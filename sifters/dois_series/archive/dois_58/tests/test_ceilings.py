"""The number the whole residue search is conditioned on, checked against reality.

`state_ceilings` claims each voice can reach 2 x (the weather combinations occurring at
its attack steps) velocity states. From dois_35 the weather is chosen so that every voice
meets every combination, so every ceiling here is the FULL table — but the calculation is
what makes that claim checkable rather than assumed, and a sieve where no weather manages
it is still possible. Every version since dois_28 has searched for residues
that put every voice AT that number, so if the claim were wrong the search would be
optimising against a fiction — refusing sieves that work, or settling for less than they
can give. Nothing verified it until dois_33.

This sweeps residue sets and compares the claim with what is actually reachable. It
must be exact in both directions: a ceiling that can be exceeded is an under-estimate,
and one that nothing reaches is an over-estimate that would make the search refuse a
workable sieve. Until dois_53 it tried every set of up to four residues below 16, sized
for psappha's old moduli (32 and 3); dois_54's are 25 and 64, where D states its rhythm
eight times and no such set tells its passes apart. So it sweeps what the search derives
and every set one residue away from it (added or taken out), modulus by modulus.
"""
import subprocess
import sys
import tempfile
import unittest

from test_engine import B_VOICE, C_VOICE, REMAINDERS_VOICE, project_copy, with_voices

SWEEP = '''
import itertools, math, json, sys
import config, compose
from accents import derive_weather
from sieve import build_binary, voice_configs

base, layers = {}, {}
for cfg in voice_configs():
    binary, period = build_binary(cfg, base)
    base[cfg['name']], layers[cfg['name']] = binary, period
units = {c['name']: compose.get_step_ticks(c) for c in voice_configs()}
parity = math.lcm(*(layers[n] * units[n] for n in layers))
first = config.INSTRUMENT_CONFIGS[0]
weather = config.WEATHER or derive_weather(base, first['sieve'], layers, quiet=True)
claimed = compose.state_ceilings(base, weather, layers)

def field(cfg, source, quiet=True):
    return compose.accent_field(cfg, base, layers, units, parity, weather, source, quiet)

derived = compose.derive_span_residues(field, layers, claimed, units, parity, base)[0]
candidates = [derived]
for modulus, residues in derived.items():
    for r in range(modulus):
        changed = set(residues) ^ {r}
        if changed:
            candidates.append(dict(derived, **{str(modulus): None}) and
                              {**derived, modulus: tuple(sorted(changed))})
reached = {n: 0 for n in layers}
qualifying = 0
for candidate in candidates:
    if True:
        got = compose.try_residues(field, layers, candidate)
        if got is None:
            continue                      # this set leaves two passes identical
        qualifying += 1
        fields, levels = got
        for name, f in fields.items():
            reached[name] = max(reached[name],
                                len({int(v) for v in compose.velocities_of(f, levels) if v}))
print(json.dumps({'claimed': claimed, 'reached': reached, 'qualifying': qualifying}))
'''


class Ceilings(unittest.TestCase):

    def sweep(self, root):
        result = subprocess.run([sys.executable, '-B', '-c', SWEEP], cwd=root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        import json
        return json.loads(result.stdout.strip().splitlines()[-1])

    def assert_exact(self, root, expected_ceilings):
        got = self.sweep(root)
        self.assertGreater(got['qualifying'], 0, 'no residue set made the passes distinct')
        self.assertEqual(got['claimed'], expected_ceilings)
        for name, claimed in got['claimed'].items():
            reached = got['reached'][name]
            self.assertLessEqual(reached, claimed,
                                 f'{name} reached {reached}, above its ceiling {claimed} '
                                 f'— state_ceilings is an UNDER-estimate')
            self.assertEqual(reached, claimed,
                             f'{name} never got past {reached} of its ceiling {claimed} '
                             f'— state_ceilings is an OVER-estimate, and the search will '
                             f'refuse sieves it should accept')

    def test_the_ceiling_is_exact_for_the_psappha_sieve(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assert_exact(project_copy(tmp), {n: 8 for n in 'AD'})

    def test_the_ceiling_is_exact_for_a_different_sieve(self):
        """Principle VII: the claim has to hold for a sieve it was not written against."""
        with tempfile.TemporaryDirectory() as tmp:
            # With every voice dois_57 had: Psappha's B and C, and the 'remainders',
            # which 7 and 5 make two (2 and 1 statements), so six voices in all.
            root = with_voices(project_copy(tmp, sieve='(7@0|7@1|7@3)&(5@0|5@2|5@3)|7@5|5@1'),
                               B_VOICE, C_VOICE, REMAINDERS_VOICE)
            self.assert_exact(root, {n: 8 for n in 'ADBCEF'})


if __name__ == '__main__':
    unittest.main()
