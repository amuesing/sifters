"""config.py pins the residues; this proves the search still derives exactly those.

From dois_42 there is one residue set per span modulus, and for every modulus whose
voices restate their layer the search fills each block halfway: exhaustively while it can
(all 100,000 sets for psappha's 25, A, B and C stating their rhythm five times since
dois_54), and by a local search that says so beyond that (64, for D's eight). `config.SPAN_RESIDUES` still
carries the answer so a render does not repeat it, and if the two ever disagree the
pinned value is stale and this fails: that is the whole point of it.
"""
import subprocess
import sys
import tempfile
import unittest

from test_engine import PROJECT, project_copy, run

DERIVE = '''
import math, config, compose
from accents import derive_weather, required_modulus
from sieve import build_binary, voice_configs

base, layers = {}, {}
for cfg in voice_configs():
    binary, period = build_binary(cfg, base)
    base[cfg['name']], layers[cfg['name']] = binary, period
units = {c['name']: compose.get_step_ticks(c) for c in voice_configs()}
parity = math.lcm(*(layers[n] * units[n] for n in layers))
first = config.INSTRUMENT_CONFIGS[0]
weather = config.WEATHER or derive_weather(base, first['sieve'], layers, quiet=True)

def field(cfg, source, quiet=True):
    return compose.accent_field(cfg, base, layers, units, parity, weather, source, quiet)

source, used, apart, how = compose.derive_span_residues(
    field, layers, compose.state_ceilings(base, weather, layers), units, parity, base)
print(f'DERIVED {compose.format_residues(source)} apart={apart}')
print('HOW ' + ' | '.join(f'{m}: {how[m]}' for m in sorted(how, reverse=True)))
'''


class PinnedResiduesAreTheDerivedOnes(unittest.TestCase):

    def test_the_search_still_chooses_what_config_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = subprocess.run([sys.executable, '-B', '-c', DERIVE], cwd=root,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            line = [x for x in result.stdout.splitlines() if x.startswith('DERIVED')][0]
            self.assertEqual(line, 'DERIVED {64: (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 15, 16, 17, 19, 22, 23, 24, 25, 26, 28, 30, 31, 35, 36, 37, 45, 46, 50, 51, 60), 40: (0, 1, 4, 6), 25: (0, 1, 7, 8, 9, 11, 14, 20, 22, 23), 16: (0, 1, 2, 3, 4, 5, 6, 7), 3: (0,)} apart=6')
            how = [x for x in result.stdout.splitlines() if x.startswith('HOW')][0]
            self.assertIn('25: half of every block, the best of all 100,000', how)
            self.assertIn('64: half of every block, found by a local search', how)
            # dois_57's slower voices: F states its rhythm twice (16), E three times (3),
            # and G once, so its third accent takes its whole layer (40) and is not moved.
            self.assertIn('16: half of every block, the best of all 256', how)
            self.assertIn('3: half of every block, the best of all 3', how)
            self.assertIn('40: a local search over 760,098 possible sets', how)

    def test_each_span_accent_fills_half_of_every_block(self):
        """A block is the residues one layer step reads across the passes: gcd(40, M) of
        them, each M / gcd long. Half of each, rounded down: 64 has 8 blocks of 8, so 32
        residues; 25 has 5 blocks of 5 (five passes), so 2 of each, 10; 16 has 8 blocks of
        2 (F's two passes), 8; 3 one block of 3 (E's three), 1. G's 40 is its whole layer,
        stated once: no block holds two passes, so the rule does not apply to it."""
        import math
        import sys
        sys.path.insert(0, str(PROJECT))
        try:
            import config
            self.assertEqual(sorted(config.SPAN_RESIDUES), [3, 16, 25, 40, 64])
            for modulus, residues in config.SPAN_RESIDUES.items():
                if modulus == 40:
                    continue
                blocks = math.gcd(40, modulus)
                self.assertEqual(len(residues), blocks * (modulus // blocks // 2), modulus)
                for block in range(blocks):
                    filled = sum(1 for r in residues if r % blocks == block)
                    self.assertEqual(filled, modulus // blocks // 2, (modulus, block))
        finally:
            sys.path.remove(str(PROJECT))

    def test_suggest_span_reports_the_pinned_sets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = project_copy(tmp)
            result = run(root, '--suggest-span')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('{64: (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 15, 16, 17, 19, 22, 23, 24, 25, 26, 28, 30, 31, 35, 36, 37, 45, 46, 50, 51, 60), 40: (0, 1, 4, 6), 25: (0, 1, 7, 8, 9, 11, 14, 20, 22, 23), 16: (0, 1, 2, 3, 4, 5, 6, 7), 3: (0,)}', result.stdout)
            self.assertIn('every pass distinct', result.stdout)


if __name__ == '__main__':
    unittest.main()
