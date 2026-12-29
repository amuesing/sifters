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
from sieve import (ARRANGEMENTS, SEAMS, SHADOWS, VARIATIONS, build_binary, form_timeline, graded,
                   is_form, parity_plan,
                   seam_stations, source_of, table_plans,
                   true_period, voice_configs, walk_timeline)
from accents import (derive_weather, create_accent_binaries, duplicate_passes, notes_for_steps,
                     shared_velocity_levels, states_met, velocities_of)
from midi import (commit_staged, output_dir, get_step_ticks, make_track, meter_for, staged_output,
                  step_starts, tempo_bpm, ticks_per_quarter, save_tracks, voice_events)
from check import check_live_set, check_presets, check_wavetables, verify
from pitch import BY_FORM, check_scale, degrees, form_orders, roots
from wavetable import (install_into_serum, serum_folder, serum_presets_folder,
                       serum_tables_folder, write_wavetables)
from serum import install_presets, presets_folder, presets_for, write_presets
from live import block_offsets, install_live_set, write_live_set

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
    layer: int                 # its rhythm's length in steps: a statement
    durations: np.ndarray      # each step's length, in ticks
    heard: np.ndarray          # the sieve step each step sounds (its turn undone)
    bars: list[int]            # the steps where its bars begin (a meter each)
    clips: list[int]           # the steps where its clips begin (in the Live Set)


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


def statement_plans(base_binaries, note_layers, units, passes, arrangement, start=None):
    """Each voice's statements, [(shift, unit), ...], and the form that made them: the
    sieve's table where config asks for it and it applies (sieve.table_plans), walked in
    the `arrangement`'s order, otherwise each voice stating its rhythm to parity, each
    pass turned (sieve.parity_plan)."""
    if config.FORM not in (None, 'table'):
        raise ValueError(f"FORM = {config.FORM!r}: known forms are 'table' and None. "
                         f"Nothing was written.")
    if config.FORM == 'table':
        plans, why = table_plans(base_binaries, note_layers, units, passes, arrangement, start)
        if plans:
            return plans, 'table'
        shadows = [c['name'] for c in voice_configs() if is_form(c)]
        if shadows:
            raise ValueError(f"the table does not apply ({why}), and {', '.join(shadows)} "
                             f"hear{'s' if len(shadows) == 1 else ''} it ('relationship': "
                             f"'form'): a shadow has no rows or columns to hear without it. "
                             f"Take the 'form' voices out of config for this setting. "
                             f"Nothing was written.")
        print(f"  The table does not apply ({why}): each voice states its rhythm to "
              f"parity instead, each pass turned.")
    shadows = [c['name'] for c in voice_configs() if is_form(c)]
    if shadows:
        raise ValueError(f"FORM = None, and {', '.join(shadows)} hear the table ('relationship': "
                         f"'form'). Take the 'form' voices out of config, or set FORM = "
                         f"'table'. Nothing was written.")
    return {name: parity_plan(note_layers[name], passes[name], units[name], name)
            for name in note_layers}, 'parity'


def voice_timelines(base_binaries, plans, passes, form):
    """{voice: (rhythm, ticks of each step, the sieve step each sounds, where its bars
    begin, where its clips begin)}. A voice that states its rhythm has a bar and a clip per
    statement (sieve.walk_timeline), its seams graded where SEAMS asks and the table gives
    it two speeds (sieve.graded). A shadow ('form') is its source's statements, a step
    each, each as long as the source's statement (sieve.form_timeline), tolling through the
    source's rests where SHADOWS asks: a bar a step, and
    a clip per group of them, the source's row or column of the table (the source's passes
    to parity: A's 5, B's 8)."""
    if config.SEAMS not in SEAMS:
        raise ValueError(f"SEAMS = {config.SEAMS!r}: known seams are "
                         f"{', '.join(map(repr, SEAMS))}. Nothing was written.")
    if config.SHADOWS not in SHADOWS:
        raise ValueError(f"SHADOWS = {config.SHADOWS!r}: known shadows are "
                         f"{', '.join(map(repr, SHADOWS))}. Nothing was written.")
    stations = None
    if config.SEAMS == 'graded' and form == 'table':
        units = {unit for plan in plans.values() for _, unit in plan}
        layer = len(next(iter(base_binaries[name] for name in plans)))
        stations = seam_stations(max(units), min(units), [passes[n] for n in plans], layer)
    found, lengths = {}, {}
    for cfg in voice_configs():
        name = cfg['name']
        if is_form(cfg):
            continue
        rhythm, durations, heard, bars = walk_timeline(base_binaries[name], plans[name])
        if stations:
            durations = graded(durations, plans[name], len(base_binaries[name]), stations)
        found[name] = (rhythm, durations, heard, bars, bars)
        size = len(base_binaries[name])
        lengths[name] = [int(durations[k:k + size].sum()) for k in range(0, len(durations), size)]
    for cfg in voice_configs():
        if is_form(cfg):
            source = source_of(cfg)
            rhythm, durations, heard, bars = form_timeline(base_binaries[source], plans[source],
                                                           lengths[source],
                                                           toll=config.SHADOWS == 'toll')
            found[cfg['name']] = (rhythm, durations, heard, bars,
                                  list(range(0, len(rhythm), passes[source])))
    return {cfg['name']: found[cfg['name']] for cfg in voice_configs()}


def describe_plans(plans, note_layers, units, form, timelines, start=None):
    """What each voice plays, said once."""
    if form == 'table':
        slow, fast = max(units.values()), min(units.values())
        print(f"\nThe form: the sieve's table, a statement per step, on {slow} ticks a step "
              f"where the sieve strikes and {fast} where it rests")
        between = sorted({int(d) for name in plans for d in timelines[name][1]} - {slow, fast},
                         reverse=True)
        print("  The seams" + (f", graded: a change of speed passes through "
                               f"{' and '.join(map(str, between))} ticks a step, mirrored "
                               f"about the barline, every length unchanged" if between
                               else ": a change of speed is a jump at the barline"))
        first = next(iter(plans))
        layer = note_layers[first]
        cell = -plans[first][0][0] % layer
        print(f"  The start: " + (f"framed, the reading moved to begin on step {cell}, so the "
                                  f"piece opens and closes on its calmest statements"
                                  if start == 'framed' else
                                  f"a variation of the framed start, the reading moved to "
                                  f"begin on step {cell}" if isinstance(start, int) else
                                  f"the reading begins on step {cell}"))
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
    for cfg in voice_configs():
        if is_form(cfg):
            source = source_of(cfg)
            strokes = sum(1 for _, unit in plans[source] if unit == max(units.values()))
            rests = len(plans[source]) - strokes
            print(f"  {cfg['name']}: {source}'s form, a step per statement of {source}'s: a "
                  f"stroke where {source}'s statement enters the sieve on a stroke, held "
                  f"through it ({strokes} of {len(plans[source])}), "
                  + (f"and its last note tolled again at each rest ({rests}), "
                     if config.SHADOWS == 'toll' else "")
                  + f"a clip per "
                  f"{len(timelines[cfg['name']][4]) and len(plans[source]) // len(timelines[cfg['name']][4])} "
                  f"statements")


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

def choose_meters(timelines):
    """Each voice's meters: one bar is one statement for a voice that states its rhythm
    (psappha's 40 sixteenths 40/16, its 40 steps of 5/32 of a quarter 25/16), one step for a
    shadow (a step being a whole statement); a time signature wherever that changes. And
    the ensemble's, for the Live Set, the bar every bar is a whole number of."""
    meters, lengths, said = {}, [], []
    for name, (_, durations, _, bars, _) in timelines.items():
        starts = step_starts(durations)
        changes = []
        for first, last in zip(bars, [*bars[1:], len(durations)]):
            bar = starts[last] - starts[first]
            lengths.append(bar)
            meter = meter_for(bar)
            if meter is None:
                meter = config.TIME_SIGNATURE
                print(f"  !! {name}: no meter lands on its {bar}-tick bar — "
                      f"{meter[0]}/{meter[1]} instead; a host will pad it")
            if not changes or changes[-1][1] != meter:
                changes.append((starts[first], meter))
        meters[name] = changes
        used = sorted({meter for _, meter in changes}, key=lambda m: -m[0] / m[1])
        said.append(f"{name} {', '.join(f'{n}/{d}' for n, d in used)}")
    ensemble_meter = meter_for(math.gcd(*lengths)) or config.TIME_SIGNATURE
    print(f"\n  Meters, a bar a statement: {'; '.join(said)}; the ensemble's "
          f"{ensemble_meter[0]}/{ensemble_meter[1]}, the bar every bar is made of")
    return meters, ensemble_meter


def build_voices(fields, note_layers, base_binaries, keys, weather, timelines, orders):
    """Each voice: wherever it sounds, its drum's key plus its degree there, in the order
    its form gives (`orders`), or its walk's where there is none."""
    walks = degrees({name: f['velocities'] for name, f in fields.items()}, note_layers,
                    base_binaries, keys, {name: t[2] for name, t in timelines.items()}, orders,
                    {name: step_starts(t[1]) for name, t in timelines.items()})
    return [Voice(name=cfg['name'],
                  notes=notes_for_steps(fields[cfg['name']]['velocities'],
                                        lambda step, n=cfg['name']: keys[n] + walks[n][step]),
                  velocities=fields[cfg['name']]['velocities'],
                  step_ticks=get_step_ticks(cfg),
                  accents=weather,
                  layer=note_layers[cfg['name']],
                  durations=timelines[cfg['name']][1],
                  heard=timelines[cfg['name']][2],
                  bars=timelines[cfg['name']][3],
                  clips=timelines[cfg['name']][4])
            for cfg in voice_configs()]


def write_set(voices, total_ticks, meters, ensemble_meter, parity, prefix, weather):
    """`<prefix>.mid`: one track per voice, named for it, each its whole statement.
    Dragged into a DAW it becomes one track per voice."""
    stamp = provenance(prefix, parity, weather)
    print(f"\n  provenance stamped on every track: cfg={config_fingerprint()}\n")
    tracks = []
    for voice in voices:
        line = f"{stamp} voice={voice.name} accents={'+'.join(voice.accents)}"
        events = voice_events(voice.notes, voice.velocities, voice.durations, total_ticks)
        tracks.append(make_track(voice.name, events, total_ticks, meters[voice.name], line))
    save_tracks(tracks, prefix, total_ticks, ensemble_meter,
                note=f", a track per voice: {', '.join(v.name for v in voices)}")
    return [prefix]


def render_midi(piece, base_binaries, written, failed):
    """One arrangement's MIDI file, `<prefix>.mid`, written and verified."""
    print(f"\n{'=' * 70}\nThe MIDI{piece['heading']}: a track per voice, each playing its "
          f"sieve as a scale ({piece['pitches']})")
    voices = build_voices(piece['fields'], piece['note_layers'], base_binaries, piece['keys'],
                          piece['weather'], piece['timelines'], piece['orders'])
    written += write_set(voices, piece['total_ticks'], piece['meters'], piece['ensemble_meter'],
                         piece['parity'], piece['prefix'], piece['weather'])
    if not verify(voices, piece['periods'], piece['total_ticks'], piece['note_layers'],
                  base_binaries, piece['prefix'], piece['weather'], piece['parity']):
        failed.append(f"MIDI ({piece['prefix']})")
    return voices


def played_velocities(voices):
    """Every velocity the piece's notes use: the frames that are heard."""
    return sorted({int(v) for voice in voices for v in voice.velocities if v})


def every_voice(pieces):
    """The voices of every arrangement rendered, for what they share: the frames heard."""
    return [voice for piece in pieces for voice in piece['voices']]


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
              "filter the notes move and velocity opens, decays, strike, the 1:1, the FM "
              "depth from the pitch, phase, tables and routings")


def blocks_of(pieces):
    """The Live Set's blocks of scenes, one per arrangement rendered: (its name, or None
    when there is one, its voices, its length in ticks)."""
    arranged = [piece for piece in pieces if not piece['variation']]
    return [(piece['arrangement'] if len(arranged) > 1 else None, piece['voices'],
             piece['total_ticks']) for piece in arranged]


def lanes_of(pieces):
    """The Live Set's variation tracks: (the variation's label, its voices that state the
    rhythm), a track each beside the piece's own, its shadows left to the piece's own."""
    return [(piece['variation'], [voice for voice, cfg in zip(piece['voices'], voice_configs())
                                  if not is_form(cfg)])
            for piece in pieces if piece['variation']]


def render_live_set(pieces, base_binaries, units, written, failed):
    heard = played_velocities(every_voice(pieces))
    print(f"\n{'=' * 70}\nThe Live Set: open it and launch scene 1\n")
    patches = {name.removeprefix(f"{serum_folder()} "): patch
               for name, (patch, _) in presets_for(base_binaries, units, heard).items()}
    lanes = lanes_of(pieces)
    written += write_live_set(blocks_of(pieces), patches, pieces[0]['ensemble_meter'],
                              output_dir('live'), lanes)
    problems = check_live_set(config.TITLE, [voice.name for voice in pieces[0]['voices']]
                              + [f"{voice.name} {label}" for label, voices in lanes
                                 for voice in voices])
    for problem in problems:
        print(f"    - {problem}")
    if problems:
        failed.append('Live Set')
    else:
        print("  Live Set verified: read back with readers of its own and held to the MIDI "
              "file (every note) and the presets (every value of every patch)")


# ------------------------------------------------------------------------ the run

def next_steps(pieces):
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
        lanes = lanes_of(pieces)
        if lanes:
            print(f"    The variations, off until you switch them on (each track's activator): "
                  + "; ".join(f"{', '.join(f'{v.name} {label}' for v in voices)}"
                              for label, voices in lanes))
        if len(blocks_of(pieces)) > 1:
            starts = block_offsets(blocks_of(pieces))
            print("    The arrangements, each the whole piece: "
                  + "; ".join(f"scene {start + 1}, {piece['arrangement']}"
                              for start, piece in zip(starts, [p for p in pieces
                                                                if not p['variation']])))
    else:
        mid = os.path.relpath(os.path.join(config.OUTPUT_DIRS['mid'], f"{config.TITLE}.mid"), HERE)
        print(f"\n  Next, in Ableton, at {tempo_bpm()} BPM:"
              f"\n    1. drag {mid} in: one track per voice, {', '.join(names)}"
              f"\n    2. on each track, Serum with the preset of the same name ('{folder} "
              f"{names[0]}' ...), under User > {config.SERUM_PROJECT} > {folder}")
    if '--install-serum' not in sys.argv:
        print("    (run once with --install-serum to put the presets and tables in Serum)")


def asked_arrangements():
    """The arrangements config asks for (ARRANGEMENTS), the first the piece's own."""
    asked = list(config.ARRANGEMENTS)
    unknown = [a for a in asked if a not in ARRANGEMENTS]
    if not asked or unknown or len(set(asked)) != len(asked):
        raise ValueError(f"ARRANGEMENTS = {config.ARRANGEMENTS!r}: name one or more of "
                         f"{', '.join(map(repr, ARRANGEMENTS))}, each once (the first is the "
                         f"piece's own). Nothing was written.")
    return asked


def prefix_for(index, arrangement):
    """An arrangement's file name: the piece's own (the first) is `<TITLE>`, each other
    `<TITLE> <arrangement>`."""
    return config.TITLE if index == 0 else f"{config.TITLE} {arrangement}"


def arrange(arrangement, prefix, several, base_binaries, note_layers, units, walkers, parity,
            passes, start=None, variation=None):
    """One arrangement worked out in full, before anything is written: its form, its
    voices' timelines, weather, accents, length, meters and scale. Returns its piece (a
    dict), every value the writing needs."""
    heading = f", {arrangement}" if several else ""
    if variation:
        heading = f", the variation {variation}"
        print(f"\n{'#' * 70}\nThe variation {variation}: {prefix}")
    elif several:
        print(f"\n{'#' * 70}\nThe arrangement '{arrangement}'"
              + (" (the piece's own)" if prefix == config.TITLE else "") + f": {prefix}")
    # Every voice's statements (the form), and each voice's whole timeline.
    plans, form = statement_plans({n: base_binaries[n] for n in walkers},
                                  {n: note_layers[n] for n in walkers},
                                  {n: units[n] for n in walkers}, passes, arrangement, start)
    timelines = voice_timelines(base_binaries, plans, passes, form)
    for cfg in voice_configs():
        if is_form(cfg):                # a shadow's layer: one step per source statement
            note_layers[cfg['name']] = len(timelines[cfg['name']][0])
    rhythms = {name: t[0] for name, t in timelines.items()}
    weather = config.WEATHER or derive_weather(base_binaries, voice_configs()[0]['sieve'],
                                               note_layers, rhythms)
    print("\nWeather " + ("(from config)" if config.WEATHER else "(derived from the sieve)")
          + ": " + ", ".join(f"{k} = {v}" for k, v in weather.items()))
    require_static_weather(weather, note_layers)
    fields = {name: accent_field(rhythm, weather) for name, rhythm in rhythms.items()}
    prepare_accents(fields, note_layers, weather)
    require_distinct_passes(fields, note_layers)
    describe_plans(plans, note_layers, {n: units[n] for n in walkers}, form, timelines, start)

    periods = {name: int(sum(t[1])) for name, t in timelines.items()}
    total_ticks = require_one_length(periods, parity, form)
    seconds = total_ticks * 60 / (ticks_per_quarter() * tempo_bpm())
    print(f"\n  Every voice {total_ticks} ticks = {seconds:.1f} s "
          f"({int(seconds // 60)} min {seconds % 60:.0f} s) at {tempo_bpm()} BPM")
    meters, ensemble_meter = choose_meters(timelines)

    # The scale is checked before ANY writes. The notes in the form's order where the table
    # gives one (pitch.form_orders), and with 'arrival' brought in as the form reaches them.
    keys = roots(base_binaries, units)
    orders = form_orders(plans) if config.PITCH_ORDER in BY_FORM and form == 'table' else None
    if config.PITCH_ORDER in BY_FORM and orders is None:
        print("  Without the table there is no form to order the notes: each voice walks "
              "them by chance instead.")
    pitches = check_scale(note_layers, keys, orders is not None)
    return {'arrangement': arrangement, 'prefix': prefix, 'heading': heading, 'form': form,
            'variation': variation, 'plans': plans,
            'timelines': timelines, 'note_layers': note_layers, 'weather': weather,
            'fields': fields, 'periods': periods, 'total_ticks': total_ticks,
            'meters': meters, 'ensemble_meter': ensemble_meter, 'keys': keys,
            'orders': orders, 'pitches': pitches,
            'parity': total_ticks if form == 'table' else parity}


def variation_pieces(pieces, base_binaries, note_layers, units, walkers, parity, passes):
    """THE VARIATIONS (VARIATIONS 'framed', dois_70): the framed start's family beyond its
    first (sieve.framed_family), each worked out as a whole piece of its own, `<TITLE> from
    <step>` after the step its reading begins on. The Live Set gives each its own pair of
    tracks, A and B, off, beside the piece's own (render_live_set)."""
    if config.VARIATIONS not in VARIATIONS:
        raise ValueError(f"VARIATIONS = {config.VARIATIONS!r}: known variations are "
                         f"{', '.join(map(repr, VARIATIONS))}. Nothing was written.")
    if not config.VARIATIONS:
        return []
    if config.START != 'framed':
        raise ValueError(f"VARIATIONS = {config.VARIATIONS!r} varies the framed start: set START "
                         f"= 'framed' too. Nothing was written.")
    if len(pieces) > 1:
        raise ValueError(f"VARIATIONS = {config.VARIATIONS!r} varies one arrangement, and "
                         f"ARRANGEMENTS names {len(pieces)}: name one, or set VARIATIONS = "
                         f"None. Nothing was written.")
    primary = pieces[0]
    if primary['form'] != 'table':
        print("  Without the table there is no framed start to vary: no variations.")
        return []
    args = ({n: base_binaries[n] for n in walkers}, {n: note_layers[n] for n in walkers},
            {n: units[n] for n in walkers}, passes, primary['arrangement'])
    family, _ = table_plans(*args, family=True)
    first = walkers[0]
    layer = note_layers[first]
    found = []
    for move in family[1:]:
        plans, _ = table_plans(*args, start=move)
        label = f"from {-plans[first][0][0] % layer}"
        found.append(arrange(primary['arrangement'], f"{config.TITLE} {label}", False,
                             base_binaries, dict(note_layers), units, walkers, parity, passes,
                             start=move, variation=label))
    print(f"\n  The variations: {len(found)}, " + ", ".join(p['variation'] for p in found)
          + " (the framed start's family; the piece's own, "
          + f"from {-primary['plans'][first][0][0] % layer}, ranks first)")
    return found


def main():
    """The whole process, in order."""
    unknown = [arg for arg in sys.argv[1:] if arg.startswith('-') and arg not in OPTIONS]
    if unknown:
        sys.exit(f"unknown option(s) {unknown}; compose.py takes {', '.join(OPTIONS)} "
                 f"(see the top of compose.py). Nothing was written.")

    base_binaries, note_layers = derive_note_layers()
    units = {cfg['name']: get_step_ticks(cfg) for cfg in voice_configs()}
    # The voices that state the rhythm make the form; a shadow ('form') hears it.
    walkers = [cfg['name'] for cfg in voice_configs() if not is_form(cfg)]
    parity = parity_point({n: note_layers[n] for n in walkers}, {n: units[n] for n in walkers})
    # How often each voice states its rhythm before parity.
    passes = {n: parity // (note_layers[n] * units[n]) for n in walkers}
    print(f"  Tempo: {tempo_bpm()} BPM"
          + (" (config)" if config.TEMPO_BPM else
             f" (derived: the fastest step lasts {config.FASTEST_STEP_SECONDS} s)"))

    # THE ARRANGEMENTS: each the whole piece, its form walked in another order. Without
    # the table there is one order only, and one rendering.
    asked = asked_arrangements()
    pieces = []
    for index, arrangement in enumerate(asked):
        piece = arrange(arrangement, prefix_for(index, arrangement), len(asked) > 1,
                        base_binaries, dict(note_layers), units, walkers, parity, passes,
                        config.START)
        pieces.append(piece)
        if piece['form'] != 'table':
            if len(asked) > 1:
                print(f"  Without the table there is one order only: the other "
                      f"arrangements ({', '.join(asked[1:])}) are not rendered.")
            pieces[0]['heading'] = ''
            break

    pieces += variation_pieces(pieces, base_binaries, note_layers, units, walkers, parity, passes)

    # Everything renders into a staging folder: nothing moves into place until every file
    # has been written and verified.
    failed, written = [], []
    with staged_output():
        for piece in pieces:
            piece['voices'] = render_midi(piece, base_binaries, written, failed)
        heard = played_velocities(every_voice(pieces))
        if config.WAVETABLES and not failed:
            render_wavetables(base_binaries, heard, written, failed)
        if config.SERUM_PRESETS and config.WAVETABLES and not failed:
            render_presets(base_binaries, units, heard, written, failed)
        if config.LIVE_SET and config.SERUM_PRESETS and config.WAVETABLES and not failed:
            render_live_set(pieces, base_binaries, units, written, failed)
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
        next_steps(pieces)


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
