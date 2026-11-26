"""Serum wavetables, dois_53: a few FM frames, dull to bright, read up the voice.

The rule: one frame for each velocity the piece plays, climbing in equal steps of
brightness from the voice's first number alone to its last number as deep as the
two-period bound allows (99.9% of the energy within harmonic 98). A voice's numbers are
read as its notes are, in semitones above the drum (since dois_53): the harmonics whose
nearest semitone lies on its sieve, within one period of 40 semitones, the bound two.
Each step is met by a sine carrier at the voice's number just under it (else the next up,
else the next down), phase-modulated by the lowest number of its complement that shares
no factor with it. What has to be true, and is tested here with code of its own:

  * Serum 2's file format, a marker with no blending and the factory flag clear;
  * eight frames, and Serum puts each of the eight velocities on a frame of its own, in
    order (its rule, measured: of N frames, velocity v plays frame vN/127, rounded down);
  * the frames climb from dull to bright, each exactly on its equal step, so neighbours
    sit at least a step apart (dois_48's came within 0.08-0.17 octave of each other);
  * every frame is, sine for sine, the pair the rule names at some depth, found by a
    search of the test's own; the first frame is the voice's first number alone;
  * a frame with FM repeats once a cycle, so the drum keeps its pitch; a carrier alone is
    a sine at its own number; nothing above harmonic 98 and nothing at 0 Hz;
  * one level: every frame the same RMS, the loudest peak at the headroom limit;
  * the checker refuses tables broken eight ways, with nothing reaching mid/;
  * installation finds Serum's own folder and writes Tables/<project>/<version>.
"""
import json
import math
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

from test_engine import (B_VOICE, C_VOICE, PROJECT, project_copy, run, set_notes, snapshot,
                         with_voices, without_velocity)

FRAME = 2048
MARKER = '<!>2048 00000000 wavetable (www.xferrecords.com)'
VELOCITIES = (1, 19, 37, 55, 73, 91, 109, 127)
BOUND = int(2 ** (79.5 / 12))      # 98: the last harmonic within two periods of 40 semitones
GOLDEN = (math.sqrt(5) - 1) / 2


def read(path):
    """A third reader, separate from both the writer and the checker."""
    blob = Path(path).read_bytes()
    chunks, at = {}, 12
    while at + 8 <= len(blob):
        tag, size = blob[at:at + 4], struct.unpack('<I', blob[at + 4:at + 8])[0]
        chunks[tag] = blob[at + 8:at + 8 + size]
        at += 8 + size + size % 2
    return chunks, np.frombuffer(chunks[b'data'], dtype='<f4')


def sines(frame):
    """Sine amplitudes at harmonics 0 .. 1024."""
    return -np.fft.rfft(frame).imag / (FRAME / 2)


def harmonics(frame):
    mag = np.abs(np.fft.rfft(frame))
    return {h for h in range(1, len(mag)) if mag[h] > 1e-4 * mag.max()}


def energy(lines):
    power = np.asarray(lines)[1:BOUND + 1] ** 2
    return power / power.sum()


def bright(lines):
    """Octaves above the fundamental at which the energy sits on average."""
    return float(energy(lines) @ np.log2(np.arange(1, BOUND + 1)))


def apart(p, q):
    """Octaves one energy spread must move to become the other: the area between their
    running totals, along log2 of the harmonic number."""
    x = np.log2(np.arange(1, len(p) + 1))
    return float(np.sum(np.abs(np.cumsum(p) - np.cumsum(q))[:-1] * np.diff(x)))


def fm(c, m, depth):
    """sin(ct + I sin mt), its sine amplitudes measured at 4 times the frame's length."""
    n = 4 * FRAME
    t = 2 * np.pi * np.arange(n) / n
    return -np.fft.rfft(np.sin(c * t + depth * np.sin(m * t))).imag / (n / 2)


def deepest(c, m):
    """The first depth that lets 0.1% of the energy past the bound: a quarter radian at a
    time, then halving."""
    def within(depth):
        power = fm(c, m, depth)[1:] ** 2
        return power[:BOUND].sum() / power.sum()
    low = 0.0
    while within(low + 0.25) >= 0.999:
        low += 0.25
    high = low + 0.25
    for _ in range(30):
        middle = (low + high) / 2
        low, high = (middle, high) if within(middle) >= 0.999 else (low, middle)
    return low


def fitted(frame, c, m):
    """(match, depth): how closely the frame is c over m at the best depth, found by a scan
    of a tenth of a radian and golden sections around the best."""
    heard = sines(frame)[1:BOUND + 1]
    heard = heard / np.linalg.norm(heard)

    def match(depth):
        lines = fm(c, m, depth)[1:BOUND + 1]
        return float(heard @ lines / np.linalg.norm(lines))
    grid = np.arange(0, deepest(c, m) + 0.1, 0.1)
    j = int(np.argmax([match(d) for d in grid]))
    low, high = grid[max(j - 1, 0)], grid[min(j + 1, len(grid) - 1)]
    for _ in range(50):
        a, b = high - GOLDEN * (high - low), low + GOLDEN * (high - low)
        low, high = (low, b) if match(a) >= match(b) else (a, high)
    return match((low + high) / 2), (low + high) / 2


class Rendered(unittest.TestCase):
    """The piece's tables: A's, and D's, which plays A's rhythm on a step of its own and so
    has A's two, and their complements'."""

    EXTRA = ()                           # voices put back beside the piece's two
    TABLES = ('A', 'D', 'not_A', 'not_D')
    FITTED = ('A', 'D', 'not_A')         # matched sine for sine, the slowest test here

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = with_voices(project_copy(cls.tmp.name), *cls.EXTRA)
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-3000:] + result.stderr
        sys.path.insert(0, str(PROJECT))
        import config
        from sieve import build_binary, voice_configs
        written = config.INSTRUMENT_CONFIGS
        config.INSTRUMENT_CONFIGS = written + list(cls.EXTRA)
        try:
            base = {}
            for cfg in voice_configs():
                binary, _ = build_binary(cfg, base)
                base[cfg['name']] = [int(x) for x in binary]
        finally:
            config.INSTRUMENT_CONFIGS = written
        cls.base = base
        sys.path.remove(str(PROJECT))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def table(self, name):
        chunks, audio = read(self.root / 'wavetables' / f'dois_58_wavetable_{name}.wav')
        return chunks, audio.reshape(-1, FRAME).astype(float)

    def rhythm(self, name):
        voice = self.base[name[-1]]
        return [1 - x for x in voice] if name.startswith('not') else voice

    def pairs(self, name):
        """The voice's usable numbers, each over its complement's lowest coprime number. A
        number is a harmonic under 39.5 semitones (one period, to the nearest semitone)
        whose nearest semitone is on the sieve."""
        sieve = self.rhythm(name)
        semitone = {h: int(12 * math.log2(h) + 0.5) for h in range(1, int(2 ** (39.5 / 12)) + 1)}
        mine = [h for h, s in semitone.items() if sieve[s]]
        theirs = [h for h, s in semitone.items() if not sieve[s]]
        return [(c, min(m for m in theirs if math.gcd(c, m) == 1)) for c in mine
                if any(math.gcd(c, m) == 1 for m in theirs)]

    def steps(self, name):
        """Eight equal steps from the first number alone to the last at its deepest."""
        pairs = self.pairs(name)
        c, m = pairs[-1]
        start, end = math.log2(pairs[0][0]), bright(fm(c, m, deepest(c, m)))
        return [start + (end - start) * k / 7 for k in range(8)]

    def test_the_tables_and_nothing_else(self):
        """Each voice's table and its complement's: no sweeps or sidecars since dois_47."""
        self.assertEqual(sorted(p.name for p in (self.root / 'wavetables').iterdir()),
                         sorted(f'dois_58_wavetable_{name}.wav' for name in self.TABLES))

    def test_format_and_marker(self):
        for name in self.TABLES:
            chunks, frames = self.table(name)
            self.assertEqual(len(frames), 8, 'a frame for each velocity the piece plays')
            tag, channels = struct.unpack('<HH', chunks[b'fmt '][:4])
            bits = struct.unpack('<H', chunks[b'fmt '][14:16])[0]
            self.assertEqual((tag, channels, bits), (3, 1, 32))
            marker = chunks[b'clm '].rstrip(b'\0').decode()
            self.assertEqual(marker, MARKER)
            self.assertEqual(marker[8:10], '00', 'no blending, factory flag clear')

    def test_serum_puts_each_velocity_on_a_frame_of_its_own(self):
        """Measured on a nine-frame factory table: the frames share velocities evenly."""
        self.assertEqual([min(v * 8 // 127, 7) for v in VELOCITIES], list(range(8)))

    def test_the_frames_climb_in_equal_steps(self):
        """Dull to bright: every frame exactly on its step, from the voice's first number
        alone to its last number at its deepest."""
        for name in self.TABLES:
            _, frames = self.table(name)
            np.testing.assert_allclose([bright(sines(f)) for f in frames], self.steps(name),
                                       atol=1e-5, err_msg=name)

    def test_neighbouring_frames_sit_at_least_a_step_apart(self):
        """Brightness is a mean, so frames a step apart must move their energy at least a
        step: here 0.51 octave or more (0.38 for C's, whose rhythm gives it the numbers 6
        and 9: RenderedWithPsapphasLines), where dois_48's played frames came within
        0.08-0.17 of one another."""
        for name in self.TABLES:
            _, frames = self.table(name)
            steps = self.steps(name)
            spreads = [energy(sines(f)) for f in frames]
            for a, b in zip(spreads, spreads[1:]):
                self.assertGreater(apart(a, b), steps[1] - steps[0] - 1e-6, name)
            self.assertGreater(steps[1] - steps[0], 0.35, name)

    def test_the_first_frame_is_the_first_number_alone(self):
        for name in self.TABLES:
            _, frames = self.table(name)
            self.assertEqual(harmonics(frames[0]), {self.pairs(name)[0][0]}, name)

    def test_each_frame_is_the_number_just_under_its_step(self):
        """Sine for sine, at a depth this test finds for itself: the number just under the
        step over its complement's lowest coprime number, unless that pair's FM cannot
        meet the step; then the next number up that can, then the next down."""
        for name in self.FITTED:
            _, frames = self.table(name)
            pairs = self.pairs(name)
            for k, target in enumerate(self.steps(name)):
                under = max(i for i, (c, _) in enumerate(pairs) if math.log2(c) <= target + 1e-9)
                for i in [under, *range(under + 1, len(pairs)), *range(under - 1, -1, -1)]:
                    c, m = pairs[i]
                    reach = [bright(fm(c, m, d)) for d in np.linspace(0, deepest(c, m), 600)]
                    if min(reach) - 1e-9 <= target <= max(reach) + 1e-9:
                        break
                match, _ = fitted(frames[k], c, m)
                self.assertGreater(match, 1 - 1e-6, (name, k, c, m))

    def test_a_frame_with_fm_keeps_the_drums_pitch(self):
        """Coprime operators: a frame with FM has harmonics that share no factor, so it is
        one cycle. A carrier alone is a sine at its own number: the complement's softest
        accent (not A, B's table in dois_54-57) is its first number, 4 (24 semitones up, on
        the complement's sieve), two octaves above its drum."""
        for name in self.TABLES:
            _, frames = self.table(name)
            for k, frame in enumerate(frames):
                found = harmonics(frame)
                if len(found) > 1:
                    self.assertEqual(math.gcd(*found), 1, (name, k))
        _, frames = self.table('not_A')
        self.assertEqual(harmonics(frames[0]), {4})

    def test_nothing_above_two_periods_and_nothing_at_0_hz(self):
        """98 at most: 8.5 kHz on the highest drum, 86.4 Hz, which keeps its pitch."""
        for name in self.TABLES:
            _, frames = self.table(name)
            spectra = np.abs(np.fft.rfft(frames, axis=1)) / (FRAME / 2)
            self.assertLess(spectra[:, BOUND + 1:].max(), 1e-5, name)
            self.assertLess(spectra[:, 0].max(), 1e-5, name)

    def test_one_level_for_the_whole_table(self):
        """Same RMS in every frame, the loudest peak at the headroom limit (ChatGPT, 2026-10-12)."""
        for name in self.TABLES:
            _, frames = self.table(name)
            rms = np.sqrt((frames ** 2).mean(axis=1))
            np.testing.assert_allclose(rms, rms[0], rtol=1e-4, err_msg=name)
            self.assertAlmostEqual(float(np.abs(frames).max()), 0.95, places=6)

    def test_a_keeps_the_dois_42_rhythm(self):
        self.assertEqual(without_velocity(set_notes(self.root)),
                         without_velocity(snapshot('dois_42_notes.json')))


class RenderedWithPsapphasLines(Rendered):
    """The same, with Psappha's B and C put back as dois_54-57 played them: B's table is
    not A, and C's, the complement one step early, has the fewest numbers, 6 and 9."""

    EXTRA = (B_VOICE, C_VOICE)
    TABLES = ('A', 'D', 'B', 'C', 'not_A', 'not_D', 'not_B', 'not_C')
    FITTED = ('B', 'C', 'not_C')


class TheCheckerIsNotFooled(unittest.TestCase):
    """Break a table eight ways; each must refuse the run with nothing reaching mid/."""

    SCRIPT = """
import sys, io, contextlib
import numpy as np
import compose, wavetable
mode = sys.argv[1]
real_cycles = wavetable.cycles
def broken_cycles(change):
    def cycles(lines):
        return change(real_cycles(lines))
    wavetable.cycles = cycles
t = 2 * np.pi * np.arange(2048) / 2048
def row(k, change):
    def apply(waves):
        waves[k] = change(waves[k])
        return waves
    return apply
if mode == 'factory':
    wavetable.serum_marker = lambda: '<!>2048 01000000 wavetable (www.xferrecords.com)'
elif mode == 'harmonic':
    broken_cycles(row(3, lambda wave: wave + 0.05 * np.sin(120 * t)))
elif mode == 'phase':
    broken_cycles(row(5, lambda wave: np.roll(wave, 3)))
elif mode == 'level':
    broken_cycles(row(6, lambda wave: 0.9 * wave))
elif mode == 'reversed':
    broken_cycles(lambda waves: waves[::-1].copy())
elif mode == 'depth':
    real = wavetable.climb
    def shallow(*args):
        pairs, depths, targets = real(*args)
        return pairs, [0.97 * d for d in depths], targets
    wavetable.climb = shallow
elif mode == 'pair':
    real = wavetable.climb
    def swapped(*args):
        pairs, depths, targets = real(*args)
        pairs[3], pairs[4] = pairs[4], pairs[3]
        depths[3], depths[4] = depths[4], depths[3]
        return pairs, depths, targets
    wavetable.climb = swapped
elif mode == 'count':
    real = wavetable.frame_count
    wavetable.frame_count = lambda heard: real(heard) + 1
out = io.StringIO()
try:
    with contextlib.redirect_stdout(out):
        compose.main()
except SystemExit as stop:
    text = out.getvalue()
    assert stop.code and 'wavetables FAILED' in text, text[-2000:]
    print('REFUSED'); sys.exit(0)
sys.exit('a broken wavetable passed verification')
"""

    def refuse(self, mode):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'copy'
            shutil.copytree(PROJECT, root, ignore=shutil.ignore_patterns(
                'mid', 'wavetables', 'presets', 'live', '__pycache__', '.venv', '.staging-*'))
            result = subprocess.run([sys.executable, '-B', '-c', self.SCRIPT, mode],
                                    cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertEqual(list((root / 'wavetables').glob('*')), [])

    def test_the_factory_flag_is_caught(self):
        self.refuse('factory')

    def test_a_harmonic_beyond_the_bound_is_caught(self):
        self.refuse('harmonic')

    def test_a_frame_out_of_phase_is_caught(self):
        self.refuse('phase')

    def test_a_frame_at_another_level_is_caught(self):
        self.refuse('level')

    def test_a_table_bright_to_dull_is_caught(self):
        self.refuse('reversed')

    def test_a_depth_off_its_step_is_caught(self):
        self.refuse('depth')

    def test_two_frames_out_of_turn_are_caught(self):
        self.refuse('pair')

    def test_a_frame_too_many_is_caught(self):
        self.refuse('count')


class InstallingIntoSerum(unittest.TestCase):
    """Against stand-ins: no test writes to Serum's real folders or reads its real prefs."""

    def setUp(self):
        sys.path.insert(0, str(PROJECT))
        self.addCleanup(sys.path.remove, str(PROJECT))
        import wavetable
        self.wavetable = wavetable
        trash = tempfile.TemporaryDirectory()
        self.addCleanup(trash.cleanup)
        real, wavetable.TRASH = wavetable.TRASH, trash.name
        self.addCleanup(setattr, wavetable, 'TRASH', real)

    def test_serum_s_own_presets_folder_is_used(self):
        with tempfile.TemporaryDirectory() as tmp:
            prefs = Path(tmp) / 'Serum2Prefs.json'
            prefs.write_text(json.dumps({'Serum Presets Path': '/Users/x/My Serum/'}))
            self.assertEqual(self.wavetable.serum_presets_folder(str(prefs)), '/Users/x/My Serum')

    def test_without_prefs_it_falls_back_to_the_default(self):
        self.assertEqual(self.wavetable.serum_presets_folder('/nonexistent/prefs.json'),
                         self.wavetable.SERUM_DEFAULT)

    def test_one_project_folder_with_a_folder_per_version(self):
        folder = self.wavetable.serum_tables_folder('/P')
        self.assertEqual(folder, '/P/Tables/sifters/dois_58')

    def test_tables_get_short_names_and_nothing_else_is_copied(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'wavetables'
            source.mkdir()
            for name in ('dois_58_wavetable_A.wav', 'dois_58_wavetable_not_A.wav'):
                (source / name).write_bytes(b'wav')
            target = Path(tmp) / 'Tables' / 'sifters' / 'dois_58'
            copied = self.wavetable.install_into_serum(
                str(source), ['dois_58_wavetable_A.wav', 'dois_58_wavetable_not_A.wav',
                              'x.mid'], str(target))
            self.assertEqual(sorted(copied), ['A.wav', 'not A.wav'])
            self.assertEqual(sorted(p.name for p in target.iterdir()), ['A.wav', 'not A.wav'])

    def test_a_folder_outside_the_scheme_is_refused(self):
        """Deeper than Serum's own tables go, or the old top-level `sifters dois_40` name."""
        with tempfile.TemporaryDirectory() as tmp:
            for wrong in (Path(tmp) / 'Tables' / 'a' / 'b' / 'c',
                          Path(tmp) / 'Tables' / 'sifters dois_58'):
                with self.assertRaises(ValueError, msg=str(wrong)):
                    self.wavetable.install_into_serum(tmp, [], str(wrong))

    def test_a_plain_render_installs_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run(project_copy(tmp))
            self.assertEqual(result.returncode, 0)
            self.assertNotIn('installed in Serum', result.stdout)


if __name__ == '__main__':
    unittest.main()
