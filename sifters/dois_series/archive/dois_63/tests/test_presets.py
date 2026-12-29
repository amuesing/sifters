"""The Serum presets (dois_60): written without Serum, read back, and held to the rule.

The engine writes Serum 2's preset format itself, CBOR inside a zstd container. These tests
pin the encoder against RFC 8949's own examples, read every preset back with check.py's
reader, and require a broken preset to be refused with nothing moved.
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_engine import PROJECT, project_copy, rendered, run

sys.path.insert(0, str(PROJECT))
import check                # noqa: E402
import serum                # noqa: E402


def preset(root, name):
    return check.read_preset(Path(root) / 'presets' / f'{name}.SerumPreset')


VOICES = 'ABCD'
# Each drum's nearest key, and its pitch: the voice's attack rate four octaves up. B states
# A's rhythm 8 times to its 5, so its drum is A's times 8/5.
ROOT = {'A': 32, 'B': 40, 'C': 28, 'D': 36}
# at 72 BPM, dois_61's derived tempo; the shadows' (dois_61) are A's and B's times 32/40: their
# strokes a statement (40 steps) apart, lifted SHADOW_OCTAVES_UP = 5 octaves more
DRUM = {'A': 51.84, 'B': 82.944, 'C': 41.472, 'D': 66.3552}


def heard_hz(patch, osc='Oscillator0'):
    """What every key plays with pitch tracking off: OCT/SEM/FINE above MIDI note 0."""
    p = patch[osc]['plainParams']
    return serum.MIDI0_HZ * 2 ** (p['kParamOctave'] + (p['kParamCoarsePit'] + p['kParamFine'] / 100) / 12)


def cutoff_hz(patch, key):
    """Where the filter sits for `key`, by Serum's measured law (serum.py)."""
    value = patch['VoiceFilter0']['plainParams']['kParamFreq']
    return 8.865 * 2 ** (11.185 * value + (key - 32.35) / 12)


class TheEncoder(unittest.TestCase):
    """RFC 8949, Appendix A: the examples the standard gives, byte for byte."""

    EXAMPLES = [(0, '00'), (1, '01'), (10, '0a'), (23, '17'), (24, '1818'), (25, '1819'),
                (100, '1864'), (1000, '1903e8'), (1000000, '1a000f4240'),
                (1000000000000, '1b000000e8d4a51000'), (-1, '20'), (-10, '29'), (-100, '3863'),
                (-1000, '3903e7'), (1.1, 'fb3ff199999999999a'), (-4.1, 'fbc010666666666666'),
                (1.0e+300, 'fb7e37e43c8800759c'), (False, 'f4'), (True, 'f5'), (None, 'f6'),
                ('', '60'), ('a', '6161'), ('IETF', '6449455446'), ('"\\', '62225c'),
                ('ü', '62c3bc'), ('水', '63e6b0b4'), ([], '80'), ([1, 2, 3], '83010203'),
                ([1, [2, 3], [4, 5]], '8301820203820405'),
                (list(range(1, 26)), '98190102030405060708090a0b0c0d0e0f101112131415161718181819'),
                ({}, 'a0'), ({'a': 1, 'b': [2, 3]}, 'a26161016162820203'),
                (['a', {'b': 'c'}], '826161a161626163')]

    def test_every_example_in_the_standard(self):
        for value, expected in self.EXAMPLES:
            self.assertEqual(serum.cbor(value).hex(), expected, repr(value))

    def test_the_checker_reads_back_what_the_writer_writes(self):
        value = {'a': [1, -2, 3.5, True, None, 'x' * 300], 'b': {'c': list(range(70000, 70003))}}
        decoded, end = check.read_cbor(serum.cbor(value))
        self.assertEqual(decoded, value)
        self.assertEqual(end, len(serum.cbor(value)))


class ThePresets(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = project_copy(cls.tmp.name)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-3000:] + cls.result.stderr

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_one_preset_per_track_is_written_and_verified(self):
        self.assertIn('presets verified', self.result.stdout)
        self.assertEqual({p.name for p in (self.root / 'presets').glob('*')},
                         {f'dois_63 {v}.SerumPreset' for v in VOICES})

    def test_they_are_marked_as_sifters(self):
        header, patch = preset(self.root, 'dois_63 B')
        self.assertEqual(header['presetAuthor'], 'sifters')
        self.assertEqual(header['tags'], ['sifters', 'FM pair', 'Percussion', 'Wavetable'])
        self.assertEqual(patch['presetName'], 'dois_63 B')
        self.assertIn('for track B', header['presetDescription'])
        self.assertIn('complement', header['presetDescription'])

    def test_each_drum_comes_from_its_voices_rhythm(self):
        """At 72 BPM A strikes 3.24 times a second on its own sixteenths, four octaves up
        51.84 Hz, ringing one of its steps, 208 ms; B, A's rhythm on steps of 5/8 of a
        sixteenth, 5.184 (82.944 Hz), ringing one of its, 130 ms. The drums follow the tempo
        (the author's choice, dois_60)."""
        for voice, decay in (('A', 60 / 72 / 4), ('B', 60 / 72 / 4 * 5 / 8)):
            _, patch = preset(self.root, f'dois_63 {voice}')
            self.assertAlmostEqual(heard_hz(patch), DRUM[voice], delta=0.05)
            self.assertAlmostEqual(patch['Env0']['plainParams']['kParamDecay'], decay, places=9)
            # the strike: d = 13 semitones, the canon's distance, at 1.28 semitones a unit
            self.assertAlmostEqual(patch['ModSlot2']['plainParams']['kParamAmount'], 13 / 1.28, places=9)

    def test_a_shadow_rings_a_whole_statement_and_glides_down_over_it(self):
        """C and D (dois_61) strike once a statement of their source's, so their drum, by the
        same rule, rings a whole statement (8.3 s for C, 5.2 for D, at their sources' own
        steps) and its strike falls 13 semitones over it; their pitch is lifted 5 octaves
        more than A's and B's, into hearing."""
        for voice, step in (('C', 40 * 60 / 72 / 4), ('D', 40 * 60 / 72 / 4 * 5 / 8)):
            _, patch = preset(self.root, f'dois_63 {voice}')
            self.assertAlmostEqual(heard_hz(patch), DRUM[voice], delta=0.05)
            self.assertAlmostEqual(patch['Env0']['plainParams']['kParamDecay'], step, places=9)
            self.assertAlmostEqual(patch['Env1']['plainParams']['kParamDecay'], step, places=9)

    def test_each_is_modulated_by_its_complement_at_1_to_1(self):
        for voice in VOICES:
            _, patch = preset(self.root, f'dois_63 {voice}')
            self.assertEqual(patch['Oscillator0']['WTOsc0']['relativePathToWT'],
                             f'sifters/dois_63/{voice}.wav')
            self.assertEqual(patch['Oscillator1']['WTOsc1']['relativePathToWT'],
                             f'sifters/dois_63/not {voice}.wav')
            self.assertEqual(patch['Oscillator0']['WTOsc0']['plainParams']['kParamWarpMenu'], 'kFM_OSC')
            self.assertEqual(heard_hz(patch, 'Oscillator1'), heard_hz(patch))
            self.assertEqual(patch['ModSlot0']['source'], [16, 0])     # velocity picks the frame
            self.assertEqual(patch['ModSlot3']['source'], [16, 0])     # in both tables

    def test_every_stroke_starts_at_the_start_of_its_cycle(self):
        """PHASE 0 and RAND 0 on both oscillators: Serum's default random phase made two
        strokes at one velocity sound up to half an octave apart (measured in dois_49)."""
        for voice in VOICES:
            _, patch = preset(self.root, f'dois_63 {voice}')
            for osc, wt in (('Oscillator0', 'WTOsc0'), ('Oscillator1', 'WTOsc1')):
                params = patch[osc][wt]['plainParams']
                self.assertEqual((params['kParamInitialPhase'], params['kParamRandomPhase']),
                                 (0.0, 0.0), (voice, osc))

    def test_the_fm_swings_each_pitch_by_itself_at_the_hardest_accent(self):
        """Serum's FM swings the carrier by 55,850 Hz x depth^4 (measured), so the depth
        that swings it by its own pitch is the fourth root of pitch / 55,850: 17.5% for A
        at 51.84 Hz, 19.6% for B at 82.944; dois_49 used 100%."""
        for voice, hz, depth in (('A', 51.84, 17.455), ('B', 82.944, 19.631)):
            _, patch = preset(self.root, f'dois_63 {voice}')
            amount = patch['ModSlot4']['plainParams']['kParamAmount']
            self.assertAlmostEqual(amount, 100 * (heard_hz(patch) / 55850) ** 0.25, places=3)
            self.assertAlmostEqual(amount, depth, places=2)
            self.assertAlmostEqual(55850 * (amount / 100) ** 4, hz, delta=0.1)

    def test_every_drum_keeps_its_pitch_and_the_walk_moves_its_filter(self):
        """Pitch tracking off in both oscillators, no tuning file: every note plays the drum.
        The note moves an MG Low 24 instead, key tracking on (an octave per octave of notes,
        measured), resonance 25%. At the root key it sits an octave above the table's
        dullest frame (A's is its fundamental, so 103.7 Hz at key 32), and velocity opens it
        by the table's climb, so each accent keeps its place, dull to bright."""
        sys.path.insert(0, str(PROJECT))
        from sieve import build_binary, voice_configs
        base = {}
        for cfg in voice_configs():
            base[cfg['name']], _ = build_binary(cfg, base)
        for voice in VOICES:
            _, patch = preset(self.root, f'dois_63 {voice}')
            for osc in ('Oscillator0', 'Oscillator1'):
                self.assertEqual(patch[osc]['plainParams']['kParamPitchTrack'], 0.0, (voice, osc))
            self.assertNotIn('tuningData', patch)
            filt = patch['VoiceFilter0']['plainParams']
            self.assertEqual((filt['kParamEnable'], filt['kParamType'], filt['kParamKeyTrack'],
                              filt['kParamReso']), (1.0, 'MgL24', 1.0, 25.0))
            dullest, brightest = check.table_climb(base[voice], 8)
            self.assertAlmostEqual(cutoff_hz(patch, ROOT[voice]), DRUM[voice] * 2 ** (dullest + 1), delta=0.05)
            opens = patch['ModSlot6']
            self.assertEqual((opens['source'], opens['destModuleTypeString'], opens['destModuleParamName']),
                             ([16, 0], 'VoiceFilter', 'kParamFreq'))
            self.assertAlmostEqual(opens['plainParams']['kParamAmount'] * 11.185 / 100,
                                   brightest - dullest, places=4)
        _, a = preset(self.root, 'dois_63 A')
        self.assertAlmostEqual(cutoff_hz(a, 32), 103.68, delta=0.05)
        self.assertAlmostEqual(cutoff_hz(a, 32 + 12), 207.36, delta=0.1)  # the walk an octave up

    def test_both_tables_have_a_frame_per_velocity(self):
        for voice in VOICES:
            _, patch = preset(self.root, f'dois_63 {voice}')
            self.assertEqual(patch['Oscillator0']['WTOsc0']['numFrames'], 4 * 2048)
            self.assertEqual(patch['Oscillator1']['WTOsc1']['numFrames'], 4 * 2048)

    def test_d_takes_as_tables(self):
        """B, A's rhythm on another unit, takes A's two tables, its own and its
        complement's, byte for byte."""
        tables = self.root / 'wavetables'
        for name in ('', 'not_'):
            self.assertEqual((tables / f'dois_63_wavetable_{name}B.wav').read_bytes(),
                             (tables / f'dois_63_wavetable_{name}A.wav').read_bytes())

    def test_a_rerender_writes_the_same_bytes(self):
        before = {p.name: p.read_bytes() for p in (self.root / 'presets').glob('*')}
        self.assertEqual(run(self.root).returncode, 0)
        self.assertEqual(before, {p.name: p.read_bytes() for p in (self.root / 'presets').glob('*')})


class TheCheckerIsNotFooled(unittest.TestCase):
    """Break a preset in the writer; the run must refuse, and nothing may move."""

    SCRIPT = """
import sys, io, contextlib
import serum, compose
mode = sys.argv[1]
if mode == 'modulator':
    real = serum.fm_patch
    def wrong(init, title, cfg, *rest):
        data = real(init, title, cfg, *rest)
        data['Oscillator1']['WTOsc1']['relativePathToWT'] = serum.table_path(title, cfg['name'])
        return data
    serum.fm_patch = wrong
elif mode == 'decay':
    real = serum.drum
    serum.drum = lambda binary, step, octaves=None: dict(real(binary, step, octaves),
                                                         decay_s=2 * real(binary, step, octaves)['decay_s'])
elif mode == 'ratio':
    real = serum.fm_patch
    def detuned(*args):
        data = real(*args)
        data['Oscillator1']['plainParams']['kParamCoarsePit'] += 0.1
        return data
    serum.fm_patch = detuned
elif mode == 'phase':
    real = serum.fm_patch
    def random_start(*args):
        data = real(*args)
        data['Oscillator1']['WTOsc1']['plainParams']['kParamRandomPhase'] = 100.0
        return data
    serum.fm_patch = random_start
elif mode == 'depth':
    serum.fm_depth = lambda hz: 1.0
elif mode == 'tracking':
    real = serum.fm_patch
    def tracking(*args):
        data = real(*args)
        data['Oscillator1']['plainParams']['kParamPitchTrack'] = 1.0
        return data
    serum.fm_patch = tracking
elif mode == 'opening':
    real = serum.fm_patch
    def half(*args):
        data = real(*args)
        data['ModSlot6']['plainParams']['kParamAmount'] *= 0.5
        return data
    serum.fm_patch = half
elif mode == 'tuning':
    real = serum.fm_patch
    def tuned(*args):
        data = real(*args)
        data['tuningName'], data['tuningData'] = 'stray', list(b'[Tuning]')
        return data
    serum.fm_patch = tuned
elif mode == 'key':
    serum.root_key = lambda hz: real_key(hz) + 1
    real_key = __import__('pitch').root_key
elif mode == 'bytes':
    real = serum.preset_bytes
    def corrupt(*args):
        blob = bytearray(real(*args))
        blob[-1] ^= 1
        return bytes(blob)
    serum.preset_bytes = corrupt
out = io.StringIO()
with contextlib.redirect_stdout(out):
    try:
        compose.main()
    except SystemExit:
        pass
sys.exit(0 if 'presets FAILED' in out.getvalue() else 'a broken preset passed verification')
"""

    def refuse(self, mode):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = subprocess.run([sys.executable, '-B', '-c', self.SCRIPT, mode],
                                    cwd=root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr)
            self.assertEqual(rendered(root), {})

    def test_a_modulator_that_is_not_the_complement_is_caught(self):
        self.refuse('modulator')

    def test_a_decay_that_is_not_the_median_gap_is_caught(self):
        self.refuse('decay')

    def test_a_modulator_off_1_to_1_is_caught(self):
        self.refuse('ratio')

    def test_a_corrupted_file_is_caught(self):
        self.refuse('bytes')

    def test_a_random_start_phase_is_caught(self):
        self.refuse('phase')

    def test_dois_49s_fm_depth_is_caught(self):
        self.refuse('depth')

    def test_a_modulator_that_tracks_the_notes_is_caught(self):
        self.refuse('tracking')

    def test_a_filter_that_velocity_opens_too_little_is_caught(self):
        self.refuse('opening')

    def test_a_stray_tuning_file_is_caught(self):
        self.refuse('tuning')

    def test_a_filter_set_for_another_key_is_caught(self):
        self.refuse('key')


class Installing(unittest.TestCase):
    """Installing replaces a version's folder (the author's rule: versions never mix), and
    whatever it takes out goes to the Trash. Every test here uses a Trash of its own."""

    def setUp(self):
        import wavetable
        self.wavetable = wavetable
        self.tmp = tempfile.TemporaryDirectory()
        self.trash = Path(self.tmp.name) / 'Trash'
        self.real_trash, wavetable.TRASH = wavetable.TRASH, str(self.trash)

    def tearDown(self):
        self.wavetable.TRASH = self.real_trash
        self.tmp.cleanup()

    def trashed(self):
        return sorted(p.name for p in self.trash.iterdir()) if self.trash.exists() else []

    def test_the_folder_is_presets_user_project_piece(self):
        self.assertEqual(serum.presets_folder('/P'), '/P/Presets/User/sifters/dois_63')

    def test_a_preset_saved_by_hand_goes_to_the_trash_not_away(self):
        """dois_47 deleted it: 'dois_47 A (my tweak)' saved in the folder was gone for good."""
        source, target = Path(self.tmp.name) / 'out', Path(self.tmp.name) / 'Presets/User/sifters/dois_63'
        source.mkdir()
        target.mkdir(parents=True)
        (source / 'dois_63 A.SerumPreset').write_bytes(b'rendered')
        (target / 'dois_63 A (my tweak).SerumPreset').write_bytes(b'the author\'s edit')
        serum.install_presets(str(source), ['dois_63 A.SerumPreset'], str(target))
        self.assertEqual([p.name for p in target.iterdir()], ['dois_63 A.SerumPreset'])
        self.assertEqual(self.trashed(), ['dois_63 A (my tweak).SerumPreset'])
        self.assertEqual((self.trash / 'dois_63 A (my tweak).SerumPreset').read_bytes(),
                         b'the author\'s edit')

    def test_a_preset_saved_over_goes_to_the_trash_and_an_unchanged_one_does_not(self):
        source, target = Path(self.tmp.name) / 'out', Path(self.tmp.name) / 'Presets/User/sifters/dois_63'
        source.mkdir()
        target.mkdir(parents=True)
        for voice in 'AB':
            (source / f'dois_63 {voice}.SerumPreset').write_bytes(b'rendered')
        (target / 'dois_63 A.SerumPreset').write_bytes(b'rendered')        # as installed
        (target / 'dois_63 B.SerumPreset').write_bytes(b'saved over in Serum')
        serum.install_presets(str(source), [f'dois_63 {v}.SerumPreset' for v in 'AB'], str(target))
        self.assertEqual(self.trashed(), ['dois_63 B.SerumPreset'])
        self.assertEqual((self.trash / 'dois_63 B.SerumPreset').read_bytes(), b'saved over in Serum')
        self.assertTrue(all(p.read_bytes() == b'rendered' for p in target.iterdir()))

    def test_a_name_already_in_the_trash_is_not_overwritten(self):
        self.trash.mkdir()
        (self.trash / 'x.wav').write_bytes(b'already there')
        folder = Path(self.tmp.name) / 'folder'
        folder.mkdir()
        (folder / 'x.wav').write_bytes(b'mine')
        self.wavetable.to_trash(str(folder / 'x.wav'))
        self.assertEqual(self.trashed(), ['x 2.wav', 'x.wav'])
        self.assertEqual((self.trash / 'x 2.wav').read_bytes(), b'mine')

    def test_a_failed_copy_leaves_the_installed_folder_as_it_was(self):
        source, target = Path(self.tmp.name) / 'out', Path(self.tmp.name) / 'Presets/User/sifters/dois_63'
        source.mkdir()
        target.mkdir(parents=True)
        (source / 'one.SerumPreset').write_bytes(b'new')
        (target / 'old.SerumPreset').write_bytes(b'installed')
        with self.assertRaises(FileNotFoundError):     # the second file was never rendered
            serum.install_presets(str(source), ['one.SerumPreset', 'two.SerumPreset'], str(target))
        self.assertEqual([p.name for p in target.iterdir()], ['old.SerumPreset'])
        self.assertEqual(self.trashed(), [])
        self.assertEqual([p.name for p in target.parent.iterdir()], ['dois_63'])   # no staging left

    def test_installing_replaces_its_own_folder_and_nothing_else(self):
        """A preset or table a render no longer makes must not linger beside the new ones."""
        wavetable = self.wavetable
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'out'
            source.mkdir()
            (source / 'new.SerumPreset').write_bytes(b'preset')
            (source / 'dois_63_wavetable_A.wav').write_bytes(b'wav')
            presets = Path(tmp) / 'Presets' / 'User' / 'sifters' / 'dois_63'
            tables = Path(tmp) / 'Tables' / 'sifters' / 'dois_63'
            other = Path(tmp) / 'Presets' / 'User' / 'sifters' / 'dois_45'
            for folder in (presets, tables, other):
                folder.mkdir(parents=True)
            (presets / 'stale.SerumPreset').write_bytes(b'old')
            (tables / 'stale.wav').write_bytes(b'old')
            (other / 'kept.SerumPreset').write_bytes(b'another version')
            serum.install_presets(str(source), ['new.SerumPreset'], str(presets))
            wavetable.install_into_serum(str(source), ['dois_63_wavetable_A.wav'], str(tables))
            self.assertEqual([p.name for p in presets.iterdir()], ['new.SerumPreset'])
            self.assertEqual([p.name for p in tables.iterdir()], ['A.wav'])
            self.assertEqual([p.name for p in other.iterdir()], ['kept.SerumPreset'])
            self.assertEqual(self.trashed(), ['stale.SerumPreset', 'stale.wav'])

    def test_only_presets_are_copied_and_only_into_that_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'presets'
            source.mkdir()
            (source / 'x.SerumPreset').write_bytes(b'preset')
            target = Path(tmp) / 'Presets' / 'User' / 'sifters' / 'dois_63'
            copied = serum.install_presets(str(source), ['x.SerumPreset', 'y.mid'], str(target))
            self.assertEqual(copied, ['x.SerumPreset'])
            self.assertEqual([p.name for p in target.iterdir()], ['x.SerumPreset'])
            with self.assertRaises(ValueError):
                serum.install_presets(str(source), [], str(Path(tmp) / 'Presets' / 'sifters'))


if __name__ == '__main__':
    unittest.main()
