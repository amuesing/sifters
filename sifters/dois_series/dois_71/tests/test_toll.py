"""THE TOLL (dois_71, Fable 5.2's proposal of 28 December): where A or B plays a fast statement
(a rest of the table), its shadow strikes its last note again instead of falling silent.
Fable's predictions, by clip, for the piece as configured; SHADOWS None is dois_70's piece."""
import re
import subprocess
import sys
import tempfile
import unittest

from test_engine import SHADOWS_LINE, project_copy, run, voice_track

FAST = {'C': [6, 10, 15, 17, 19, 20, 22, 24, 29, 31, 32, 33, 34],       # A's fast clips
        'D': [2, 7, 12, 13, 15, 23, 28, 29, 30, 31, 34, 35, 36]}        # B's


def set_line(root, pattern, line):
    path = root / 'config.py'
    text, found = pattern.subn(line, path.read_text(), count=1)
    assert found, f'config.py has no line for {line}'
    path.write_text(text)


def rendered(tmp, *lines, **kwargs):
    root = project_copy(tmp, **kwargs)
    for pattern, line in lines:
        set_line(root, pattern, line)
    return root, run(root)


SILENT = (SHADOWS_LINE, 'SHADOWS = None')


class TheToll(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp, cls.other = tempfile.TemporaryDirectory(), tempfile.TemporaryDirectory()
        cls.root, cls.result = rendered(cls.tmp.name, reference=False)
        silent, without = rendered(cls.other.name, SILENT, reference=False)
        for result in (cls.result, without):
            assert result.returncode == 0, result.stdout[-2000:] + result.stderr
        cls.new = {v: voice_track(cls.root / 'mid' / 'dois_71.mid', v) for v in 'ABCD'}
        cls.old = {v: voice_track(silent / 'mid' / 'dois_71.mid', v) for v in 'ABCD'}
        cls.silent = silent

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()
        cls.other.cleanup()

    def keys(self, voice, first, last):
        return [key for _, _, key, *_ in self.new[voice][first - 1:last]]

    def test_a_and_b_are_untouched(self):
        for voice in 'AB':
            self.assertEqual(self.new[voice], self.old[voice], voice)

    def test_forty_strokes_the_old_27_as_they_were_and_13_repeats(self):
        for voice, fast in FAST.items():
            new = self.new[voice]
            self.assertEqual((len(new), len(self.old[voice])), (40, 27), voice)
            kept = [note for k, note in enumerate(new, 1) if k not in fast]
            self.assertEqual(kept, self.old[voice], voice)
            repeats = [k + 1 for k in range(1, 40) if new[k][2] == new[k - 1][2]]
            self.assertEqual(repeats, fast, voice)

    def test_no_silence_in_either(self):
        for voice in FAST:
            new = self.new[voice]
            self.assertEqual([a[0] + a[1] for a in new], [b[0] for b in new[1:]] + [168600], voice)

    def test_the_climax_is_three_tolls_in_relay(self):
        self.assertEqual(self.keys('D', 27, 31), [52] * 5)
        self.assertEqual(self.keys('C', 30, 34), [64] * 5)
        self.assertEqual(self.keys('D', 33, 36), [42] * 4)
        self.assertEqual([v for _, _, _, v, _ in self.new['C'][30:34]], [43, 85, 1, 127])

    def test_they_strike_together_at_five_clips(self):
        c, d = ([note[0] for note in self.new[v]] for v in 'CD')
        self.assertEqual([k for k, onset in enumerate(c, 1) if onset in d], [1, 20, 38, 39, 40])

    def test_the_render_says_it(self):
        self.assertIn('its last note tolled again at each rest (13)', self.result.stdout)
        self.assertEqual(self.result.stdout.count('All checks passed'), 5)

    def test_the_sound_is_unchanged(self):
        for path in (self.root / 'presets').glob('*'):
            self.assertEqual(path.read_bytes(), (self.silent / 'presets' / path.name).read_bytes())

    def test_the_checker_catches_a_toll_on_another_note_and_one_left_out(self):
        for change, said in (("m.note += 1", 'off its scale'),
                             ("m.velocity = 0", 'the rendered rhythm is not the sieve')):
            with tempfile.TemporaryDirectory() as tmp:
                root = project_copy(tmp, reference=False)
                script = (
                    "import contextlib, io, mido, compose, check\n"
                    "captured = []\n"
                    "original = compose.verify\n"
                    "compose.verify = lambda *a: captured.append(a) or original(*a)\n"
                    "with contextlib.redirect_stdout(io.StringIO()):\n"
                    "    compose.main()\n"
                    "path = 'mid/dois_71.mid'\n"
                    "mid = mido.MidiFile(path)\n"
                    "track = next(t for t in mid.tracks if t.name == 'C')\n"
                    "ons = [m for m in track if m.type == 'note_on' and m.velocity]\n"
                    "offs = [m for m in track if m.type == 'note_off' or (m.type == 'note_on' and not m.velocity)]\n"
                    f"for m in [ons[5]] + ([offs[5]] if 'note' in {change!r} else []):\n"
                    f"    {change}\n"
                    "mid.save(path)\n"
                    "print('PASSED' if original(*captured[0]) else 'REFUSED')\n")
                out = subprocess.run([sys.executable, '-B', '-c', script], cwd=root,
                                     capture_output=True, text=True)
                self.assertIn('REFUSED', out.stdout, out.stderr[-1500:])
                self.assertIn(said, out.stdout)


class TheTollAnywhere(unittest.TestCase):

    def test_every_order_of_the_notes(self):
        for order in ('arrival', 'form', 'walk'):
            with tempfile.TemporaryDirectory() as tmp:
                _, result = rendered(tmp, (re.compile(r"^PITCH_ORDER = .*$", re.M),
                                           f"PITCH_ORDER = {order!r}"), reference=False)
                self.assertEqual(result.returncode, 0, order + result.stdout[-1500:] + result.stderr)

    def test_a_form_that_opens_on_a_rest_strikes_the_lowest_note(self):
        """The rule itself (pitch.tolled): steps before the first note take the lowest."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False)
            out = subprocess.run([sys.executable, '-B', '-c',
                                  "import pitch; print(pitch.tolled({2: 7, 4: 9}, range(6), 3))"],
                                 cwd=root, capture_output=True, text=True, check=True).stdout
        self.assertEqual(eval(out), {0: 3, 1: 3, 2: 7, 3: 7, 4: 9, 5: 9})

    def test_another_sieve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, sieve='(7@0|7@2|7@3)&(5@0|5@2|5@3)|7@5|5@4', reference=False)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:] + result.stderr)
            self.assertIn('All checks passed', result.stdout)
            count = {v: len(voice_track(root / 'mid' / 'dois_71.mid', v)) for v in 'CD'}
            self.assertEqual(count, {'C': 35, 'D': 35})

    def test_an_unknown_setting_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, result = rendered(tmp, (SHADOWS_LINE, "SHADOWS = 'echo'"), reference=False)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("SHADOWS = 'echo': known shadows are None, 'toll'", result.stderr)


if __name__ == '__main__':
    unittest.main()
