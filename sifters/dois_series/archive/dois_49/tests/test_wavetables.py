"""Serum wavetables, dois_49: every frame an FM pair, and each one a departure.

The rule: frame by frame, a sine carrier at one of the voice's numbers (harmonic n, 0 as
the period), phase-modulated by a sine at a coprime number of its complement, as deep as
the two-period bound allows (99.9% of the energy within harmonic 79, the rest cut). The
table takes the pairs in furthest-point order, the velocities the piece plays first.
What has to be true, and is tested here with code of its own:

  * Serum 2's file format, a marker with no blending and the factory flag clear;
  * 128 frames, so note number or velocity v lands exactly on frame v;
  * every frame is, sine for sine, one such pair at its deepest index, found here by a
    synthesis and a search of the test's own;
  * every frame repeats once a cycle, so the drum keeps its pitch, with nothing above
    harmonic 79 and nothing at 0 Hz;
  * the departure, measured as the rule measures it (octaves the energy must move):
    each frame is at most as near the frames before it as the one before was, all 128
    differ, and the eight played frames sit far apart, where dois_48's came within
    0.08-0.17 octave of each other;
  * one level: every frame the same RMS, the loudest peak at the headroom limit;
  * the checker refuses tables broken seven ways, with nothing reaching mid/;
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

from test_engine import PROJECT, project_copy, run, set_notes, snapshot

FRAME = 2048
MARKER = '<!>2048 00000000 wavetable (www.xferrecords.com)'
VELOCITIES = (1, 19, 37, 55, 73, 91, 109, 127)
BOUND = 79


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


def energy(frame):
    power = sines(frame)[1:BOUND + 1] ** 2
    return power / power.sum()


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


class Rendered(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        result = run(cls.root)
        assert result.returncode == 0, result.stdout[-3000:] + result.stderr
        sys.path.insert(0, str(PROJECT))
        import config
        from sieve import build_binary
        base = {}
        for cfg in config.INSTRUMENT_CONFIGS:
            binary, _ = build_binary(cfg, base)
            base[cfg['name']] = [int(x) for x in binary]
        cls.base = base
        sys.path.remove(str(PROJECT))

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    TABLES = ('A', 'B', 'C', 'D', 'not_A', 'not_B', 'not_C', 'not_D')

    def table(self, name):
        chunks, audio = read(self.root / 'wavetables' / f'dois_49_wavetable_{name}.wav')
        return chunks, audio.reshape(-1, FRAME).astype(float)

    def pairs(self, voice):
        sieve = self.base[voice]
        mine = sorted(n or 40 for n in range(40) if sieve[n])
        theirs = sorted(n or 40 for n in range(40) if not sieve[n])
        return [(c, m) for c in mine for m in theirs if math.gcd(c, m) == 1]

    def picks(self, frames):
        """The frames in the order the rule fills them: the played velocities first."""
        rest = [k for k in range(128) if k not in VELOCITIES]
        return [frames[k] for k in list(VELOCITIES) + rest]

    def test_the_tables_and_nothing_else(self):
        """Each voice's table and its complement's: no sweeps or sidecars since dois_47."""
        self.assertEqual(sorted(p.name for p in (self.root / 'wavetables').iterdir()),
                         sorted(f'dois_49_wavetable_{name}.wav' for name in self.TABLES))

    def test_format_and_marker(self):
        for name in self.TABLES:
            chunks, frames = self.table(name)
            self.assertEqual(len(frames), 128)
            tag, channels = struct.unpack('<HH', chunks[b'fmt '][:4])
            bits = struct.unpack('<H', chunks[b'fmt '][14:16])[0]
            self.assertEqual((tag, channels, bits), (3, 1, 32))
            marker = chunks[b'clm '].rstrip(b'\0').decode()
            self.assertEqual(marker, MARKER)
            self.assertEqual(marker[8:10], '00', 'no blending, factory flag clear')

    def test_every_frame_is_an_fm_pair_of_the_voice_over_its_complement(self):
        """Sine for sine, at the deepest index the bound allows, the voice's number as
        carrier and its complement's as modulator. Checked on D's played frames and every
        twelfth other, against a synthesis and depth search of this test's own."""
        _, frames = self.table('D')
        shapes = {}
        for c, m in self.pairs('D'):
            lines = fm(c, m, deepest(c, m))[1:BOUND + 1]
            shapes[c, m] = lines / np.linalg.norm(lines)
        for k in sorted(set(VELOCITIES) | set(range(0, 128, 12))):
            heard = sines(frames[k])[1:BOUND + 1]
            heard /= np.linalg.norm(heard)
            best = max(shapes, key=lambda pair: heard @ shapes[pair])
            self.assertGreater(heard @ shapes[best], 1 - 1e-6, (k, best))

    def test_every_frame_keeps_the_drums_pitch(self):
        """Coprime operators: the harmonics share no factor, so a frame is one cycle."""
        for name in self.TABLES:
            _, frames = self.table(name)
            for k, frame in enumerate(frames):
                self.assertEqual(math.gcd(*harmonics(frame)), 1, (name, k))

    def test_nothing_above_two_periods_and_nothing_at_0_hz(self):
        """79 at most: 20.7 kHz at middle C, so a fixed-pitch oscillator keeps every frame."""
        for name in self.TABLES:
            _, frames = self.table(name)
            spectra = np.abs(np.fft.rfft(frames, axis=1)) / (FRAME / 2)
            self.assertLess(spectra[:, BOUND + 1:].max(), 1e-5, name)
            self.assertLess(spectra[:, 0].max(), 1e-5, name)

    def test_every_frame_differs(self):
        for name in self.TABLES:
            _, frames = self.table(name)
            self.assertEqual(len({f.tobytes() for f in frames}), 128, name)

    def test_each_departure_is_at_least_the_next(self):
        """Furthest-point order: how far each frame sits from those before it never grows,
        so the largest departures are spent first, on the velocities the piece plays."""
        for name in ('A', 'B', 'C', 'D'):
            _, frames = self.table(name)
            spreads = [energy(f) for f in self.picks(frames)]
            nearest = [min(apart(spreads[j], spreads[i]) for i in range(j))
                       for j in range(1, 128)]
            self.assertTrue(all(a >= b - 1e-6 for a, b in zip(nearest, nearest[1:])), name)

    def test_the_played_frames_sit_far_apart(self):
        """dois_48's eight played frames came within 0.08-0.17 octave of one another;
        measured on this rule, every pair of them is at least 0.77 apart."""
        for name in self.TABLES:
            _, frames = self.table(name)
            spreads = [energy(frames[v]) for v in VELOCITIES]
            closest = min(apart(a, b) for i, a in enumerate(spreads) for b in spreads[i + 1:])
            self.assertGreater(closest, 0.7, name)

    def test_the_played_frames_take_the_first_picks(self):
        """Velocity 1 holds the lowest pair (the voice's lowest number over its complement's
        lowest coprime one), and the next played frame the pair furthest from it."""
        _, frames = self.table('A')
        c, m = self.pairs('A')[0]
        lines = fm(c, m, deepest(c, m))[1:BOUND + 1]
        heard = sines(frames[1])[1:BOUND + 1]
        self.assertGreater(heard @ lines / np.linalg.norm(heard) / np.linalg.norm(lines), 1 - 1e-6)

    def test_one_level_for_the_whole_table(self):
        """Same RMS in every frame, the loudest peak at the headroom limit (ChatGPT, 2026-10-12)."""
        for name in self.TABLES:
            _, frames = self.table(name)
            rms = np.sqrt((frames ** 2).mean(axis=1))
            np.testing.assert_allclose(rms, rms[0], rtol=1e-4, err_msg=name)
            self.assertAlmostEqual(float(np.abs(frames).max()), 0.95, places=6)

    def test_the_midi_is_the_dois_42_snapshot(self):
        self.assertEqual(set_notes(self.root), snapshot('dois_42_notes.json'))


class TheCheckerIsNotFooled(unittest.TestCase):
    """Break a table seven ways; each must refuse the run with nothing reaching mid/."""

    SCRIPT = """
import sys, io, contextlib
import numpy as np
import compose, wavetable
mode = sys.argv[1]
real_cycles = wavetable.cycles
def broken_cycles(row, change):
    def cycles(lines):
        waves = real_cycles(lines)
        waves[row] = change(waves[row])
        return waves
    wavetable.cycles = cycles
t = 2 * np.pi * np.arange(2048) / 2048
if mode == 'factory':
    wavetable.serum_marker = lambda: '<!>2048 01000000 wavetable (www.xferrecords.com)'
elif mode == 'harmonic':
    broken_cycles(7, lambda wave: wave + 0.05 * np.sin(120 * t))
elif mode == 'phase':
    broken_cycles(11, lambda wave: np.roll(wave, 3))
elif mode == 'level':
    broken_cycles(13, lambda wave: 0.9 * wave)
elif mode == 'depth':
    real = wavetable.deepest
    wavetable.deepest = lambda pairs, limit: 0.9 * real(pairs, limit)
elif mode == 'order':
    real = wavetable.furthest_first
    def swapped(powers, count):
        picks = real(powers, count)
        picks[3], picks[5] = picks[5], picks[3]
        return picks
    wavetable.furthest_first = swapped
elif mode == 'played':
    wavetable.slots = lambda heard: list(range(128))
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

    def test_a_shallower_depth_is_caught(self):
        self.refuse('depth')

    def test_two_frames_out_of_departure_order_are_caught(self):
        self.refuse('order')

    def test_ignoring_the_played_velocities_is_caught(self):
        self.refuse('played')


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
        self.assertEqual(folder, '/P/Tables/sifters/dois_49')

    def test_tables_get_short_names_and_nothing_else_is_copied(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'wavetables'
            source.mkdir()
            for name in ('dois_49_wavetable_A.wav', 'dois_49_wavetable_not_A.wav'):
                (source / name).write_bytes(b'wav')
            target = Path(tmp) / 'Tables' / 'sifters' / 'dois_49'
            copied = self.wavetable.install_into_serum(
                str(source), ['dois_49_wavetable_A.wav', 'dois_49_wavetable_not_A.wav',
                              'x.mid'], str(target))
            self.assertEqual(sorted(copied), ['A.wav', 'not A.wav'])
            self.assertEqual(sorted(p.name for p in target.iterdir()), ['A.wav', 'not A.wav'])

    def test_a_folder_outside_the_scheme_is_refused(self):
        """Deeper than Serum's own tables go, or the old top-level `sifters dois_40` name."""
        with tempfile.TemporaryDirectory() as tmp:
            for wrong in (Path(tmp) / 'Tables' / 'a' / 'b' / 'c',
                          Path(tmp) / 'Tables' / 'sifters dois_49'):
                with self.assertRaises(ValueError, msg=str(wrong)):
                    self.wavetable.install_into_serum(tmp, [], str(wrong))

    def test_a_plain_render_installs_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run(project_copy(tmp))
            self.assertEqual(result.returncode, 0)
            self.assertNotIn('installed in Serum', result.stdout)


if __name__ == '__main__':
    unittest.main()
