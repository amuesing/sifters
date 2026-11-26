"""The Live Set (dois_57): open it and launch scene 1.

check.py holds every render's set to the MIDI file and the presets. These tests add what one
render cannot show: that the clips are the passes parity asks for, each one pass of its
voice's step long; that a broken set is caught; that the meter falls back when Live has none
like the piece's; and that installing never writes over a set in the Ableton project.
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
    with gzip.open(Path(root) / 'live' / 'dois_57.als') as handle:
        return ET.parse(handle).getroot()


def write_set(root, document):
    text = '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(document, encoding='unicode')
    with gzip.open(Path(root) / 'live' / 'dois_57.als', 'wb') as handle:
        handle.write(text.encode())


def session_clips(track):
    """A track's clips in Session View, in slot order."""
    return [slot.find('ClipSlot/Value/MidiClip')
            for slot in track.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')
            if slot.find('ClipSlot/Value/MidiClip') is not None]


def broken(edit):
    """The report check.py gives on a fresh render after `edit(document)`."""
    with tempfile.TemporaryDirectory() as tmp:
        root = project_copy(tmp)
        assert run(root).returncode == 0
        document = read_set(root)
        edit(document)
        write_set(root, document)
        return checked(root)


def track(document, name):
    return next(t for t in document.find('LiveSet/Tracks')
                if t.find('Name/EffectiveName').get('Value') == name)


def checked(root):
    """check.check_live_set on a copy's files, as the render runs it."""
    result = subprocess.run(
        [sys.executable, '-B', '-c', "import check; print(check.check_live_set('dois_57', list('ABCDEFG')))"],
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
        self.assertIn('Next, in Ableton: open live/dois_57.als and launch scene 1', self.result.stdout)

    def test_a_track_per_voice_each_serum_on_its_preset(self):
        tracks = list(self.document.find('LiveSet/Tracks'))
        self.assertEqual([t.find('Name/EffectiveName').get('Value') for t in tracks], list('ABCDEFG'))
        for track, voice in zip(tracks, 'ABCDEFG'):
            self.assertEqual(track.find('.//Vst3Preset/Name').get('Value'), f'dois_57 {voice}')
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
                                   10 ** (1 / 20))      # measured through Serum: +1 dB

    def test_the_same_piece_gives_the_same_bytes(self):
        """gzip stamps a time unless told not to; the set must not."""
        with tempfile.TemporaryDirectory() as tmp:
            again = project_copy(tmp)
            self.assertEqual(run(again).returncode, 0)
            self.assertEqual((again / 'live' / 'dois_57.als').read_bytes(),
                             (self.root / 'live' / 'dois_57.als').read_bytes())

    def test_a_changed_note_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            document = read_set(root)
            note = next(document.iter('MidiNoteEvent'))
            note.set('Velocity', str(int(note.get('Velocity')) % 127 + 1))
            write_set(root, document)
            self.assertIn("clip 1's 27 notes are not the MIDI file's 27 in pass 1 of track A",
                          checked(root))

    def test_a_set_that_loops_is_caught(self):
        """Since dois_54 the piece is one cycle, played once."""
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            document = read_set(root)
            document.find('LiveSet/Transport/LoopOn').set('Value', 'true')
            write_set(root, document)
            self.assertIn('expected off (the cycle plays once)', checked(root))

    def test_a_clip_per_pass_each_one_pass_of_its_step(self):
        """Parity restates A, B and C 5 times, D 8, and E, F and G 3, 2 and 1: so many
        clips, each its voice's 40 steps long (40 sixteenths, 10 beats; 40 of D's 5/32
        beats, 6.25; 40 of E's 5/12, 16 2/3; F's 25; G's 50, the piece), one bar of its own
        meter where there is one (no meter has a bar of 16 2/3 beats: E's clips show 4/4),
        named for its place; together the 50-beat cycle."""
        expected = {'A': (5, '10', ('40', '16')), 'B': (5, '10', ('40', '16')),
                    'C': (5, '10', ('40', '16')), 'D': (8, '6.25', ('25', '16')),
                    'E': (3, '16.666666666666668', ('4', '4')), 'F': (2, '25', ('50', '8')),
                    'G': (1, '50', ('50', '4'))}
        for name, (count, beats, meter) in expected.items():
            clips = session_clips(track(self.document, name))
            self.assertEqual([c.find('Name').get('Value') for c in clips],
                             [f'{name} {i}/{count}' for i in range(1, count + 1)])
            for clip in clips:
                self.assertEqual([clip.find(k).get('Value') for k in
                                  ('CurrentStart', 'CurrentEnd', 'Loop/LoopEnd', 'Loop/LoopOn')],
                                 ['0', beats, beats, 'false'])
                signature = clip.find('.//RemoteableTimeSignature')
                self.assertEqual((signature.find('Numerator').get('Value'),
                                  signature.find('Denominator').get('Value')), meter)
            self.assertAlmostEqual(count * float(beats), 50)
            events = track(self.document, name).find(
                'DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events')
            self.assertEqual(len(events), 0)            # nothing in the arrangement

    def test_each_clip_launches_the_next_and_the_last_stops(self):
        for name in 'ABCDEFG':
            clips = session_clips(track(self.document, name))
            for clip in clips[:-1]:
                follow = {e.tag: e.get('Value') for e in clip.find('FollowAction')}
                self.assertEqual([follow[k] for k in ('FollowActionEnabled', 'IsLinked',
                                                      'LoopIterations', 'FollowActionA',
                                                      'FollowChanceA', 'FollowChanceB')],
                                 ['true', 'true', '1', '4', '100', '0'])     # Next, linked
                self.assertEqual(clip.find('LaunchQuantisation').get('Value'), '0')  # Global
            self.assertEqual(clips[-1].find('FollowAction/FollowActionEnabled').get('Value'),
                             'false')

    def test_the_checker_reckons_the_passes_from_the_midi_file(self):
        """Not from live.py: each voice's step from config, its pass from its own track."""
        result = subprocess.run(
            [sys.executable, '-B', '-c', "import check; print([check.expected_pass('dois_57', n) "
             "for n in 'ABCDEFG'])"], cwd=self.root, capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), '[(4800, 5), (4800, 5), (4800, 5), (3000, 8), '
                                                '(8000, 3), (12000, 2), (24000, 1)]')

    def test_a_missing_pass_is_caught(self):
        def drop_last(document):
            slot = track(document, 'D').findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')[7]
            value = slot.find('ClipSlot/Value')
            value.remove(value[0])
        self.assertIn('clips in slots [1, 2, 3, 4, 5, 6, 7], expected one per pass in slots 1 '
                      'to 8: parity restates its rhythm 8 times', broken(drop_last))

    def test_a_clip_of_another_length_is_caught(self):
        def stretch(document):
            clip = session_clips(track(document, 'D'))[0]
            for key in ('CurrentEnd', 'Loop/LoopEnd', 'Loop/OutMarker', 'Loop/HiddenLoopEnd'):
                clip.find(key).set('Value', '10')
        self.assertIn('clip 1 runs 0 to [10.0, 10.0, 10.0, 10.0], expected one pass, 0 to 6.25 '
                      'beats', broken(stretch))

    def test_a_broken_chain_or_a_looping_clip_is_caught(self):
        def unchain(document):
            clips = session_clips(track(document, 'A'))
            clips[1].find('FollowAction/FollowActionEnabled').set('Value', 'false')
            clips[4].find('FollowAction/FollowActionEnabled').set('Value', 'true')
            clips[2].find('Loop/LoopOn').set('Value', 'true')
        report = broken(unchain)
        self.assertIn('clip 2 does not launch clip 3', report)
        self.assertIn('clip 5, the last, has a follow action', report)
        self.assertIn('clip 3 loops: a pass would repeat identically', report)

    def test_a_clip_left_in_the_arrangement_is_caught(self):
        def arrange(document):
            events = track(document, 'B').find(
                'DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events')
            events.append(session_clips(track(document, 'B'))[0])
        self.assertIn("1 clip(s) in the arrangement, expected none", broken(arrange))

    def test_a_swapped_serum_state_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            self.assertEqual(run(root).returncode, 0)
            document = read_set(root)
            a, b = [t.find('.//Vst3Preset/ProcessorState') for t in list(document.find('LiveSet/Tracks'))[:2]]
            a.text, b.text = b.text, a.text
            write_set(root, document)
            report = checked(root)
            self.assertIn("Serum's patch is not the preset 'dois_57 A'", report)
            self.assertIn("Serum's patch is not the preset 'dois_57 B'", report)


class TheScenes(unittest.TestCase):

    def test_scenes_grow_past_the_template_s_forty_when_a_voice_needs_them(self):
        """A piece whose voice restates its rhythm more than 40 times needs more scenes, and
        a slot in every clip-slot list for each (Live keeps them in step)."""
        with gzip.open(live.TEMPLATE) as handle:
            document = ET.parse(handle).getroot()
        live_set = document.find('LiveSet')
        self.assertEqual(len(live_set.find('Scenes')), 40)
        live.scenes_for(live_set, 45)
        scenes = live_set.find('Scenes')
        self.assertEqual(len(scenes), 45)
        self.assertEqual(len({s.get('Id') for s in scenes}), 45)          # ids of their own
        for slots in live_set.iter('ClipSlotList'):
            self.assertEqual(len(slots), 45)
            self.assertEqual([s.get('Id') for s in slots], [str(i) for i in range(45)])
            self.assertTrue(all(len(s.find('ClipSlot/Value')) == 0 for s in slots))
        live.scenes_for(live_set, 10)                                      # never fewer
        self.assertEqual(len(live_set.find('Scenes')), 45)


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
        (self.source / 'dois_57.als').write_bytes(b'rendered')

    def tearDown(self):
        self.tmp.cleanup()

    def install(self):
        return live.install_live_set(str(self.source), ['dois_57.als', 'dois_57.mid'], str(self.project))

    def test_installs_into_a_project_without_one(self):
        self.assertIn('Live Set installed', self.install())
        self.assertEqual([p.name for p in self.project.iterdir()], ['dois_57.als'])
        self.assertIn('already in place, unchanged', self.install())

    def test_never_writes_over_a_set_saved_there(self):
        target = self.project / 'dois_57.als'
        target.write_bytes(b'the author saved this in Live')
        self.assertIn('kept your dois_57.als', self.install())
        self.assertEqual(target.read_bytes(), b'the author saved this in Live')

    def test_no_project_folder_installs_nothing(self):
        said = live.install_live_set(str(self.source), ['dois_57.als'], str(self.project / 'missing'))
        self.assertIn('no Ableton project folder', said)
        self.assertFalse((self.project / 'missing').exists())
        self.assertIn('no Ableton project folder', live.install_live_set(str(self.source), ['dois_57.als'], None))


if __name__ == '__main__':
    unittest.main()
