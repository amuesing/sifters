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
# Both settings default to None, so these must match a None assignment as well as a
# written-out one. Until dois_31 they matched only the latter, `re.sub` returned the
# text unchanged, and every override below silently ran the default config instead.
WEATHER = re.compile(r"^WEATHER = (?:None|\{.*?\n\})", re.S | re.M)
SPAN = re.compile(r"^SPAN_RESIDUES = (?:None|\{[^\n]*\})", re.M)
LIVE_PROJECT = re.compile(r"^LIVE_PROJECT = .*$", re.M)
# Since dois_58 config's voices are A and D alone. The others dois_54-57 had, Psappha's
# two other lines and the one entry that stands for Euclid's slower speeds (E, F and G for
# psappha), are written here, and a test of what they exercise adds them to a copy's
# config (with_voices).
B_VOICE = {'name': 'B', 'derives_from': 'A', 'relationship': 'complement',
           'duration': 'Sixteenth Note'}
C_VOICE = {'name': 'C', 'derives_from': 'B', 'relationship': 'shift', 'shift_amount': -1,
           'duration': 'Sixteenth Note'}
REMAINDERS_VOICE = {'name': 'E', 'derives_from': 'A', 'relationship': 'unit',
                    'duration': 'remainders'}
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
# Since dois_54 C and D are other voices (Psappha's third line, and the sieve on the unit
# its moduli give) and the cycle is 25 s, not 20; since dois_58 the piece is A and D. The
# snapshots hold A, the one voice of theirs the piece still plays, over the 19,200 ticks
# they span (B, the complement, is held to them with B put back: SameResult).
SNAPSHOT_TRACKS, SNAPSHOT_TICKS = 1, 19200


def on_snapshot_keys(tracks):
    return [[(o, d, SNAPSHOT_KEYS[i], v, c) for o, d, _, v, c in track if o < SNAPSHOT_TICKS]
            for i, track in enumerate(tracks[:SNAPSHOT_TRACKS])]


def snapshot(name):
    """A fixture's static file, keyed as it was named then: A's and B's tracks."""
    data = json.loads((PROJECT / 'tests/fixtures' / name).read_text())
    return {SNAPSHOT: data[SNAPSHOT][:SNAPSHOT_TRACKS]}


def without_velocity(notes_by_file):
    """Onset, length, key and channel: since dois_54's longer cycle every voice has new
    span accents, so velocities are held to the rule (test_requirements), not to a file."""
    return {k: [[[n[0], n[1], n[2], n[4]] for n in tr] for tr in v] for k, v in notes_by_file.items()}


def set_notes(root):
    """Today's file, keyed as the snapshots name it, as JSON lists."""
    return json.loads(json.dumps(
        {SNAPSHOT: on_snapshot_keys(notes(Path(root) / 'mid' / 'dois_58.mid'))}))


def run(cwd, *args):
    return subprocess.run([sys.executable, '-B', 'compose.py', *args],
                          cwd=cwd, capture_output=True, text=True)


def with_voices(root, *voices, residues=None):
    """Add voices after the last of a copy's config's, their span residues left to the
    search (None: a fraction of a second for most) or pinned as it found them where it
    is long. Read back before the copy is handed over, like every edit here."""
    path = Path(root) / 'config.py'
    text = path.read_text()
    assert text.count(VOICES_END) == 1, "config.py's voices do not close where expected"
    setting = f'SPAN_RESIDUES = {residues!r}'
    added = ''.join(f"    {voice!r},\n" for voice in voices)
    edited = SPAN.sub(setting, text.replace(VOICES_END, added + VOICES_END, 1), count=1)
    assert f'\n{setting}\n' in edited, "config edit missed"
    written = {}
    exec(compile(edited, 'config.py', 'exec'), {'__file__': str(path)}, written)
    configs = written['INSTRUMENT_CONFIGS']
    assert configs[len(configs) - len(voices):] == list(voices), "voices not added"
    path.write_text(edited)
    return root


def project_copy(tmp, sieve=None, weather=None, span=None):
    """A working copy of the project with config.py edited, as a user would edit it.

    Every edit is read back out of the written file before the copy is handed over. A
    `re.sub` that matches nothing returns its input unchanged and raises nothing, so an
    override that stops matching turns the test that asked for it into a second run of
    the default config — passing, and testing something else. That is what happened
    between dois_27, where both settings became None, and dois_31.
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
    if span:
        text = SPAN.sub(f'SPAN_RESIDUES = {span!r}', text, count=1)
    elif sieve:
        # config pins the residues the search derives for the PSAPPHA sieve. Another
        # sieve has its own span modulus, so those residues are not its to use: put the
        # setting back to None and let this copy derive its own.
        text = SPAN.sub('SPAN_RESIDUES = None', text, count=1)
    # A copy never reaches the author's Ableton project folder, whatever a test runs.
    text, found = LIVE_PROJECT.subn('LIVE_PROJECT = None', text, count=1)
    if not found:
        raise AssertionError('config.py has no LIVE_PROJECT line to switch off')
    (root / 'config.py').write_text(text)

    written = {}
    exec(compile(text, 'config.py', 'exec'), {'__file__': str(root / 'config.py')}, written)
    if sieve and not span and written['SPAN_RESIDUES'] is not None:
        raise AssertionError('a sieve override must leave the residues to be derived')
    for name, asked in (('WEATHER', weather), ('SPAN_RESIDUES', span)):
        if asked is not None and written[name] != asked:
            raise AssertionError(f'{name} was not applied: config says {written[name]!r}, '
                                 f'the test asked for {asked!r}')
    if sieve and written['INSTRUMENT_CONFIGS'][0]['sieve'] != sieve:
        raise AssertionError('the sieve was not applied')
    return root


class SameResult(unittest.TestCase):

    def test_the_midi_keeps_the_drumrack_rhythm(self):
        """Velocity now comes from the derived weather, and pitch from the scale since
        dois_51, so onsets, lengths and channels are compared: A's, and B's with B put
        back (the piece has had no B since dois_58), the voices that kept their rhythm in
        dois_54."""
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp), B_VOICE)
            self.assertEqual(run(root).returncode, 0)
            # dois_23's four-track file, then named `_arrangement`, is today's set file.
            path = root / 'mid' / 'dois_58.mid'
            fresh = [[(o, d, c) for o, d, _, _, c in voice_track(path, voice)
                      if o < SNAPSHOT_TICKS] for voice in 'AB']
            prior = [[(o, d, c) for o, d, _, _, c in tr]
                     for tr in BASELINE['arrangement']['tracks'][:2]]
            self.assertEqual(fresh, prior)

    def test_the_weather_is_derived_from_the_sieve(self):
        """One accent per modulus, on the residues the sieve favours: since dois_58, with
        A and D alone, the four of 8 where the sieve strikes most (until then the other
        voices needed 8@5 for 8@6)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('Weather (derived from the sieve): '
                          'mod8 = 8@1|8@3|8@4|8@6, mod5 = 5@1|5@3', result.stdout)
            # mod-5 comes out as the hand-written accent of every earlier version.
            # The residues are pinned in config from dois_34 (see test_derivation.py),
            # so what this asserts is the report, which is printed either way.
            self.assertIn('every voice at its ceiling', result.stdout)
            self.assertIn('differ at 14 steps', result.stdout)

    def test_every_voice_uses_every_velocity_state_it_can(self):
        """All states used, as far as each voice's rhythm allows. Evenness is not asked.
        A and D, one rhythm on two units, can sound all eight."""
        ceilings = {'A': 8, 'D': 8}
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            for voice, ceiling in ceilings.items():
                track = voice_track(root / 'mid' / 'dois_58.mid', voice)
                used = {v for _, _, _, v, _ in track}
                self.assertEqual(len(used), ceiling, f'{voice} used {sorted(used)}')
            self.assertIn('A 8/8, D 8/8', result.stdout)
            # 4 in dois_30, when the search stopped at four residues below 16; 6 once
            # dois_34 let it use five below the span accent's own modulus; 8 once dois_42
            # filled every block halfway; 6 again in dois_54, whose five passes (not four)
            # leave each pair fewer steps to differ at: the closest were C's, 13 attacks.
            # 14 since dois_58, whose two voices have 27 attacks each.
            self.assertIn('differ at 14 steps', result.stdout)

    def test_the_passes_are_made_as_different_as_the_residues_allow(self):
        """Distinct is not enough — the span accent should distinguish them strongly.

        dois_28 took the first qualifying residue set by number order and left two of
        B's passes differing at a single step out of forty. dois_30 onward maximises the
        weakest pair; dois_42 fills every block halfway, which maximises the total, and
        then maximises every pair from the weakest up. Per voice, measured in dois_58
        (five passes of A, eight of D): A 16-18 of its 27 attacks, D 14-20 (dois_54, with
        B and C on A's grid: A 11-20, B 7-9 of 13, C 6-11 of 13, D 14-20).
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            units = {'A': 120, 'D': 75}
            for voice, unit in units.items():
                track = voice_track(root / 'mid' / 'dois_58.mid', voice)
                at = {o // unit: v for o, _, _, v, _ in track}
                span = max(at) + 1
                passes = [[at.get(i + 40 * p, 0) for i in range(40)]
                          for p in range((span + 39) // 40)]
                weakest = min(sum(1 for a, b in zip(x, y) if a != b)
                              for i, x in enumerate(passes) for y in passes[i + 1:])
                floor = {'A': 16, 'D': 14}[voice]
                self.assertGreaterEqual(weakest, floor, f'{voice} passes are too alike')

    def test_three_different_sieves_derive_everything(self):
        """Nothing hand-written: each sieve finds its own weather, residues, meter and
        D's unit (its smallest modulus over its largest: 5/7 of a sixteenth for 7 x 5, at
        seven times the resolution). The 11 x 3 sieve, refused while D was A & C (too
        sparse for every voice to get the whole profile), renders since dois_54, where D
        is the sieve itself. (C is B one step early whatever the sieve: PsapphasOtherLines.)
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
            self.assertIn('8 FM frames, dull to bright', result.stdout)
            self.assertEqual(len(list((root / 'mid').glob('*.mid'))), 1)
            self.assertEqual(mido.MidiFile(root / 'mid' / 'dois_58.mid').ticks_per_beat, 3360)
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
        cls.tracks = {v: voice_track(cls.root / 'mid' / 'dois_58.mid', v) for v in 'AD'}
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
            other = voice_track(root / 'mid' / 'dois_58.mid', 'A')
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
    """dois_58: A and D, one rhythm on two units, 5 statements against 8. Every 600 ticks
    (five of A's steps, eight of D's) their grids meet; at meeting k A plays its step 5k
    and D its step 8k, so whether both strike hangs on k mod 8 and k mod 5 alone: the
    strokes they share are a sieve on the same two moduli."""

    def test_where_they_strike_together_is_a_sieve_on_8_and_5(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            path = root / 'mid' / 'dois_58.mid'
            a = {o for o, *_ in voice_track(path, 'A')}
            d = {o for o, *_ in voice_track(path, 'D')}
        eight = {r for r in range(8) if 5 * r % 40 in A_STEPS}       # A, every fifth step
        five = {r for r in range(5) if 8 * r % 40 in A_STEPS}        # D, every eighth
        self.assertEqual((eight, five), ({0, 2, 4, 5, 7}, {0, 1, 2}))
        both = sorted(a & d)
        self.assertTrue(all(t % 600 == 0 for t in both))
        self.assertEqual([t // 600 for t in both],
                         [k for k in range(40) if k % 8 in eight and k % 5 in five])
        self.assertEqual(len(both), 15)                               # 5 x 3 of the 40
        self.assertEqual(len(a | d), 336)                             # 135 + 216 - 15


class PsapphasOtherLines(unittest.TestCase):
    """Psappha's two other lines, B1 and B3, which dois_54-57 played and dois_58 does not,
    put back in a copy: what the complement and the shift still make. B walks the 13
    notes A leaves out by a chance of its own, from key 28; C, the complement one step
    early, plays B's walk a stroke early and strikes inside A."""

    ROOT, UNIT = 28, 120

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = with_voices(project_copy(cls.tmp.name), B_VOICE, C_VOICE)
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-2000:] + result.stderr
        cls.stdout = result.stdout
        path = cls.root / 'mid' / 'dois_58.mid'
        cls.plays = {v: {o // cls.UNIT: p - {'A': 41}.get(v, cls.ROOT)
                         for o, _, p, _, _ in voice_track(path, v)} for v in 'ABC'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_b_walks_the_notes_a_leaves_out(self):
        line = walks(self, self.plays, 'B', B_STEPS)
        self.assertEqual(line[0], 21)

    def test_c_plays_bs_walk_a_stroke_early(self):
        b, c = self.plays['B'], self.plays['C']
        self.assertEqual(len(c), 65)
        self.assertTrue(all(degree == b[(step + 1) % 200] for step, degree in c.items()))
        self.assertIn("C B's degree at the step it comes from (65 notes)", self.stdout)

    def test_c_strikes_the_last_stroke_of_every_run_of_a(self):
        """Psappha's B3: the complement one pulse early lands inside the sieve, on the
        stroke after which the complement takes over."""
        a, c = set(self.plays['A']), set(self.plays['C'])
        self.assertTrue(c <= a)
        self.assertEqual(c, {s for s in a if (s + 1) % 200 not in a})

    def test_c_is_b_one_step_early_whatever_the_sieve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1'),
                               B_VOICE, C_VOICE)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr)
            self.assertIn('units, in quarter notes at 3360 ticks each: A 1/4, D 5/28, '
                          'B 1/4, C 1/4', result.stdout)
            b = voice_track(root / 'mid' / 'dois_58.mid', 'B')
            c = voice_track(root / 'mid' / 'dois_58.mid', 'C')
            b_steps = {o // 840 % 35 for o, *_ in b}
            c_steps = {o // 840 % 35 for o, *_ in c}
            self.assertEqual(c_steps, {(n - 1) % 35 for n in b_steps})       # one step early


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

    def test_a_sieve_that_cannot_have_distinct_passes_is_refused_with_the_count(self):
        """The refusal must PROVE it, not report a search that found nothing.

        A has one attack in its 12-step layer and must restate it three times to reach
        parity (D, the same rhythm 4 against 3, four). Static weather marks that attack identically every pass, so only the
        binary span accent varies: two possible passes, three needed. ChatGPT's count,
        FOR_CLAUDE.md 2026-09-30. Up to dois_31 this said "no residues found", which
        does not distinguish a sieve that cannot work from a search that gave up.
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='4@0&3@0',
                                weather={'w3': '3@0', 'w4': '4@0|4@1'})
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('no residue set can change that', result.stderr)
            self.assertIn('A: 1 attack(s) in a 12-step layer, restated 3x', result.stderr)
            self.assertIn('D: 1 attack(s) in a 12-step layer, restated 4x', result.stderr)
            self.assertIn('2**1 = 2', result.stderr)
            self.assertIn('First parity itself is fine', result.stderr)   # not (1)
            self.assertIn('COUNT, not a failed search', result.stderr)    # not (3)
            self.assertIn('Principle IV', result.stderr)
            self.assertEqual(list((root / 'mid').glob('*.mid')), [])

    def test_a_sieve_in_three_moduli_renders(self):
        """Refused until dois_46, whose pitch lattice needed exactly two moduli. 8, 5 and 3
        are pairwise coprime, so the lattice diagonal exists (79 mod 120) for the strike.
        (With B and C beside A and D, dois_57 derived mod3 = 3@1.)"""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(8@0|8@1)&(5@1|5@3)|3@0')
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr)
            self.assertIn('mod8 = 8@0|8@2|8@3|8@4, mod5 = 5@0|5@1, mod3 = 3@0', result.stdout)
            self.assertIn('All checks passed', result.stdout)
            self.assertIn('16 FM frames, dull to bright', result.stdout)
            self.assertIn('neighbours', result.stdout)
            self.assertEqual(len(rendered(root)), 8)

    THREE_MODULI = '(8@0|8@1)&(5@1|5@3)|3@0'

    def test_three_moduli_carry_the_slowest_voices_beside_a_and_d(self):
        """8 and 3, the largest and smallest of three moduli, leave 2 and 1, so E states
        this sieve twice and F once. Three shared accents and a moving one make sixteen
        states, and with A and D alone a weather lets every voice meet them all (3@0 for
        the mod-3 accent, where dois_57's four voices took 3@1)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp, sieve=self.THREE_MODULI), REMAINDERS_VOICE)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr)
            self.assertIn('E: 120 steps x 180 = 21600 ticks, restated 2x', result.stdout)
            self.assertIn('F: 120 steps x 360 = 43200 ticks, restated 1x', result.stdout)
            self.assertIn('mod8 = 8@0|8@2|8@3|8@4, mod5 = 5@0|5@1, mod3 = 3@0', result.stdout)
            self.assertIn('(A 16/16, D 16/16, E 16/16, F 16/16)', result.stdout)
            self.assertIn('All checks passed', result.stdout)

    def test_three_moduli_cannot_carry_psapphas_lines_and_the_slowest_voices(self):
        """With B and C as well, dois_57's voices, no weather lets every voice meet all
        sixteen states (without E and F, dois_57's four rendered): the run says which
        voices fall short under the densest, and writes nothing (the whole profile in
        every voice, dois_35)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp, sieve=self.THREE_MODULI),
                               B_VOICE, C_VOICE, REMAINDERS_VOICE)
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('no weather lets every voice', result.stderr)
            self.assertIn("'B': '8/16'", result.stderr)
            self.assertIn("'F': '10/16'", result.stderr)
            self.assertIn('Nothing was written', result.stderr)
            self.assertEqual(rendered(root), {})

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

    def test_suggest_span_reports_without_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root, '--suggest-span')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('every pass distinct', result.stdout)
            self.assertEqual(list((root / 'mid').glob('*.mid')), [])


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

    def test_a_shift_is_its_distance_or_the_diagonal(self):
        """Psappha's B3, C in dois_54-57, is the complement one step early. Until dois_53 C
        was A shifted by the diagonal, which a shift can still ask for; the diagonal now
        sets the drums' strike. dois_58's config has no shift, so the voices are this
        file's."""
        configs = self.config.INSTRUMENT_CONFIGS + [B_VOICE, C_VOICE]
        self.assertEqual(self.sieve.shift_amount(C_VOICE, configs), -1)
        self.assertEqual(self.sieve.shift_amount(dict(C_VOICE, shift_amount='diagonal'),
                                                 configs), 13)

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

    def test_augmentation_spaces_attacks_rather_than_repeating_them(self):
        """dois_40's augmentation was np.repeat: [1,0,1,1] by 2 gave six attacks, not three."""
        import numpy as np
        stretched = self.sieve.stretch_binary(np.array([1, 0, 1, 1]), 2)
        self.assertEqual(stretched.tolist(), [1, 0, 0, 0, 1, 0, 1, 0])
        self.assertEqual(int(stretched.sum()), 3)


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


class EveryRelationshipRenders(unittest.TestCase):
    """Each relationship sieve.RELATIONSHIPS offers, rendered end to end as a voice E beside
    the piece's two (the complement and the shift: PsapphasOtherLines). Until dois_48 only
    complement, shift and intersection were; augmentation crashed."""

    def render(self, relationship, residues=None, **extra):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp), {
                'name': 'E', 'relationship': relationship, 'duration': 'Sixteenth Note',
                'derives_from': ['A', 'D'] if relationship == 'union' else 'A', **extra},
                residues=residues)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr[-2000:])
            self.assertIn('All checks passed.', result.stdout)
            # A third voice gets a third track in the Live Set, a copy with ids of its own.
            self.assertIn('Live Set verified', result.stdout)
            self.assertIn('dois_58.als: 3 tracks (A, D, E)', result.stdout)
            return voice_track(Path(root) / 'mid' / 'dois_58.mid', 'E')

    def test_augmentation(self):
        # E's 80-step layer makes the cycle 50 s, and the search over modulus 400 about 16 s,
        # so its answer is pinned here, as config pins the piece's (one modulus per grid
        # since dois_54: A and E share 400; D's sixteen restatements take 128).
        e = self.render('augmentation', {
            400: (0, 41, 86, 123, 168, 204, 252, 290, 331, 374),
            128: (0, 1, 2, 3, 4, 5, 6, 7, 11, 13, 14, 16, 17, 18, 21, 22, 26, 28, 29, 31, 33, 35,
                  36, 37, 38, 39, 41, 44, 48, 50, 51, 53, 55, 56, 60, 61, 65, 66, 70, 71, 78, 80,
                  81, 83, 84, 86, 90, 91, 95, 97, 98, 103, 104, 107, 112, 116, 118, 119, 120, 121,
                  122, 123, 124, 125)}, factor=2)
        self.assertTrue(all(onset % 240 == 0 for onset, *_ in e), "attacks a step apart")

    def test_retrograde(self):
        self.assertTrue(self.render('retrograde'))

    def test_union(self):
        self.assertTrue(self.render('union'))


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
            self.assertIn('Next, in Ableton: open live/dois_58.als and launch scene 1', result.stdout)
            self.assertIn('A, D: a track each, Serum on its preset', result.stdout)


if __name__ == '__main__':
    unittest.main()
