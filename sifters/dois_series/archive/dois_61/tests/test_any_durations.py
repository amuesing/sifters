"""The engine must serve any sieve AND any combination of base durations.

The author's rule (2026-10-03): *"I want the code to be useful for any given sieve, or
combination of base durations."* Since dois_59 a voice's passes differ by the turn (the
residues of one modulus move up by one each pass, sieve.turn_shift), and the turn closes
only on a number of passes the sieve's moduli allow; any other is refused, saying why.
Since dois_61 the form is the sieve's table where it applies (sieve.table_plans).
Also held here: a single pass ending on a rest reads back whole, and a weather that
cannot give every voice the whole profile refuses the run instead of warning.
"""
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

from test_engine import C_VOICE, PROJECT

sys.path.insert(0, str(PROJECT))
import accents          # noqa: E402
import config           # noqa: E402
import midi             # noqa: E402
import sieve            # noqa: E402


PSAPPHA = config.INSTRUMENT_CONFIGS[0]['sieve']


class TheTurn(unittest.TestCase):
    """How far each pass turns a layer: the one rotation that moves one modulus's residues
    by one and leaves the others where they were."""

    def test_psappha_turns_16_steps_on_5_and_25_on_8(self):
        self.assertEqual(sieve.turn_shift(40, 5), 16)
        self.assertEqual(sieve.turn_shift(40, 8), 25)
        self.assertEqual((16 % 5, 16 % 8, 25 % 8, 25 % 5), (1, 0, 1, 0))

    def test_one_pass_needs_no_turn(self):
        self.assertEqual(sieve.turn_shift(40, 1), 0)

    def test_both_moduli_turn_together_on_their_product(self):
        self.assertEqual(sieve.turn_shift(40, 40), 1)

    def test_a_count_no_turn_closes_on_is_refused(self):
        for passes in (2, 3, 10, 16):
            with self.subTest(passes=passes), self.assertRaises(ValueError) as refused:
                sieve.turn_shift(40, passes, 'A')
            self.assertIn('Nothing was written', str(refused.exception))

    def test_the_turned_passes_are_all_different_and_close_on_the_first(self):
        layer = np.array(sieve.evaluate(PSAPPHA, 40))
        for passes in (5, 8):
            rhythm = sieve.turned_rhythm(layer, sieve.parity_plan(40, passes, 1))
            chunks = {tuple(rhythm[k * 40:(k + 1) * 40]) for k in range(passes)}
            self.assertEqual(len(chunks), passes)
            self.assertTrue(np.array_equal(
                np.roll(rhythm[-40:], sieve.turn_shift(40, passes)), layer))


class TheTable(unittest.TestCase):
    """dois_61's form: each step of the sieve's table a statement, entering the sieve there,
    on the slower unit where it strikes and the faster where it rests; A walks the table by
    rows, B by columns."""

    def plans(self):
        layer = np.array(sieve.evaluate(PSAPPHA, 40))
        plans, why = sieve.table_plans({'A': layer, 'B': layer}, {'A': 40, 'B': 40},
                                       {'A': 120, 'B': 75}, {'A': 5, 'B': 8})
        self.assertIsNone(why)
        return layer, plans

    def test_every_turn_of_the_sieve_once_for_each_voice(self):
        _, plans = self.plans()
        for name, plan in plans.items():
            self.assertEqual(sorted(shift for shift, _ in plan), list(range(40)), name)

    def test_a_statement_is_slow_where_the_sieve_strikes_and_fast_where_it_rests(self):
        layer, plans = self.plans()
        for name, plan in plans.items():
            for shift, unit in plan:
                self.assertEqual(unit, 120 if layer[-shift % 40] else 75, (name, shift))
            self.assertEqual(sum(1 for _, unit in plan if unit == 120), 27)

    def test_the_voices_fill_the_same_time_but_change_in_different_places(self):
        _, plans = self.plans()
        ends = {name: np.cumsum([40 * unit for _, unit in plan]) for name, plan in plans.items()}
        self.assertEqual(ends['A'][-1], ends['B'][-1])
        self.assertEqual(ends['A'][-1], 168600)
        self.assertFalse(np.array_equal(ends['A'], ends['B']))

    def test_each_voice_starts_with_its_turn_to_parity(self):
        """A's first five statements are dois_59's A, B's first eight dois_59's D (B, by
        the author's rule since dois_61: voices are named A, B, C ... in order)."""
        _, plans = self.plans()
        self.assertEqual([s for s, _ in plans['A'][:5]], [0, 16, 32, 8, 24])
        self.assertEqual([s for s, _ in plans['B'][:8]], [0, 25, 10, 35, 20, 5, 30, 15])
        self.assertEqual(plans['A'][5][0], 25)      # the next row: the 8's residues move
        self.assertEqual(plans['B'][8][0], 16)      # the next column: the 5's residues move

    def test_where_it_does_not_apply_it_says_why(self):
        layer = np.array(sieve.evaluate(PSAPPHA, 40))
        three = sieve.table_plans({'A': layer, 'B': layer, 'C': layer}, {n: 40 for n in 'ABC'},
                                  {'A': 120, 'B': 75, 'C': 60}, {'A': 5, 'B': 8, 'C': 10})
        self.assertEqual(three, (None, 'it needs two voices, and there are 3'))
        shared = sieve.table_plans({'A': layer, 'B': layer}, {'A': 40, 'B': 40},
                                   {'A': 120, 'B': 120}, {'A': 1, 'B': 1})
        self.assertIsNone(shared[0])
        self.assertIn('share one unit', shared[1])


class StatesMet(unittest.TestCase):

    def test_the_combinations_a_rhythm_meets(self):
        firing = {'w': np.array([1, 1, 0, 0])}
        self.assertEqual(accents.states_met(np.array([1, 0, 1, 1]), firing, ['w']), 2)
        self.assertEqual(accents.states_met(np.array([1, 1, 0, 0]), firing, ['w']), 1)


class EndToEnd(unittest.TestCase):
    """The combinations that were refused or impractical before dois_36, rendered."""

    SCRIPT = """
import ast, sys, tempfile, io, contextlib, re
import config, compose
units = [int(x) for x in sys.argv[1].split(',')]
config.OUTPUT_DIRS = {kind: tempfile.mkdtemp() for kind in config.OUTPUT_DIRS}
# Three voices on three units: the piece's A and B, and C, A's rhythm on a unit of its
# own (these combinations are about units, and three voices try more of them).
# The shadows ('form') hear the table, which three voices stating the rhythm do not make.
config.INSTRUMENT_CONFIGS[:] = [*(c for c in config.INSTRUMENT_CONFIGS if c.get('relationship') != 'form'),
                               *ast.literal_eval(sys.argv[2])]
for cfg, ticks in zip(config.INSTRUMENT_CONFIGS, units):
    cfg.pop('duration', None)
    cfg['step_ticks'] = ticks
out = io.StringIO()
with contextlib.redirect_stdout(out):
    compose.main()
text = out.getvalue()
assert 'All checks passed' in text and 'FAILED' not in text, text[-3000:]
print(re.search(r'ceiling \\(([^)]*)\\)', text).group(1))
"""

    def render(self, units):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'copy'
            shutil.copytree(PROJECT, root,
                            ignore=shutil.ignore_patterns('mid', 'wavetables', 'presets', '__pycache__', '.venv',
                                                          '.staging-*'))
            result = subprocess.run([sys.executable, '-B', '-c', self.SCRIPT, units,
                                     repr([C_VOICE])],
                                    cwd=root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr[-3000:])
        return result.stdout.strip().splitlines()[-1]

    def refused(self, units):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'copy'
            shutil.copytree(PROJECT, root,
                            ignore=shutil.ignore_patterns('mid', 'wavetables', 'presets', '__pycache__', '.venv',
                                                          '.staging-*'))
            result = subprocess.run([sys.executable, '-B', '-c', self.SCRIPT, units,
                                     repr([C_VOICE])],
                                    cwd=root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        return result.stderr

    def test_every_voice_on_the_same_unit(self):
        """One pass each: no turn, and each voice meets the whole profile in one pass."""
        self.assertEqual(self.render('120,120,120'), 'A 4/4, B 4/4, C 4/4')

    def test_a_third_voice_making_one_statement(self):
        """C on 600 ticks states the sieve once while A states it 5 times and B 8."""
        self.assertEqual(self.render('120,75,600'), 'A 4/4, B 4/4, C 4/4')

    def test_units_whose_passes_no_turn_closes_on_are_refused(self):
        """120 against 240: A must pass twice, and no turn of 8 and 5 closes in 2."""
        self.assertIn('no turn of the sieve', self.refused('120,240,120'))


class TheWeatherRefuses(unittest.TestCase):
    """Fix 4: no silent fallback when the whole profile cannot sound everywhere."""

    def test_a_voice_with_too_few_attacks_refuses_the_run(self):
        # Two accents make four on/off combinations; a voice with three attacks can
        # meet at most three of them, whatever weather is chosen.
        many = np.array([1, 1, 0, 1, 1, 0, 1, 1, 1, 0] * 4)
        few = np.zeros(40, dtype=int)
        few[[0, 11, 27]] = 1
        voices = {'A': many, 'B': few}
        layers = {'A': 40, 'B': 40}
        with self.assertRaises(ValueError) as refused:
            accents.derive_weather(voices, '8@0|8@1|5@0', layers, voices)
        message = str(refused.exception)
        self.assertIn('cannot sound in every voice', message)
        self.assertIn("'B'", message)
        self.assertIn('Nothing was written', message)

    def test_the_current_sieve_still_finds_its_weather(self):
        """A and B: the four residues of 8 the sieve strikes most, the two of 5."""
        import config
        base = {}
        for cfg in sieve.voice_configs():
            binary, _ = sieve.build_binary(cfg, base)
            base[cfg['name']] = binary
        rhythms = {'A': sieve.turned_rhythm(base['A'], sieve.parity_plan(40, 5, 1)),
                   'B': sieve.turned_rhythm(base['B'], sieve.parity_plan(40, 8, 1))}
        weather = accents.derive_weather(base, config.INSTRUMENT_CONFIGS[0]['sieve'],
                                         {n: 40 for n in base}, rhythms)
        self.assertEqual(weather, {'mod8': '8@1|8@3|8@4|8@6', 'mod5': '5@1|5@3'})


class OneModulusParser(unittest.TestCase):
    """ChatGPT's point: the weather and the diagonal read the moduli one way."""

    SIEVES = ['(8@0|8@1|8@7)&(5@1|5@3)|((8@0|8@1|8@2)&5@0)|((8@5|8@6)&(5@2|5@3|5@4))'
              '|8@3|8@4|(8@1&5@2)|(8@6&5@1)',
              '(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1',
              '(11@0|11@2|11@5|11@7)&(3@1|3@2)|11@9',
              '(4@0|4@1)&3@1|4@2']

    def test_both_use_the_same_function(self):
        self.assertIs(accents.sieve_moduli, sieve.sieve_moduli)

    def test_what_it_reads_agrees_with_music21(self):
        import music21
        for expression in self.SIEVES:
            moduli = sieve.sieve_moduli(expression)
            self.assertEqual(math.lcm(*moduli),
                             music21.sieve.Sieve(expression).period(), expression)

    def test_a_disagreement_is_refused_not_trusted(self):
        # sieve_moduli is cached from dois_41: clear it, or an earlier read of the same
        # expression would answer without ever consulting the patched parse.
        real = sieve.nominal_period
        sieve.nominal_period = lambda expression: 7
        sieve._moduli.cache_clear()
        try:
            with self.assertRaises(ValueError):
                sieve.sieve_moduli('8@0|5@1')
        finally:
            sieve.nominal_period = real
            sieve._moduli.cache_clear()


if __name__ == '__main__':
    unittest.main()
