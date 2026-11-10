"""The Live Set (dois_54): open it and press play.

check.py holds every render's set to the MIDI file and the presets. These tests add what one
render cannot show: that a broken set is caught, that the meter falls back when Live has none
like the piece's, and that installing never writes over a set in the Ableton project.
"""
import gzip
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from test_engine import PROJECT, project_copy, run

sys.path.insert(0, str(PROJECT))
import config               # noqa: E402
import live                 # noqa: E402


def read_set(root):
    with gzip.open(Path(root) / 'live' / 'dois_54.als') as handle:
        return ET.parse(handle).getroot()


def write_set(root, document):
    text = '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(document, encoding='unicode')
    with gzip.open(Path(root) / 'live' / 'dois_54.als', 'wb') as handle:
        handle.write(text.encode())


def checked(root):
    """check.check_live_set on a copy's files, as the render runs it."""
    result = subprocess.run(
        [sys.executable, '-B', '-c', "import check; print(check.check_live_set('dois_54', list('ABCD')))"],
        cwd=root, capture_output=True, text=True, check=True)
    return result.stdout


class TheSet(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        cls.result = run(cls.root)
        cls.document = read_set(cls.root)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_it_renders_verified_and_says_what_to_open(self):
        self.assertEqual(self.result.returncode, 0, self.result.stderr)
        self.assertIn('Live Set verified', self.result.stdout)
        self.assertIn('Next, in Ableton: open live/dois_54.als and press play', self.result.stdout)

    def test_a_track_per_voice_each_serum_on_its_preset(self):
        tracks = list(self.document.find('LiveSet/Tracks'))
        self.assertEqual([t.find('Name/EffectiveName').get('Value') for t in tracks], list('ABCD'))
        for track, voice in zip(tracks, 'ABCD'):
            self.assertEqual(track.find('.//Vst3Preset/Name').get('Value'), f'dois_54 {voice}')
            self.assertEqual(track.find('.//Vst3PluginInfo/Name').get('Value'), 'Serum 2')

    def test_tempo_meter_loop_and_faders(self):
        live_set = self.document.find('LiveSet')
        mixer = live_set.find('MainTrack/DeviceChain/Mixer')
        self.assertEqual(mixer.find('Tempo/Manual').get('Value'), '120')
        self.assertEqual(mixer.find('TimeSignature/Manual').get('Value'), '420')     # 25/16
        # The piece is one cycle and plays once: the loop off, set over the 50 beats.
        self.assertEqual([live_set.find(f'Transport/{k}').get('Value')
                          for k in ('LoopOn', 'LoopStart', 'LoopLength')], ['false', '0', '50'])
        for track in live_set.find('Tracks'):
            self.assertAlmostEqual(float(track.find('DeviceChain/Mixer/Volume/Manual').get('Value')),
                                   10 ** (5 / 20))      # measured through Serum: +5 dB

    def test_the_same_piece_gives_the_same_bytes(self):
        """gzip stamps a time unless told not to; the set must not."""
        with tempfile.TemporaryDirectory() as tmp:
            again = project_copy(tmp)
            self.assertEqual(run(again).returncode, 0)
            self.assertEqual((again / 'live' / 'dois_54.als').read_bytes(),
                             (self.root / 'live' / 'dois_54.als').read_bytes())

    def test_a_changed_note_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            document = read_set(root)
            note = next(document.iter('MidiNoteEvent'))
            note.set('Velocity', str(int(note.get('Velocity')) % 127 + 1))
            write_set(root, document)
            self.assertIn("the clip's 135 notes are not the MIDI file's 135 for track A", checked(root))

    def test_a_set_that_loops_is_caught(self):
        """Since dois_54 the piece is one cycle, played once."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            document = read_set(root)
            document.find('LiveSet/Transport/LoopOn').set('Value', 'true')
            write_set(root, document)
            self.assertIn('expected off (the cycle plays once)', checked(root))

    def test_a_swapped_serum_state_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            document = read_set(root)
            a, b = [t.find('.//Vst3Preset/ProcessorState') for t in list(document.find('LiveSet/Tracks'))[:2]]
            a.text, b.text = b.text, a.text
            write_set(root, document)
            report = checked(root)
            self.assertIn("Serum's patch is not the preset 'dois_54 A'", report)
            self.assertIn("Serum's patch is not the preset 'dois_54 B'", report)


class TheMeter(unittest.TestCase):

    def test_live_s_code_for_a_meter(self):
        self.assertEqual(live.meter_code(4, 4), 201)          # as Live writes 4/4
        self.assertEqual(live.meter_code(40, 16), 435)

    def test_a_meter_live_cannot_show_falls_back_to_time_signature(self):
        self.assertEqual(live.live_meter((40, 16)), (40, 16))
        self.assertEqual(live.live_meter((5, 32)), config.TIME_SIGNATURE)
        self.assertEqual(live.live_meter((120, 16)), config.TIME_SIGNATURE)


class Installing(unittest.TestCase):
    """The set goes into the Ableton project once; after that, what is there is the author's."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.source = Path(self.tmp.name) / 'live'
        self.project = Path(self.tmp.name) / 'dois Project'
        self.source.mkdir()
        self.project.mkdir()
        (self.source / 'dois_54.als').write_bytes(b'rendered')

    def tearDown(self):
        self.tmp.cleanup()

    def install(self):
        return live.install_live_set(str(self.source), ['dois_54.als', 'dois_54.mid'], str(self.project))

    def test_installs_into_a_project_without_one(self):
        self.assertIn('Live Set installed', self.install())
        self.assertEqual([p.name for p in self.project.iterdir()], ['dois_54.als'])
        self.assertIn('already in place, unchanged', self.install())

    def test_never_writes_over_a_set_saved_there(self):
        target = self.project / 'dois_54.als'
        target.write_bytes(b'the author saved this in Live')
        self.assertIn('kept your dois_54.als', self.install())
        self.assertEqual(target.read_bytes(), b'the author saved this in Live')

    def test_no_project_folder_installs_nothing(self):
        said = live.install_live_set(str(self.source), ['dois_54.als'], str(self.project / 'missing'))
        self.assertIn('no Ableton project folder', said)
        self.assertFalse((self.project / 'missing').exists())
        self.assertIn('no Ableton project folder', live.install_live_set(str(self.source), ['dois_54.als'], None))


if __name__ == '__main__':
    unittest.main()
