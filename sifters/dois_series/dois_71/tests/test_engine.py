"""Tests for the engine: the piece as it was, and nothing tied to one sieve.

Two contracts:
  1. the MIDI is note-for-note the drumrack version, dois_23;
  2. a DIFFERENT sieve works. Each such test copies the project to a temporary folder,
     edits config.py there and runs it, which is exactly what you would do yourself.

Nothing here touches mid/.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import mido

PROJECT = Path(__file__).resolve().parents[1]
BASELINE = json.loads((PROJECT / 'tests/fixtures/dois_23_baseline.json').read_text())
PSAPPHA = "'(8@0|8@1|8@7)&(5@1|5@3)|((8@0|8@1|8@2)&5@0)|((8@5|8@6)&(5@2|5@3|5@4))'"
# WEATHER defaults to None, so this must match a None assignment as well as a
# written-out one. Until dois_31 they matched only the latter, `re.sub` returned the
# text unchanged, and every override below silently ran the default config instead.
WEATHER = re.compile(r"^WEATHER = (?:None|\{.*?\n\})", re.S | re.M)
LIVE_PROJECT = re.compile(r"^LIVE_PROJECT = .*$", re.M)
# A third voice for tests of more voices than the piece's two (with_voices): A's rhythm on
# 600 ticks, so it states the sieve once in the 25 s while A states it 5 times and B 8. A
# voice is a sieve or another voice on a unit of its own; dois_54-58's other kinds
# (Psappha's complement and shift, Euclid's remainders, retrograde, augmentation,
# intersection, union) are in the archive.
C_VOICE = {'name': 'C', 'derives_from': 'A', 'relationship': 'unit', 'step_ticks': 600}
VOICES_END = "]\n\n# PITCH,"           # where config's list of voices closes


OUTPUTS = ('mid', 'wavetables', 'presets', 'live')


def rendered(root):
    """Every rendered file, as {'folder/name': bytes}."""
    return {f"{kind}/{p.name}": p.read_bytes() for kind in OUTPUTS
            for p in sorted((Path(root) / kind).glob('*')) if p.is_file()}


def notes(path):
    tracks = []
    for track in mido.MidiFile(path).tracks:
        t, sounding, out = 0, {}, []
        for msg in track:
            t += msg.time
            if msg.type == 'note_on' and msg.velocity > 0:
                sounding[(msg.channel, msg.note)] = (t, msg.velocity)
            elif msg.type in ('note_on', 'note_off') and (msg.channel, msg.note) in sounding:
                onset, vel = sounding.pop((msg.channel, msg.note))
                out.append((onset, t - onset, msg.note, vel, msg.channel))
        tracks.append(sorted(out))
    return tracks


def voice_track(path, voice):
    """One voice's notes from a set's file, found by its track's name."""
    names = [next((m.name for m in track if m.type == 'track_name'), None)
             for track in mido.MidiFile(path).tracks]
    return notes(path)[names.index(voice)]


# The snapshots in fixtures/ were taken when every set also had a file per voice and a
# one-track ensemble, copies of the four-track file then named `static_arrangement.mid`
# (and a pitched `lattice_` set, retired in dois_47). Today that file is `<title>.mid`;
# these compare it with its snapshot.
SNAPSHOT = 'static_arrangement.mid'
# Until dois_51 every voice sat on one key, C1 upward; the snapshots were taken then. Since
# dois_51 each plays its sieve as a scale (dois_52-61 walked by chance, as Xenakis did,
# since dois_62 in the form's order: ScaleInTheFormsOrder below) and nothing else about a note moved, so these compare today's
# notes on those keys: every onset, length, velocity and channel is still held to it.
SNAPSHOT_KEYS = (36, 37, 38, 39)
# The snapshots hold A, the one voice of theirs the piece still plays. Since dois_59 each
# pass of A turns the sieve (sieve.turn_shift), and since dois_60 each statement is a step
# of the sieve's table (sieve.table_plans), so only its first statement, the sieve as
# written on sixteenths, is the rhythm they recorded: they are compared over that, 4,800
# ticks.
SNAPSHOT_TRACKS, SNAPSHOT_TICKS = 1, 4800


def on_snapshot_keys(tracks):
    return [[(o, d, SNAPSHOT_KEYS[i], v, c) for o, d, _, v, c in track if o < SNAPSHOT_TICKS]
            for i, track in enumerate(tracks[:SNAPSHOT_TRACKS])]


def snapshot(name):
    """A fixture's static file, keyed as it was named then: A's track, its first pass."""
    data = json.loads((PROJECT / 'tests/fixtures' / name).read_text())
    return {SNAPSHOT: [[n for n in track if n[0] < SNAPSHOT_TICKS]
                       for track in data[SNAPSHOT][:SNAPSHOT_TRACKS]]}


def without_velocity(notes_by_file):
    """Onset, length, key and channel: velocities are held to the rule
    (test_requirements), not to a file."""
    return {k: [[[n[0], n[1], n[2], n[4]] for n in tr] for tr in v] for k, v in notes_by_file.items()}


def set_notes(root):
    """Today's file, keyed as the snapshots name it, as JSON lists."""
    return json.loads(json.dumps(
        {SNAPSHOT: on_snapshot_keys(notes(Path(root) / 'mid' / 'dois_71.mid'))}))


def statement_steps(track, plan, layer=40):
    """{step: (key, velocity)} for a voice's notes: each onset placed in its statement
    (`plan`, [(turn, step ticks)]) and counted from the voice's first step."""
    starts = [0]
    for _, unit in plan:
        starts.append(starts[-1] + layer * unit)
    found = {}
    for onset, _, key, velocity, _ in track:
        index = max(i for i, start in enumerate(starts[:-1]) if start <= onset)
        at, off = divmod(onset - starts[index], plan[index][1])
        assert off == 0, onset
        found[index * layer + at] = (key, velocity)
    return found


def psappha_plans():
    """The piece's two voices' statements, as the engine plans them."""
    sys.path.insert(0, str(PROJECT))
    import numpy as np
    import config
    import sieve
    layer = np.array(sieve.evaluate(config.INSTRUMENT_CONFIGS[0]['sieve'], 40))
    plans, _ = sieve.table_plans({'A': layer, 'B': layer}, {'A': 40, 'B': 40},
                                 {'A': 120, 'B': 75}, {'A': 5, 'B': 8})
    return plans


def run(cwd, *args):
    return subprocess.run([sys.executable, '-B', 'compose.py', *args],
                          cwd=cwd, capture_output=True, text=True)


def with_voices(root, *voices):
    """Add voices after the last of a copy's config's, read back before the copy is
    handed over, like every edit here."""
    path = Path(root) / 'config.py'
    text = path.read_text()
    assert text.count(VOICES_END) == 1, "config.py's voices do not close where expected"
    added = ''.join(f"    {voice!r},\n" for voice in voices)
    edited = text.replace(VOICES_END, added + VOICES_END, 1)
    written = {}
    exec(compile(edited, 'config.py', 'exec'), {'__file__': str(path)}, written)
    configs = written['INSTRUMENT_CONFIGS']
    assert configs[len(configs) - len(voices):] == list(voices), "voices not added"
    path.write_text(edited)
    return root


def without_shadows(root):
    """Take the shadows ('relationship': 'form') out of a copy's config: they hear the
    table, and a test of a setting the table does not apply to (a third voice stating the
    rhythm, a sieve in three moduli) needs the piece's two voices that state it."""
    path = Path(root) / 'config.py'
    text = path.read_text()
    edited, found = re.subn(r"    \{\n        'name': '[A-Z]',\n        'derives_from': '[A-Z]',\n"
                            r"        'relationship': 'form',[^\n]*\n    \},\n", '', text)
    written = {}
    exec(compile(edited, 'config.py', 'exec'), {'__file__': str(path)}, written)
    assert found and not any(c.get('relationship') == 'form'
                             for c in written['INSTRUMENT_CONFIGS']), "shadows not removed"
    path.write_text(edited)
    return root


# THE REFERENCE (dois_67, dois_68): the engine's pins (the plans, meetings, ceilings, file
# counts) were written against dois_66's settings, all four arrangements with 'backward'
# first, PITCH_ORDER 'arrival' and the seams a jump (SEAMS None). A copy renders them unless
# a test asks for the piece as configured (`reference=False`: 'forward' alone, 'crossed',
# the seams graded, the start framed; tests/test_start.py). The reference also reads from
# step 0 (START None, dois_68), as do tests/test_crossed.py and tests/test_seams.py, whose
# pins are dois_68's.
ARRANGEMENTS_LINE = re.compile(r"^ARRANGEMENTS = .*$", re.M)
PITCH_ORDER_LINE = re.compile(r"^PITCH_ORDER = .*$", re.M)
SEAMS_LINE = re.compile(r"^SEAMS = .*$", re.M)
START_LINE = re.compile(r"^START = .*$", re.M)
VARIATIONS_LINE = re.compile(r"^VARIATIONS = .*$", re.M)
SHADOWS_LINE = re.compile(r"^SHADOWS = .*$", re.M)
KEEP = object()               # project_copy: leave START as config has it
REFERENCE_ARRANGEMENTS = ('backward', 'forward', 'sieve', 'mixed')


def project_copy(tmp, sieve=None, weather=None, reference=True, start=KEEP):
    """A working copy of the project with config.py edited, as a user would edit it; with
    `reference`, set to the reference the engine's pins were written against (above); with
    `start`, START set to it (the reference has None, dois_68's reading from step 0), and
    where it is not 'framed', VARIATIONS None (they vary the framed start) and SHADOWS None
    (those pins are older than the toll, dois_71).

    Every edit is read back out of the written file before the copy is handed over. A
    `re.sub` that matches nothing returns its input unchanged and raises nothing, so an
    override that stops matching turns the test that asked for it into a second run of
    the default config — passing, and testing something else. That is what happened
    between dois_27, where the settings became None, and dois_31.
    """
    root = Path(tmp) / 'copy'
    shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns(*OUTPUTS, '__pycache__', '.venv',
                                                                 '.staging-*'))
    (root / 'mid').mkdir()
    text = (root / 'config.py').read_text()
    if sieve:
        begin = text.index(PSAPPHA)
        end = text.index("',\n", text.index("'|8@3", begin)) + 1
        text = text[:begin] + repr(sieve) + text[end:]
    if weather:
        text = WEATHER.sub('WEATHER = ' + repr(weather), text, count=1)
    # A copy never reaches the author's Ableton project folder, whatever a test runs.
    text, found = LIVE_PROJECT.subn('LIVE_PROJECT = None', text, count=1)
    if not found:
        raise AssertionError('config.py has no LIVE_PROJECT line to switch off')
    if reference:
        text, one = ARRANGEMENTS_LINE.subn(f"ARRANGEMENTS = {REFERENCE_ARRANGEMENTS!r}", text,
                                           count=1)
        text, two = PITCH_ORDER_LINE.subn("PITCH_ORDER = 'arrival'", text, count=1)
        text, three = SEAMS_LINE.subn("SEAMS = None", text, count=1)
        if not (one and two and three):
            raise AssertionError('config.py has no ARRANGEMENTS, PITCH_ORDER or SEAMS line to set')
        start = None if start is KEEP else start
    if start is not KEEP:
        text, found = START_LINE.subn(f"START = {start!r}", text, count=1)
        if not found:
            raise AssertionError('config.py has no START line to set')
        if start != 'framed':
            text, found = VARIATIONS_LINE.subn("VARIATIONS = None", text, count=1)
            if not found:
                raise AssertionError('config.py has no VARIATIONS line to set')
            text, found = SHADOWS_LINE.subn("SHADOWS = None", text, count=1)
            if not found:
                raise AssertionError('config.py has no SHADOWS line to set')
    (root / 'config.py').write_text(text)

    written = {}
    exec(compile(text, 'config.py', 'exec'), {'__file__': str(root / 'config.py')}, written)
    if weather is not None and written['WEATHER'] != weather:
        raise AssertionError(f"WEATHER was not applied: config says {written['WEATHER']!r}, "
                             f"the test asked for {weather!r}")
    if start is not KEEP and written['START'] != start:
        raise AssertionError(f"START was not applied: config says {written['START']!r}")
    if start not in (KEEP, 'framed') and written['VARIATIONS'] is not None:
        raise AssertionError('VARIATIONS was not switched off')
    if start not in (KEEP, 'framed') and written['SHADOWS'] is not None:
        raise AssertionError('SHADOWS was not switched off')
    if sieve and written['INSTRUMENT_CONFIGS'][0]['sieve'] != sieve:
        raise AssertionError('the sieve was not applied')
    if reference and (tuple(written['ARRANGEMENTS']) != REFERENCE_ARRANGEMENTS
                      or written['PITCH_ORDER'] != 'arrival' or written['SEAMS'] is not None):
        raise AssertionError('the reference settings were not applied')
    return root


class SameResult(unittest.TestCase):

    def test_the_midi_keeps_the_drumrack_rhythm(self):
        """Velocity now comes from the derived weather, and pitch from the scale since
        dois_51, so onsets, lengths and channels are compared: A's first pass, the sieve as
        written, the rhythm it has kept since dois_23."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            # dois_23's four-track file, then named `_arrangement`, is today's set file.
            path = root / 'mid' / 'dois_71.mid'
            fresh = [[(o, d, c) for o, d, _, _, c in voice_track(path, 'A')
                      if o < SNAPSHOT_TICKS]]
            prior = [[(o, d, c) for o, d, _, _, c in tr if o < SNAPSHOT_TICKS]
                     for tr in BASELINE['arrangement']['tracks'][:1]]
            self.assertEqual(fresh, prior)

    def test_the_weather_is_derived_from_the_sieve(self):
        """One accent per modulus, on the residues the sieve favours: the four of 8 and
        the two of 5 where the sieve strikes most."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('Weather (derived from the sieve): '
                          'mod8 = 8@1|8@3|8@4|8@6, mod5 = 5@1|5@3', result.stdout)
            # mod-5 comes out as the hand-written accent of every earlier version.
            self.assertIn('every voice at its ceiling (A 4/4, B 4/4, C 4/4, D 4/4)', result.stdout)

    def test_every_voice_uses_every_velocity_state_it_can(self):
        """All states used, as far as each voice's rhythm allows. Evenness is not asked.
        A and B, one rhythm on two units, sound all four of the weather's."""
        ceilings = {'A': 4, 'B': 4, 'C': 4, 'D': 4}
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            for voice, ceiling in ceilings.items():
                track = voice_track(root / 'mid' / 'dois_71.mid', voice)
                used = {v for _, _, _, v, _ in track}
                self.assertEqual(len(used), ceiling, f'{voice} used {sorted(used)}')
            self.assertIn('A 4/4, B 4/4, C 4/4, D 4/4', result.stdout)

    def test_the_turn_makes_the_passes_differ_strongly(self):
        """Distinct is not enough: the statements should differ at many steps. Each is the
        sieve entered at another of its steps, and the weather lies under all of them the
        same way, so two differ in where they strike and how hard. Since dois_60 each voice
        plays every turn of the sieve, neighbours included, so the closest two differ at 12
        of their 40 steps (dois_59's five and eight turns, chosen far apart: 14)."""
        plans = psappha_plans()
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            for voice in 'AB':
                track = voice_track(root / 'mid' / 'dois_71.mid', voice)
                at = statement_steps(track, plans[voice])
                passes = [[at.get(i + 40 * p, (0, 0))[1] for i in range(40)] for p in range(40)]
                weakest = min(sum(1 for a, b in zip(x, y) if a != b)
                              for i, x in enumerate(passes) for y in passes[i + 1:])
                self.assertGreaterEqual(weakest, 12, f'{voice} statements are too alike')

    def test_three_different_sieves_derive_everything(self):
        """Nothing hand-written: each sieve finds its own weather, residues, meter and
        B's unit (its smallest modulus over its largest: 5/7 of a sixteenth for 7 x 5, at
        seven times the resolution), and each voice turns on the modulus its passes
        give it. The 11 x 3 sieve, refused while dois_54's D was A & C (too sparse for every voice
        to get the whole profile), renders since dois_54, where B is the sieve itself.
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1')
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr)
            self.assertIn('mod7 = 7@0|7@1|7@5, mod5 = 5@0|5@1', result.stdout)
            self.assertIn('25/16', result.stdout)
            self.assertIn('units, in quarter notes at 3360 ticks each: A 1/4, B 5/28',
                          result.stdout)
            self.assertIn('every voice at its ceiling', result.stdout)
            self.assertIn('4 FM frames, dull to bright', result.stdout)
            self.assertEqual(len(list((root / 'mid').glob('*.mid'))), 4)
            self.assertEqual(mido.MidiFile(root / 'mid' / 'dois_71.mid').ticks_per_beat, 3360)
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(11@0|11@2|11@5|11@7)&(3@1|3@2)|11@9')
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr)
            self.assertIn('restated 11x to reach parity', result.stdout)      # B, 11 against 3
            self.assertIn('All checks passed', result.stdout)



A_STEPS = [0, 1, 3, 4, 6, 8, 10, 11, 12, 13, 14, 16, 17, 19, 20, 22, 23, 25, 27, 28, 29,
           31, 33, 35, 36, 37, 38]                  # the psappha sieve's 27 of its 40
B_STEPS = [2, 5, 7, 9, 15, 18, 21, 24, 26, 30, 32, 34, 39]


def walks(case, plays, voice, scale):
    """A voice's degrees in order, held to the walk: only its sieve, from the middle, a
    neighbour at a time."""
    line = [plays[voice][s] for s in sorted(plays[voice])]
    case.assertTrue(set(line) <= set(scale), voice)                     # only its sieve
    places = [scale.index(d) for d in line]
    case.assertEqual(places[0], (len(scale) - 1) // 2, voice)           # from the middle
    case.assertTrue(all(abs(b - a) == 1 for a, b in zip(places, places[1:])), voice)
    return line


# A's notes in the order its form reaches them (A by rows: cells 0, 24, 8, 32, 16, 15 ...),
# as ranks 1 (lowest) to 27, stroke by stroke through the sieve as written; B's by columns.
A_RANKS = [1, 27, 20, 14, 9, 2, 23, 22, 16, 11, 6, 3, 26, 19, 13, 8, 4, 24, 21, 15, 10, 5,
           25, 18, 17, 12, 7]
B_RANKS = [1, 27, 15, 8, 24, 10, 4, 26, 19, 13, 6, 22, 21, 9, 2, 17, 11, 5, 20, 14, 7, 23,
           16, 3, 25, 18, 12]


def ordering(root, order):
    """A copy's config set to another PITCH_ORDER than dois_63's 'arrival'."""
    text = (root / 'config.py').read_text()
    assert "PITCH_ORDER = 'arrival'" in text
    (root / 'config.py').write_text(text.replace("PITCH_ORDER = 'arrival'",
                                                 f"PITCH_ORDER = {order!r}"))


def walking(root):
    """A copy's config set to walk by chance (PITCH_ORDER 'walk', dois_52-61)."""
    ordering(root, 'walk')


def own_notes(ranks):
    """{sieve step: its note} in the form's order: A_STEPS ranked by `ranks`."""
    return {step: A_STEPS[rank - 1] for step, rank in zip(A_STEPS, ranks)}


class ScaleInTheFormsOrder(unittest.TestCase):
    """PITCH_ORDER 'form' (dois_62), after Cage: the sieve is the scale, in semitones upward from each drum (as
    since dois_52), and the form orders it: the stroke cells, in the order a voice's form
    reaches them, are its notes from the lowest up, and a stroke always plays the note of
    the sieve step it sounds. At the derived 72 BPM A starts from key 32, B from 40, C from
    28, D from 36; the presets play the keys as the filter's cutoff, not as pitch."""

    ROOT = {'A': 32, 'B': 40, 'C': 28, 'D': 36}

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        ordering(cls.root, 'form')
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-2000:] + result.stderr
        cls.stdout = result.stdout
        path = cls.root / 'mid' / 'dois_71.mid'
        cls.tracks = {v: voice_track(path, v) for v in 'ABCD'}
        cls.plans = plans = psappha_plans()
        cls.plays = {v: {step: key - cls.ROOT[v] for step, (key, _) in
                         statement_steps(cls.tracks[v], plans[v]).items()} for v in 'AB'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def notes_by_step(self, voice):
        """{sieve step: the notes it plays}: each step of a statement (40 steps) read back
        to the sieve step it sounds, the statement's turn undone."""
        found = {}
        for step, degree in self.plays[voice].items():
            statement, at = divmod(step, 40)
            found.setdefault((at - self.plans[voice][statement][0]) % 40, set()).add(degree)
        return found

    def test_each_sieve_step_plays_one_note_its_own(self):
        for voice in 'AB':
            found = self.notes_by_step(voice)
            self.assertEqual(sorted(found), A_STEPS, voice)                 # only its strokes
            self.assertTrue(all(len(d) == 1 for d in found.values()), voice)
            self.assertEqual(sorted(d.pop() for d in found.values()), A_STEPS, voice)  # all 27

    def test_a_statement_plays_the_form_in_small(self):
        for voice, ranks in (('A', A_RANKS), ('B', B_RANKS)):
            found = self.notes_by_step(voice)
            line = [A_STEPS.index(found[s].pop()) + 1 for s in A_STEPS]
            self.assertEqual(line, ranks, voice)
        self.assertEqual([p - 32 for _, _, p, _, _ in self.tracks['A'][:6]], [0, 38, 28, 19, 12, 1])

    def test_a_shadow_climbs_the_scale_once_over_the_piece(self):
        for shadow in 'CD':
            line = [p - self.ROOT[shadow] for _, _, p, _, _ in self.tracks[shadow]]
            self.assertEqual(line, A_STEPS, shadow)

    def test_each_statement_plays_the_one_melody_from_its_own_stroke(self):
        """The melody is entered at the statement's step: 27 ways in, one per stroke. A
        statement entering on a rest starts its notes as the one entering at the next stroke
        does (its rhythm, opening on the rest, still its own: test_requirements)."""
        for voice in 'AB':
            line = [self.plays[voice][s] for s in sorted(self.plays[voice])]
            passes = [tuple(line[i:i + 27]) for i in range(0, 1080, 27)]
            self.assertEqual(len(set(passes)), 27, voice)                   # one per stroke
            self.assertEqual(len({tuple(sorted(p)) for p in passes}), 1, voice)  # the one scale

    def test_the_render_says_what_the_order_is(self):
        self.assertIn("ordered by the form: each voice's notes rise in the order its form "
                      "visits the sieve's steps", self.stdout)
        self.assertIn("in the form's order: A 27 notes from key 32, rising as its form "
                      "reaches them", self.stdout)

    def test_the_seed_plays_no_part(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            ordering(root, 'form')
            text = (root / 'config.py').read_text()
            (root / 'config.py').write_text(text.replace('PITCH_WALK_SEED = 3',
                                                         'PITCH_WALK_SEED = 18'))
            self.assertEqual(run(root).returncode, 0)
            self.assertEqual(voice_track(root / 'mid' / 'dois_71.mid', 'A'), self.tracks['A'])

    def test_an_unknown_order_stops_before_anything_is_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            ordering(root, 'spiral')
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("PITCH_ORDER = 'spiral': known orders are 'arrival', 'crossed', 'form', 'walk'",
                          result.stderr)
            self.assertEqual(list((root / 'mid').glob('*.mid')), [])

    def test_drums_too_high_for_a_scale_are_refused(self):
        sys.path.insert(0, str(PROJECT))
        import pitch
        with self.assertRaises(ValueError) as caught:
            pitch.check_scale({'A': 40, 'B': 40}, {'A': 127, 'B': 43})
        self.assertIn('the drums sit too high', str(caught.exception))


class TheScaleArrives(unittest.TestCase):
    """PITCH_ORDER 'arrival' (dois_63, Fable 5.2's proposal): the form brings the scale in
    as it reaches it. A statement plays only the notes its voice's form has reached so far:
    a stroke its own note (in the form's order, as in dois_62) once its cell has been
    reached, otherwise the newest arrival, the lower of the two. A shadow strikes each
    arrival as it comes."""

    ROOT = ScaleInTheFormsOrder.ROOT
    OWN = {'A': own_notes(A_RANKS), 'B': own_notes(B_RANKS)}

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-2000:] + result.stderr
        cls.stdout = result.stdout
        path = cls.root / 'mid' / 'dois_71.mid'
        cls.tracks = {v: voice_track(path, v) for v in 'ABCD'}
        cls.plans = plans = psappha_plans()
        cls.plays = {v: {step: key - cls.ROOT[v] for step, (key, _) in
                         statement_steps(cls.tracks[v], plans[v]).items()} for v in 'AB'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def statement(self, voice, k):
        """{sieve step: note} for statement k (from 0), its turn undone."""
        shift = self.plans[voice][k][0]
        return {(step % 40 - shift) % 40: note for step, note in self.plays[voice].items()
                if step // 40 == k}

    def tops(self, voice):
        return [max(self.statement(voice, k).values()) for k in range(40)]

    def test_a_and_b_open_in_unison_on_the_lowest_note(self):
        for voice in 'AB':
            self.assertEqual(set(self.statement(voice, 0).values()), {0}, voice)

    def test_the_range_grows_row_by_row_and_column_by_column(self):
        """Fable's prediction: the ceiling at the end of each of A's rows (8) and B's
        columns (5)."""
        self.assertEqual(self.tops('A')[4::5], [3, 6, 12, 16, 23, 31, 33, 38])
        self.assertEqual(self.tops('B')[7::8], [6, 12, 22, 29, 38])
        for voice in 'AB':
            tops = self.tops(voice)
            self.assertEqual(tops, sorted(tops), voice)
            self.assertEqual(tops.index(38), 39, voice)        # the top first at the end

    def test_each_stroke_plays_its_own_note_or_the_newest_arrival(self):
        for voice in 'AB':
            tops = self.tops(voice)
            for k in range(40):
                for step, note in self.statement(voice, k).items():
                    self.assertEqual(note, min(self.OWN[voice][step], tops[k]), (voice, k, step))

    def test_a_slow_statement_brings_its_own_note_a_fast_one_none(self):
        for voice in 'AB':
            tops, slow = self.tops(voice), max(unit for _, unit in self.plans[voice])
            for k, (shift, unit) in enumerate(self.plans[voice]):
                if unit == slow:
                    self.assertEqual(tops[k], self.OWN[voice][-shift % 40], (voice, k))
                elif k:
                    self.assertEqual(tops[k], tops[k - 1], (voice, k))

    def test_only_the_last_statement_plays_the_whole_melody(self):
        for voice in 'AB':
            whole = [k for k in range(40) if self.statement(voice, k) == self.OWN[voice]]
            self.assertEqual(whole, [39], voice)

    def test_a_shadow_strikes_each_arrival_of_its_source(self):
        for shadow, source in (('C', 'A'), ('D', 'B')):
            tops = self.tops(source)
            slow = max(unit for _, unit in self.plans[source])
            arrivals = [tops[k] for k, (_, unit) in enumerate(self.plans[source]) if unit == slow]
            line = [p - self.ROOT[shadow] for _, _, p, _, _ in self.tracks[shadow]]
            self.assertEqual(line, arrivals, shadow)
            self.assertEqual(line, A_STEPS, shadow)

    def test_the_statements_differ_more_than_in_the_forms_order(self):
        """36 and 35 pitch lines as played (in time), against dois_62's 27 each. (Read by
        sieve step instead, a statement is its ceiling alone: 27 of them.)"""
        for voice, count in (('A', 36), ('B', 35)):
            lines = {tuple(n for step, n in sorted(self.plays[voice].items()) if step // 40 == k)
                     for k in range(40)}
            self.assertEqual(len(lines), count, voice)

    def test_the_render_says_the_scale_arrives(self):
        self.assertIn("and arrive as it reaches them: a statement plays no note its form has "
                      "not reached", self.stdout)
        self.assertIn("A 27 notes from key 32, rising as its form reaches them, arriving: 27 "
                      "arrivals over 40 statements", self.stdout)

    def test_the_checker_catches_a_note_ahead_of_its_arrival(self):
        sys.path.insert(0, str(PROJECT))
        import check
        mine = {s: n for s, n in enumerate([0, 0, 3, 1])}
        failures = []
        check.check_arrival(lambda ok, m: ok or failures.append(m) or ok, 'A', mine,
                            {0: 0, 1: 3, 2: 1, 3: 1}, [0, 1, 2, 3], 2, ['A'])
        self.assertTrue(any('neither its own note' in f for f in failures), failures)


class WalkWithoutTheForm(unittest.TestCase):
    """PITCH_ORDER 'walk' (dois_52-61, after Xenakis): a random walk orders the scale, a
    neighbouring note of the sieve at each stroke (pitch.py), as it does wherever the table
    does not apply. B walks A's notes by a chance of its own (since dois_56: reading A's walk
    stroke by stroke, as dois_54 and 55 did, wrapped after A's strokes, so B's passes
    repeated A's)."""

    ROOT = {'A': 32, 'B': 40}
    A = A_STEPS

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        walking(cls.root)
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-2000:] + result.stderr
        cls.stdout = result.stdout
        cls.tracks = {v: voice_track(cls.root / 'mid' / 'dois_71.mid', v) for v in 'AB'}
        plans = psappha_plans()
        cls.plays = {v: {step: key - cls.ROOT[v] for step, (key, _) in
                         statement_steps(cls.tracks[v], plans[v]).items()} for v in 'AB'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def walks(self, voice, scale):
        return walks(self, self.plays, voice, scale)

    def test_a_walks_its_own_sieve_a_neighbour_at_a_time(self):
        line = self.walks('A', self.A)
        self.assertEqual(line[0], 19)
        self.assertEqual(len(line), 1080)                                # 27 strokes x 40
        self.assertEqual(len(set(line)), 27)                             # it reaches all 27
        passes = [tuple(line[i:i + 27]) for i in range(0, 1080, 27)]
        self.assertEqual(len(set(passes)), 40)                           # every one its own

    def test_b_walks_as_notes_by_a_chance_of_its_own(self):
        line = self.walks('B', self.A)                                   # A's 27 notes
        self.assertEqual(len(line), 1080)                                # 27 strokes x 40
        a = [self.plays['A'][s] for s in sorted(self.plays['A'])]
        self.assertNotEqual(line, a)                                     # not A's walk
        passes = [tuple(line[i:i + 27]) for i in range(0, 1080, 27)]
        self.assertEqual(len(set(passes)), 40)                           # none repeats

    def test_the_notes_are_ordinary_semitones_above_each_drum(self):
        self.assertEqual({p for _, _, p, _, _ in self.tracks['A']} - set(range(32, 72)), set())
        self.assertEqual(min(p for _, _, p, _, _ in self.tracks['A']), 32)  # it reaches the drum

    def test_the_render_says_what_the_scale_is(self):
        self.assertIn('the sieve in semitones from each drum, 40 of them', self.stdout)
        self.assertIn('walked by chance (seed 3)', self.stdout)
        self.assertIn("A walks 27 notes from key 32", self.stdout)
        self.assertIn("B walks 27 notes from key 40", self.stdout)

    def test_another_seed_is_another_walk_and_nothing_else(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            walking(root)
            text = (root / 'config.py').read_text()
            self.assertIn('PITCH_WALK_SEED = 3', text)
            (root / 'config.py').write_text(text.replace('PITCH_WALK_SEED = 3',
                                                         'PITCH_WALK_SEED = 18'))
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            other = voice_track(root / 'mid' / 'dois_71.mid', 'A')
            self.assertNotEqual([p for _, _, p, _, _ in other],
                                [p for _, _, p, _, _ in self.tracks['A']])
            self.assertEqual([(o, d, v) for o, d, _, v, _ in other],
                             [(o, d, v) for o, d, _, v, _ in self.tracks['A']])

    def test_without_the_table_the_form_order_falls_back_to_the_walk(self):
        """No table, no order to hear: PITCH_ORDER 'arrival' (as 'form') walks, and says so."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            without_shadows(root)
            text = (root / 'config.py').read_text()
            (root / 'config.py').write_text(text.replace("FORM = 'table'", 'FORM = None'))
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertIn('Without the table there is no form to order the notes: each voice '
                          'walks them by chance instead.', result.stdout)
            self.assertIn('walked by chance (seed 3)', result.stdout)
            self.assertIn('A walks 27 notes from key', result.stdout)


class TheSieveAgainstItself(unittest.TestCase):
    """A and B, one rhythm, each statement on the slower step where the sieve's table strikes
    and the faster where it rests, A walking the table by rows and B by columns. They
    strike together wherever both voices' statements put a stroke on the same tick:
    reckoned here from the two plans, and held to the file."""

    def test_where_they_strike_together_follows_both_walks(self):
        plans = psappha_plans()
        sieve_steps = set(A_STEPS)

        def onsets(plan):
            found, start = set(), 0
            for turn, unit in plan:
                found |= {start + i * unit for i in range(40) if (i - turn) % 40 in sieve_steps}
                start += 40 * unit
            return found

        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            path = root / 'mid' / 'dois_71.mid'
            a = {o for o, *_ in voice_track(path, 'A')}
            d = {o for o, *_ in voice_track(path, 'B')}
        self.assertEqual(a, onsets(plans['A']))
        self.assertEqual(d, onsets(plans['B']))
        self.assertEqual(len(a & d), 486)
        self.assertEqual(len(a | d), 1674)                            # 1080 + 1080 - 486


class AnotherSieve(unittest.TestCase):

    def test_a_different_sieve_renders_and_verifies(self):
        """Moduli 7 and 5 instead of 8 and 5: different period, parity and meter."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp,
                                sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1',
                                weather={'w5': '5@0|5@2|5@3', 'w7': '7@0|7@1|7@3'})
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr)
            self.assertIn('All checks passed', result.stdout)
            self.assertIn('P = LCM = 147000', result.stdout)     # its own parity, 21.9 s
            self.assertIn('25/16', result.stdout)                # its own meter
            self.assertEqual(len(list((root / 'mid').glob('*.mid'))), 4)

    def test_one_attack_still_makes_distinct_passes(self):
        """A sieve with one attack in its 12 steps: until dois_60 static weather marked
        that attack the same on every pass, and the moving accent could tell at most two
        passes apart, so its three were refused. The turn moves the attack itself."""
        sys.path.insert(0, str(PROJECT))
        import numpy as np
        import sieve
        layer = np.array(sieve.evaluate('4@0&3@0', 12))
        for passes in (3, 4):
            rhythm = sieve.turned_rhythm(layer, sieve.parity_plan(12, passes, 1))
            self.assertEqual(len({tuple(rhythm[k * 12:(k + 1) * 12]) for k in range(passes)}),
                             passes)

    def test_a_sieve_in_three_moduli_renders(self):
        """Refused until dois_46, whose pitch lattice needed exactly two moduli. 8, 5 and 3
        are pairwise coprime, so the lattice diagonal exists (79 mod 120) for the strike."""
        with tempfile.TemporaryDirectory() as tmp:
            root = without_shadows(project_copy(tmp, sieve='(8@0|8@1)&(5@1|5@3)|3@0'))
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr)
            self.assertIn('mod8 = 8@0|8@1|8@2|8@3, mod5 = 5@0|5@1, mod3 = 3@0', result.stdout)
            self.assertIn('All checks passed', result.stdout)
            self.assertIn('8 FM frames, dull to bright', result.stdout)
            self.assertIn('neighbours', result.stdout)
            self.assertEqual(len(rendered(root)), 8)        # A and B: their 1 + 4 + 2 + 1

    def test_a_walk_that_cannot_be_rolled_stops_before_anything_is_written(self):
        """The scale is checked before the first file is written, so a bad setting leaves
        the last render as it was."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            walking(root)
            self.assertEqual(run(root).returncode, 0)
            before = rendered(root)
            self.assertEqual(len(before), 17)      # 4 MIDI (an arrangement each), 8 wavetables, 4 presets, 1 Live Set
            text = (root / 'config.py').read_text()
            self.assertIn('PITCH_WALK_SEED = 3', text)
            (root / 'config.py').write_text(text.replace('PITCH_WALK_SEED = 3',
                                                         'PITCH_WALK_SEED = 3.5'))
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('PITCH_WALK_SEED must be a whole number, got 3.5', result.stderr)
            self.assertNotIn('Saved', result.stdout)
            self.assertEqual(before, rendered(root))

class OneDerivedNumber(unittest.TestCase):
    """dois_41: the lattice's diagonal, derived once, drives the canon and the drums' strike
    (and, until dois_49's FM frames, the wavetables' frame order)."""

    def setUp(self):
        sys.path.insert(0, str(PROJECT))
        self.addCleanup(sys.path.remove, str(PROJECT))
        import config
        import sieve
        self.config, self.sieve = config, sieve

    def test_the_diagonal_is_the_sum_of_the_exchanged_moduli(self):
        self.assertEqual(self.sieve.diagonal([8, 5]), 13)
        self.assertEqual(self.sieve.diagonal([7, 5]), 12)
        self.assertEqual(self.sieve.diagonal([3, 5, 7]), 71)     # 35 + 21 + 15
        self.assertIsNone(self.sieve.diagonal([4, 6]))            # no lattice

    def test_the_diagonal_is_what_the_lattice_multiplies_by(self):
        """sum((P/m)(n mod m)) == d*n mod P, for every n: the definition, checked."""
        for moduli in ([8, 5], [7, 5], [3, 5, 7], [11, 3]):
            period = 1
            for m in moduli:
                period *= m
            d = self.sieve.diagonal(moduli)
            for n in range(period):
                self.assertEqual(sum((period // m) * (n % m) for m in moduli) % period,
                                 (d * n) % period, (moduli, n))

    def test_d_takes_its_unit_from_the_moduli(self):
        """The smallest modulus over the largest: 5/8 of A's sixteenth, 75 ticks, so 8 of
        B's steps sound in the time of 5 of A's and the cycle is 25 s."""
        import midi
        from fractions import Fraction
        d = next(cfg for cfg in self.config.INSTRUMENT_CONFIGS if cfg['name'] == 'B')
        self.assertEqual((d['relationship'], d['duration']), ('unit', 'moduli'))
        self.assertEqual(midi.unit_in_quarters(d), Fraction(5, 32))
        self.assertEqual(midi.ticks_per_quarter(), 480)
        self.assertEqual(midi.get_step_ticks(d), 75)

    def test_moduli_need_a_source_and_two_moduli(self):
        import midi
        with self.assertRaises(ValueError) as caught:
            midi.unit_in_quarters({'name': 'X', 'sieve': '8@0|5@1', 'duration': 'moduli'})
        self.assertIn("needs 'derives_from'", str(caught.exception))

class TheCheckerHoldsTheUnits(unittest.TestCase):
    """A writer that set B on the other way round of the moduli (8/5 of a sixteenth, the
    40 s cycle) must be refused by the check's own reckoning of the unit, with nothing
    moved."""

    SCRIPT = '''
import io, contextlib, sys
from fractions import Fraction
import config, midi, compose
# B the other way round: A states the sieve 8 times and B 5, so each takes the other's
# pinned set (64 and 25), and the run reaches the check this is about.
midi.moduli_unit = lambda cfg, statements=None: Fraction(1, 4) * Fraction(8, 5)
out = io.StringIO()
with contextlib.redirect_stdout(out):
    try:
        compose.main()
    except SystemExit:
        pass
text = out.getvalue()
sys.exit(0 if 'FAILED verification' in text and 'B: steps of 2/5 quarter note, config gives 5/32' in text
         else 'a wrong unit passed verification')
'''

    def test_d_on_the_wrong_unit_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = subprocess.run([sys.executable, '-B', '-c', self.SCRIPT], cwd=root,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertEqual(rendered(root), {})


class TheVoiceKinds(unittest.TestCase):
    """A voice is a sieve, or another voice's rhythm on a unit of its own; a third voice
    renders end to end, and any other kind is refused before anything is written."""

    def test_a_third_voice_on_a_unit_of_its_own_renders(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(without_shadows(project_copy(tmp)), C_VOICE)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertIn('All checks passed.', result.stdout)
            # A third voice gets a third track in the Live Set, a copy with ids of its own.
            self.assertIn('dois_71.als: 3 tracks (A, B, C)', result.stdout)

    def test_another_kind_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(without_shadows(project_copy(tmp)), dict(C_VOICE, relationship='complement'))
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unknown relationship 'complement'", result.stderr)
            self.assertEqual(rendered(root), {})


class TheCommandLine(unittest.TestCase):

    def test_a_name_without_dashes_is_refused_and_nothing_written(self):
        """`compose.py install-serum` once rendered, said nothing, and installed nothing."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root, 'install-serum')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("did you mean '--install-serum'?", result.stderr)
            self.assertEqual(rendered(root), {})

    def test_a_config_mistake_is_told_as_a_message_not_a_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            config = root / 'config.py'
            text = config.read_text()
            config.write_text(text.replace("'duration': 'Sixteenth Note'", "'duration': 'Sixteeth Note'", 1))
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn('Traceback', result.stderr)
            self.assertIn("compose.py refused: voice 'A': unknown duration 'Sixteeth Note'",
                          result.stderr)
            self.assertEqual(rendered(root), {})

    def test_the_stamp_covers_serum_s_init_patch(self):
        """Every preset is built on serum_init.json; dois_47's stamp did not see it change."""
        def stamp(root):
            return subprocess.run([sys.executable, '-B', '-c',
                                   'import compose; print(compose.config_fingerprint())'],
                                  cwd=root, capture_output=True, text=True, check=True).stdout
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            first, second = project_copy(one), project_copy(two)
            init = second / 'serum_init.json'
            patch = json.loads(init.read_text())
            patch['Global0']['plainParams']['kParamMasterVolume'] = 0.123
            init.write_text(json.dumps(patch))
            self.assertNotEqual(stamp(first), stamp(second))

    def test_an_unknown_option_is_refused_and_nothing_written(self):
        """`--install` is the studies' spelling; here it once rendered and installed nothing."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root, '--install')
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unknown option(s) ['--install']", result.stderr)
            self.assertEqual(rendered(root), {})

    def test_the_same_piece_renders_the_same_bytes_in_any_folder(self):
        """The provenance stamp hashes settings, code and libraries, never the folder."""
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
            first, second = project_copy(one), project_copy(Path(two) / 'elsewhere')
            self.assertEqual(run(first).returncode, 0)
            self.assertEqual(run(second).returncode, 0)
            self.assertEqual(rendered(first), rendered(second))

    def test_a_render_ends_with_what_to_open(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run(project_copy(tmp))
            self.assertIn('Next, in Ableton: open live/dois_71.als and launch scene 1', result.stdout)
            self.assertIn('A, B, C, D: a track each, Serum on its preset', result.stdout)


if __name__ == '__main__':
    unittest.main()
