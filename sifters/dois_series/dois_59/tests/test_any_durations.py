"""The engine must serve any sieve AND any combination of base durations.

The author's rule (2026-10-03): *"I want the code to be useful for any given sieve, or
combination of base durations."* Since dois_59 a voice's passes differ by the turn (the
residues of one modulus move up by one each pass, sieve.turn_shift), and the turn closes
only on a number of passes the sieve's moduli allow; any other is refused, saying why.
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

from test_engine import E_VOICE, PROJECT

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
            rhythm = sieve.turned_rhythm(layer, passes)
            chunks = {tuple(rhythm[k * 40:(k + 1) * 40]) for k in range(passes)}
            self.assertEqual(len(chunks), passes)
            self.assertTrue(np.array_equal(
                np.roll(rhythm[-40:], sieve.turn_shift(40, passes)), layer))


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
# Three voices on three units: the piece's A and D, and E, A's rhythm on a unit of its
# own (these combinations are about units, and three voices try more of them).
config.INSTRUMENT_CONFIGS[:] = [*config.INSTRUMENT_CONFIGS, *ast.literal_eval(sys.argv[2])]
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
                                     repr([E_VOICE])],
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
                                     repr([E_VOICE])],
                                    cwd=root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        return result.stderr

    def test_every_voice_on_the_same_unit(self):
        """One pass each: no turn, and each voice meets the whole profile in one pass."""
        self.assertEqual(self.render('120,120,120'), 'A 4/4, D 4/4, E 4/4')

    def test_a_third_voice_making_one_statement(self):
        """E on 600 ticks states the sieve once while A states it 5 times and D 8."""
        self.assertEqual(self.render('120,75,600'), 'A 4/4, D 4/4, E 4/4')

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
        """A and D: the four residues of 8 the sieve strikes most, the two of 5."""
        import config
        base = {}
        for cfg in sieve.voice_configs():
            binary, _ = sieve.build_binary(cfg, base)
            base[cfg['name']] = binary
        rhythms = {'A': sieve.turned_rhythm(base['A'], 5), 'D': sieve.turned_rhythm(base['D'], 8)}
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
