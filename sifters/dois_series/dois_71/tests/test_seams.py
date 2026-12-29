"""THE SEAMS (dois_68, Fable 5.2's proposal of 14 December): where a voice of the table changes
speed, it passes through the units between the moduli, mirrored about the barline (psappha:
8 steps at 105 ticks and 8 at 90, between 120 and 75), each seam zero-sum. Fable's numbers,
for the piece as configured ('forward', 'crossed', SEAMS 'graded'), read from step 0
(START = None) as dois_68 was: its pins are dois_68's."""
import collections
import re
import subprocess
import sys
import tempfile
import unittest

import mido

from test_arrangements import statements
from test_engine import project_copy, run

FORWARD = ('SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf', 'SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf')
SEAM_TIMES = {
    'A': '0:16.5↑ 0:22.1↓ 0:30.0↑ 0:35.6↓ 1:08.5↑ 1:14.2↓ 1:22.1↑ 1:43.3↓ 3:06.2↑ 3:17.1↓ '
         '3:41.7↑ 3:47.3↓ 4:20.2↑ 4:25.8↓ 4:33.8↑ 4:39.4↓ 4:47.3↑',
    'B': '0:41.5↑ 0:57.5↓ 1:13.8↑ 1:19.4↓ 1:35.6↑ 1:41.2↓ 1:57.5↑ 2:03.1↓ 2:11.0↑ 2:16.7↓ '
         '2:49.6↑ 2:55.2↓ 3:11.5↑ 3:17.1↓ 3:58.3↑ 4:14.4↓ 4:47.3↑',
}
BARS = {'A': {25: 2, 26: 5, 27: 6, 38: 4, 39: 9, 40: 14},
        'B': {25: 2, 26: 5, 27: 6, 38: 1, 39: 15, 40: 11}}
SEAMS_LINE = re.compile(r"^SEAMS = .*$", re.M)


def clock(tick):
    return '%d:%04.1f' % divmod(tick * 60 / (72 * 480), 60)


def set_seams(root, value):
    path = root / 'config.py'
    text, found = SEAMS_LINE.subn(f"SEAMS = {value!r}", path.read_text(), count=1)
    assert found, 'config.py has no SEAMS line'
    path.write_text(text)


def onsets(path, voice):
    mid = mido.MidiFile(path)
    track = next(t for t in mid.tracks if any(m.type == 'track_name' and m.name == voice for m in t))
    at, found = 0, []
    for message in track:
        at += message.time
        if message.type == 'note_on' and message.velocity:
            found.append(at)
    return found


class TheGradedSeams(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name, reference=False, start=None)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        cls.path = cls.root / 'mid' / 'dois_71.mid'
        script = ("import check; t = check.expected_timeline('dois_71'); "
                  "print({v: (t[v]['rows'], t[v]['durations'], t[v]['end']) for v in 'ABCD'})")
        out = subprocess.run([sys.executable, '-B', '-c', script], cwd=cls.root,
                             capture_output=True, text=True, check=True).stdout
        cls.timeline = eval(out)                   # the checker's own reckoning

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_seams_fall_where_fable_said(self):
        for voice in 'AB':
            rows = self.timeline[voice][0]
            found = ' '.join(clock(rows[k][0]) + ('↑' if rows[k][1] < rows[k - 1][1] else '↓')
                             for k in range(1, len(rows)) if rows[k][1] != rows[k - 1][1])
            self.assertEqual(found, SEAM_TIMES[voice], voice)

    def test_the_form_is_unchanged(self):
        """The same statements, slow and fast, in the same order: only their seams move."""
        self.assertEqual((statements(self.path, 'A'), statements(self.path, 'B')), FORWARD)

    def test_a_seam_passes_through_7_and_6(self):
        """Into fast: 8 steps at 105, then 8 at 90; into slow, 8 at 90, then 8 at 105."""
        durations = self.timeline['A'][1]
        self.assertEqual(sorted(set(durations)), [75, 90, 105, 120])
        first = 2 * 40                       # A's third statement, its first fast one
        self.assertEqual(durations[first - 9:first + 9], [120] + [105] * 8 + [90] * 8 + [75])
        self.assertEqual(durations[3 * 40 - 9:3 * 40 + 9], [75] + [90] * 8 + [105] * 8 + [120])
        gaps = {b - a for a, b in zip(onsets(self.path, 'A'), onsets(self.path, 'A')[1:])}
        self.assertTrue({90, 105} <= gaps, 'the file plays the stations')

    def test_the_bars(self):
        for voice in 'AB':
            rows, end = self.timeline[voice][0], self.timeline[voice][2]
            starts = [row[0] for row in rows] + [end]
            self.assertEqual(dict(collections.Counter((b - a) // 120 for a, b in zip(starts, starts[1:]))),
                             BARS[voice], voice)
        self.assertIn("the ensemble's 1/16", self.result.stdout)

    def test_every_length_is_unchanged(self):
        self.assertEqual({v: self.timeline[v][2] for v in 'ABCD'},
                         {v: 168600 for v in 'ABCD'})
        self.assertIn('Every voice 168600 ticks', self.result.stdout)
        self.assertIn('passes through 105 and 90 ticks a step', self.result.stdout)

    def test_eleven_meetings_stay_exact_and_two_shadow_strokes_become_a_flam(self):
        a, b = ({row[0] for row in self.timeline[v][0]} for v in 'AB')
        self.assertEqual(len(a & b), 12)                    # the opening and 11 more
        c, d = onsets(self.path, 'C'), onsets(self.path, 'D')
        flams = sorted((clock(min(x, y)), abs(x - y)) for x in c for y in d if 0 < abs(x - y) <= 240)
        self.assertEqual(flams, [('2:16.5', 120), ('4:39.2', 120)])

    def test_the_checker_catches_a_seam_played_as_a_jump(self):
        """A's first seam moved back to a jump in the file: the checker refuses it."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False, start=None)
            script = (
                "import contextlib, io, mido, compose, check\n"
                "captured = []\n"
                "original = compose.verify\n"
                "compose.verify = lambda *a: captured.append(a) or original(*a)\n"
                "with contextlib.redirect_stdout(io.StringIO()):\n"
                "    compose.main()\n"
                "path = 'mid/dois_71.mid'\n"
                "mid = mido.MidiFile(path)\n"
                "track = next(t for t in mid.tracks if any(m.type == 'track_name' and m.name == 'A' for m in t))\n"
                "at, first = 0, None\n"
                "for m in track:\n"
                "    at += m.time\n"
                "    if m.type == 'note_on' and m.velocity and at % 120 and first is None:\n"
                "        first = m\n"
                "first.time -= 15\n"
                "following = track[track.index(first) + 1]\n"
                "following.time += 15\n"
                "mid.save(path)\n"
                "print('verified', check.verify(*captured[0]))\n")
            result = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                    capture_output=True, text=True)
            self.assertIn('verified False', result.stdout, result.stderr[-1500:])


class TheSeamsAnywhere(unittest.TestCase):

    def test_off_they_are_a_jump(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False, start=None)
            set_seams(root, None)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:])
            self.assertIn('The seams: a change of speed is a jump at the barline', result.stdout)
            self.assertIn("the ensemble's 5/16", result.stdout)

    def test_an_unknown_seam_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False, start=None)
            set_seams(root, 'smooth')
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SEAMS = 'smooth': known seams are None, 'graded'",
                          result.stdout + result.stderr)

    def test_a_7_by_5_sieve_passes_through_6_on_both_sides(self):
        """Moduli 7 and 5: one station, 6 units, the middle, on both sides of the barline,
        held 7 steps (at 3,360 ticks a quarter: 840 and 600 ticks, the station 720)."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1', reference=False, start=None)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr[-1500:])
            self.assertIn('passes through 720 ticks a step', result.stdout)
            self.assertIn('All checks passed', result.stdout)

    def test_stations_that_take_more_than_half_a_statement_are_refused(self):
        """11 and 3: seven stations, four a side, each held 11 steps, 44 of a 33-step statement."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(11@0|11@2|11@5|11@7)&(3@1|3@2)|11@9', reference=False, start=None)
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('more than half the 33-step statement', result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
