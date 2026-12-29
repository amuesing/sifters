"""THE START (dois_69, Fable 5.2's report of 27 December): both voices' reading of the table
moved, together, to where A opens and closes on its calmest rows and both voices close slow
the longest (sieve.framed_offset). The reading itself is Cage's, unchanged. Fable's
predictions, by clip, for the piece as configured ('forward', 'crossed', the seams graded,
START 'framed')."""
import subprocess
import sys
import tempfile
import unittest

from test_arrangements import statements
from test_engine import project_copy, run, voice_track

FRAMED = ('SSSSSfSSSfSSSSfSfSffSfSfSSSSfSffffSSSSSS', 'SfSSSSfSSSSffSfSSSSSSSfSSSSffffSSfffSSSS')
FORWARD = ('SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf', 'SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf')


def fast_runs(text, at_least=1):
    """The runs of fast clips, as (first clip, last clip), clips counted from 1."""
    runs, k = [], 0
    while k < len(text):
        if text[k] == 'f':
            end = k
            while end < len(text) and text[end] == 'f':
                end += 1
            if end - k >= at_least:
                runs.append((k + 1, end))
            k = end
        else:
            k += 1
    return runs


class TheFramedStart(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name, reference=False)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        cls.path = cls.root / 'mid' / 'dois_71.mid'
        cls.text = statements(cls.path, 'A'), statements(cls.path, 'B')
        script = ("import check; t = check.expected_timeline('dois_71'); "
                  "print({v: ([row[0] for row in t[v]['rows']], t[v]['order']) for v in 'AB'})")
        out = subprocess.run([sys.executable, '-B', '-c', script], cwd=cls.root,
                             capture_output=True, text=True, check=True).stdout
        cls.timeline = eval(out)                   # the checker's own reckoning

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_reading_begins_on_step_36_for_both(self):
        self.assertEqual([self.timeline[v][1][0] for v in 'AB'], [36, 36])
        self.assertIn('the reading moved to begin on step 36', self.result.stdout)
        self.assertIn('All checks passed', self.result.stdout)

    def test_the_strings_fable_gave(self):
        self.assertEqual(self.text, FRAMED)

    def test_calm_at_both_ends(self):
        """A's rows: 0 | 2 1 3 | 2 1 4 | 0 fast; A opens with 5 slow and closes with 6, B
        closes with 4; each of B's columns (D's clips) opens and closes slow."""
        a, b = self.text
        self.assertEqual([a[i:i + 5].count('f') for i in range(0, 40, 5)], [0, 2, 1, 3, 2, 1, 4, 0])
        self.assertEqual([b[i:i + 8].count('f') for i in range(0, 40, 8)], [2, 3, 1, 4, 3])
        self.assertEqual((a[:5], a[-7:], b[-5:]), ('SSSSS', 'fSSSSSS', 'fSSSS'))
        self.assertTrue(all(b[i] == b[i + 7] == 'S' for i in range(0, 40, 8)))

    def test_the_climax_is_a_relay(self):
        """B 28-31 fast, then A 31-34, then B 34-36: the only runs of three or more."""
        a, b = self.text
        self.assertEqual((fast_runs(a, 3), fast_runs(b, 3)), ([(31, 34)], [(28, 31), (34, 36)]))
        self.assertEqual(fast_runs(a), [(6, 6), (10, 10), (15, 15), (17, 17), (19, 20), (22, 22),
                                        (24, 24), (29, 29), (31, 34)])

    def test_the_meetings(self):
        """Clips 1, 20, 38, 39 and 40 begin together; 2, 11, 12, 31, 32 and 37 within a
        sixteenth (120 ticks)."""
        a, b = (self.timeline[v][0] for v in 'AB')
        self.assertEqual([k + 1 for k in range(40) if a[k] == b[k]], [1, 20, 38, 39, 40])
        self.assertEqual([k + 1 for k in range(40) if 0 < abs(a[k] - b[k]) <= 120],
                         [2, 11, 12, 31, 32, 37])
        self.assertEqual(len(set(a) & set(b)), 5)

    def test_a_unison_opening_and_the_highest_note_saved_for_clip_40(self):
        for voice in 'AB':
            notes = voice_track(self.path, voice)
            starts = self.timeline[voice][0]
            keys = [key for _, _, key, *_ in notes]
            self.assertEqual({key for onset, _, key, *_ in notes if onset < starts[1]}, {min(keys)},
                             f'{voice} 1 plays only its lowest note')
            first_top = min(onset for onset, _, key, *_ in notes if key == max(keys))
            self.assertGreaterEqual(first_top, starts[39], f'{voice} first reaches its top in clip 40')
            self.assertEqual(max(keys) - min(keys), 38)


class TheStartAnywhere(unittest.TestCase):

    def test_none_reads_from_step_0_as_dois_68_did(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False, start=None)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:])
            self.assertIn('The start: the reading begins on step 0', result.stdout)
            path = root / 'mid' / 'dois_71.mid'
            self.assertEqual((statements(path, 'A'), statements(path, 'B')), FORWARD)

    def test_an_unknown_start_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False, start='middle')
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("START = 'middle': known starts are None, 'framed'",
                          result.stdout + result.stderr)

    def test_another_sieve_finds_its_own_start(self):
        """A 7 x 5 sieve: the engine and the checker each find the start, and agree."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1', reference=False)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr[-1500:])
            self.assertIn('The start: framed, the reading moved to begin on step', result.stdout)
            self.assertIn('All checks passed', result.stdout)

    def test_the_checker_catches_a_file_read_from_the_wrong_start(self):
        """Rendered framed, then checked as if START were None: the checker refuses it."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False)
            script = (
                "import contextlib, io, compose, check, config\n"
                "captured = []\n"
                "original = compose.verify\n"
                "compose.verify = lambda *a: captured.append(a) or original(*a)\n"
                "with contextlib.redirect_stdout(io.StringIO()):\n"
                "    compose.main()\n"
                "with contextlib.redirect_stdout(io.StringIO()):\n"
                "    rendered = check.verify(*captured[0])\n"
                "    config.START = None\n"
                "    wrong = check.verify(*captured[0])\n"
                "print('as rendered', rendered)\n"
                "print('from step 0', wrong)\n")
            result = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                    capture_output=True, text=True)
            self.assertIn('as rendered True', result.stdout, result.stderr[-1500:])
            self.assertIn('from step 0 False', result.stdout, result.stderr[-1500:])


if __name__ == '__main__':
    unittest.main()
