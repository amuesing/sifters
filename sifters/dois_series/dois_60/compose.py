"""Run the composition: config -> voices -> files -> checks.

    python3 compose.py                    the piece in config.py: the MIDI into mid/, the
                                          wavetables into wavetables/, the Serum presets
                                          into presets/, the Live Set into live/
        --install-serum                   also install the wavetables and presets in Serum,
                                          and the Live Set in config's LIVE_PROJECT
"""
import sys

if sys.version_info < (3, 14):
    sys.exit(f"sifters needs Python 3.14 or later (the Serum presets are compressed with its "
             f"compression.zstd); this is Python {sys.version.split()[0]}")

import hashlib
import importlib.metadata
import json
import math
import os
from dataclasses import dataclass

import numpy as np

import config
from sieve import (build_binary, parity_plan, table_plans, true_period, turned_rhythm,
                   voice_configs)
from accents import (derive_weather, create_accent_binaries, duplicate_passes, notes_for_steps,
                     shared_velocity_levels, states_met, velocities_of)
from midi import (commit_staged, output_dir, get_step_ticks, make_track, meter_for, staged_output,
                  statement_starts, tempo_bpm, ticks_per_quarter, save_tracks, voice_events)
from check import check_live_set, check_presets, check_wavetables, verify
from pitch import check_scale, degrees, roots
from wavetable import (install_into_serum, serum_folder, serum_presets_folder,
                       serum_tables_folder, write_wavetables)
from serum import install_presets, presets_folder, presets_for, write_presets
from live import install_live_set, write_live_set

HERE = os.path.dirname(os.path.abspath(__file__))
OPTIONS = ('--install-serum',)
# The files the outputs are built on, besides the code: in the provenance stamp too.
TEMPLATES = ('serum_init.json', 'serum_controller.json', 'live_template.als')


@dataclass
class Voice:
    """One voice's notes, velocities, timing and accents."""
    name: str
    notes: list[list[int]]
    velocities: np.ndarray
    step_ticks: int            # its own unit: the one its drum and its walk are tuned to
    accents: dict[str, str]
    layer: int                 # its rhythm's length in steps: a statement (a clip in Live)
    units: list[int]           # each statement's step, in ticks
    shifts: list[int]          # each statement's turn of the sieve


# ------------------------------------------------------------------- provenance

def config_fingerprint():
    """A short hash of everything that determines the output: settings, code, Serum's init
    patch (every preset is built on it), libraries. Not where the project sits: the output
    folders and config's own `_HERE` are left out, so the same piece renders the same bytes
    in any folder."""
    settings = {key: value for key, value in sorted(vars(config).items())
                if key.isupper() and not key.startswith('_')
                and key not in ('OUTPUT_DIRS', 'LIVE_PROJECT')}
    source = {name: hashlib.sha256(open(os.path.join(HERE, name), 'rb').read()).hexdigest()
              for name in sorted(os.listdir(HERE))
              if name.endswith('.py') or name in TEMPLATES}
    libraries = {name: importlib.metadata.version(name)
                 for name in ('mido', 'music21', 'numpy')}
    document = json.dumps({'settings': settings, 'source': source,
                           'libraries': libraries}, sort_keys=True, default=repr)
    return hashlib.sha256(document.encode()).hexdigest()[:8]


def provenance(prefix, parity, weather):
    """The text stamped on every track: what made it, never when (so a re-render with
    no musical change rewrites nothing)."""
    return (f"{prefix} cfg={config_fingerprint()} "
            f"parity={parity} tempo={tempo_bpm()} "
            f"weather={'+'.join(weather)} sieve={voice_configs()[0]['sieve']}")


# ------------------------------------------------------- the rhythm and its parity

def derive_note_layers():
    """Every voice's pattern and the period it actually closes on: measured, never
    declared, so an independent sieve or an early-closing derivation carries its own."""
    base_binaries, note_layers = {}, {}
    for cfg in voice_configs():
        binary, period = build_binary(cfg, base_binaries)
        base_binaries[cfg['name']] = binary
        note_layers[cfg['name']] = period

    distinct = sorted(set(note_layers.values()))
    print("Note layers (each derived from that voice's own sieve): "
          + ", ".join(f"{n} {p}" for n, p in note_layers.items())
          + (f"  — all {distinct[0]} steps\n" if len(distinct) == 1
             else f"  — {len(distinct)} different periods in play\n"))
    print("Densities:")
    for cfg in voice_configs():
        b = base_binaries[cfg['name']]
        print(f"  {cfg['name']}: {b.sum()}/{len(b)} steps ({100 * b.mean():.1f}%)")
    return base_binaries, note_layers


def parity_point(note_layers, units):
    """P: the first tick at which every voice has finished a whole number of layers."""
    parity = math.lcm(*(note_layers[n] * units[n] for n in note_layers))
    print("\nParity — the first convergence of the raw rhythms:")
    for n in note_layers:
        raw = note_layers[n] * units[n]
        print(f"  {n}: {note_layers[n]} steps x {units[n]} = {raw} ticks, "
              f"restated {parity // raw}x to reach parity")
    print(f"  P = LCM = {parity} ticks = {parity / (ticks_per_quarter() * 4):g} bars "
          f"of 4/4 = {parity * 60 / (ticks_per_quarter() * tempo_bpm()):g} s\n")
    return parity


def require_static_weather(weather, note_layers):
    """The weather's TRUE period must divide every note layer, or it would move against
    the layer and push the piece past first parity."""
    for label, expression in weather.items():
        period = true_period(expression, quiet=True)
        against = {name: layer for name, layer in note_layers.items() if layer % period}
        if against:
            raise ValueError(
                f"weather {label!r} = {expression!r} has period {period}, which does not "
                f"divide these note layers: {against}. A weather accent must be static "
                f"within the layer, or it would push the piece past first parity. "
                f"Nothing was written.")


# ------------------------------------------------------------------ the accents

def accent_field(rhythm, weather):
    """One voice's whole statement (its rhythm, every pass with its turn) and the weather
    across it, sampled at the voice's OWN step index, so every voice is under one weather."""
    return {'rhythm': rhythm, 'accents': create_accent_binaries(weather, len(rhythm))}


def prepare_accents(fields, note_layers, weather):
    """The piece's one velocity table and every voice's velocities, computed ONCE."""
    levels = shared_velocity_levels({n: f['accents'] for n, f in fields.items()})
    print("  velocity table, shared by every voice: "
          + " ".join(str(v) for _, v in sorted(levels.items())))
    for got in fields.values():
        got['velocities'] = velocities_of(got, levels)

    full = len(levels)
    met = {name: states_met(f['rhythm'], f['accents'], list(weather))
           for name, f in fields.items()}
    print("  accent states: " + ("every voice at its ceiling ("
                                 if set(met.values()) == {full} else "states used (")
          + ", ".join(f"{name} {got}/{full}" for name, got in met.items()) + ")")


def require_distinct_passes(fields, note_layers):
    """Principle III, checked BEFORE any file is replaced (check.py checks it again)."""
    found = {name: duplicate_passes(f['velocities'], note_layers[name])
             for name, f in fields.items()}
    bare = {name: pairs for name, pairs in found.items() if pairs}
    if bare:
        raise ValueError(
            f"identical passes ({bare}): the turn left two statements of a voice the same, "
            f"so the repetition parity forces would be bare — Principle III. Nothing was "
            f"written.")


def statement_plans(base_binaries, note_layers, units, passes):
    """Each voice's statements, [(shift, unit), ...], and the form that made them: the
    sieve's table where config asks for it and it applies (sieve.table_plans), otherwise
    each voice stating its rhythm to parity, each pass turned (sieve.parity_plan)."""
    if config.FORM not in (None, 'table'):
        raise ValueError(f"FORM = {config.FORM!r}: known forms are 'table' and None. "
                         f"Nothing was written.")
    if config.FORM == 'table':
        plans, why = table_plans(base_binaries, note_layers, units, passes)
        if plans:
            return plans, 'table'
        print(f"  The table does not apply ({why}): each voice states its rhythm to "
              f"parity instead, each pass turned.")
    return {name: parity_plan(note_layers[name], passes[name], units[name], name)
            for name in note_layers}, 'parity'


def describe_plans(plans, note_layers, units, form):
    """What each voice plays, said once."""
    if form == 'table':
        slow, fast = max(units.values()), min(units.values())
        print(f"\nThe form: the sieve's table, a statement per step, on {slow} ticks a step "
              f"where the sieve strikes and {fast} where it rests")
    else:
        print("\nThe form: each voice states its rhythm to parity, each pass turned")
    for name, plan in plans.items():
        layer = note_layers[name]
        on = {unit: sum(1 for _, u in plan if u == unit) for unit in sorted({u for _, u in plan},
                                                                          reverse=True)}
        print(f"  {name}: {len(plan)} statement(s) of its {layer}-step rhythm ("
              + ", ".join(f"{count} on {unit} ticks" for unit, count in on.items())
              + "), turned " + " ".join(str(shift) for shift, _ in plan[:12])
              + (" ..." if len(plan) > 12 else ""))


def require_one_length(periods, parity, form):
    """Every voice fills the same time, checked before writing. In the table each voice
    makes every statement once, so they are the same length by construction; to parity
    the length must be the FIRST convergence (Principle II)."""
    if len(set(periods.values())) != 1:
        raise ValueError(f"voice lengths {periods} differ: the voices must fill the same "
                         f"time. Nothing was written.")
    if form == 'parity' and set(periods.values()) != {parity}:
        raise ValueError(
            f"voice periods {periods} are not all the first convergence {parity}. A "
            f"voice must make exactly the restatements parity requires, no more and "
            f"no fewer — Principle II. Nothing was written.")
    return next(iter(periods.values()))


# ------------------------------------------------------------------- writing

def choose_meters(plans, note_layers):
    """Each voice's meters: one bar is one statement (psappha's 40 sixteenths 40/16, its 40
    steps of 5/32 of a quarter 25/16), a time signature wherever that changes; and the
    ensemble's, for the Live Set, the bar every statement is a whole number of."""
    meters, lengths, said = {}, [], []
    for name, plan in plans.items():
        units = [unit for _, unit in plan]
        changes = []
        for start, unit in zip(statement_starts(units, note_layers[name]), units):
            bar = note_layers[name] * unit
            lengths.append(bar)
            meter = meter_for(bar)
            if meter is None:
                meter = config.TIME_SIGNATURE
                print(f"  !! {name}: no meter lands on its {bar}-tick statement — "
                      f"{meter[0]}/{meter[1]} instead; a host will pad it")
            if not changes or changes[-1][1] != meter:
                changes.append((start, meter))
        meters[name] = changes
        used = sorted({meter for _, meter in changes}, key=lambda m: -m[0] / m[1])
        said.append(f"{name} {', '.join(f'{n}/{d}' for n, d in used)}")
    ensemble_meter = meter_for(math.gcd(*lengths)) or config.TIME_SIGNATURE
    print(f"\n  Meters, a statement a bar: {'; '.join(said)}; the ensemble's "
          f"{ensemble_meter[0]}/{ensemble_meter[1]}, the bar every statement is made of")
    return meters, ensemble_meter


def build_voices(fields, note_layers, base_binaries, keys, weather, plans):
    """Each voice: wherever it sounds, its drum's key plus the degree its walk is on."""
    walks = degrees({name: f['velocities'] for name, f in fields.items()}, note_layers,
                    base_binaries, keys,
                    {name: [shift for shift, _ in plan] for name, plan in plans.items()})
    return [Voice(name=cfg['name'],
                  notes=notes_for_steps(fields[cfg['name']]['velocities'],
                                        lambda step, n=cfg['name']: keys[n] + walks[n][step]),
                  velocities=fields[cfg['name']]['velocities'],
                  step_ticks=get_step_ticks(cfg),
                  accents=weather,
                  layer=note_layers[cfg['name']],
                  units=[unit for _, unit in plans[cfg['name']]],
                  shifts=[shift for shift, _ in plans[cfg['name']]])
            for cfg in voice_configs()]


def write_set(voices, total_ticks, meters, ensemble_meter, parity, prefix, weather):
    """`<prefix>.mid`: one track per voice, named for it, each its whole statement.
    Dragged into a DAW it becomes one track per voice."""
    stamp = provenance(prefix, parity, weather)
    print(f"\n  provenance stamped on every track: cfg={config_fingerprint()}\n")
    tracks = []
    for voice in voices:
        line = f"{stamp} voice={voice.name} accents={'+'.join(voice.accents)}"
        events = voice_events(voice.notes, voice.velocities, voice.units, voice.layer,
                              total_ticks)
        tracks.append(make_track(voice.name, events, total_ticks, meters[voice.name], line))
    save_tracks(tracks, prefix, total_ticks, ensemble_meter,
                note=f", a track per voice: {', '.join(v.name for v in voices)}")
    return [prefix]


def render_midi(fields, note_layers, base_binaries, periods, total_ticks, meters,
                ensemble_meter, parity, weather, keys, pitches, plans, written, failed):
    """The MIDI file, written and verified."""
    print(f"\n{'=' * 70}\nThe MIDI: a track per voice, each playing its sieve as a scale "
          f"({pitches})")
    voices = build_voices(fields, note_layers, base_binaries, keys, weather, plans)
    written += write_set(voices, total_ticks, meters, ensemble_meter, parity, config.TITLE,
                         weather)
    if not verify(voices, periods, total_ticks, note_layers, base_binaries, config.TITLE,
                  weather, parity):
        failed.append('MIDI')
    return voices


def played_velocities(voices):
    """Every velocity the piece's notes use: the frames that are heard."""
    return sorted({int(v) for voice in voices for v in voice.velocities if v})


def render_wavetables(base_binaries, heard, written, failed):
    print(f"\n{'=' * 70}\nSerum wavetables: a frame for every velocity the piece plays, "
          f"dull to bright in equal steps, each an FM pair of one of the voice's numbers over "
          f"its complement's\n")
    written += write_wavetables(base_binaries, heard, config.TITLE, output_dir('wavetables'))
    problems = check_wavetables(base_binaries, config.TITLE)
    for problem in problems:
        print(f"    - {problem}")
    if problems:
        failed.append('wavetables')
    else:
        print("  wavetables verified: Serum 2's format and a non-factory marker; a frame "
              "for each velocity played, each landing on its own; every frame measured "
              "with an FFT and matched by Bessel's series to the FM pair that meets its "
              "step of an even climb from the voice's first number to its last (the "
              "number just under the step, over its complement's lowest coprime one), "
              "nothing above the bound; one level across every frame")


def render_presets(base_binaries, units, heard, written, failed):
    print(f"\n{'=' * 70}\nSerum presets: one per voice, named for its track, the voice's "
          f"drum frequency-modulated by its complement\n")
    written += write_presets(base_binaries, units, heard, output_dir('presets'))
    problems = check_presets(base_binaries, units, config.TITLE)
    for problem in problems:
        print(f"    - {problem}")
    if problems:
        failed.append('presets')
    else:
        print("  presets verified: each read back by a reader of its own (container, hash, "
              "CBOR), and every derived number recomputed: the drum's pitch (fixed), the "
              "filter the walk moves and velocity opens, decays, strike, the 1:1, the FM "
              "depth from the pitch, phase, tables and routings")


def render_live_set(voices, base_binaries, units, total_ticks, meter, written, failed):
    heard = played_velocities(voices)
    print(f"\n{'=' * 70}\nThe Live Set: open it and launch scene 1\n")
    patches = {name.removeprefix(f"{serum_folder()} "): patch
               for name, (patch, _) in presets_for(base_binaries, units, heard).items()}
    written += write_live_set(voices, patches, total_ticks, meter, output_dir('live'))
    problems = check_live_set(config.TITLE, [voice.name for voice in voices])
    for problem in problems:
        print(f"    - {problem}")
    if problems:
        failed.append('Live Set')
    else:
        print("  Live Set verified: read back with readers of its own and held to the MIDI "
              "file (every note) and the presets (every value of every patch)")


# ------------------------------------------------------------------------ the run

def next_steps():
    """What to open, printed after a render."""
    names = [cfg['name'] for cfg in voice_configs()]
    folder = serum_folder()
    if config.LIVE_SET:
        rendered = os.path.join(config.OUTPUT_DIRS['live'], f"{config.TITLE}.als")
        installed = os.path.join(config.LIVE_PROJECT or '', f"{config.TITLE}.als")
        same = (config.LIVE_PROJECT and os.path.isfile(installed)
                and open(installed, 'rb').read() == open(rendered, 'rb').read())
        where = installed if same else os.path.relpath(rendered, HERE)
        print(f"\n  Next, in Ableton: open {where} and launch scene 1"
              f"\n    ({', '.join(names)}: a track each, Serum on its preset, a clip per "
              f"statement; it plays the whole piece once, at {tempo_bpm()} BPM)")
    else:
        mid = os.path.relpath(os.path.join(config.OUTPUT_DIRS['mid'], f"{config.TITLE}.mid"), HERE)
        print(f"\n  Next, in Ableton, at {tempo_bpm()} BPM:"
              f"\n    1. drag {mid} in: one track per voice, {', '.join(names)}"
              f"\n    2. on each track, Serum with the preset of the same name ('{folder} "
              f"{names[0]}' ...), under User > {config.SERUM_PROJECT} > {folder}")
    if '--install-serum' not in sys.argv:
        print("    (run once with --install-serum to put the presets and tables in Serum)")


def main():
    """The whole process, in order."""
    unknown = [arg for arg in sys.argv[1:] if arg.startswith('-') and arg not in OPTIONS]
    if unknown:
        sys.exit(f"unknown option(s) {unknown}; compose.py takes {', '.join(OPTIONS)} "
                 f"(see the top of compose.py). Nothing was written.")

    base_binaries, note_layers = derive_note_layers()
    units = {cfg['name']: get_step_ticks(cfg) for cfg in voice_configs()}
    parity = parity_point(note_layers, units)
    # How often each voice states its rhythm before parity.
    passes = {n: parity // (note_layers[n] * units[n]) for n in note_layers}
    print(f"  Tempo: {tempo_bpm()} BPM"
          + (" (config)" if config.TEMPO_BPM else
             f" (derived: the fastest step lasts {config.FASTEST_STEP_SECONDS} s)"))

    # Every voice's statements (the form), and its whole rhythm, each statement turned.
    plans, form = statement_plans(base_binaries, note_layers, units, passes)
    rhythms = {name: turned_rhythm(base_binaries[name], plan) for name, plan in plans.items()}
    weather = config.WEATHER or derive_weather(base_binaries, voice_configs()[0]['sieve'],
                                               note_layers, rhythms)
    print("\nWeather " + ("(from config)" if config.WEATHER else "(derived from the sieve)")
          + ": " + ", ".join(f"{k} = {v}" for k, v in weather.items()))
    require_static_weather(weather, note_layers)
    fields = {name: accent_field(rhythm, weather) for name, rhythm in rhythms.items()}
    prepare_accents(fields, note_layers, weather)
    require_distinct_passes(fields, note_layers)
    describe_plans(plans, note_layers, units, form)

    periods = {name: statement_starts([u for _, u in plan], note_layers[name])[-1]
               for name, plan in plans.items()}
    total_ticks = require_one_length(periods, parity, form)
    seconds = total_ticks * 60 / (ticks_per_quarter() * tempo_bpm())
    print(f"\n  Every voice {total_ticks} ticks = {seconds:.1f} s "
          f"({int(seconds // 60)} min {seconds % 60:.0f} s) at {tempo_bpm()} BPM")
    meters, ensemble_meter = choose_meters(plans, note_layers)

    # The scale is checked before ANY writes, and everything renders into a staging
    # folder: nothing moves into place until every file has been written and verified.
    keys = roots(base_binaries, units)
    pitches = check_scale(note_layers, keys)
    failed, written = [], []
    with staged_output():
        voices = render_midi(fields, note_layers, base_binaries, periods, total_ticks, meters,
                             ensemble_meter, total_ticks if form == 'table' else parity,
                             weather, keys, pitches, plans, written, failed)
        if config.WAVETABLES and not failed:
            render_wavetables(base_binaries, played_velocities(voices), written, failed)
        if config.SERUM_PRESETS and config.WAVETABLES and not failed:
            render_presets(base_binaries, units, played_velocities(voices), written, failed)
        if config.LIVE_SET and config.SERUM_PRESETS and config.WAVETABLES and not failed:
            render_live_set(voices, base_binaries, units, total_ticks, ensemble_meter,
                            written, failed)
        if failed:
            print(f"\n  {', '.join(failed)} FAILED verification — nothing was moved, "
                  f"the files you had are still there")
            sys.exit(1)
        commit_staged(written)

    # Only on request: the one thing that writes outside the project.
    if '--install-serum' in sys.argv and config.WAVETABLES:
        folder = serum_tables_folder()
        copied = install_into_serum(config.OUTPUT_DIRS['wavetables'], written, folder)
        print(f"\n  {len(copied)} wavetable(s) installed in Serum: {folder}"
              f"\n  In Serum, pick them from an oscillator's wavetable menu, under "
              f"'{os.path.basename(folder)}'.")
        if config.SERUM_PRESETS:
            target = presets_folder(serum_presets_folder())
            copied = install_presets(config.OUTPUT_DIRS['presets'], written, target)
            print(f"  {len(copied)} preset(s) installed in Serum's browser: {target}")
            if config.LIVE_SET:
                print("  " + install_live_set(config.OUTPUT_DIRS['live'], written,
                                              config.LIVE_PROJECT))
    if config.SERUM_PRESETS and config.WAVETABLES:
        next_steps()


if __name__ == '__main__':
    # Checked here, not in main(): the tests call main() from scripts with arguments of
    # their own. `compose.py install-serum` once rendered and installed nothing.
    stray = [arg for arg in sys.argv[1:] if not arg.startswith('-')]
    if stray:
        sys.exit(f"compose.py takes no names, only the options {', '.join(OPTIONS)}; got "
                 f"{stray} (did you mean '--{stray[0].lstrip('-')}'?). Nothing was written.")
    # A refusal from the config or the checks is a message for the author, not a crash:
    # print the message alone. Anything else keeps its traceback.
    try:
        main()
    except (ValueError, KeyError) as refusal:
        sys.exit(f"\ncompose.py refused: {refusal.args[0] if refusal.args else refusal}")
