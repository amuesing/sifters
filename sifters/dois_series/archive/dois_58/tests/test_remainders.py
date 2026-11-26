"""The sieve against itself at every speed Euclid's algorithm gives (dois_57).

One entry in config, `'duration': 'remainders'`, stands for a voice per remainder the
algorithm leaves between the sieve's largest and smallest modulus: for psappha 8 = 5 + 3,
5 = 3 + 2, 3 = 2 + 1, so E, F and G state the sieve 3, 2 and 1 times while A states it 5
times and D 8. All end together where A ends its fifth statement, and G only there: the
piece is one statement of its own sieve. dois_57 played them; since dois_58 the piece is A
and D alone (the author found seven voices too many to follow), and these tests put the
entry back, in config here or in a copy, to hold the rule, the canon as it renders, another
sieve's own voices, and a writer that gets a voice's step wrong.
"""
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import mido

from test_engine import (PROJECT, REMAINDERS_VOICE, project_copy, rendered, run, voice_track,
                         with_voices)

sys.path.insert(0, str(PROJECT))
import check                # noqa: E402
import config               # noqa: E402
import midi                 # noqa: E402
import sieve                # noqa: E402

A = [0, 1, 3, 4, 6, 8, 10, 11, 12, 13, 14, 16, 17, 19, 20, 22, 23, 25, 27, 28, 29, 31, 33, 35,
     36, 37, 38]
UNIT = {'A': 120, 'D': 75, 'E': 200, 'F': 300, 'G': 600}
STATEMENTS = {'A': 5, 'D': 8, 'E': 3, 'F': 2, 'G': 1}
ROOT = {'A': 41, 'D': 49, 'E': 32, 'F': 25, 'G': 13}


class EuclidsRemainders(unittest.TestCase):

    def test_what_the_algorithm_leaves(self):
        self.assertEqual(sieve.remainders(8, 5), [3, 2, 1])
        self.assertEqual(sieve.remainders(5, 8), [3, 2, 1])        # either way round
        self.assertEqual(sieve.remainders(7, 5), [2, 1])
        self.assertEqual(sieve.remainders(7, 6), [1])
        self.assertEqual(sieve.remainders(13, 8), [5, 3, 2, 1])
        self.assertEqual(sieve.remainders(11, 3), [2, 1])

    def test_moduli_with_no_common_factor_always_end_on_one(self):
        """So the slowest voice always states its sieve once: the piece."""
        for a in range(2, 40):
            for b in range(1, a):
                found = sieve.remainders(a, b)
                if sieve.math.gcd(a, b) == 1 and b > 1:
                    self.assertEqual(found[-1], 1, (a, b))
                    self.assertEqual(found, sorted(found, reverse=True), (a, b))
                elif found:
                    self.assertEqual(found[-1], sieve.math.gcd(a, b), (a, b))

    def test_moduli_that_share_a_factor_end_on_it(self):
        self.assertEqual(sieve.remainders(6, 4), [2])
        self.assertEqual(sieve.remainders(4, 2), [])


class TheVoicesItStandsFor(unittest.TestCase):
    """The entry in config, as dois_57 wrote it after the piece's own voices."""

    def setUp(self):
        written = config.INSTRUMENT_CONFIGS
        config.INSTRUMENT_CONFIGS = written + [REMAINDERS_VOICE]
        self.addCleanup(setattr, config, 'INSTRUMENT_CONFIGS', written)

    def test_the_entry_stands_for_three_voices_for_psappha(self):
        voices = sieve.voice_configs()
        self.assertEqual([v['name'] for v in voices], list('ADEFG'))
        self.assertEqual([(v['name'], v['statements']) for v in voices if 'statements' in v],
                         [('E', 3), ('F', 2), ('G', 1)])
        for voice in voices[2:]:
            self.assertEqual((voice['derives_from'], voice['relationship'], voice['duration']),
                             ('A', 'unit', 'remainders'))

    def test_config_itself_is_left_as_written(self):
        declared = [v['name'] for v in config.INSTRUMENT_CONFIGS]
        sieve.voice_configs()
        self.assertEqual(declared, list('ADE'))
        self.assertTrue(all('statements' not in v for v in config.INSTRUMENT_CONFIGS))

    def test_without_the_entry_the_voices_are_configs_own(self):
        config.INSTRUMENT_CONFIGS = config.INSTRUMENT_CONFIGS[:-1]
        self.assertEqual(sieve.voice_configs(), config.INSTRUMENT_CONFIGS)
        self.assertEqual([v['name'] for v in sieve.voice_configs()], list('AD'))

    def test_each_step_is_the_sources_times_the_smallest_modulus_over_its_statements(self):
        by_name = {v['name']: v for v in sieve.voice_configs()}
        self.assertEqual(midi.unit_in_quarters(by_name['A']), Fraction(1, 4))
        for name, statements in (('D', 8), ('E', 3), ('F', 2), ('G', 1)):
            self.assertEqual(midi.unit_in_quarters(by_name[name]),
                             Fraction(1, 4) * Fraction(5, statements), name)
            self.assertEqual(midi.get_step_ticks(by_name[name]), UNIT[name])
        self.assertEqual(midi.ticks_per_quarter(), 480)          # every step is whole ticks

    def test_the_entry_read_straight_from_config_says_where_to_read_it(self):
        entry = next(v for v in config.INSTRUMENT_CONFIGS if v.get('duration') == 'remainders')
        with self.assertRaises(KeyError) as caught:
            midi.unit_in_quarters(entry)
        self.assertIn('sieve.voice_configs()', str(caught.exception))

    def test_the_checker_reads_the_same_voices_its_own_way(self):
        """check.expected_voices finds the remainders by repeated subtraction and names
        them itself; it must agree with the writer's list, voice for voice."""
        self.assertEqual(check.expected_voices(), sieve.voice_configs())

    def test_names_run_on_from_the_entrys_own_past_names_in_use(self):
        self.assertEqual(sieve.following_names('E', 3, set('ABCDE')), ['E', 'F', 'G'])
        self.assertEqual(sieve.following_names('E', 3, set('ABCDEF')), ['E', 'G', 'H'])
        self.assertEqual(sieve.following_names('low', 3, {'A', 'low'}), ['low', 'low 2', 'low 3'])
        with self.assertRaises(ValueError) as caught:
            sieve.following_names('Y', 3, {'Y'})
        self.assertIn('out of letters', str(caught.exception))


class TheCanon(unittest.TestCase):
    """The entry put back beside A and D, rendered: one cycle, in which the sieve is stated
    8, 5, 3, 2 and 1 times (dois_57's canon, without Psappha's B and C)."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = with_voices(project_copy(cls.tmp.name), REMAINDERS_VOICE)
        cls.result = run(cls.root)
        assert cls.result.returncode == 0, cls.result.stdout[-2000:] + cls.result.stderr
        cls.path = cls.root / 'mid' / 'dois_58.mid'
        cls.tracks = {v: voice_track(cls.path, v) for v in 'ADEFG'}

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_the_check_counts_the_statements_in_the_file(self):
        self.assertIn('the sieve against itself, statements in the file: A 5, D 8, E 3, F 2, G 1',
                      self.result.stdout)
        self.assertIn('All checks passed.', self.result.stdout)

    def test_every_voice_states_the_sieve_whole_on_its_own_step(self):
        for name, unit in UNIT.items():
            notes = self.tracks[name]
            self.assertEqual(len(notes), 27 * STATEMENTS[name], name)
            self.assertTrue(all(onset % unit == 0 and length == unit for onset, length, *_ in notes))
            steps = sorted(onset // unit for onset, *_ in notes)
            self.assertEqual(steps, [40 * p + s for p in range(STATEMENTS[name]) for s in A], name)

    def test_they_end_together_once_and_g_states_the_sieve_once(self):
        """The first tick at which every statement ends is the end: 24,000 ticks, 25 s.
        G's one statement fills it, so the piece is the sieve's period on G's step."""
        lengths = {name: 40 * unit for name, unit in UNIT.items()}
        self.assertEqual(lengths['G'], 24000)
        together = [t for t in range(600, 24000 + 1, 600)
                    if all(t % length == 0 for length in lengths.values())]
        self.assertEqual(together, [24000])
        for track in mido.MidiFile(self.path).tracks:
            self.assertEqual(sum(message.time for message in track), 24000)

    def test_every_restatement_differs(self):
        for name in 'EF':
            unit, notes = UNIT[name], self.tracks[name]
            passes = [tuple(v for onset, _, _, v, _ in notes if onset // (40 * unit) == p)
                      for p in range(STATEMENTS[name])]
            self.assertEqual(len(set(passes)), STATEMENTS[name], name)

    def test_the_drums_are_the_same_numbers_as_the_statements(self):
        """A drum is its voice's attack rate four octaves up, so the five drums stand as
        8 : 5 : 3 : 2 : 1 over G's 17.28 Hz. In semitones above G's key they are 36, 28,
        19, 12 and 0: every one a step of A's own sieve."""
        hz = {}
        for name in STATEMENTS:
            _, patch = check.read_preset(self.root / 'presets' / f'dois_58 {name}.SerumPreset')
            p = patch['Oscillator0']['plainParams']
            hz[name] = 8.175798915643707 * 2 ** (p['kParamOctave'] + (p['kParamCoarsePit'] + p['kParamFine'] / 100) / 12)
        for name, statements in STATEMENTS.items():
            self.assertAlmostEqual(hz[name] / hz['G'], statements, places=3, msg=name)
        self.assertAlmostEqual(hz['G'], 17.28, places=2)
        above = sorted(ROOT[name] - ROOT['G'] for name in STATEMENTS)
        self.assertEqual(above, [0, 12, 19, 28, 36])
        self.assertTrue(set(above) <= set(A))

    def test_each_slow_voice_walks_as_notes_by_a_chance_of_its_own(self):
        lines = {}
        for name in 'ADEFG':
            degrees = [key - ROOT[name] for _, _, key, _, _ in self.tracks[name]]
            self.assertTrue(set(degrees) <= set(A), name)
            places = [A.index(d) for d in degrees]
            self.assertEqual(places[0], 13, name)                       # the middle note
            self.assertTrue(all(abs(b - a) == 1 for a, b in zip(places, places[1:])), name)
            lines[name] = tuple(degrees[:27])
        self.assertEqual(len(set(lines.values())), 5)                   # no two the same

    def test_a_track_and_a_preset_and_two_tables_for_each(self):
        files = rendered(self.root)
        self.assertEqual(len(files), 17)            # 1 MIDI, 10 tables, 5 presets, 1 Live Set
        for name in 'EFG':
            self.assertIn(f'presets/dois_58 {name}.SerumPreset', files)
            # the same rhythm as A's, so the same table, and the same complement's
            self.assertEqual(files[f'wavetables/dois_58_wavetable_{name}.wav'],
                             files['wavetables/dois_58_wavetable_A.wav'])
            self.assertEqual(files[f'wavetables/dois_58_wavetable_not_{name}.wav'],
                             files['wavetables/dois_58_wavetable_not_A.wav'])

    def test_a_statement_no_meter_can_bar_takes_the_ensembles(self):
        """E's statement is 40 steps of 5/12 of a beat, 16 2/3 beats: no meter has that bar,
        so its track takes the ensemble's 25/16 and still ends on a bar line."""
        self.assertIn("E: no meter has a bar of its 8000-tick statement; its track takes the "
                      "ensemble's 25/16", self.result.stdout)
        meters = {}
        for track in mido.MidiFile(self.path).tracks:
            name = next(m.name for m in track if m.type == 'track_name')
            meters[name] = next((m.numerator, m.denominator) for m in track if m.type == 'time_signature')
        self.assertEqual(meters, {'A': (40, 16), 'D': (25, 16), 'E': (25, 16), 'F': (50, 8),
                                  'G': (50, 4)})


class AnotherSieveHasItsOwn(unittest.TestCase):

    def test_seven_and_five_leave_two_voices(self):
        """Nothing but the sieve is changed: 7 = 5 + 2, 5 = 2 + 2 + 1, so E states it twice
        and F once while A states it 5 times and D 7."""
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1',
                                            weather={'w5': '5@0|5@2|5@3', 'w7': '7@0|7@1|7@3'}),
                               REMAINDERS_VOICE)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr)
            self.assertIn('the sieve against itself, statements in the file: A 5, D 7, E 2, F 1',
                          result.stdout)
            self.assertIn('dois_58.als: 4 tracks (A, D, E, F)', result.stdout)
            names = [next(m.name for m in t if m.type == 'track_name')
                     for t in mido.MidiFile(root / 'mid' / 'dois_58.mid').tracks]
            self.assertEqual(names, list('ADEF'))

    def test_one_modulus_leaves_nothing_to_set_against_itself(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp, sieve='8@0|8@1|8@3|8@6'), REMAINDERS_VOICE)
            result = run(root)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("'remainders' are what Euclid's algorithm leaves between two moduli",
                          result.stderr)
            self.assertIn('Nothing was written', result.stderr)
            self.assertEqual(rendered(root), {})


class TheCheckerHoldsTheirSteps(unittest.TestCase):
    """A writer that gave E four statements where Euclid leaves three is refused by the
    check's own reckoning, from the file, with nothing moved."""

    SCRIPT = '''
import io, contextlib, sys
import config, midi, compose
real = midi.moduli_unit
midi.moduli_unit = lambda cfg, statements=None: real(cfg, 4 if statements == 3 else statements)
config.SPAN_RESIDUES = None             # E's four passes need accents of their own
out = io.StringIO()
with contextlib.redirect_stdout(out):
    try:
        compose.main()
    except SystemExit:
        pass
text = out.getvalue()
wanted = ('MIDI FAILED', 'E: steps of 5/16 quarter note, config gives 5/12',
          "E: 4 statement(s) to A's 5, the moduli ask for 3 to 5")
sys.exit(0 if all(w in text for w in wanted) else 'a wrong step passed verification: ' + text[-1500:])
'''

    def test_a_remainder_on_the_wrong_step_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp), REMAINDERS_VOICE)
            result = subprocess.run([sys.executable, '-B', '-c', self.SCRIPT], cwd=root,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout[-2000:] + result.stderr[-2500:])
            self.assertEqual(rendered(Path(root)), {})


if __name__ == '__main__':
    unittest.main()
