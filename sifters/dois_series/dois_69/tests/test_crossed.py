"""The crossed arrival (dois_67, Fable 5.2's proposal of 13 December), in 'forward': the piece
as configured, not the reference the engine's pins use (test_engine.project_copy), read
from step 0 (START = None) as dois_68 was: its pins are dois_68's.

Each voice keeps its own notes, but they arrive as its PARTNER's form reaches them: a note of
A's at the tick B begins the slow statement on its cell, and B's when A does. A stroke plays
its own note once it has arrived, otherwise the newest arrival. So the levels rise and fall
in waves; the shadows strike what the partner receives.
"""
import bisect
import gzip
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

from test_arrangements import statements
from test_engine import PROJECT, project_copy, run, voice_track

sys.path.insert(0, str(PROJECT))

ROOTS = {'A': 32, 'B': 40, 'C': 28, 'D': 36}
FORWARD = ('SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf', 'SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf')


def seconds(tick):
    return round(tick * 60 / (72 * 480), 1)


class TheCrossedArrival(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name, reference=False, start=None)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        cls.path = cls.root / 'mid' / 'dois_69.mid'
        cls.tracks = {v: voice_track(cls.path, v) for v in 'ABCD'}
        script = ("import check; t = check.expected_timeline('dois_69'); "
                  "print({v: (t[v]['starts'], t[v]['heard']) for v in 'AB'})")
        out = subprocess.run([sys.executable, '-B', '-c', script], cwd=cls.root,
                             capture_output=True, text=True, check=True).stdout
        cls.timeline = eval(out)                   # the checker's own reckoning of the steps

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def played(self, voice):
        """(onset, the sieve step it sounds, its degree, its statement) for every stroke."""
        starts, heard = self.timeline[voice]
        found = []
        for onset, _, key, *_ in self.tracks[voice]:
            step = bisect.bisect_right(starts, onset) - 1
            found.append((onset, heard[step], key - ROOTS[voice], step // 40))
        return found

    def falls(self, voice):
        """Where the level (what the strokes not yet given their own note play) falls:
        (seconds, from, to)."""
        played = self.played(voice)
        own = {cell: degree for _, cell, degree, k in played if k == 39}   # all arrived
        levels = [(onset, degree) for onset, cell, degree, _ in played if own[cell] != degree]
        return [(seconds(onset), a, b) for (_, a), (onset, b) in zip(levels, levels[1:]) if b < a]

    def test_the_piece_is_forward_alone(self):
        self.assertEqual([p.name for p in (self.root / 'mid').glob('*.mid')], ['dois_69.mid'])
        self.assertEqual((statements(self.path, 'A'), statements(self.path, 'B')), FORWARD)
        with gzip.open(self.root / 'live' / 'dois_69.als') as handle:
            scenes = ET.parse(handle).getroot().find('LiveSet/Scenes')
        self.assertEqual(len(scenes), 40)
        self.assertIn('arrive as its partner\'s form reaches them', self.result.stdout)

    def test_it_opens_in_unison_and_lifts_within_half_a_minute(self):
        for voice in 'AB':
            self.assertEqual(self.played(voice)[0][2], 0, voice)
        self.assertEqual(max(d for o, _, d, _ in self.played('A') if seconds(o) < 34), 19)

    def test_the_levels_rise_and_fall_in_waves(self):
        """Fable's prediction: A falls 4 times, B 6, as each new column (row) of the
        partner's begins to bring notes. (dois_68: the third of A's at 175.2 s, not 175.0,
        since the slow statement of B's that brings it begins a sixteenth later, at a seam; B's
        at 74.2, 197.6 and 228.8, not 74.1, 197.5 and 227.1, for the same reason: at 3:47 A's
        slow statement now begins at 227.3 s, just after B's stroke at 227.08, and B's next
        strokes play their own notes, so the lower level is first heard at 228.75.)"""
        self.assertEqual(self.falls('A'), [(57.5, 19, 1), (123.1, 37, 8), (175.2, 33, 3),
                                           (255.2, 38, 17)])
        self.assertEqual([(t, b) for t, _, b in self.falls('B')],
                         [(35.6, 1), (74.2, 3), (144.8, 6), (197.6, 20), (228.8, 13), (266.5, 14)])
        self.assertIn('crossed: its level changes 25 times and falls 4', self.result.stdout)

    def test_the_top_note_arrives_before_the_end(self):
        top = {v: seconds(next(o for o, _, d, _ in self.played(v) if d == 38)) for v in 'AB'}
        self.assertEqual(top, {'A': 230.6, 'B': 252.7})

    def test_while_one_voice_runs_fast_the_other_holds(self):
        """A's four fast statements (1:14-1:43) bring B nothing: B's level holds at 3."""
        played = self.played('B')
        own = {cell: degree for _, cell, degree, k in played if k == 39}
        held = {d for o, c, d, _ in played if 75 <= seconds(o) < 103.5 and own[c] != d}
        self.assertEqual(held, {3})

    def test_each_shadow_strikes_what_the_partner_receives(self):
        self.assertEqual([k - ROOTS['D'] for _, _, k, *_ in self.tracks['D']],
                         [0, 4, 11, 12, 19, 1, 6, 13, 20, 31, 37, 8, 14, 22, 27, 33, 3, 10, 16,
                          23, 28, 35, 38, 17, 25, 29, 36])         # A's notes, in B's order
        self.assertEqual([k - ROOTS['C'] for _, _, k, *_ in self.tracks['C']],
                         [0, 8, 23, 1, 10, 16, 25, 3, 4, 11, 17, 27, 35, 6, 12, 19, 28, 36, 20,
                          29, 37, 13, 22, 31, 38, 14, 33])         # B's notes, in A's order

    def test_the_checker_catches_a_note_that_arrives_too_soon(self):
        """A stroke in A's first statement given its own note before B has brought it."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False, start=None)
            script = (
                "import contextlib, io, mido, compose, check\n"
                "captured = []\n"
                "original = compose.verify\n"
                "compose.verify = lambda *a: captured.append(a) or original(*a)\n"
                "with contextlib.redirect_stdout(io.StringIO()):\n"
                "    compose.main()\n"
                "path = 'mid/dois_69.mid'\n"
                "mid = mido.MidiFile(path)\n"
                "track = next(t for t in mid.tracks if any(m.type == 'track_name' and m.name == 'A' for m in t))\n"
                "ons = [m for m in track if m.type == 'note_on' and m.velocity]\n"
                "on = ons[3]\n"
                "off = next(m for m in track[track.index(on) + 1:] if m.note == on.note)\n"
                "on.note += 7\n"
                "off.note += 7\n"
                "mid.save(path)\n"
                "print('verified', check.verify(*captured[0]))\n")
            result = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                    capture_output=True, text=True)
            self.assertIn('verified False', result.stdout, result.stderr[-1500:])


if __name__ == '__main__':
    unittest.main()
