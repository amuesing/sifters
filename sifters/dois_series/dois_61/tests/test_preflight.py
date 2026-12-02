"""A bad setting must refuse the run and leave the existing files alone.

dois_31 exists because three defects in dois_30 were found by ChatGPT in
`dois_30(gpt)`, and none of them could have been caught by the suite as it stood:

  1. a weather named in config skipped the static check, so a mod-7 accent replaced
     all twelve files with 134400-tick renders and only THEN failed verification;
  2. explicit residues that left identical passes raised NameError from a refusal
     path that called a function deleted in dois_30 (since dois_61 there are no
     residues to set; a unit no turn closes on is refused the same way);
  3. the helper's overrides silently did nothing, which is why 1 and 2 went unseen.

These tests are the ones that would have caught them. Each renders the real files
first, then breaks config.py, and requires every byte of them to survive.
"""
import tempfile
import unittest

from test_engine import PROJECT, project_copy, run, set_notes, snapshot, without_velocity


class MusicUnchanged(unittest.TestCase):

    def rendered(self, root):
        result = run(root)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(list((root / 'mid').glob('*.mid'))), 1)
        return set_notes(root)

    def test_a_keeps_the_dois_42_rhythm(self):
        """A, the sieve, keeps every onset and length of the dois_42 snapshot over its
        first pass, the sieve as written (the later passes turn it, since dois_61)."""
        expected = snapshot('dois_42_notes.json')
        with tempfile.TemporaryDirectory() as tmp:
            actual = self.rendered(project_copy(tmp))
        self.assertEqual(without_velocity(actual), without_velocity(expected))
        self.assertNotEqual(actual, expected)      # the weather's four velocities, not eight

    def test_a_keeps_the_dois_35_and_dois_30_rhythm(self):
        """The rhythm comes from the sieve: A's first pass keeps the onsets, lengths and
        channels dois_30 and dois_35 wrote, field by field."""
        with tempfile.TemporaryDirectory() as tmp:
            actual = without_velocity(self.rendered(project_copy(tmp)))
        for name in ('dois_35_notes.json', 'dois_30_notes.json'):
            self.assertEqual(actual, without_velocity(snapshot(name)), name)


class Preflight(unittest.TestCase):

    def assert_files_survive(self, edits, expected_message):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            before = {p.name: p.read_bytes() for p in (root / 'mid').glob('*.mid')}
            self.assertEqual(len(before), 1)

            text = (root / 'config.py').read_text()
            for old, new in edits.items():
                self.assertIn(old, text)
                text = text.replace(old, new)
            (root / 'config.py').write_text(text)

            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(expected_message, result.stderr)
            self.assertNotIn('NameError', result.stderr)   # the dois_30 refusal path
            self.assertNotIn('Saved:', result.stdout)
            self.assertEqual(before, {p.name: p.read_bytes()
                                      for p in (root / 'mid').glob('*.mid')})

    def test_a_weather_that_is_not_static_is_refused_before_writing(self):
        self.assert_files_survive(
            {"WEATHER = None\n":
                "WEATHER = {'mod8': '8@1|8@3|8@4|8@6', 'mod5': '5@1|5@3', 'mod7': '7@0'}\n"},
            'must be static')

    def test_a_unit_the_table_does_not_apply_to_is_refused_before_writing(self):
        """B on eighths: A must state its rhythm twice before parity and B once, so there is
        no table, and the shadows C and D have nothing to hear. (Without the shadows the
        same run is refused because no turn of 8 and 5 closes in two passes:
        test_any_durations.TheTurn.)"""
        self.assert_files_survive(
            {"'duration': 'moduli',": "'duration': 'Eighth Note',"},
            'the table does not apply')


class OverridesReallyApply(unittest.TestCase):
    """The helper must fail loudly when an override does not land — defect 3."""

    def test_explicit_settings_reach_the_run(self):
        weather = {'mod8': '8@1|8@3|8@4|8@6', 'mod5': '5@1|5@3'}
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, weather=weather)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('Weather (from config)', result.stdout)

    def test_an_override_that_stops_matching_fails_the_test_that_asked_for_it(self):
        """Rename the setting and the helper must raise, not carry on quietly."""
        import test_engine
        original = test_engine.WEATHER
        try:
            test_engine.WEATHER = __import__('re').compile(r'^NOT_A_SETTING = .*$',
                                                           __import__('re').M)
            with tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(AssertionError):
                    project_copy(tmp, weather={'mod5': '5@0'})
        finally:
            test_engine.WEATHER = original


if __name__ == '__main__':
    unittest.main()
