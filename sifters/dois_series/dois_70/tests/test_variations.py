"""THE VARIATIONS (dois_70): the framed start chose one of a family, the moves whose reading
opens and closes A on its calmest rows (psappha: the five cells of row 4). The rest of the
family are the variations, each rendered whole and given a pair of tracks in the Live Set,
off, beside the piece's own; which sound, and when, is the author's."""
import gzip
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

from test_arrangements import statements
from test_engine import project_copy, run, voice_track

FAMILY = {    # step: (A, B, the clip A's highest note first sounds in)
    4: ('SSSSSSffSSSfSSSffSfSfSSfSfSSSSfSfffSSSSS', 'SSSffffSSfffSSSSSfSSSSfSSSSffSfSSSSSSSfS', 31),
    12: ('SSSSSSSSffSSSfSfSffSfSfSSSSfSSfffSfSSSSS', 'SSSffSfSSSSSSSfSSSSffffSSfffSSSSSfSSSSfS', 31),
    20: ('SSSSSffSSSfSSSSfSfSfSSfSfSSSSfSffffSSSSS', 'SfffSSSSSfSSSSfSSSSffSfSSSSSSSfSSSSffffS', 32),
    28: ('SSSSSSSffSSSfSSSffSfSfSSfSfSSSffSffSSSSS', 'SSSSSSfSSSSffffSSfffSSSSSfSSSSfSSSSffSfS', 32),
}
PRIMARY = ('SSSSSfSSSfSSSSfSfSffSfSfSSSSfSffffSSSSSS', 'SfSSSSfSSSSffSfSSSSSSSfSSSSffffSSfffSSSS')
LANES = [f"{voice} from {step}" for step in FAMILY for voice in 'AB']
VARIATIONS_LINE = re.compile(r"^VARIATIONS = .*$", re.M)


def live_tracks(root):
    with gzip.open(root / 'live' / 'dois_70.als') as handle:
        live = ET.parse(handle).getroot().find('LiveSet')
    return {t.find('Name/EffectiveName').get('Value'): t for t in live.find('Tracks')}


def set_variations(root, value):
    path = root / 'config.py'
    text, found = VARIATIONS_LINE.subn(f"VARIATIONS = {value!r}", path.read_text(), count=1)
    assert found, 'config.py has no VARIATIONS line'
    path.write_text(text)


class TheFamily(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name, reference=False)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        script = ("import check\n"
                  "for p in ['dois_70'] + [f'dois_70 from {s}' for s in (4, 12, 20, 28)]:\n"
                  "    t = check.expected_timeline(p)\n"
                  "    print(repr((p, [row[0] for row in t['A']['rows']], t['A']['end'], t['B']['end'])))\n")
        out = subprocess.run([sys.executable, '-B', '-c', script], cwd=cls.root,
                             capture_output=True, text=True, check=True).stdout
        cls.timelines = {p: (starts, ends) for p, starts, *ends in map(eval, out.splitlines())}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def mid(self, step=None):
        return self.root / 'mid' / (f'dois_70 from {step}.mid' if step else 'dois_70.mid')

    def test_five_files_the_piece_and_its_four_variations(self):
        self.assertEqual(sorted(p.name for p in (self.root / 'mid').glob('*.mid')),
                         sorted(['dois_70.mid'] + [f'dois_70 from {s}.mid' for s in FAMILY]))
        self.assertIn('The variations: 4, from 4, from 12, from 20, from 28', self.result.stdout)
        self.assertEqual(self.result.stdout.count('All checks passed'), 5)

    def test_the_piece_is_dois_69s(self):
        self.assertEqual((statements(self.mid(), 'A'), statements(self.mid(), 'B')), PRIMARY)

    def test_each_variation_by_clip(self):
        for step, (a, b, top) in FAMILY.items():
            path = self.mid(step)
            self.assertEqual((statements(path, 'A'), statements(path, 'B')), (a, b), step)
            notes = voice_track(path, 'A')
            starts = self.timelines[f'dois_70 from {step}'][0]
            highest = max(key for _, _, key, *_ in notes)
            first = min(onset for onset, _, key, *_ in notes if key == highest)
            self.assertEqual(sum(1 for s in starts if s <= first), top, step)

    def test_the_form_they_share(self):
        """A's rows: 0 | 2 1 3 | 2 1 4 | 0 fast in all five, its sections beginning within
        two sixteenths of each other; every voice of every file 168,600 ticks."""
        for prefix, (starts, ends) in self.timelines.items():
            self.assertEqual(ends, [168600, 168600], prefix)
        for a, _, _ in FAMILY.values():
            self.assertEqual([a[i:i + 5].count('f') for i in range(0, 40, 5)], [0, 2, 1, 3, 2, 1, 4, 0])
        sections = [starts[::5] for starts, _ in self.timelines.values()]
        spread = [max(column) - min(column) for column in zip(*sections)]
        self.assertEqual(max(spread), 240)

    def test_the_live_set_a_pair_of_tracks_each_off(self):
        tracks = live_tracks(self.root)
        self.assertEqual(list(tracks), list('ABCD') + LANES)
        on = {name: t.find('DeviceChain/Mixer/Speaker/Manual').get('Value') for name, t in tracks.items()}
        self.assertEqual(on, {**{v: 'true' for v in 'ABCD'}, **{lane: 'false' for lane in LANES}})
        clips = [slot.find('ClipSlot/Value/MidiClip/Name').get('Value')
                 for slot in tracks['B from 12'].findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')
                 if len(slot.find('ClipSlot/Value'))]
        self.assertEqual(clips, [f'B from 12 {k}/40' for k in range(1, 41)])
        self.assertIn('Live Set verified', self.result.stdout)
        self.assertIn('The variations, off until you switch them on', self.result.stdout)

    def test_each_variation_in_a_colour_of_its_own(self):
        """The piece's tracks keep the template's colours; each variation's pair, and every
        clip on it, is in its own colour from LIVE_VARIATION_COLORS, in the family's order."""
        def colours(track):
            return {track.find('Color').get('Value')} | {
                clip.find('Color').get('Value') for clip in track.iter('MidiClip')}
        tracks = live_tracks(self.root)
        self.assertEqual({v: colours(tracks[v]) for v in 'ABCD'},
                         {'A': {'14'}, 'B': {'14'}, 'C': {'3'}, 'D': {'3'}})
        for step, colour in zip(FAMILY, ('6', '9', '11', '12')):
            for voice in 'AB':
                self.assertEqual(colours(tracks[f'{voice} from {step}']), {colour}, (voice, step))

    def test_the_checker_catches_a_variation_left_on_or_recoloured(self):
        script = (
            "import gzip, check\n"
            "path = 'live/dois_70.als'\n"
            "original = open(path, 'rb').read()\n"
            "text = gzip.open(path).read().decode()\n"
            "at = text.index('<EffectiveName Value=\"A from 4\" />')\n"
            "speaker = text.index('<Speaker>', at)\n"
            "off = text.index('<Manual Value=\"false\" />', speaker)\n"
            "text = text[:off] + '<Manual Value=\"true\" />' + text[off + len('<Manual Value=\"false\" />'):]\n"
            "at = text.index('<EffectiveName Value=\"B from 12\" />')\n"
            "tint = text.index('<Color Value=\"9\" />', at)\n"
            "text = text[:tint] + '<Color Value=\"6\" />' + text[tint + len('<Color Value=\"9\" />'):]\n"
            "gzip.open(path, 'wb').write(text.encode())\n"
            "names = list('ABCD') + [f'{v} from {s}' for s in (4, 12, 20, 28) for v in 'AB']\n"
            "print(check.check_live_set('dois_70', names))\n"
            "open(path, 'wb').write(original)          # the class's other tests read it\n")
        result = subprocess.run([sys.executable, '-B', '-c', script], cwd=self.root,
                                capture_output=True, text=True)
        self.assertIn("track A from 4: its activator is on, expected off", result.stdout,
                      result.stderr[-1500:])
        self.assertIn("track B from 12: its colours ['6', '9'], expected 9", result.stdout)


class TheVariationsAnywhere(unittest.TestCase):

    def test_none_is_the_piece_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False)
            set_variations(root, None)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-1500:])
            self.assertEqual([p.name for p in (root / 'mid').glob('*.mid')], ['dois_70.mid'])
            self.assertEqual(list(live_tracks(root)), list('ABCD'))

    def test_they_need_the_framed_start(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False)
            text = (root / 'config.py').read_text().replace("START = 'framed'", "START = None", 1)
            (root / 'config.py').write_text(text)
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("varies the framed start: set START = 'framed' too",
                          result.stdout + result.stderr)

    def test_an_unknown_variation_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp, reference=False)
            set_variations(root, 'all')
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("VARIATIONS = 'all': known variations are None, 'framed'",
                          result.stdout + result.stderr)


if __name__ == '__main__':
    unittest.main()
