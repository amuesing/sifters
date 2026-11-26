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
# 600 ticks, so it states the sieve once in the 25 s while A states it 5 times and D 8. A
# voice is a sieve or another voice on a unit of its own; dois_54-58's other kinds
# (Psappha's complement and shift, Euclid's remainders, retrograde, augmentation,
# intersection, union) are in the archive.
E_VOICE = {'name': 'E', 'derives_from': 'A', 'relationship': 'unit', 'step_ticks': 600}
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
# dois_51 each plays its sieve as a scale (since dois_52 walked by chance, as Xenakis did:
# ScaleFromTheSieve below) and nothing else about a note moved, so these compare today's
# notes on those keys: every onset, length, velocity and channel is still held to it.
SNAPSHOT_KEYS = (36, 37, 38, 39)
# The snapshots hold A, the one voice of theirs the piece still plays. Since dois_59 each
# pass of A turns the sieve (sieve.turn_shift), so only its first pass, the sieve as
# written, is the rhythm they recorded: they are compared over that, 4,800 ticks.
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
        {SNAPSHOT: on_snapshot_keys(notes(Path(root) / 'mid' / 'dois_59.mid'))}))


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


def project_copy(tmp, sieve=None, weather=None):
    """A working copy of the project with config.py edited, as a user would edit it.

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
        start = text.index(PSAPPHA)
        end = text.index("',\n", text.index("'|8@3", start)) + 1
        text = text[:start] + repr(sieve) + text[end:]
    if weather:
        text = WEATHER.sub('WEATHER = ' + repr(weather), text, count=1)
    # A copy never reaches the author's Ableton project folder, whatever a test runs.
    text, found = LIVE_PROJECT.subn('LIVE_PROJECT = None', text, count=1)
    if not found:
        raise AssertionError('config.py has no LIVE_PROJECT line to switch off')
    (root / 'config.py').write_text(text)

    written = {}
    exec(compile(text, 'config.py', 'exec'), {'__file__': str(root / 'config.py')}, written)
    if weather is not None and written['WEATHER'] != weather:
        raise AssertionError(f"WEATHER was not applied: config says {written['WEATHER']!r}, "
                             f"the test asked for {weather!r}")
    if sieve and written['INSTRUMENT_CONFIGS'][0]['sieve'] != sieve:
        raise AssertionError('the sieve was not applied')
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
            path = root / 'mid' / 'dois_59.mid'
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
            self.assertIn('every voice at its ceiling (A 4/4, D 4/4)', result.stdout)

    def test_every_voice_uses_every_velocity_state_it_can(self):
        """All states used, as far as each voice's rhythm allows. Evenness is not asked.
        A and D, one rhythm on two units, sound all four of the weather's."""
        ceilings = {'A': 4, 'D': 4}
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            for voice, ceiling in ceilings.items():
                track = voice_track(root / 'mid' / 'dois_59.mid', voice)
                used = {v for _, _, _, v, _ in track}
                self.assertEqual(len(used), ceiling, f'{voice} used {sorted(used)}')
            self.assertIn('A 4/4, D 4/4', result.stdout)

    def test_the_turn_makes_the_passes_differ_strongly(self):
        """Distinct is not enough: the passes should differ at many steps. Since dois_59
        the turn moves the rhythm itself, and the weather lies under it the same way, so
        two passes differ in where they strike and how hard: measured, A's five at 14-16
        of their 40 steps, D's eight at 14-26 (dois_58's moving accent: A 16-18 and D
        14-20 of their 27 strokes)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            units = {'A': 120, 'D': 75}
            for voice, unit in units.items():
                track = voice_track(root / 'mid' / 'dois_59.mid', voice)
                at = {o // unit: v for o, _, _, v, _ in track}
                span = max(at) + 1
                passes = [[at.get(i + 40 * p, 0) for i in range(40)]
                          for p in range((span + 39) // 40)]
                weakest = min(sum(1 for a, b in zip(x, y) if a != b)
                              for i, x in enumerate(passes) for y in passes[i + 1:])
                floor = {'A': 14, 'D': 14}[voice]
                self.assertGreaterEqual(weakest, floor, f'{voice} passes are too alike')

    def test_three_different_sieves_derive_everything(self):
        """Nothing hand-written: each sieve finds its own weather, residues, meter and
        D's unit (its smallest modulus over its largest: 5/7 of a sixteenth for 7 x 5, at
        seven times the resolution), and each voice turns on the modulus its passes
        give it. The 11 x 3 sieve, refused while D was A & C (too sparse for every voice
        to get the whole profile), renders since dois_54, where D is the sieve itself.
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1')
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr)
            self.assertIn('mod7 = 7@0|7@1|7@5, mod5 = 5@0|5@1', result.stdout)
            self.assertIn('25/16', result.stdout)
            self.assertIn('units, in quarter notes at 3360 ticks each: A 1/4, D 5/28',
                          result.stdout)
            self.assertIn('every voice at its ceiling', result.stdout)
            self.assertIn('4 FM frames, dull to bright', result.stdout)
            self.assertEqual(len(list((root / 'mid').glob('*.mid'))), 1)
            self.assertEqual(mido.MidiFile(root / 'mid' / 'dois_59.mid').ticks_per_beat, 3360)
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(11@0|11@2|11@5|11@7)&(3@1|3@2)|11@9')
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr)
            self.assertIn('restated 11x to reach parity', result.stdout)      # D, 11 against 3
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


class ScaleFromTheSieve(unittest.TestCase):
    """dois_52, after Xenakis: the sieve is the scale, in semitones upward from each drum,
    and a random walk orders it, a neighbouring note of the sieve at each stroke (pitch.py).
    A starts from key 41 (its drum 86.4 Hz since dois_53), D from 49 (its drum 138.2 Hz, its
    strokes faster since dois_54); the presets play the keys as the filter's cutoff, not
    as pitch. D walks A's notes by a chance of its own (since dois_56: reading A's walk
    stroke by stroke, as dois_54 and 55 did, wrapped after A's 135 strokes, so D's passes
    6, 7 and 8 repeated 1, 2 and 3)."""

    ROOT = {'A': 41, 'D': 49}
    UNIT = {'A': 120, 'D': 75}
    A = A_STEPS

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-2000:] + result.stderr
        cls.stdout = result.stdout
        cls.tracks = {v: voice_track(cls.root / 'mid' / 'dois_59.mid', v) for v in 'AD'}
        cls.plays = {v: {o // cls.UNIT[v]: p - cls.ROOT[v] for o, _, p, _, _ in cls.tracks[v]}
                     for v in 'AD'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def walks(self, voice, scale):
        return walks(self, self.plays, voice, scale)

    def test_a_walks_its_own_sieve_a_neighbour_at_a_time(self):
        line = self.walks('A', self.A)
        self.assertEqual(line[0], 19)
        self.assertEqual(len(set(line)), 15)                             # seed 3 reaches 15
        passes = [tuple(line[i:i + 27]) for i in range(0, 135, 27)]
        self.assertEqual(len(set(passes)), 5)                            # every pass its own

    def test_d_walks_as_notes_by_a_chance_of_its_own(self):
        line = self.walks('D', self.A)                                   # A's 27 notes
        self.assertEqual(len(line), 216)                                 # 27 strokes x 8
        a = [self.plays['A'][s] for s in sorted(self.plays['A'])]
        self.assertNotEqual(line[:135], a)                               # not A's walk
        passes = [tuple(line[i:i + 27]) for i in range(0, 216, 27)]
        self.assertEqual(len(set(passes)), 8)                            # no pass repeats

    def test_the_notes_are_ordinary_semitones_above_each_drum(self):
        self.assertEqual({p for _, _, p, _, _ in self.tracks['A']} - set(range(41, 80)), set())
        self.assertEqual(min(p for _, _, p, _, _ in self.tracks['A']), 41)  # it reaches the drum

    def test_the_render_says_what_the_scale_is(self):
        self.assertIn('the sieve in semitones from each drum, 40 of them', self.stdout)
        self.assertIn('walked by chance (seed 3)', self.stdout)
        self.assertIn("A walks 27 notes from key 41", self.stdout)
        self.assertIn("D walks 27 notes from key 49", self.stdout)

    def test_another_seed_is_another_walk_and_nothing_else(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            text = (root / 'config.py').read_text()
            self.assertIn('PITCH_WALK_SEED = 3', text)
            (root / 'config.py').write_text(text.replace('PITCH_WALK_SEED = 3',
                                                         'PITCH_WALK_SEED = 18'))
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            other = voice_track(root / 'mid' / 'dois_59.mid', 'A')
            self.assertNotEqual([p for _, _, p, _, _ in other],
                                [p for _, _, p, _, _ in self.tracks['A']])
            self.assertEqual([(o, d, v) for o, d, _, v, _ in other],
                             [(o, d, v) for o, d, _, v, _ in self.tracks['A']])

    def test_drums_too_high_for_a_scale_are_refused(self):
        sys.path.insert(0, str(PROJECT))
        import pitch
        with self.assertRaises(ValueError) as caught:
            pitch.check_scale({'A': 40, 'D': 40}, {'A': 127, 'D': 43})
        self.assertIn('the drums sit too high', str(caught.exception))


class TheSieveAgainstItself(unittest.TestCase):
    """A and D, one rhythm on two units, 5 statements against 8. Every 600 ticks (five of
    A's steps, eight of D's) their grids meet. At meeting k A is in its pass k // 8 and
    plays step 5k of its sieve turned 16 steps a pass, D in its pass k // 5 and step 8k of
    its sieve turned 25 a pass; they strike together wherever both of those are strokes.
    Until dois_59, with no turn, the 15 meetings where they did were themselves a sieve on
    8 and 5; the turn makes them 19, in no such pattern."""

    def test_where_they_strike_together_follows_both_turns(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            path = root / 'mid' / 'dois_59.mid'
            a = {o for o, *_ in voice_track(path, 'A')}
            d = {o for o, *_ in voice_track(path, 'D')}
        sieve = set(A_STEPS)
        expected = [k for k in range(40)
                    if (5 * k - 16 * (k // 8)) % 40 in sieve
                    and (8 * k - 25 * (k // 5)) % 40 in sieve]
        both = sorted(a & d)
        self.assertTrue(all(t % 600 == 0 for t in both))
        self.assertEqual([t // 600 for t in both], expected)
        self.assertEqual(len(both), 19)
        self.assertEqual(len(a | d), 332)                             # 135 + 216 - 19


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
            self.assertEqual(len(list((root / 'mid').glob('*.mid'))), 1)

    def test_one_attack_still_makes_distinct_passes(self):
        """A sieve with one attack in its 12 steps: until dois_59 static weather marked
        that attack the same on every pass, and the moving accent could tell at most two
        passes apart, so its three were refused. The turn moves the attack itself."""
        sys.path.insert(0, str(PROJECT))
        import numpy as np
        import sieve
        layer = np.array(sieve.evaluate('4@0&3@0', 12))
        for passes in (3, 4):
            rhythm = sieve.turned_rhythm(layer, passes)
            self.assertEqual(len({tuple(rhythm[k * 12:(k + 1) * 12]) for k in range(passes)}),
                             passes)

    def test_a_sieve_in_three_moduli_renders(self):
        """Refused until dois_46, whose pitch lattice needed exactly two moduli. 8, 5 and 3
        are pairwise coprime, so the lattice diagonal exists (79 mod 120) for the strike."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(8@0|8@1)&(5@1|5@3)|3@0')
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr)
            self.assertIn('mod8 = 8@0|8@1|8@2|8@3, mod5 = 5@0|5@1, mod3 = 3@0', result.stdout)
            self.assertIn('All checks passed', result.stdout)
            self.assertIn('8 FM frames, dull to bright', result.stdout)
            self.assertIn('neighbours', result.stdout)
            self.assertEqual(len(rendered(root)), 8)

    def test_a_walk_that_cannot_be_rolled_stops_before_anything_is_written(self):
        """The scale is checked before the first file is written, so a bad setting leaves
        the last render as it was."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            before = rendered(root)
            self.assertEqual(len(before), 8)       # 1 MIDI, 4 wavetables, 2 presets, 1 Live Set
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
        D's steps sound in the time of 5 of A's and the cycle is 25 s."""
        import midi
        from fractions import Fraction
        d = next(cfg for cfg in self.config.INSTRUMENT_CONFIGS if cfg['name'] == 'D')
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
    """A writer that set D on the other way round of the moduli (8/5 of a sixteenth, the
    40 s cycle) must be refused by the check's own reckoning of the unit, with nothing
    moved."""

    SCRIPT = '''
import io, contextlib, sys
from fractions import Fraction
import config, midi, compose
# D the other way round: A states the sieve 8 times and D 5, so each takes the other's
# pinned set (64 and 25), and the run reaches the check this is about.
midi.moduli_unit = lambda cfg, statements=None: Fraction(1, 4) * Fraction(8, 5)
out = io.StringIO()
with contextlib.redirect_stdout(out):
    try:
        compose.main()
    except SystemExit:
        pass
text = out.getvalue()
sys.exit(0 if 'MIDI FAILED' in text and 'D: steps of 2/5 quarter note, config gives 5/32' in text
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
            root = with_voices(project_copy(tmp), E_VOICE)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertIn('All checks passed.', result.stdout)
            # A third voice gets a third track in the Live Set, a copy with ids of its own.
            self.assertIn('dois_59.als: 3 tracks (A, D, E)', result.stdout)

    def test_another_kind_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp), dict(E_VOICE, relationship='complement'))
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
            self.assertIn('Next, in Ableton: open live/dois_59.als and launch scene 1', result.stdout)
            self.assertIn('A, D: a track each, Serum on its preset', result.stdout)


if __name__ == '__main__':
    unittest.main()
