"""The three things the author asked for, asserted from the rendered MIDI.

  1. every repeat of every voice is UNIQUE, while it is still the same rhythm;
  2. the ENTIRE velocity profile is expressed — every level, in every voice;
  3. what makes the repeats differ lasts EXACTLY as long as that voice needs to reach
     parity with the others. Not longer, not shorter.

Requirements 1 and 3 have been enforced since dois_27 and dois_32, requirement 2 since
dois_35. Until dois_59 a moving accent made the repeats differ over a rhythm that
repeated exactly; since then the turn does (sieve.turn_shift): each pass is the sieve
with one modulus's residues moved up by one more, the same figure entered at another
place, under a weather that lies the same way every pass.
"""
import tempfile
import unittest

from test_engine import PROJECT, project_copy, run, voice_track

PARITY_TICKS = 24000                     # 25 s since dois_54: the moduli, 8 against 5
STEP_TICKS = {'A': 120, 'D': 75}
PASSES = {'A': 5, 'D': 8}               # the moduli, 8 against 5
TURNS = {'A': 16, 'D': 25}              # 1 on the modulus it turns, 0 on the other
LAYER = 40


class TheThreeRequirements(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        root = project_copy(cls.tmp.name)
        result = run(root)
        assert result.returncode == 0, result.stderr
        cls.root, cls.stdout = root, result.stdout

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def velocities_by_step(self, voice):
        track = voice_track(self.root / 'mid' / 'dois_59.mid', voice)
        unit = STEP_TICKS[voice]
        return {onset // unit: velocity for onset, _, _, velocity, _ in track}

    def test_1_every_repeat_is_unique(self):
        for voice, passes in PASSES.items():
            at = self.velocities_by_step(voice)
            patterns = [tuple(at.get(i + LAYER * p, 0) for i in range(LAYER))
                        for p in range(passes)]
            self.assertEqual(len(patterns), passes, voice)
            self.assertEqual(len(set(patterns)), passes,
                             f'{voice} repeats a pass')

    def test_1b_it_is_the_same_rhythm_turned(self):
        """Each pass is the first one turned: the same figure, entered at another place,
        by TURNS[voice] steps more each pass (5 = 16 mod 5 ... the residues of one modulus
        moved up by one), not a new rhythm."""
        for voice, passes in PASSES.items():
            at = self.velocities_by_step(voice)
            attacks = [[1 if i + LAYER * p in at else 0 for i in range(LAYER)]
                       for p in range(passes)]
            for p, attack in enumerate(attacks):
                turned = attacks[0][-(TURNS[voice] * p) % LAYER:] + \
                    attacks[0][:-(TURNS[voice] * p) % LAYER]
                self.assertEqual(attack, turned, f"{voice}'s pass {p + 1} is not its first, turned")

    def test_2_every_voice_expresses_the_entire_velocity_profile(self):
        table = sorted(int(v) for v in
                       self.stdout.split('velocity table, shared by every voice: ')[1]
                       .splitlines()[0].split())
        self.assertEqual(len(table), 4)
        for voice in PASSES:
            used = sorted(set(self.velocities_by_step(voice).values()))
            self.assertEqual(used, table,
                             f'{voice} is missing {sorted(set(table) - set(used))}')

    def test_3_the_variation_is_exactly_the_parity_duration(self):
        for voice, passes in PASSES.items():
            at = self.velocities_by_step(voice)
            last_step = max(at) + 1
            self.assertLessEqual(last_step, passes * LAYER, voice)
            self.assertEqual(passes * LAYER * STEP_TICKS[voice], PARITY_TICKS, voice)
            # and the variation does not close sooner than that, which would mean
            # something repeats inside the parity span
            patterns = [tuple(at.get(i + LAYER * p, 0) for i in range(LAYER))
                        for p in range(passes)]
            for shorter in range(1, passes):
                if passes % shorter:
                    continue
                self.assertNotEqual(patterns, patterns[:shorter] * (passes // shorter),
                                    f'{voice} closes after {shorter} pass(es), '
                                    f'not the {passes} parity costs')


class TheWeatherIsWhatMakesRequirementTwoPossible(unittest.TestCase):

    def test_the_derived_weather_satisfies_it(self):
        """The piece's two voices meet every combination under the densest half of each
        modulus's residues itself, so the rule derives it. (dois_35-57's Psappha line B
        moved the mod-8 accent to 8@5; dois_34's blind choice left B two velocities short.)"""
        with tempfile.TemporaryDirectory() as tmp:
            result = run(project_copy(tmp))
            self.assertIn('mod8 = 8@1|8@3|8@4|8@6, mod5 = 5@1|5@3', result.stdout)
            self.assertIn('A 4/4, D 4/4', result.stdout)


if __name__ == '__main__':
    unittest.main()


class ParityIsTheMinimum(unittest.TestCase):
    """What varies the passes must reach parity at the EARLIEST moment possible, not later.

    The author's wording: *"the accent sieves should achieve the exact minimum duration
    for all voices to achieve parity... and by parity I mean that voices of different
    durations (because of base durational values of rhythms) end at the exact same
    time."*

    Three separate claims hide in that, and each is tested here:

      1. the parity point is the SMALLEST tick count at which every voice ends together;
      2. every voice's statement is exactly that long — not a multiple of it;
      3. each voice's turn closes exactly there: after its last pass the next would be
         the first again, and no earlier pass is (since dois_59 the turn, not a moving
         accent, varies the passes; until then this held the accent's modulus).

    `compose.parity_point` computes an LCM, which is minimal by construction, and
    `require_first_parity` asserts the voices land on it. Neither of those would notice
    if the definition itself drifted — if the LCM were replaced by some multiple, or the
    turn chosen loosely. These tests pin the definition, not the arithmetic.
    """

    def setUp(self):
        import math
        import sys
        sys.path.insert(0, str(PROJECT))
        import compose
        from sieve import build_binary, voice_configs
        self.math = math
        base, layers = {}, {}
        for cfg in voice_configs():
            binary, period = build_binary(cfg, base)
            base[cfg['name']], layers[cfg['name']] = binary, period
        self.base, self.layers = base, layers
        self.units = {c['name']: compose.get_step_ticks(c)
                      for c in voice_configs()}
        self.raw = {n: layers[n] * self.units[n] for n in layers}
        self.parity = math.lcm(*self.raw.values())
        self.addCleanup(sys.path.remove, str(PROJECT))

    def test_1_no_shorter_duration_lets_every_voice_end_together(self):
        """Brute force, not an LCM: check every tick count below the parity point."""
        self.assertEqual(self.parity, PARITY_TICKS)
        earlier = [t for t in range(1, self.parity)
                   if all(t % raw == 0 for raw in self.raw.values())]
        self.assertEqual(earlier, [], 'a shorter shared ending exists')
        # and it IS an ending for every voice, not merely the smallest candidate
        for name, raw in self.raw.items():
            self.assertEqual(self.parity % raw, 0, name)

    def test_2_each_accent_profile_is_exactly_that_long(self):
        for voice, passes in PASSES.items():
            ticks = passes * LAYER * STEP_TICKS[voice]
            self.assertEqual(ticks, self.parity,
                             f'{voice} runs {ticks} ticks, parity is {self.parity}')

    def test_3_the_turn_closes_exactly_at_parity(self):
        import numpy as np
        from sieve import turn_shift
        for voice, layer in self.layers.items():
            passes = self.parity // self.raw[voice]
            shift = turn_shift(layer, passes, voice)
            home = [k for k in range(1, passes + 1)
                    if np.array_equal(np.roll(self.base[voice], shift * k), self.base[voice])]
            self.assertEqual(home[:1], [passes],
                             f'{voice} turns home after {home[:1]} pass(es), not its {passes}')

    def test_4_the_weather_never_extends_the_profile(self):
        """A weather accent whose period did not divide the layer would push past it."""
        from accents import derive_weather
        from sieve import true_period
        import config
        weather = config.WEATHER or derive_weather(
            self.base, config.INSTRUMENT_CONFIGS[0]['sieve'], self.layers, self.base)
        for label, expression in weather.items():
            period = true_period(expression, quiet=True)
            for voice, layer in self.layers.items():
                self.assertEqual(layer % period, 0,
                                 f'{label} (period {period}) does not divide '
                                 f"{voice}'s {layer}-step layer")
