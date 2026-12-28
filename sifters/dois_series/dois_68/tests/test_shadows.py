"""The shadows (dois_61, Fable 5.2's proposal): each voice's form heard as a rhythm.

C is A's form: one step per statement of A's, striking where A's statement enters the sieve on
a stroke (A's slow statements, in the table) and held through it, silent through the fast
ones; a clip per row of the table. D is B's, a clip per column. The sieve one scale up, in the
two orders, so the form's points are heard: each statement, each row and column, and six of
the meetings, where C and D strike together.
"""
import gzip
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

from test_engine import PROJECT, project_copy, psappha_plans, run, voice_track

sys.path.insert(0, str(PROJECT))


def statement_starts(plan):
    starts = [0]
    for _, unit in plan:
        starts.append(starts[-1] + 40 * unit)
    return starts


class TheShadows(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        cls.plans = psappha_plans()
        path = cls.root / 'mid' / 'dois_68.mid'
        cls.tracks = {v: voice_track(path, v) for v in 'ABCD'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_a_shadow_strikes_at_each_slow_statement_of_its_source_held_through_it(self):
        for shadow, source in (('C', 'A'), ('D', 'B')):
            plan, starts = self.plans[source], statement_starts(self.plans[source])
            wanted = [(starts[k], 40 * unit) for k, (_, unit) in enumerate(plan) if unit == 120]
            got = [(onset, length) for onset, length, *_ in self.tracks[shadow]]
            self.assertEqual(got, wanted, shadow)
            self.assertEqual(len(got), 27, shadow)

    def test_the_two_shadows_strike_together_at_six_meetings(self):
        c = {onset for onset, *_ in self.tracks['C']}
        d = {onset for onset, *_ in self.tracks['D']}
        seconds = sorted(round(t * 60 / (72 * 480), 1) for t in c & d)
        self.assertEqual(seconds, [0.0, 111.5, 119.8, 128.1, 166.7, 284.4])

    def test_every_shadow_plays_every_accent_state(self):
        for shadow in 'CD':
            self.assertEqual(len({v for *_, v, _ in self.tracks[shadow]}), 4, shadow)

    def test_its_clips_are_its_sources_rows_or_columns(self):
        with gzip.open(self.root / 'live' / 'dois_68.als') as handle:
            live = ET.parse(handle).getroot().find('LiveSet')
        for name, count in (('C', 8), ('D', 5)):
            track = next(t for t in live.find('Tracks')
                         if t.find('Name/EffectiveName').get('Value') == name)
            clips = [s.find('ClipSlot/Value/MidiClip') for s in
                     track.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')[:40]]
            names = [c.find('Name').get('Value') for c in clips if c is not None]
            self.assertEqual(names, [f'{name} {i}/{count}' for i in range(1, count + 1)])
        rows = statement_starts(self.plans['A'])[::5]          # A's rows: C's clips begin there
        self.assertEqual([round(t * 60 / (72 * 480), 1) for t in rows],
                         [0.0, 35.4, 67.7, 106.2, 141.7, 183.3, 225.0, 254.2, 292.7])

    def test_the_render_says_what_each_shadow_is(self):
        self.assertIn("C: A's form, a step per statement of A's", self.result.stdout)
        self.assertIn("a clip per 8 statements", self.result.stdout)       # D: B's columns
        self.assertIn('C from key 28, D from key 36', self.result.stdout)


class WithoutTheTable(unittest.TestCase):

    def test_a_shadow_without_the_table_is_refused_saying_why(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            text = (root / 'config.py').read_text()
            self.assertIn("FORM = 'table'", text)
            (root / 'config.py').write_text(text.replace("FORM = 'table'", 'FORM = None'))
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("C, D hear the table", result.stderr)
            self.assertIn('Nothing was written', result.stderr)
            self.assertEqual(list((root / 'mid').glob('*.mid')), [])


if __name__ == '__main__':
    unittest.main()
