"""Reading the rendered files back, and proving they are what was intended.

Wherever it can, a check recomputes what it tests another way than the writer did (the
velocity table from rarities, the lattice's diagonal by a search of its own, the
wavetables and presets with readers of their own, each note's key by a reckoning of its own),
so a fault in the writer cannot vouch for itself.
"""
import bisect
import gzip
import hashlib
import itertools
import math
import json
import os
import random
import re
import statistics
import struct
from compression import zstd
from fractions import Fraction
import xml.etree.ElementTree as ET

import mido
import numpy as np

import config
from accents import duplicate_passes
from sieve import evaluate, minimal_period, source_of
from midi import read_track, track_meta, gate_ticks, output_dir


def file_resolution(prefix):
    """Ticks per quarter note, as the MIDI file itself says."""
    return mido.MidiFile(set_path(prefix)).ticks_per_beat


def expected_voices():
    """The voices config asks for, as written: a sieve of its own, or ('unit') another
    voice's rhythm on a unit of its own."""
    return config.INSTRUMENT_CONFIGS


def expected_unit(cfg):
    """A voice's step in quarter notes, by this module's own reading of config: a named
    duration, a number of ticks at TICKS_PER_QUARTER_NOTE, or ('moduli') its source's step
    scaled by the smallest of the sieve's moduli (found by expected_lattice) over the
    largest."""
    if cfg.get('relationship') == 'form':
        # A shadow's own step is a statement of its source: its step times its length.
        by_name = {c['name']: c for c in expected_voices()}
        source = by_name[source_of(cfg)]
        return expected_unit(source) * len(expected_layer(source))
    if 'step_ticks' in cfg:
        return Fraction(cfg['step_ticks'], config.TICKS_PER_QUARTER_NOTE)
    if cfg['duration'] == 'moduli':
        # While its source states its rhythm (smallest modulus) times, the voice states it
        # (largest modulus) times.
        by_name = {c['name']: c for c in expected_voices()}
        moduli, _, _ = expected_lattice(cfg)
        return expected_unit(by_name[source_of(cfg)]) * Fraction(moduli[0], moduli[-1])
    return Fraction(str(config.DURATION_MULTIPLIER_KEY[cfg['duration']]))


def check_units(check, voices, prefix):
    """Every voice's step as the file plays it (its ticks over the file's resolution)
    against the step config asks for, reckoned here."""
    tpq = file_resolution(prefix)
    by_name = {c['name']: c for c in expected_voices()}
    said = []
    for voice in voices:
        want = expected_unit(by_name[voice.name])
        got = Fraction(voice.step_ticks, tpq)
        check(got == want, f"{voice.name}: steps of {got} quarter note, config gives {want}")
        said.append(f"{voice.name} {want}")
    print(f"  units, in quarter notes at {tpq} ticks each: {', '.join(said)}")
    check_statements(check, prefix)


def expected_tempo():
    """The tempo, by this module's own reckoning: TEMPO_BPM, or the tempo at which the
    fastest step config asks of any voice lasts FASTEST_STEP_SECONDS, to the nearest BPM."""
    if config.TEMPO_BPM:
        return config.TEMPO_BPM
    fastest = min(expected_unit(cfg) for cfg in expected_voices())
    return round(60 * fastest / Fraction(str(config.FASTEST_STEP_SECONDS)))


def expected_layer(cfg):
    """A voice's rhythm, one period of it, from config: its home sieve evaluated over the
    product of its moduli and cut to the period it truly repeats on."""
    expression = scale_base(cfg)['sieve']
    _, _, product = expected_lattice(cfg)
    whole = evaluate(expression, product)
    return np.array(whole[:minimal_period(whole)], dtype=int)


def arrangement_of(prefix):
    """The arrangement a file holds, by its name: `<TITLE>` the first of config's
    ARRANGEMENTS (the piece's own), `<TITLE> <arrangement>` each other."""
    for name in config.ARRANGEMENTS[1:]:
        if prefix == f"{config.TITLE} {name}":
            return name
    return config.ARRANGEMENTS[0]


def table_applies():
    """Whether the table makes the form, reckoned from config alone: FORM 'table', and two
    voices stating one rhythm on two units whose passes to parity are coprime and multiply
    to its length."""
    voices = [c for c in expected_voices() if c.get('relationship') != 'form']
    if config.FORM != 'table' or len(voices) != 2:
        return False
    layers = [expected_layer(c) for c in voices]
    units = [expected_unit(c) for c in voices]
    if len(layers[0]) != len(layers[1]) or not np.array_equal(*layers) or units[0] == units[1]:
        return False
    scale = math.lcm(*(u.denominator for u in units))
    ticks = [int(u * scale) for u in units]
    parity = math.lcm(*(len(layer) * t for layer, t in zip(layers, ticks)))
    passes = [parity // (len(layer) * t) for layer, t in zip(layers, ticks)]
    return (math.gcd(*passes) == 1 and 1 not in passes
            and passes[0] * passes[1] == len(layers[0]))


def expected_prefixes():
    """The MIDI files a render makes, in order: one per arrangement config names where the
    table applies (the first `<TITLE>`, the rest `<TITLE> <arrangement>`), else `<TITLE>`."""
    if not table_applies():
        return [config.TITLE]
    return [config.TITLE] + [f"{config.TITLE} {name}" for name in config.ARRANGEMENTS[1:]]


def expected_timeline(prefix):
    """{voice: its timeline}, rebuilt from config without the writer's code; None when a
    step is not a whole number of the file's ticks (check_units says so). A timeline is a
    dict: `rows`, [(start tick, step in ticks, turn)] per statement (for a shadow, per
    statement of its source); `durations`, each step's ticks; `heard`, the sieve step each
    step sounds; `starts`, each step's start tick; `bars` and `clips`, the steps where its
    bars and its clips begin; `statements`, how many statements of its own it makes;
    `end`, its last tick; `strikes`, whether each step sounds; `order`, the cells its form visits, in order (a shadow's, its
    source's); `table`, whether the table made it.

    THE TABLE (FORM 'table'), where it applies: two voices stating one rhythm, whose
    passes to parity are coprime and multiply to its length. Each makes one statement per
    step, entering the sieve there: a turn found here by its residues (the voice's own
    passes count its statements within a group, the other's count the groups), on the
    slower step where the sieve strikes at that step and the faster where it rests.
    Otherwise each states its rhythm to parity, each pass turned once more
    (expected_turn). A SHADOW ('form') is its source's statements, a step each: striking
    where its source's statement enters the sieve on a stroke, a bar a step, a clip per
    group of the source's passes to parity (a row or column of the table). With THE TOLL
    (SHADOWS 'toll') it strikes at every step, the rests repeating its last note.

    THE ARRANGEMENTS (the file's, arrangement_of): 'backward' moves a voice's residues up
    one at a time, its own passes' within a group and the other's between groups;
    'forward' moves them down; 'mixed' the first voice down and the second up; 'sieve'
    moves both residues at every statement, the first voice down and the second up."""
    tpq = file_resolution(prefix)
    arrangement = arrangement_of(prefix)
    voices = expected_voices()
    shadows = {c['name']: source_of(c) for c in voices if c.get('relationship') == 'form'}
    units, layers = {}, {}
    for cfg in voices:
        if cfg['name'] in shadows:
            continue
        ticks = expected_unit(cfg) * tpq
        if ticks.denominator != 1:
            return None
        units[cfg['name']], layers[cfg['name']] = int(ticks), expected_layer(cfg)
    parity = math.lcm(*(len(layers[n]) * units[n] for n in units))
    passes = {n: parity // (len(layers[n]) * units[n]) for n in units}
    names = list(units)
    table = (config.FORM == 'table' and len(names) == 2
             and len({len(layers[n]) for n in names}) == 1
             and np.array_equal(layers[names[0]], layers[names[1]])
             and units[names[0]] != units[names[1]]
             and math.gcd(*passes.values()) == 1 and 1 not in passes.values()
             and passes[names[0]] * passes[names[1]] == len(layers[names[0]]))
    found, readings = {}, {}
    for name in names:
        layer = len(layers[name])
        if table:
            inner = passes[name]
            outer = passes[names[1] if name == names[0] else names[0]]
            slow, fast = max(units.values()), min(units.values())
            down = (arrangement == 'forward'
                    or (arrangement in ('mixed', 'sieve') and name == names[0]))
            sign = -1 if down else 1
            if arrangement == 'sieve':          # both residues move at every statement
                turns = [next(s for s in range(layer) if s % inner == sign * i % inner
                              and s % outer == sign * i % outer) for i in range(layer)]
            else:
                turns = [next(s for s in range(layer) if s % inner == sign * k % inner
                              and s % outer == sign * g % outer)
                         for g in range(outer) for k in range(inner)]
            readings[name] = turns
            continue
        turn = expected_turn(layer, passes[name])
        if turn is None:
            return None
        turns = [turn * k % layer for k in range(passes[name])]
        found[name] = expected_rows(turns, [units[name]] * passes[name], layer, False)
    if table:
        layer = len(layers[names[0]])
        slow, fast = max(units.values()), min(units.values())
        moves = expected_moves(readings, layers[names[0]], passes[names[0]])
        firsts = [(move - readings[names[0]][0]) % layer for move in moves]
        wanted = variation_of(prefix)
        if wanted is None:
            move = moves[0]
        elif wanted in firsts[1:]:
            move = moves[firsts.index(wanted)]
        else:
            return None                         # not one of the variations
        for name in names:
            turns = [(turn - move) % layer for turn in readings[name]]
            steps = [slow if layers[name][-turn % layer] else fast for turn in turns]
            found[name] = expected_rows(turns, steps, layer, True)
    for name, source in shadows.items():
        rows, layer = found[source]['rows'], len(layers[source])
        found[name] = timeline(rows, [sum(found[source]['durations'][k * layer:(k + 1) * layer])
                                      for k in range(len(rows))],
                               [-turn % layer for _, _, turn in rows],
                               list(range(len(rows))),
                               list(range(0, len(rows), passes[source])), 1)
    for name, source in [(n, n) for n in names] + list(shadows.items()):
        layer = len(layers[source])
        found[name]['order'] = [-turn % layer for _, _, turn in found[source]['rows']]
        found[name]['table'] = table
        rings = name in shadows and config.SHADOWS == 'toll'
        found[name]['strikes'] = [bool(rings or layers[source][cell])
                                  for cell in found[name]['heard']]
        found[name]['family'] = firsts if table else []
    return found


def expected_rows(turns, steps, layer, table):
    """A voice that states its rhythm, as a timeline: one statement per turn, on its step's
    ticks, graded at its seams where the table made it (expected_seams)."""
    durations = expected_seams(steps, layer) if table else [
        d for step in steps for d in [step] * layer]
    starts = [0, *itertools.accumulate(durations)]
    rows = [(starts[k * layer], step, turn) for k, (turn, step) in enumerate(zip(turns, steps))]
    return timeline(rows, durations,
                    [(i - turn) % layer for _, _, turn in rows for i in range(layer)],
                    list(range(0, len(rows) * layer, layer)),
                    list(range(0, len(rows) * layer, layer)), len(rows))


def expected_moves(readings, layer, row):
    """THE START (START) and its VARIATIONS, reckoned here their own way: every move of the
    reading (both voices' turns lessened by it) is written out as each voice's slow (S) and
    fast (f) statements. The family is the moves with the fewest f in the first voice's
    first and last `row` statements, ranked by the most S closing the two voices, added,
    then by the smaller move; the first is the start. START None: the one move 0, no
    family."""
    if config.START != 'framed':
        return [0]
    size = len(layer)

    def written(turns, move):
        return ''.join('S' if layer[(move - turn) % size] else 'f' for turn in turns)
    keys = []
    for move in range(size):
        texts = [written(turns, move) for turns in readings.values()]
        keys.append((texts[0][:row].count('f') + texts[0][-row:].count('f'),
                     -sum(len(text) - len(text.rstrip('S')) for text in texts), move))
    fewest = min(key[0] for key in keys)
    return [key[2] for key in sorted(k for k in keys if k[0] == fewest)]


def variation_of(prefix):
    """The step a variation's file begins its reading on, by its name (`<TITLE> from
    <step>`); None for every other file."""
    head = f"{config.TITLE} from "
    rest = prefix[len(head):] if prefix.startswith(head) else ''
    return int(rest) if rest.isdigit() else None


def expected_variations():
    """The variations' file names (VARIATIONS 'framed'), in the family's order after the
    piece's own: `<TITLE> from <step>`, the step each one's reading begins on."""
    if config.VARIATIONS != 'framed' or config.START != 'framed' or not table_applies():
        return []
    timeline = expected_timeline(config.TITLE)
    if not timeline:
        return []
    family = next(found['family'] for found in timeline.values() if found['family'])
    return [f"{config.TITLE} from {step}" for step in family[1:]]


def expected_seams(steps, layer):
    """Each step's ticks for statements on `steps` ticks a step, `layer` steps each, with
    THE SEAMS (SEAMS 'graded') reckoned here its own way: the speeds a change passes
    through are the whole multiples of the two steps' common measure strictly between
    them (psappha: 90 and 105 between 75 and 120), each held for as many steps as that
    measure goes into the slow step. Those nearer the old speed end the outgoing
    statement, those nearer the new begin the incoming one, one at the midpoint both;
    each in order from the old speed to the new."""
    durations = [d for step in steps for d in [step] * layer]
    if config.SEAMS != 'graded' or len(set(steps)) < 2:
        return durations
    slow, fast = max(steps), min(steps)
    measure = math.gcd(slow, fast)
    hold = slow // measure
    for k in range(1, len(steps)):
        old, new = steps[k - 1], steps[k]
        if old == new:
            continue
        path = sorted(range(fast + measure, slow, measure), key=lambda s: abs(s - old))
        before = [s for s in path if abs(s - old) <= abs(s - new)]
        after = [s for s in path if abs(s - new) <= abs(s - old)]
        barline = k * layer
        for i, ticks in enumerate(before):
            at = barline - (len(before) - i) * hold
            durations[at:at + hold] = [ticks] * hold
        for i, ticks in enumerate(after):
            at = barline + i * hold
            durations[at:at + hold] = [ticks] * hold
    return durations


def timeline(rows, durations, heard, bars, clips, statements):
    """One voice's timeline (expected_timeline), its step starts reckoned from its
    durations."""
    starts = [0]
    for d in durations:
        starts.append(starts[-1] + d)
    return {'rows': rows, 'durations': durations, 'heard': heard, 'starts': starts,
            'bars': bars, 'clips': clips, 'statements': statements, 'end': starts[-1]}


def step_at(found, onset):
    """(the voice's step index, that step's ticks) for a tick, or None off its grid."""
    index = bisect.bisect_right(found['starts'], onset) - 1
    if not 0 <= index < len(found['durations']) or found['starts'][index] != onset:
        return None
    return index, found['durations'][index]


def check_statements(check, prefix):
    """How many statements each voice makes, and that they all end together: in the table
    one per step of the sieve for every voice; to parity, a voice on a unit from the moduli
    states its rhythm (largest modulus) times while its source states its own (smallest
    modulus) times. Reckoned here (expected_timeline); check_voice_file holds the file's
    every note to it."""
    timeline = expected_timeline(prefix)
    if timeline is None:
        return                          # a step off the file's ticks: check_units has said so
    ends = {name: found['end'] for name, found in timeline.items()}
    check(len(set(ends.values())) == 1, f"the voices' statements end at {ends}: they must "
                                        f"fill the same time")
    by_name = {c['name']: c for c in expected_voices()}
    made = {name: len(found['rows']) for name, found in timeline.items()}
    for name, cfg in by_name.items():
        if cfg.get('duration') != 'moduli' or made[name] == made[source_of(cfg)]:
            continue
        source = source_of(cfg)
        moduli, _, _ = expected_lattice(cfg)
        want = Fraction(moduli[-1], moduli[0])
        got = Fraction(made[name], made[source])
        check(got == want, f"{name}: {made[name]} statement(s) to {source}'s {made[source]}, "
                           f"the moduli ask for {want.numerator} to {want.denominator}")
    print(f"  statements: {', '.join(f'{n} {c}' for n, c in made.items())} (a shadow's "
          f"being its source's), all ending at tick {max(ends.values())}")


def set_path(prefix):
    """The MIDI file, `<prefix>.mid`: one track per voice."""
    return os.path.join(output_dir(), f"{prefix}.mid")


def track_of(prefix, name):
    """Where a voice's track is in its set's file, found by the track's name."""
    return [nm for nm, _, _, _ in track_meta(set_path(prefix))].index(name)


def voice_notes(prefix, name):
    """A voice's notes, read from its own track."""
    return read_track(set_path(prefix), track_index=track_of(prefix, name))[0]


def check_derivations(base_binaries):
    """Every voice really is what config says it is derived from."""
    problems = []
    for cfg in expected_voices():
        name = cfg['name']
        got = base_binaries[name]
        if 'sieve' in cfg:
            if not np.array_equal(got, evaluate(cfg['sieve'], len(got))):
                problems.append(f"{name}: does not match its own sieve expression")
            continue

        source = source_of(cfg)
        if cfg.get('relationship') not in ('unit', 'form'):
            problems.append(f"{name}: relationship {cfg.get('relationship')!r}; only 'unit' "
                            f"and 'form' are known")
        elif not np.array_equal(got, base_binaries[source]):
            problems.append(f"{name}: does not read {source}'s rhythm")
    return problems


def check_parity(check, periods, parity, voices, note_layers, timeline):
    """Every voice ends together, having made exactly the statements its form gives it
    (expected_timeline): in the table one per step of the sieve; to parity the
    restatements parity forces, ending at the FIRST convergence (more and the piece
    overruns its own parity, repeating something; fewer and it ends before the voices
    meet)."""
    spans = set(periods.values())
    check(len(spans) == 1,
          f"voices do not share a length: {periods}. The ensemble would then be their "
          f"LCM and the shorter voices would repeat inside it.")
    check(spans == {parity},
          f"the voices end at {sorted(spans)}, not at {parity}, where their form ends")
    for voice in voices:
        layer = note_layers[voice.name]
        needed = timeline[voice.name]['statements'] if timeline else None
        rendered = len(voice.velocities) // layer
        check(rendered == needed,
              f"{voice.name}: its form gives {needed} statements of its {layer}-step "
              f"rhythm, but it makes {rendered}")
    if spans == {parity}:
        print(f"  one length: every voice is {parity} ticks; "
              + ", ".join(f"{v.name} makes {len(v.velocities) // note_layers[v.name]}"
                          f" statement(s)" for v in voices))


def check_weather_is_shared(check, voices, weather):
    """Every voice carries the same weather, and nothing else."""
    for voice in voices:
        check(dict(voice.accents) == dict(weather),
              f"{voice.name}: its accents {sorted(voice.accents)} are not the shared weather "
              f"{sorted(weather)}")
    print(f"  one weather: {sorted(weather)}, the only accents, shared by all")


def check_weather_in_the_files(check, voices, prefix):
    """Principle III from the bytes: voices on one grid read the same weather at the same
    step, so wherever two strike together they must carry the SAME velocity."""
    by_grid = {}
    for voice in voices:
        by_grid.setdefault(tuple(int(d) for d in voice.durations), []).append(voice.name)
    for units, group in by_grid.items():
        unit = units[0] if len(set(units)) == 1 else 'mixed'
        at = {n: {o: v for o, _, _, v in voice_notes(prefix, n)}
              for n in group}
        for i, one in enumerate(group):
            for other in group[i + 1:]:
                shared = sorted(set(at[one]) & set(at[other]))
                if not shared:
                    continue
                clash = [t for t in shared if at[one][t] != at[other][t]]
                check(not clash,
                      f"{one} and {other} share the {unit}-tick grid but differ in velocity "
                      f"at {len(clash)} of {len(shared)} shared attacks — they are not under "
                      f"one weather")
                if not clash:
                    print(f"  one weather holds: {one} and {other} agree at all "
                          f"{len(shared)} attacks they share on the {unit}-tick grid")


def check_no_absolute_repetition(check, voices, note_layers):
    """No two statements of a voice may be identical (Principle IV)."""
    for voice in voices:
        layer = note_layers[voice.name]
        dupes = duplicate_passes(voice.velocities, layer)
        check(not dupes,
              f"{voice.name}: statements {dupes} are identical — the turn failed to tell "
              f"them apart, so a repetition is bare")
        if not dupes:
            print(f"  {voice.name}: {len(voice.velocities) // layer} statements of its "
                  f"rhythm, all distinct")


def expected_turn(layer, passes):
    """How far each pass turns a `layer`-step rhythm, FOUND rather than computed: the one
    shift that moves the indices of the modulus `passes` by one (1 mod `passes`) and leaves
    the rest of the period where it was (0 mod layer / passes). 0 for a single pass; None
    where there is no such shift."""
    if passes == 1:
        return 0
    if layer % passes:
        return None
    found = [s for s in range(layer) if s % passes == 1 % passes and s % (layer // passes) == 0]
    return found[0] if len(found) == 1 else None


def signatures(path, index):
    """[(tick, (numerator, denominator))]: every time signature on one track, read here."""
    found, t = [], 0
    for msg in mido.MidiFile(path).tracks[index]:
        t += msg.time
        if msg.type == 'time_signature':
            found.append((t, (msg.numerator, msg.denominator)))
    return found


def check_voice_file(check, name, layer, periods, base_binaries, prefix, key_of, timeline):
    """One voice's own track: length, note lengths, grid, its keys, its rhythm (each step
    the sieve step its timeline says it sounds: every statement the sieve turned as its
    form says, a shadow's step the cell of its source's statement), a meter a bar."""
    path, index = set_path(prefix), track_of(prefix, name)
    nm, sig, tempo, end = track_meta(path)[index]
    notes, hanging, overlaps = read_track(path, track_index=index)
    ends = timeline['end']

    check(end == periods[name],
          f"{name}: track is {end} ticks, its period is {periods[name]}")
    check(end == ends, f"{name}: track is {end} ticks, its statements end at {ends}")
    check(not hanging, f"{name}: {len(hanging)} hanging note(s)")
    check(not overlaps, f"{name}: {len(overlaps)} same-pitch overlap(s)")

    placed = {onset: step_at(timeline, onset) for onset, _, _, _ in notes}
    off_grid = [o for o, at in placed.items() if at is None]
    if not check(not off_grid, f"{name}: {len(off_grid)} onset(s) off their statement's "
                               f"grid; first {off_grid[:3]}"):
        return
    wrong_gate = [o for o, d, _, _ in notes if d != gate_ticks(placed[o][1])]
    check(not wrong_gate, f"{name}: {len(wrong_gate)} note(s) not their step's gate long; "
                          f"first at {wrong_gate[:3]}")

    # Notes may abut but never OVERLAP: a second Note On for a sounding pitch.
    seq = sorted((o, o + d) for o, d, _, _ in notes)
    overlapping = [(a, b) for (_, a), (b, _) in zip(seq, seq[1:]) if a > b]
    check(not overlapping,
          f"{name}: {len(overlapping)} note(s) start before the previous ends")
    abutting = sum(1 for (_, a), (b, _) in zip(seq, seq[1:]) if a == b)
    if abutting:
        print(f"     {name}: {abutting} consecutive pair(s) abut (gate {config.GATE_RATIO}) — "
              f"correct, but a device that will not retrigger from a zero-length gap "
              f"needs GATE_RATIO below 1.0")

    off_scale = [(o, p, key_of(placed[o][0])) for o, _, p, _ in notes
                 if p != key_of(placed[o][0])]
    check(not off_scale,
          f"{name}: {len(off_scale)} note(s) off its scale; first (onset, key, expected) "
          f"{off_scale[:3]}")
    check(min(v for _, _, _, v in notes) >= config.MIN_VELOCITY,
          f"{name}: a hit has velocity below {config.MIN_VELOCITY}; MIDI reads velocity 0 "
          f"as a note-off, so the note would vanish rather than sound")

    # The rhythm: each step strikes where the sieve does at the step it sounds (and a
    # tolling shadow's at every one).
    steps = len(timeline['durations'])
    sounding = np.zeros(steps, dtype=int)
    sounding[[at for at, _ in placed.values()]] = 1
    wanted = np.array(timeline['strikes'], dtype=int)
    check(np.array_equal(sounding, wanted),
          f"{name}: the rendered rhythm is not the sieve, each step sounding the sieve step "
          f"its form gives it")

    # A bar a statement: the signature in force at each statement's start is that long.
    tpq = file_resolution(prefix)
    found = signatures(path, index)
    unbarred = []
    bars = timeline['bars']
    bar_starts = [timeline['starts'][i] for i in bars]
    for first, last in zip(bars, [*bars[1:], steps]):
        start, length = timeline['starts'][first], timeline['starts'][last] - timeline['starts'][first]
        meter = [m for t, m in found if t <= start][-1]
        if meter[0] * 4 * tpq // meter[1] != length and live_bar(Fraction(length, tpq)) is not None:
            unbarred.append(start)
    check(not unbarred, f"{name}: {len(unbarred)} bar(s) not as long as the meter at their "
                        f"start; first at {unbarred[:3]}")
    check(all(t in bar_starts for t, _ in found),
          f"{name}: a time signature falls inside a bar")
    check(tempo == mido.bpm2tempo(expected_tempo()), f"{name}: tempo is not {expected_tempo()} BPM")

    # The track must not be a repeat of something shorter.
    grid = [0] * steps
    for onset, _, _, vel in notes:
        grid[placed[onset][0]] = vel
    measured = minimal_period(grid)
    check(measured == steps,
          f"{name}: track spans {steps} steps but the pattern repeats every "
          f"{measured} — it is {steps // measured} copies, not one whole")
    print(f"  {name}: {len(notes):>4} notes, {end} ticks, {steps} steps in {len(bars)} bars, "
          f"meters {', '.join(f'{n}/{d}' for n, d in sorted({m for _, m in found}))}, "
          f"no shorter period")


def check_set_file(check, voices, total_ticks, prefix):
    """The MIDI file: a track per voice, in order and named for it, every track the whole
    statement. Returns whether the tracks are there to be read."""
    path = set_path(prefix)
    meta = track_meta(path)
    # The voices this module reads from config (expected_voices), not the writer's list.
    names, wanted = [nm for nm, _, _, _ in meta], [c['name'] for c in expected_voices()]
    if not check(names == wanted,
                 f"{os.path.basename(path)}: tracks {names}, expected one per voice {wanted}"):
        return False
    for nm, _, _, end in meta:
        check(end == total_ticks,
              f"{os.path.basename(path)} track {nm!r}: {end} ticks, expected {total_ticks}")
    print(f"  {os.path.basename(path)}: a track per voice ({', '.join(names)}), each "
          f"{total_ticks} ticks")
    return True


def expected_velocity_table(voices, spans):
    """The velocity table rebuilt from each accent's rarity, independently of the writer."""
    weights = expected_accent_weights(voices, spans)
    states = range(1 << len(weights))
    by_rarity = sorted(states, key=lambda code: (
        sum(w for bit, w in enumerate(weights) if code >> bit & 1), code))
    reach = config.MAX_VELOCITY - config.MIN_VELOCITY
    return {code: round(config.MIN_VELOCITY + Fraction(reach * rank, len(by_rarity) - 1))
            for rank, code in enumerate(by_rarity)}


def expected_accent_weights(voices, spans):
    """Each weather accent's rarity, in bit order, rebuilt from config rather than asked
    for (`spans`: each voice's length in steps)."""
    weights, order = {}, None
    for voice in voices:
        name = voice.name
        labels = list(voice.accents)
        if order is None:
            order = labels
        elif labels != order:
            raise ValueError(f"{name} orders the weather differently: {labels} not {order}")
        span = spans[name]
        for label in labels:
            firing = sum(1 for x in evaluate(voice.accents[label], span) if x)
            rarity = Fraction(span - firing, span)
            if weights.setdefault(label, rarity) != rarity:
                raise ValueError(f"weather accent {label!r} is not static: density "
                                 f"differs between voices")
    return [weights[label] for label in order]


def check_every_velocity(check, voices, prefix, timeline, note_layers):
    """EVERY note's velocity, against the table rebuilt from config: the weather read at
    the voice's own step, wherever in the piece that falls."""
    spans = {name: len(found['durations']) for name, found in timeline.items()}
    expected = expected_velocity_table(voices, spans)
    wrong, states_seen = [], set()
    for voice in voices:
        name = voice.name
        labels = list(voice.accents)
        firing = {label: evaluate(expr, spans[name]) for label, expr in voice.accents.items()}
        for onset, _, _, velocity in voice_notes(prefix, name):
            found = step_at(timeline[name], onset)
            if found is None:
                continue                # off its grid: check_voice_file says so
            step = found[0]
            code = sum(1 << bit for bit, label in enumerate(labels) if firing[label][step])
            states_seen.add(code)
            if velocity != expected[code]:
                wrong.append((name, onset, code, velocity, expected[code]))
    check(not wrong,
          f"{len(wrong)} note(s) do not carry the velocity their accent state earns; "
          f"first few (voice, onset, state, played, expected): {wrong[:5]}")
    if not wrong:
        print(f"  one velocity table: {len(states_seen)} accent states reached, every "
              f"note of every voice carrying the velocity its state earns")


def scale_base(cfg):
    """The voice with a sieve of its own that `cfg` comes from."""
    by_name = {c['name']: c for c in expected_voices()}
    return cfg if 'sieve' in cfg else scale_base(by_name[source_of(cfg)])


def octaves_up(name):
    """How far a voice's drum sits above its attack rate: KIT_OCTAVES_UP, and a shadow's
    SHADOW_OCTAVES_UP more (its strokes a statement apart would sound below hearing)."""
    cfg = {c['name']: c for c in expected_voices()}[name]
    return config.KIT_OCTAVES_UP + (config.SHADOW_OCTAVES_UP
                                    if cfg.get('relationship') == 'form' else 0)


def expected_roots(voices, base_binaries, prefix):
    """{voice: the MIDI key nearest its drum}, the drum recomputed here: its attack rate,
    KIT_OCTAVES_UP octaves up."""
    seconds = 60 / (expected_tempo() * file_resolution(prefix))
    found = {}
    for voice in voices:
        binary = base_binaries[voice.name]
        hz = binary.sum() / (len(binary) * voice.step_ticks * seconds) * 2 ** octaves_up(voice.name)
        found[voice.name] = int(np.clip(round(12 * np.log2(hz / 8.175798915643707)), 0, 127))
    return found


def walk_reach(base_binaries, roots):
    """How many semitones a scale may use: the shortest period, or the keyboard above the
    highest drum."""
    periods = [len(base_binaries[scale_base(c)['name']]) for c in expected_voices()]
    return min(min(periods), 128 - max(roots.values()))


def walk_notes(cfg, base_binaries, reach):
    """The degrees a voice walks: the steps of the sieve it comes from, as written (no
    pass's turn moves the scale), in reach."""
    home = base_binaries[scale_base(cfg)['name']]
    return sorted({int(step) for step in np.flatnonzero(home)} & set(range(reach)))


def by_form(timeline):
    """Whether the notes follow the form's order: PITCH_ORDER 'form', 'arrival' or
    'crossed', where the table applies (otherwise the voices walk)."""
    return (config.PITCH_ORDER in ('form', 'arrival', 'crossed')
            and all(t['table'] for t in timeline.values()))


def arriving(cfg):
    """Whether a voice's notes arrive as its form reaches them (PITCH_ORDER 'arrival'): a
    voice that states the rhythm; a shadow strikes each arrival as it comes."""
    return config.PITCH_ORDER == 'arrival' and cfg.get('relationship') != 'form'


def crossing():
    """Whether each voice's notes arrive as its partner's form reaches them (PITCH_ORDER
    'crossed')."""
    return config.PITCH_ORDER == 'crossed'


def partner_cfg(cfg):
    """The voice whose form brings this one's notes under 'crossed': the other voice that
    states the rhythm; for a shadow, its source's other."""
    by_name = {c['name']: c for c in expected_voices()}
    if cfg.get('relationship') == 'form':
        cfg = by_name[source_of(cfg)]
    others = [c for c in expected_voices()
              if c.get('relationship') != 'form' and c['name'] != cfg['name']]
    return others[0]


def crossed_notes(note, own, mine, theirs, strokes):
    """'crossed' done again here. `note` {sieve step: degree}, a voice's own notes; `own`
    its sounding steps; `mine`, `theirs` the voice's and its partner's timelines. The
    partner's slow statements, in time: (its start tick, the cell it enters on). At each
    stroke, those begun by its tick have brought their cells' notes; the stroke plays its
    own cell's note if that cell has been brought, else the note of the last brought (the
    lowest note before any)."""
    brought = [(row[0], cell) for row, cell in zip(theirs['rows'], theirs['order'])
               if strokes[cell]]
    times = [t for t, _ in brought]
    found = {}
    for step in own:
        count = bisect.bisect_right(times, mine['starts'][step])
        cells = {cell for _, cell in brought[:count]}
        cell = mine['heard'][step]
        last = note[brought[count - 1][1]] if count else min(note.values())
        found[step] = note.get(cell, -128) if cell in cells else last
    return found


def newest_notes(order, note):
    """'arrival' done again here: at each statement, the highest note whose sieve step the
    form has visited so far (`note` {sieve step: degree}, the strokes); before any, the
    lowest."""
    top, found = min(note.values()), []
    for cell in order:
        top = max(top, note.get(cell, top))
        found.append(top)
    return found


def form_notes(cfg, base_binaries, timeline, reach):
    """{sieve step: degree}, pitch.py's 'form' order done again here: the sieve's strokes
    rise in the order the voice's form first reaches them."""
    home = base_binaries[scale_base(cfg)['name']]
    visits = [c for c in timeline[cfg['name']]['order'] if home[c] and c < reach]
    return dict(zip(visits, sorted(visits)))


def brings(cfg, timeline, base_binaries, steps):
    """Of a voice's sounding `steps`, those that bring a note of their own: all of them, but
    for a shadow only where its source's statement enters the sieve on a stroke."""
    if cfg.get('relationship') != 'form':
        return list(steps)
    home, heard = base_binaries[scale_base(cfg)['name']], timeline[cfg['name']]['heard']
    return [s for s in steps if home[heard[s]]]


def with_the_toll(notes, steps, lowest):
    """THE TOLL done again here: every one of `steps` plays the note of the latest step at or
    before it that brought one (`notes` {step: degree}), or the `lowest` before any."""
    brought = sorted(notes)
    found = {}
    for step in steps:
        at = bisect.bisect_right(brought, step)
        found[step] = notes[brought[at - 1]] if at else lowest
    return found


def expected_degrees(voices, base_binaries, roots, timeline):
    """{voice: {step: degree}}: pitch.py's rule, done again here. In the form's order
    (by_form), each step sounding a sieve step plays that step's note (form_notes), and
    with 'arrival' none above the newest its form has reached (newest_notes).
    Otherwise every voice walks its
    sieve from the middle note, one note up or down on each stroke as a coin seeded by its
    rhythm and PITCH_WALK_SEED falls (and by its unit over its base sieve's, where that is
    not 1), bouncing off the ends."""
    sounding = {v.name: [s for s, x in enumerate(v.velocities) if x] for v in voices}
    steps = {v.name: v.step_ticks for v in voices}
    reach = walk_reach(base_binaries, roots)
    found = {}
    for cfg in expected_voices():
        name, mine = cfg['name'], {}
        own = brings(cfg, timeline, base_binaries, sounding[name])
        if by_form(timeline) and crossing():
            heard = timeline[name]['heard']
            partner = partner_cfg(cfg)
            if cfg.get('relationship') == 'form':      # the note its partner receives
                note = form_notes(partner, base_binaries, timeline, reach)
                found[name] = {step: note.get(heard[step], -128) for step in own}
            else:
                note = form_notes(cfg, base_binaries, timeline, reach)
                found[name] = crossed_notes(note, own, timeline[name],
                                            timeline[partner['name']],
                                            base_binaries[scale_base(cfg)['name']])
            continue
        if by_form(timeline):
            note = form_notes(cfg, base_binaries, timeline, reach)
            heard = timeline[name]['heard']
            found[name] = {step: note.get(heard[step], -128) for step in own}
            if arriving(cfg):
                tops = newest_notes(timeline[name]['order'], note)
                layer = len(base_binaries[name])
                found[name] = {s: min(n, tops[s // layer]) for s, n in found[name].items()}
            continue
        notes = walk_notes(cfg, base_binaries, reach)
        bits = ''.join(str(int(x)) for x in base_binaries[name])
        ratio = Fraction(steps[name], steps[scale_base(cfg)['name']])
        text = f"{config.PITCH_WALK_SEED} {bits}" + (f" x{ratio}" if ratio != 1 else "")
        coin = random.Random(int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], 'big'))
        position = (len(notes) - 1) // 2
        for count, step in enumerate(own if notes else []):
            if count and len(notes) > 1:
                position += 1 if coin.random() < 0.5 else -1
                if position == -1:
                    position = 1
                elif position == len(notes):
                    position = len(notes) - 2
            mine[step] = notes[position]
        found[name] = mine
    for cfg in expected_voices():
        if cfg.get('relationship') == 'form':
            name, home = cfg['name'], base_binaries[scale_base(cfg)['name']]
            found[name] = with_the_toll(found[name], sounding[name], int(np.flatnonzero(home)[0]))
    return found


def check_scale_in_the_files(check, voices, base_binaries, prefix, roots, timeline):
    """The pitch as heard in the file, read without the coin: every note on the voice's
    sieve, in semitones above its drum's key; in the form's order (check_form_order), or
    a walk from the middle note of the voice's sieve, moving one of its notes at a time."""
    plays = {}
    for v in voices:
        layer = len(base_binaries[v.name])
        placed = [(step_at(timeline[v.name], o), p) for o, _, p, _ in voice_notes(prefix, v.name)]
        plays[v.name] = {at[0]: p - roots[v.name] for at, p in placed if at is not None}
    reach = walk_reach(base_binaries, roots)
    if by_form(timeline):
        check_form_order(check, plays, base_binaries, roots, timeline, reach)
        return
    said = []
    for cfg in expected_voices():
        name, mine = cfg['name'], plays[cfg['name']]
        own = brings(cfg, timeline, base_binaries, sorted(mine))    # the tolls do not walk
        if not own:
            continue
        notes = walk_notes(cfg, base_binaries, reach)
        places = [notes.index(mine[s]) if mine[s] in notes else None for s in own]
        if not check(None not in places,
                     f"{name}: plays degrees off its sieve, "
                     f"{sorted({mine[s] for s, at in zip(own, places) if at is None})[:5]}"):
            continue
        middle = (len(notes) - 1) // 2
        check(places[0] == middle, f"{name}: its walk starts on degree {mine[own[0]]}, not on "
                                   f"its sieve's middle note, {notes[middle]}")
        step_size = 1 if len(notes) > 1 else 0
        jumps = [own[i + 1] for i, (a, b) in enumerate(zip(places, places[1:]))
                 if abs(b - a) != step_size]
        check(not jumps, f"{name}: its walk moves other than one note of its sieve at a time, "
                         f"at steps {jumps[:3]}")
        said.append(f"{name} walks {len(notes)} notes from key {roots[name]} (it reaches "
                    f"{len(set(places))}, up to {max(mine[s] for s in own)} semitones)")
    print(f"  the scale, as heard between the tracks: {'; '.join(said)}")


def check_form_order(check, plays, base_binaries, roots, timeline, reach):
    """The form's order as heard in the file: every note on the voice's sieve; every sieve
    step, wherever it sounds, the one note; no two steps the same note; and the notes rising
    in the order the voice's form reaches their steps, so that a shadow climbs. With
    'arrival', the one note is the one a step plays in the last statement, where every note
    has arrived (check_arrival). With 'crossed', it is the one a step plays once its note
    has arrived, from the partner's slow statement on its cell on (arrived_steps): in the
    piece's own reading that is every step of the last statement, but in a variation a note
    can arrive partway through it (dois_70)."""
    said, tops, notes_of = [], {}, {}
    for cfg in expected_voices():
        name, mine = cfg['name'], plays[cfg['name']]
        if not mine:
            continue
        heard = timeline[name]['heard']
        whole = mine
        if crossing() and cfg.get('relationship') != 'form':
            layer = len(base_binaries[name])
            arrived = arrived_steps(timeline[name], timeline[partner_cfg(cfg)['name']],
                                    base_binaries[name])
            whole = {s: p for s, p in mine.items() if s in arrived}
        elif arriving(cfg):
            layer = len(base_binaries[name])
            last = len(timeline[name]['order']) - 1
            whole = {s: p for s, p in mine.items() if s // layer == last}
        elif cfg.get('relationship') == 'form':
            whole = {s: mine[s] for s in brings(cfg, timeline, base_binaries, mine)}
        home = base_binaries[scale_base(cfg)['name']]
        scale = {int(s) for s in np.flatnonzero(home)} & set(range(reach))
        off = sorted({p for p in mine.values() if p not in scale})
        if not check(not off, f"{name}: plays degrees off its sieve, {off[:5]}"):
            continue
        notes = {}
        for step in sorted(whole):
            notes.setdefault(heard[step], set()).add(whole[step])
        torn = sorted(s for s, ps in notes.items() if len(ps) > 1)
        if not check(not torn, f"{name}: sieve step(s) {torn[:5]} sound more than one note"):
            continue
        note = {s: ps.pop() for s, ps in notes.items()}
        check(len(set(note.values())) == len(note),
              f"{name}: two of its sieve's steps play the same note")
        notes_of[name] = note
        # Under 'crossed' a shadow strikes its partner's notes: they rise in the partner's order.
        whose = (partner_cfg(cfg)['name'] if crossing() and cfg.get('relationship') == 'form'
                 else name)
        reached = [c for c in dict.fromkeys(timeline[whose]['order']) if c in note]
        line = [note[c] for c in reached]
        check(line == sorted(line), f"{name}: its notes do not rise in the order "
                                    f"{'its' if whose == name else whose + chr(39) + 's'} "
                                    f"form reaches their steps")
        tolls = [s for s in sorted(mine) if s not in whole]
        if cfg.get('relationship') == 'form' and tolls:
            new = [s for s in tolls if s and mine[s] != mine.get(s - 1)]
            check(not new, f"{name}: at statement(s) {[s + 1 for s in new[:5]]} a rest of the "
                           f"form sounds a new note, not the last again")
        said.append(f"{name} {len(note)} notes from key {roots[name]}, rising as "
                    + ("its" if whose == name else f"{whose}'s") + " form reaches them"
                    + (f", {len(tolls)} rests tolling the last again"
                       if cfg.get('relationship') == 'form' and tolls else ""))
        if crossing() and cfg.get('relationship') != 'form':
            check_crossing(check, name, mine, note, heard, len(base_binaries[name]), said)
        if arriving(cfg):
            tops[name] = check_arrival(check, name, mine, note, heard, layer, said)
    for cfg in expected_voices():
        if cfg.get('relationship') == 'form' and source_of(cfg) in tops:
            name, source = cfg['name'], source_of(cfg)
            late = [s for s, p in plays[name].items() if p != tops[source][s]]
            check(not late, f"{name}: strikes other than the note {source}'s statement brings, "
                            f"at statement(s) {sorted(late)[:5]}")
    for cfg in expected_voices():
        if crossing() and cfg.get('relationship') == 'form':
            name, partner = cfg['name'], partner_cfg(cfg)['name']
            if partner in notes_of and name in notes_of:
                heard = timeline[name]['heard']
                off = [s for s, p in plays[name].items()
                       if heard[s] in notes_of[partner] and p != notes_of[partner][heard[s]]]
                check(not off, f"{name}: strikes other than the note {partner} receives, at "
                               f"statement(s) {sorted(off)[:5]}")
    print(f"  the scale, as heard between the tracks: in the form's order: {'; '.join(said)}")


def arrived_steps(mine, theirs, strokes):
    """The steps of a voice (`mine`, its timeline) whose own note has arrived under
    'crossed': the partner (`theirs`) has begun its slow statement on the step's sieve
    cell by the step's tick."""
    brought = {}
    for row, cell in zip(theirs['rows'], theirs['order']):
        if strokes[cell]:
            brought.setdefault(cell, row[0])
    return {step for step, cell in enumerate(mine['heard'])
            if cell in brought and mine['starts'][step] >= brought[cell]}


def check_crossing(check, name, mine, note, heard, layer, said):
    """'crossed' as heard: the strokes that do not play their own note (as in the last
    statement) play the level, one note at a time, changing only where a note arrives
    (mid-statement too); and the level falls, in waves, not one climb."""
    levels = [mine[s] for s in sorted(mine) if mine[s] != note.get(heard[s])]
    changes = [b for a, b in zip(levels, levels[1:]) if a != b]
    falls = sum(1 for a, b in zip(levels, levels[1:]) if b < a)
    check(falls > 0, f"{name}: its level never falls: the crossing makes no waves")
    said[-1] += (f", crossed: its level changes {len(changes)} times and falls {falls}")


def check_arrival(check, name, mine, note, heard, layer, said):
    """'arrival' as heard: each statement's highest note, its ceiling, never falls, and
    every stroke plays its own note (as in the last statement) or that ceiling, whichever
    is lower. Returns the ceilings, a statement each."""
    statements = max(mine) // layer + 1
    tops = [max((p for s, p in mine.items() if s // layer == k), default=None)
            for k in range(statements)]
    tops = [t if t is not None else (tops[k - 1] if k else None) for k, t in enumerate(tops)]
    check(all(a <= b for a, b in zip(tops, tops[1:])),
          f"{name}: its highest note falls from one statement to the next")
    wrong = sorted({s // layer for s, p in mine.items()
                    if heard[s] in note and p != min(note[heard[s]], tops[s // layer])})
    check(not wrong, f"{name}: in statement(s) {wrong[:5]} a stroke plays neither its own note "
                     f"nor the newest arrived")
    said[-1] += (f", arriving: {sum(a != b for a, b in zip(tops, tops[1:])) + 1} arrivals "
                 f"over {statements} statements")
    return tops


def verify(voices, periods, total_ticks, note_layers, base_binaries, prefix, weather,
           parity):
    """Run every check, collect every failure, and say what was found."""
    failures = []

    def check(condition, message):
        if not condition:
            failures.append(message)
        return condition

    print("\nVerifying the rendered files:")
    if not check_set_file(check, voices, total_ticks, prefix):
        print(f"\n  FAILED — {failures[0]}")
        return False
    timeline = expected_timeline(prefix)
    if not check(timeline is not None, "a voice's step is not a whole number of the file's "
                                       "ticks, or no turn closes on its passes"):
        print(f"\n  FAILED — {failures[-1]}")
        return False

    failures.extend(check_derivations(base_binaries))
    check_parity(check, periods, parity, voices, note_layers, timeline)
    check_weather_is_shared(check, voices, weather)
    check_weather_in_the_files(check, voices, prefix)
    check_every_velocity(check, voices, prefix, timeline, note_layers)
    check_no_absolute_repetition(check, voices, note_layers)
    if not failures:
        rels = ", ".join(
            f"{c['name']}={c.get('relationship', 'base sieve')}" for c in expected_voices())
        print(f"  derivations intact: {rels}")

    check_units(check, voices, prefix)
    roots = expected_roots(voices, base_binaries, prefix)
    walks = expected_degrees(voices, base_binaries, roots, timeline)
    for voice in voices:
        check_voice_file(check, voice.name, note_layers[voice.name], periods, base_binaries,
                         prefix, lambda step, n=voice.name: roots[n] + walks[n].get(step, -128),
                         timeline[voice.name])
    check_scale_in_the_files(check, voices, base_binaries, prefix, roots, timeline)

    if failures:
        print(f"\n  FAILED — {len(failures)} problem(s):")
        for f in failures:
            print(f"    - {f}")
        return False
    print("\n  All checks passed.")
    return True


# ------------------------------------------------------------------- the wavetables

def read_float_wav(path):
    """(format tag, channels, bits, marker text, samples): a minimal RIFF reader of its
    own, since `wave` reads only integer PCM and the checker must not share the
    writer's code."""
    with open(path, 'rb') as handle:
        blob = handle.read()
    if blob[:4] != b'RIFF' or blob[8:12] != b'WAVE':
        raise ValueError(f"{path} is not a RIFF WAVE file")
    found, at = {}, 12
    while at + 8 <= len(blob):
        tag, size = blob[at:at + 4], struct.unpack('<I', blob[at + 4:at + 8])[0]
        found[tag] = blob[at + 8:at + 8 + size]
        at += 8 + size + size % 2
    tag, channels = struct.unpack('<HH', found[b'fmt '][:4])
    bits = struct.unpack('<H', found[b'fmt '][14:16])[0]
    marker = found.get(b'clm ', b'').rstrip(b'\0').decode('latin1')
    return tag, channels, bits, marker, np.frombuffer(found[b'data'], dtype='<f4')


def expected_lattice(cfg):
    """(moduli, diagonal or None, product) of the sieve a voice descends from, FOUND rather
    than summed: the diagonal is the one residue k with k = P/m (mod m) for every modulus m,
    the Chinese-remainder description of the lattice's diagonal."""
    moduli = sorted({int(m) for m in re.findall(r'(\d+)\s*@', scale_base(cfg)['sieve'])})
    product = 1
    for m in moduli:
        product *= m
    if any(np.gcd(a, b) != 1 for i, a in enumerate(moduli) for b in moduli[i + 1:]):
        return moduli, None, product
    found = [k for k in range(product) if all(k % m == (product // m) % m for m in moduli)]
    return moduli, (found[0] if len(found) == 1 else None), product


def played_velocities(prefix):
    """The velocities the MIDI file's notes use, read from the file."""
    return sorted({msg.velocity for track in mido.MidiFile(set_path(prefix)).tracks
                   for msg in track if msg.type == 'note_on' and msg.velocity})


def bessel_sines(c, m, index):
    """sin(ct + I sin mt) by Jacobi-Anger, sum_n J_n(I) sin((c + nm)t): each pair's sine
    amplitudes at harmonics 0, 1, 2 ..., with J_n(I) read off the Fourier series of
    exp(iI sin t), and a negative harmonic folded back with its sign flipped. The writer
    instead computes the wave itself and measures it."""
    size = 1 << max(9, int(np.ceil(np.log2(4 * (float(np.max(index)) + 32)))))
    theta = 2 * np.pi * np.arange(size) / size
    bessel = np.fft.fft(np.exp(1j * np.outer(index, np.sin(theta))), axis=1).real / size
    harmonic = c[:, None] + np.outer(m, np.fft.fftfreq(size, 1 / size).astype(int))
    width = int(np.abs(harmonic).max()) + 1
    sines = np.zeros(len(c) * width)
    np.add.at(sines, (np.arange(len(c))[:, None] * width + np.abs(harmonic)).ravel(),
              (np.sign(harmonic) * bessel).ravel())
    return sines.reshape(len(c), width)


def share_within(c, m, index, limit):
    """The share of each pair's energy in harmonics 1 .. limit, the pairs taken a few
    octaves of index at a time so that a shallow pair needs only a short series."""
    share = np.empty(len(c))
    octave = np.floor(np.log2(index + 32)).astype(int)
    for which in np.unique(octave):
        rows = np.flatnonzero(octave == which)
        power = bessel_sines(c[rows], m[rows], index[rows])[:, 1:] ** 2
        share[rows] = power[:, :limit].sum(axis=1) / power.sum(axis=1)
    return share


def serum_plays(velocity, count):
    """The frame Serum plays at a velocity, in a table of `count` frames: the frames share
    velocities 0..127 evenly, the top one taking 127 (measured in Serum 2.1.5)."""
    return min(int(velocity * count / 127), count - 1)


def bessel_brightness(c, m, index, limit):
    """Where each pair's energy within harmonics 1 .. limit sits on average, in octaves
    above the fundamental, from Bessel's series."""
    power = bessel_sines(c, m, index)[:, 1:limit + 1] ** 2
    power = np.pad(power, ((0, 0), (0, max(0, limit - power.shape[1]))))
    return power @ np.log2(np.arange(1, limit + 1)) / power.sum(axis=1)


def deepest_by_scan(c, m, limit):
    """Each pair's first index letting more than 0.1% of its energy past the bound: a scan
    of its own, a quarter radian at a time, and then halving."""
    low, high = np.zeros(len(c)), np.zeros(len(c))
    for k in range(len(c)):                     # 64 quarter radians at a time, to the first
        done = 0
        while True:
            grid = 0.25 * np.arange(done + 1, done + 65)
            ok = share_within(np.full(64, c[k]), np.full(64, m[k]), grid, limit) >= 0.999
            if not ok.all():
                j = int(np.argmin(ok))
                low[k], high[k] = (grid[j - 1] if j else 0.0), grid[j]
                break
            done += 64
    for _ in range(24):
        middle = (low + high) / 2
        ok = share_within(c, m, middle, limit) >= 0.999
        low, high = np.where(ok, middle, low), np.where(ok, high, middle)
    return low


def meeting(c, m, target, top, limit):
    """The first index in 0 .. top at which the pair's brightness meets the target, from
    either side, a quarter radian at a time and then halving; None if it never does."""
    def bright(index):
        index = np.atleast_1d(np.asarray(index, dtype=float))
        return bessel_brightness(np.full(len(index), c), np.full(len(index), m), index, limit)
    first = bright(0.0)[0] - target
    if abs(first) <= 1e-12:
        return 0.0
    grid = np.append(0.25 * np.arange(1, int(top / 0.25) + 1), top)
    found = None
    for start in range(0, len(grid), 64):
        away = bright(grid[start:start + 64]) - target
        crossed = np.flatnonzero((np.sign(away) != np.sign(first)) | (np.abs(away) <= 1e-9))
        if len(crossed):
            found = start + int(crossed[0])
            break
    if found is None:
        return None
    low, high = (grid[found - 1] if found else 0.0), grid[found]
    for _ in range(30):
        middle = (low + high) / 2
        if np.sign(bright(middle)[0] - target) == np.sign(first):
            low = middle
        else:
            high = middle
    return high


def harmonic_step(h):
    """Which semitone above the fundamental harmonic h is nearest, found from its cents."""
    return int(np.floor(1200 * np.log2(h) / 100 + 0.5))


def table_limit(period):
    """The highest harmonic within two periods of semitones, and within a frame."""
    h = config.WAVETABLE_FRAME_SAMPLES // 2 - 1
    while harmonic_step(h) >= 2 * period:
        h -= 1
    return h


def table_numbers(rhythm):
    """The harmonics whose nearest semitone is a step of `rhythm`, within one period of
    semitones (or half the bound's, if the frame cuts the bound short)."""
    period = len(rhythm)
    reach = min(period, harmonic_step(table_limit(period)) / 2)
    found, h = [], 1
    while harmonic_step(h) < reach:
        if rhythm[harmonic_step(h) % period]:
            found.append(h)
        h += 1
    return found


def expected_ladder(rhythm, count):
    """(carriers, modulators, depths) for a table of `count` frames, found by the checker's
    own search: equal steps of brightness from the voice's first number alone to its last
    at its deepest, the numbers the harmonics nearest the sieve's semitones; each step met
    by the number just under it, or the next up that can, or the next down, over its
    complement's lowest coprime number."""
    period = len(rhythm)
    mine = table_numbers(rhythm)
    theirs = table_numbers([1 - x for x in rhythm])
    usable = [c for c in mine if any(np.gcd(c, m) == 1 for m in theirs)]
    partner = {c: min(x for x in theirs if np.gcd(c, x) == 1) for c in usable}
    limit = table_limit(period)
    tops = dict(zip(usable, deepest_by_scan(np.array(usable), np.array([partner[c] for c in usable]),
                                            limit)))
    last = usable[-1]
    start = np.log2(usable[0])
    end = bessel_brightness(np.array([last]), np.array([partner[last]]), np.array([tops[last]]), limit)[0]
    carriers, depths = [], []
    for k in range(count):
        target = start + (end - start) * k / max(count - 1, 1)
        under = max(i for i, c in enumerate(usable) if np.log2(c) <= target + 1e-12)
        for i in [under, *range(under + 1, len(usable)), *range(under - 1, -1, -1)]:
            depth = meeting(usable[i], partner[usable[i]], target, tops[usable[i]], limit)
            if depth is not None:
                break
        carriers.append(usable[i])
        depths.append(depth if depth is not None else np.nan)
    c = np.array(carriers)
    return c, np.array([partner[x] for x in carriers]), np.array(depths)


_LADDERS = {}


def ladder(rhythm, count):
    """expected_ladder, kept for the presets' check, which needs each table's climb."""
    key = (tuple(int(x) for x in rhythm), count)
    if key not in _LADDERS:
        _LADDERS[key] = expected_ladder(list(key[0]), count)
    return _LADDERS[key]


def table_climb(rhythm, count):
    """(dullest, brightest) of a table, in octaves above the drum, by Bessel's series."""
    c, m, depth = ladder(rhythm, count)
    limit = table_limit(len(rhythm))
    lights = bessel_brightness(c[[0, -1]], m[[0, -1]], depth[[0, -1]], limit)
    return float(lights[0]), float(lights[1])


def check_wavetables(base_binaries, prefix):
    """Every frame of every wavetable read back, measured, and matched to the sieve.

    Checked: the format, a non-factory marker and no blending; a frame for each velocity
    the MIDI file plays, each landing on a frame of its own in Serum, in order; that
    every frame is, sine for sine, the FM pair that meets its equal step of the climb
    from the voice's first number to its last (see expected_ladder; the numbers the
    harmonics nearest the sieve's semitones), with nothing above two periods of semitones
    or out of sine phase; that the frames climb from dull to bright; one RMS
    across the table, with the loudest peak at the headroom limit.
    """
    failures = []
    samples = config.WAVETABLE_FRAME_SAMPLES
    marker = f"<!>{samples} 00000000 wavetable (www.xferrecords.com)"
    heard = played_velocities(prefix)
    count = len(heard)
    if [serum_plays(v, count) for v in heard] != list(range(count)):
        return [f"the velocities {heard} do not each land on a frame of their own in a "
                f"{count}-frame table"]
    expected = {}

    def inspect(label, path, rhythm):
        tag, channels, bits, found, audio = read_float_wav(path)
        if (tag, channels, bits) != (3, 1, 32):
            return (f"{label}: format {tag}, {channels} ch, {bits}-bit; expected format 3, "
                    f"mono, 32-bit float")
        if found != marker:
            return f"{label}: marker {found!r}, expected {marker!r}"
        if len(audio) != samples * count:
            return (f"{label}: {len(audio) // samples} frames, expected {count}, one for "
                    f"each velocity the piece plays")
        frames = audio.reshape(count, samples).astype(float)
        limit = table_limit(len(rhythm))
        if tuple(rhythm) not in expected:
            c, m, depth = ladder(rhythm, count)
            sines = bessel_sines(c, m, depth)[:, 1:limit + 1]
            sines = np.pad(sines, ((0, 0), (0, limit - sines.shape[1])))
            expected[tuple(rhythm)] = (c, m, depth, sines / np.linalg.norm(sines, axis=1, keepdims=True))
        c, m, depth, shapes = expected[tuple(rhythm)]
        spectra = np.fft.rfft(frames, axis=1) / (samples / 2)
        if np.abs(spectra[:, limit + 1:]).max() > 1e-5 or np.abs(spectra[:, 0]).max() > 1e-5:
            return f"{label}: energy above harmonic {limit}, or at 0 Hz"
        if np.abs(spectra.real).max() > 1e-5:
            return f"{label}: a harmonic out of sine phase, so not FM of sines"
        sines = -spectra.imag[:, 1:limit + 1]
        sines = sines / np.linalg.norm(sines, axis=1, keepdims=True)
        for k in range(count):
            match = float(sines[k] @ shapes[k])
            if match < 1 - 1e-6:
                return (f"{label} frame {k + 1}: not {c[k]} over {m[k]} at depth "
                        f"{depth[k]:.4f} (match {match:.6f})")
        power = sines ** 2
        lights = power @ np.log2(np.arange(1, limit + 1))
        if np.any(np.diff(lights) < -1e-9):
            return (f"{label}: the frames do not climb from dull to bright "
                    f"({', '.join(f'{x:.2f}' for x in lights)} octaves up)")
        rms = np.sqrt((frames ** 2).mean(axis=1))
        if np.abs(rms / rms[0] - 1).max() > 1e-4:
            return (f"{label}: frames differ in level (RMS {rms.min():.5f}-{rms.max():.5f}); "
                    f"every frame must sit at one RMS")
        if abs(np.abs(audio).max() - 0.95) > 1e-6:
            return (f"{label}: loudest peak {np.abs(audio).max():.6f}, expected 0.95 — the "
                    f"gain is not set by the table's loudest frame")
        return None

    for name, binary in base_binaries.items():
        rhythm = [int(x) for x in binary]
        tables = [(f"{name} table", f"{prefix}_wavetable_{name}.wav", rhythm)]
        if config.SERUM_PRESETS:
            tables.append((f"not {name} table", f"{prefix}_wavetable_not_{name}.wav",
                           [1 - x for x in rhythm]))
        for label, filename, which in tables:
            problem = inspect(label, os.path.join(output_dir('wavetables'), filename), which)
            if problem:
                failures.append(problem)
    return failures


# ------------------------------------------------------------------- the Serum presets

def read_cbor(blob, at=0):
    """(value, next position): a CBOR reader of its own, not the writer's."""
    first = blob[at]
    major, info = first >> 5, first & 31
    at += 1
    if major == 7:
        simple = {20: False, 21: True, 22: None}
        if info in simple:
            return simple[info], at
        if info == 27:
            return struct.unpack('>d', blob[at:at + 8])[0], at + 8
        raise ValueError(f"CBOR simple value {info} is not expected in a Serum patch")
    if info < 24:
        n = info
    else:
        size = {24: 1, 25: 2, 26: 4, 27: 8}[info]
        n, at = int.from_bytes(blob[at:at + size], 'big'), at + size
    if major == 0:
        return n, at
    if major == 1:
        return -1 - n, at
    if major == 3:
        return blob[at:at + n].decode('utf-8'), at + n
    if major == 4:
        items = []
        for _ in range(n):
            item, at = read_cbor(blob, at)
            items.append(item)
        return items, at
    if major == 5:
        found = {}
        for _ in range(n):
            key, at = read_cbor(blob, at)
            found[key], at = read_cbor(blob, at)
        return found, at
    raise ValueError(f"CBOR major type {major} is not expected in a Serum patch")


def read_preset(path):
    """(header, patch) from a .SerumPreset, checking the container on the way."""
    with open(path, 'rb') as handle:
        return read_container(handle.read())


def read_container(blob):
    """(header, patch) from an Xfer container: a preset file, or a host's saved state."""
    if blob[:9] != b'XferJson\0':
        raise ValueError("not an Xfer container")
    size = struct.unpack('<Q', blob[9:17])[0]
    header = json.loads(blob[17:17 + size])
    length, marker = struct.unpack('<II', blob[17 + size:25 + size])
    compressed = blob[25 + size:]
    if marker != 2 or header.get('hash') != hashlib.md5(compressed).hexdigest():
        raise ValueError("container marker or hash does not match its contents")
    payload = zstd.decompress(compressed)
    if len(payload) != length:
        raise ValueError(f"payload is {len(payload)} bytes, the container says {length}")
    patch, end = read_cbor(payload)
    if end != len(payload):
        raise ValueError("payload has bytes after the patch")
    return header, patch


def check_presets(base_binaries, units, prefix):
    """Every Serum preset read back by its own reader, every derived number recomputed.

    For each voice, one preset named for its track: the drum's pitch from OCT/SEM/FINE
    against the attack rate the note layer gives, with pitch tracking off in both
    oscillators (no tuning file); the decays against its median gap; the strike against
    the lattice's d semitones (at 1.28 a unit, measured); the filter: FILTER_TYPE, key
    tracking on, FILTER_RESONANCE, and its cutoff, by Serum's measured law, at the drum's
    nearest key FILTER_OCTAVES_UP above the table's dullest frame, velocity opening it by
    the table's climb (both from this module's own ladder); velocity picking the frame of a table
    with one per velocity played; both oscillators starting every note at phase 0, with
    no random phase; and the complement as FM modulator at 1:1, through its strike, its
    depth at velocity 127 the one at which Serum's FM (55,850 Hz x depth^4, measured)
    swings the pitch by the pitch itself. Nothing may be missing and nothing extra.
    """
    failures = []
    folder = output_dir('presets')
    title = config.TITLE                  # the labelled folder in Serum
    project = config.SERUM_PROJECT
    seconds_per_tick = 60 / (expected_tempo() * file_resolution(prefix))
    velocity = [16, 0]
    expected = set()
    frames = len(played_velocities(prefix)) * config.WAVETABLE_FRAME_SAMPLES

    def near(a, b, tolerance=1e-9):
        return abs(a - b) <= tolerance

    for cfg in expected_voices():
        name = cfg['name']
        binary = [int(x) for x in base_binaries[name]]
        step = units[name] * seconds_per_tick
        onsets = [i for i, x in enumerate(binary) if x]
        gaps = [(b - a) % len(binary) or len(binary) for a, b in zip(onsets, onsets[1:] + onsets[:1])]
        pitch = len(onsets) / (len(binary) * step) * 2 ** octaves_up(name)
        decay = statistics.median(gaps) * step
        _, d, product = expected_lattice(cfg)
        strike = float(d) if d else 0.0
        preset = f'{title} {name}'
        expected.add(f'{preset}.SerumPreset')
        try:
            header, patch = read_preset(os.path.join(folder, f'{preset}.SerumPreset'))
        except (OSError, ValueError) as error:
            failures.append(f"{preset}: {error}")
            continue
        problems = []
        a, b = patch['Oscillator0'], patch['Oscillator1']
        params = a['plainParams']
        root = int(np.clip(round(12 * np.log2(pitch / 8.175798915643707)), 0, 127))
        heard = 8.175798915643707 * 2 ** (params['kParamOctave']
                                          + (params['kParamCoarsePit'] + params['kParamFine'] / 100) / 12)
        filt = patch['VoiceFilter0']['plainParams']
        slots = [patch[f'ModSlot{i}'] for i in range(6)]
        if header.get('presetName') != preset or patch.get('presetName') != preset:
            problems.append("name")
        if header.get('presetAuthor') != 'sifters' or 'sifters' not in header.get('tags', []):
            problems.append("not marked as sifters")
        if a['WTOsc0']['relativePathToWT'] != f'{project}/{title}/{name}.wav':
            problems.append("carrier table")
        if not near(heard, pitch, 0.05):
            problems.append(f"pitch {heard:.2f} Hz, the attack rate gives {pitch:.2f}")
        if params.get('kParamPitchTrack') != 0.0 or b['plainParams'].get('kParamPitchTrack') != 0.0:
            problems.append("pitch tracking on: the drum would follow the walk")
        if 'tuningData' in patch or 'tuningName' in patch:
            problems.append("a tuning file")
        dullest, brightest = table_climb(binary, len(played_velocities(prefix)))
        target = pitch * 2 ** (dullest + config.FILTER_OCTAVES_UP)
        sits = 8.865 * 2 ** (11.185 * filt.get('kParamFreq', -1) + (root - 32.35) / 12)
        if (filt.get('kParamEnable'), filt.get('kParamType'), filt.get('kParamKeyTrack'),
                filt.get('kParamReso')) != (1.0, config.FILTER_TYPE, 1.0,
                                            float(config.FILTER_RESONANCE)) or \
                not near(sits, target, 0.05):
            problems.append(f"filter: cutoff {sits:.2f} Hz at key {root}, expected "
                            f"{target:.2f}, or not {config.FILTER_TYPE} with key tracking")
        opens = patch.get('ModSlot6', {})
        if opens.get('source') != velocity or opens.get('destModuleTypeString') != 'VoiceFilter' \
                or opens.get('destModuleParamName') != 'kParamFreq' or \
                not near(opens['plainParams']['kParamAmount'] * 11.185 / 100, brightest - dullest, 1e-4):
            problems.append(f"velocity does not open the filter by the table's climb "
                            f"({brightest - dullest:.4f} octaves)")
        if not near(patch['Env0']['plainParams']['kParamDecay'], decay) or \
                not near(patch['Env1']['plainParams']['kParamDecay'], step):
            problems.append("decays")
        if slots[0]['source'] != velocity or slots[0]['destModuleParamName'] != 'kParamTablePos':
            problems.append("colour routing")
        if a['WTOsc0'].get('numFrames') != frames or b['WTOsc1'].get('numFrames') != frames:
            problems.append(f"tables of {a['WTOsc0'].get('numFrames')} and "
                            f"{b['WTOsc1'].get('numFrames')} samples, expected {frames}")
        for osc in (a['WTOsc0'], b['WTOsc1']):
            if osc['plainParams'].get('kParamInitialPhase') != 0.0 or \
                    osc['plainParams'].get('kParamRandomPhase') != 0.0:
                problems.append("a stroke may start at another phase (PHASE 0, RAND 0 expected)")
                break
        if not near(slots[4]['plainParams']['kParamAmount'], 100 * (pitch / 55850) ** 0.25, 1e-5):
            problems.append(f"FM depth {slots[4]['plainParams']['kParamAmount']:.4f}%, the "
                            f"pitch gives {100 * (pitch / 55850) ** 0.25:.4f}%")
        if not near(slots[2]['plainParams']['kParamAmount'] * 1.28, strike, 1e-6):
            problems.append(f"strike {slots[2]['plainParams']['kParamAmount'] * 1.28:.3f} "
                            f"semitones, expected {strike}")
        if a['WTOsc0']['plainParams'].get('kParamWarpMenu') != 'kFM_OSC':
            problems.append("no FM warp")
        if b['plainParams'].get('kParamEnable') != 1.0 or b['plainParams'].get('kParamVolume') != 0.0:
            problems.append("modulator not enabled and silent")
        if b['WTOsc1']['relativePathToWT'] != f'{project}/{title}/not {name}.wav':
            problems.append("modulator is not the complement")
        offset = b['plainParams']['kParamCoarsePit'] - params['kParamCoarsePit']
        if any(b['plainParams'][k] != params[k] for k in ('kParamOctave', 'kParamFine')) \
                or not near(offset, 0.0):
            problems.append(f"ratio {2 ** (offset / 12):.4f}, expected 1:1")
        if not near(patch['Env2']['plainParams']['kParamDecay'], decay):
            problems.append("FM decay")
        if slots[3]['source'] != velocity or slots[4]['source'] != [4, 16] or \
                slots[4]['destModuleParamName'] != 'kParamWarp' or \
                slots[5]['plainParams']['kParamAmount'] != slots[2]['plainParams']['kParamAmount']:
            problems.append("FM routings")
        if problems:
            failures.append(f"{preset}: " + ", ".join(problems))
    found = {f for f in os.listdir(folder) if f.endswith('.SerumPreset')}
    if found != expected:
        failures.append(f"presets missing {sorted(expected - found)[:3]}, extra {sorted(found - expected)[:3]}")
    if not failures:
        print(f"  {len(expected)} presets, one per track: every drum's pitch (fixed), decays "
              f"and strike recomputed from its note layer; the filter the notes move, its "
              f"cutoff at the drum's key; its complement as modulator, 1:1, as deep as its "
              f"pitch allows; phase 0; its routings")
    return failures


# ------------------------------------------------------------------------- the Live Set

# What a preset file adds to a patch, and a host's saved state does not carry.
PRESET_FILE_FIELDS = ('arpBankDisplayName', 'clipBankDisplayName', 'fileType', 'presetAuthor',
                      'presetDescription', 'presetName')
LIVE_POINTEE = re.compile(r'AutomationTarget|Pointee|\w*ModulationTarget|ControllerTargets\.\d+')
LIVE_DENOMINATORS = (1, 2, 4, 8, 16)


LIVE_FOLLOW_NEXT = 4                  # Live's code for the follow action Next
LIVE_LAUNCH_GLOBAL = 0                # a clip's launch quantization: Global


def hex_blob(element):
    return bytes.fromhex(''.join(element.text.split()))


def live_bar(pass_beats):
    """A meter Live can show whose bar is `pass_beats` long (in the finest beat: 40/16, not
    5/2), or None."""
    for denominator in sorted(LIVE_DENOMINATORS, reverse=True):
        numerator = pass_beats * denominator / 4
        if numerator == int(numerator) and 1 <= numerator <= 99:
            return int(numerator), denominator
    return None


def check_session_clips(name, track, prefix, offset=0, label=None):
    """A voice's clips: one per statement (expected_timeline) in the track's first slots,
    each one statement long, its bar the statement where Live can show one, holding exactly
    the MIDI file's notes of that statement; each launching the next as it ends (Next,
    linked, once, at Global quantization) and the last playing out (loop off, no follow
    action); nothing in the arrangement. An arrangement's block begins at slot `offset`.
    A variation's track names its clips for itself (`label`, 'A from 4')."""
    label_of = label or name
    problems = []
    arranged = list(track.find('DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events'))
    if arranged:
        problems.append(f"{len(arranged)} clip(s) in the arrangement, expected none")
    timeline = expected_timeline(prefix)
    if timeline is None:
        return problems + ["its step is not a whole number of the file's ticks"]
    found = timeline[name]
    starts = [found['starts'][i] for i in found['clips']] + [found['end']]
    count = len(found['clips'])
    tpq = file_resolution(prefix)
    slots = [slot.find('ClipSlot/Value') for slot in
             track.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')]
    if not all(len(value) for value in slots[offset:offset + count]):
        return problems + [f"slots {offset + 1} to {offset + count} are not all filled: "
                           f"expected a clip per statement (a shadow's: per row or column)"]
    slots = slots[offset:offset + count]
    heard = {}
    for onset, length, pitch, velocity in voice_notes(prefix, name):
        index = bisect.bisect_right(starts, onset) - 1
        at = onset - starts[index]
        heard.setdefault(index, []).append((at / tpq, length / tpq, pitch, velocity,
                                            onset + length <= starts[index + 1]))
    for index in range(count):
        clip, label = slots[index][0], f"clip {index + 1}"
        span = starts[index + 1] - starts[index]
        beats, bar = span / tpq, live_bar(Fraction(span, tpq))
        if clip.tag != 'MidiClip':
            problems.append(f"{label} is a {clip.tag}")
            continue
        if clip.find('Name').get('Value') != f"{label_of} {index + 1}/{count}":
            problems.append(f"{label} is named {clip.find('Name').get('Value')!r}, expected "
                            f"'{label_of} {index + 1}/{count}'")
        bounds = [float(clip.get('Time')), float(clip.find('CurrentStart').get('Value')),
                  float(clip.find('Loop/LoopStart').get('Value'))]
        ends = [float(clip.find(k).get('Value')) for k in
                ('CurrentEnd', 'Loop/LoopEnd', 'Loop/OutMarker', 'Loop/HiddenLoopEnd')]
        if bounds != [0, 0, 0] or ends != [beats] * 4:
            problems.append(f"{label} runs {bounds[1]:g} to {ends}, expected one statement, "
                            f"0 to {beats:g} beats")
        if clip.find('Loop/LoopOn').get('Value') != 'false':
            problems.append(f"{label} loops: a statement would repeat identically")
        signature = clip.find('TimeSignature/TimeSignatures/RemoteableTimeSignature')
        meter = (int(signature.find('Numerator').get('Value')),
                 int(signature.find('Denominator').get('Value')))
        if meter[1] not in LIVE_DENOMINATORS or (bar and meter[0] * 4 / meter[1] != beats):
            problems.append(f"{label}'s meter {meter[0]}/{meter[1]}: its bar is not the "
                            f"statement ({bar[0]}/{bar[1]})" if bar else
                            f"{label}'s meter {meter[0]}/{meter[1]} is not one Live can show")
        stored = sorted((float(e.get('Time')), float(e.get('Duration')),
                         int(keytrack.find('MidiKey').get('Value')), int(e.get('Velocity')))
                        for keytrack in clip.find('Notes/KeyTracks')
                        for e in keytrack.find('Notes'))
        wanted = heard.get(index, [])
        if not all(within for *_, within in wanted):
            problems.append(f"{label}: a note of the MIDI file outlasts its statement; the "
                            f"clip would cut it")
        if stored != sorted(note[:4] for note in wanted):
            problems.append(f"{label}'s {len(stored)} notes are not the MIDI file's "
                            f"{len(wanted)} in statement {index + 1} of track {name}")
        follow = {e.tag: e.get('Value') for e in clip.find('FollowAction')}
        last = index == count - 1
        chained = (follow.get('FollowActionEnabled') == 'true' and follow.get('IsLinked') == 'true'
                   and follow.get('LoopIterations') == '1'
                   and follow.get('FollowActionA') == str(LIVE_FOLLOW_NEXT)
                   and float(follow.get('FollowTime', 'nan')) == beats
                   and follow.get('FollowChanceA') == '100' and follow.get('FollowChanceB') == '0')
        if last and follow.get('FollowActionEnabled') != 'false':
            problems.append(f"{label}, the last, has a follow action: it must play out and stop")
        elif not last and not chained:
            problems.append(f"{label} does not launch clip {index + 2} as it ends (Next, linked "
                            f"to its length, once)")
        if clip.find('LaunchQuantisation').get('Value') != str(LIVE_LAUNCH_GLOBAL):
            problems.append(f"{label}'s launch is quantized: a follow action would wait for it")
    return problems


def check_live_track(name, track, blocks, gain, voice=None, color=None):
    """One track of the set: Serum alone on its preset, and each MIDI file's notes, a clip
    per pass in its block (check_session_clips); no clip outside the blocks. `blocks` are
    (MIDI prefix, first slot, slots). A variation's track (`voice`, the voice it plays,
    'A' for 'A from 4') has that voice's preset and is off, and it and its clips are in its
    variation's `color`; every other track is on."""
    problems = []
    lane, name = name, voice or name
    if color is not None:
        colors = {track.find('Color').get('Value')} | {
            clip.find('Color').get('Value') for clip in track.iter('MidiClip')}
        if colors != {str(color)}:
            problems.append(f"its colours {sorted(colors)}, expected {color} for the track and "
                            f"every clip (LIVE_VARIATION_COLORS)")
    speaker = track.find('DeviceChain/Mixer/Speaker/Manual').get('Value')
    if speaker != ('false' if voice else 'true'):
        problems.append(f"its activator is {'on' if speaker == 'true' else 'off'}, expected "
                        + ("off: a variation waits to be switched on" if voice else "on"))
    devices = list(track.find('DeviceChain/DeviceChain/Devices'))
    if (len(devices) != 1 or devices[0].tag != 'PluginDevice'
            or devices[0].find('PluginDesc/Vst3PluginInfo/Name').get('Value') != 'Serum 2'):
        problems.append(f"devices {[d.tag for d in devices]}, expected Serum 2 alone")
    else:
        preset = devices[0].find('PluginDesc/Vst3PluginInfo/Preset/Vst3Preset')
        label = f"{config.TITLE} {name}"
        try:
            p_header, p_patch = read_container(hex_blob(preset.find('ProcessorState')))
            c_header, c_patch = read_container(hex_blob(preset.find('ControllerState')))
            _, saved = read_preset(os.path.join(output_dir('presets'), f"{label}.SerumPreset"))
        except (OSError, ValueError) as error:
            problems.append(f"Serum's state: {error}")
        else:
            want = {k: v for k, v in saved.items() if k not in PRESET_FILE_FIELDS}
            want['component'] = 'processor'
            if p_header.get('component') != 'processor' or p_patch != want:
                problems.append(f"Serum's patch is not the preset '{label}'")
            if (c_header.get('component') != 'controller'
                    or c_header.get('presetName') != label or c_patch.get('presetName') != label):
                problems.append(f"Serum would not show '{label}'")

    filled = [i for i, value in enumerate(
        slot.find('ClipSlot/Value') for slot in
        track.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')) if len(value)]
    for prefix, offset, _ in blocks:
        timeline = expected_timeline(prefix)
        count = len(timeline[name]['clips']) if timeline else 0
        filled = [i for i in filled if not offset <= i < offset + count]
        problems += [f"{prefix}: {problem}" if len(blocks) > 1 else problem
                     for problem in check_session_clips(name, track, prefix, offset,
                                                        lane if voice else None)]
    if filled:
        problems.append(f"clips in slots {[i + 1 for i in filled]}, outside every block")
    volume = float(track.find('DeviceChain/Mixer/Volume/Manual').get('Value'))
    if abs(volume - gain) > 1e-9:
        problems.append(f"fader {volume}, expected {gain} ({config.LIVE_TRACK_GAIN_DB:+g} dB)")
    return problems


def check_live_set(prefix, names):
    """The Live Set read back, and held to the MIDI file and the presets, not to the writer.

    Checked: a MIDI track per voice, in order and named for it, Serum 2 alone on each, its
    two states (decoded by this module's own reader) that voice's preset as a host saves it
    and its name; its clips, one per pass of its rhythm, each one pass long and holding
    exactly the MIDI file's notes of that pass, chained to play once (check_session_clips);
    tempo and meter both as a value and as the main track's envelope, the meter one Live
    can show and, where the MIDI tracks share one, theirs; the arrangement's loop off over
    the whole statement; the faders; ids unique where Live numbers them together.
    """
    path = os.path.join(output_dir('live'), f"{prefix}.als")
    try:
        with gzip.open(path) as handle:
            root = ET.parse(handle).getroot()
    except (OSError, EOFError, ET.ParseError) as error:
        return [f"{prefix}.als: {error}"]
    live = root.find('LiveSet')
    tracks = list(live.find('Tracks'))
    found = [(t.tag, t.find('Name/EffectiveName').get('Value')) for t in tracks]
    # The variations' tracks, reckoned here: a pair per variation file, after the voices.
    walkers = [c['name'] for c in expected_voices() if c.get('relationship') != 'form']
    lanes = [(f"{voice} {midi.removeprefix(config.TITLE + ' ')}", voice, midi)
             for midi in expected_variations() for voice in walkers]
    voices = [name for name in names if name not in {lane for lane, _, _ in lanes}]
    expected = voices + [lane for lane, _, _ in lanes]
    if found != [('MidiTrack', name) for name in expected] or list(names) != expected:
        return [f"{prefix}.als: tracks {found}, expected a MIDI track per voice and one per "
                f"variation's voice {expected}"]
    # The blocks of scenes, an arrangement each, reckoned from config and the MIDI files.
    blocks, at = [], 0
    for midi in expected_prefixes():
        timeline = expected_timeline(midi)
        if timeline is None:
            return [f"{midi}: a voice's step is not a whole number of the file's ticks"]
        height = max(len(found['clips']) for found in timeline.values())
        blocks.append((midi, at, height))
        at += height
    meta = track_meta(set_path(prefix))
    beats = meta[0][3] / file_resolution(prefix)
    gain = 10 ** (config.LIVE_TRACK_GAIN_DB / 20)
    failures = []
    scene_list = live.find('Scenes')
    if len(blocks) > 1:
        for midi, offset, _ in blocks:
            label = arrangement_of(midi)
            got = (scene_list[offset].find('Name').get('Value')
                   if offset < len(scene_list) else None)
            if got != label:
                failures.append(f"{prefix}.als: scene {offset + 1} is named {got!r}, expected "
                                f"{label!r}, where that arrangement's block begins")
    for name, track in zip(voices, tracks):
        problems = check_live_track(name, track, blocks, gain)
        if problems:
            failures.append(f"{prefix}.als track {name}: " + "; ".join(problems))
    palette = config.LIVE_VARIATION_COLORS
    for number, ((lane, voice, midi), track) in enumerate(zip(lanes, tracks[len(voices):])):
        color = palette[number // len(walkers) % len(palette)]
        problems = check_live_track(lane, track, [(midi, 0, None)], gain, voice, color)
        if problems:
            failures.append(f"{prefix}.als track {lane}: " + "; ".join(problems))

    mixer = live.find('MainTrack/DeviceChain/Mixer')
    envelopes = {env.find('EnvelopeTarget/PointeeId').get('Value'):
                 [float(e.get('Value')) for e in env.find('Automation/Events')]
                 for env in live.findall('MainTrack/AutomationEnvelopes/Envelopes/AutomationEnvelope')}
    tempo = float(mixer.find('Tempo/Manual').get('Value'))
    if tempo != expected_tempo() or envelopes.get(mixer.find('Tempo/AutomationTarget').get('Id')) != [tempo]:
        failures.append(f"{prefix}.als: tempo is not {expected_tempo()} BPM in both places")
    code = int(mixer.find('TimeSignature/Manual').get('Value'))
    meter = (code % 99 + 1, 2 ** (code // 99))        # Live's code: 4/4 is 201
    timeline = expected_timeline(prefix) or {}
    lengths = [found['starts'][b] - found['starts'][a] for found in timeline.values()
               for a, b in zip(found['bars'], [*found['bars'][1:], len(found['durations'])])]
    common = live_bar(Fraction(math.gcd(*lengths), file_resolution(prefix))) if lengths else None
    if envelopes.get(mixer.find('TimeSignature/AutomationTarget').get('Id')) != [code]:
        failures.append(f"{prefix}.als: the meter's value and its envelope disagree")
    if meter[1] not in LIVE_DENOMINATORS:
        failures.append(f"{prefix}.als: meter {meter[0]}/{meter[1]} is not one Live can show")
    elif common and meter != common:
        failures.append(f"{prefix}.als: meter {meter[0]}/{meter[1]}, but the bar every "
                        f"statement is made of is {common[0]}/{common[1]}")
    transport = live.find('Transport')
    loop = [transport.find(k).get('Value') for k in ('LoopOn', 'LoopStart', 'LoopLength')]
    if loop[0] != 'false' or float(loop[1]) != 0 or float(loop[2]) != beats:
        failures.append(f"{prefix}.als: the loop is {loop}, expected off (the cycle plays "
                        f"once), set over 0 to {beats:g} beats")

    ids = [int(e.get('Id')) for e in root.iter() if 'Id' in e.attrib and LIVE_POINTEE.fullmatch(e.tag)]
    if len(ids) != len(set(ids)) or max(ids) >= int(live.find('NextPointeeId').get('Value')):
        failures.append(f"{prefix}.als: ids Live numbers together repeat, or pass NextPointeeId")
    if len({t.get('Id') for t in tracks}) != len(tracks):
        failures.append(f"{prefix}.als: two tracks share an id")
    scenes = len(live.find('Scenes'))
    if any(len(t.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')) != scenes for t in tracks):
        failures.append(f"{prefix}.als: a track's clip slots do not match the {scenes} scenes")
    if not failures:
        said = ', '.join(f"{name} {len(timeline[name]['clips'])}" for name in voices)
        if lanes:
            said += f"; {len(lanes)} variation tracks, off, each its file's A or B"
        names = expected
        where = ("; " + ", ".join(f"{arrangement_of(midi)} from scene {offset + 1}"
                                  for midi, offset, _ in blocks) if len(blocks) > 1 else "")
        print(f"  {prefix}.als: {len(tracks)} tracks ({', '.join(names)}), Serum on its preset "
              f"and a clip per statement, the MIDI file's notes: {said}, each launching the next, "
              f"the last stopping at {beats:g} beats; {tempo:g} BPM, {meter[0]}/{meter[1]}{where}")
    return failures
