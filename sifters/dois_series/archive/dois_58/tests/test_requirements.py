"""The three things the author asked for, asserted from the rendered MIDI.

  1. every repeat of every voice has a UNIQUE velocity pattern, even where its rhythm
     and its pitches repeat exactly;
  2. the ENTIRE velocity profile is expressed — all eight levels, in every voice;
  3. the accent profile lasts EXACTLY as long as that voice needs to reach parity with
     the others. Not longer, not shorter.

Requirements 1 and 3 have been enforced since dois_27 and dois_32. Requirement 2 is new
in dois_35: until then the weather was chosen one modulus at a time, which left B unable
to reach two of the eight velocities no matter what the span accent did.
"""
import tempfile
import unittest

from test_engine import B_VOICE, PROJECT, project_copy, run, voice_track, with_voices

PARITY_TICKS = 24000                     # 25 s since dois_54: the moduli, 8 against 5
STEP_TICKS = {'A': 120, 'D': 75}
PASSES = {'A': 5, 'D': 8}               # the moduli, 8 against 5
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
        track = voice_track(self.root / 'mid' / 'dois_58.mid', voice)
        unit = STEP_TICKS[voice]
        return {onset // unit: velocity for onset, _, _, velocity, _ in track}

    def test_1_every_repeat_has_a_unique_velocity_pattern(self):
        for voice, passes in PASSES.items():
            at = self.velocities_by_step(voice)
            patterns = [tuple(at.get(i + LAYER * p, 0) for i in range(LAYER))
                        for p in range(passes)]
            self.assertEqual(len(patterns), passes, voice)
            self.assertEqual(len(set(patterns)), passes,
                             f'{voice} repeats a velocity pattern')

    def test_1b_the_rhythm_really_does_repeat_underneath(self):
        """Otherwise requirement 1 would be trivially satisfied by a changing rhythm."""
        for voice, passes in PASSES.items():
            at = self.velocities_by_step(voice)
            attacks = [tuple(sorted(i for i in range(LAYER) if i + LAYER * p in at))
                       for p in range(passes)]
            self.assertEqual(len(set(attacks)), 1,
                             f"{voice}'s rhythm is not identical on every pass")

    def test_2_every_voice_expresses_the_entire_velocity_profile(self):
        table = sorted(int(v) for v in
                       self.stdout.split('velocity table, shared by every voice: ')[1]
                       .splitlines()[0].split())
        self.assertEqual(len(table), 8)
        for voice in PASSES:
            used = sorted(set(self.velocities_by_step(voice).values()))
            self.assertEqual(used, table,
                             f'{voice} is missing {sorted(set(table) - set(used))}')

    def test_3_the_accent_profile_is_exactly_the_parity_duration(self):
        for voice, passes in PASSES.items():
            at = self.velocities_by_step(voice)
            span_steps = max(at) + 1
            self.assertLessEqual(span_steps, passes * LAYER, voice)
            self.assertEqual(passes * LAYER * STEP_TICKS[voice], PARITY_TICKS, voice)
            # and the profile does not close sooner than that, which would mean the
            # accents repeat inside the parity span
            patterns = [tuple(at.get(i + LAYER * p, 0) for i in range(LAYER))
                        for p in range(passes)]
            for shorter in range(1, passes):
                if passes % shorter:
                    continue
                self.assertNotEqual(patterns, patterns[:shorter] * (passes // shorter),
                                    f'{voice} closes after {shorter} pass(es), '
                                    f'not the {passes} parity costs')


class TheWeatherIsWhatMakesRequirementTwoPossible(unittest.TestCase):

    BLIND = {'mod8': '8@1|8@3|8@4|8@6', 'mod5': '5@1|5@3'}

    def test_the_blind_choice_of_dois_34_could_not_satisfy_it(self):
        """Pin the weather dois_34 derived, the densest half per modulus, and B falls two
        velocities short.

        This is the test that gives dois_35 its reason to exist. If the densest half
        per modulus had been good enough, this would pass with eight. The piece has had
        no B since dois_58, so B is put back here.
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = with_voices(project_copy(tmp, weather=self.BLIND), B_VOICE)
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stderr)
            used = {v: len(set(
                velocity for _, _, _, velocity, _ in
                voice_track(root / 'mid' / 'dois_58.mid', v)))
                for v in 'ADB'}
            self.assertEqual(used['B'], 6, 'B should be short under the blind weather')
            self.assertEqual([used['A'], used['D']], [8, 8])

    def test_the_derived_weather_satisfies_it(self):
        """With B, the rule moves the mod-8 accent from 8@6 to 8@5, as dois_35-57 had it.
        dois_58's two voices meet every combination under the densest half itself, so
        the rule now derives dois_34's weather."""
        with tempfile.TemporaryDirectory() as tmp:
            result = run(with_voices(project_copy(tmp), B_VOICE))
            self.assertIn('mod8 = 8@1|8@3|8@4|8@5, mod5 = 5@1|5@3', result.stdout)
            self.assertIn('A 8/8, D 8/8, B 8/8', result.stdout)
        with tempfile.TemporaryDirectory() as tmp:
            result = run(project_copy(tmp))
            self.assertIn('mod8 = 8@1|8@3|8@4|8@6, mod5 = 5@1|5@3', result.stdout)
            self.assertIn('A 8/8, D 8/8', result.stdout)


if __name__ == '__main__':
    unittest.main()


class ParityIsTheMinimum(unittest.TestCase):
    """The accents must reach parity at the EARLIEST moment it is possible, not later.

    The author's wording: *"the accent sieves should achieve the exact minimum duration
    for all voices to achieve parity... and by parity I mean that voices of different
    durations (because of base durational values of rhythms) end at the exact same
    time."*

    Three separate claims hide in that, and each is tested here:

      1. the parity point is the SMALLEST tick count at which every voice ends together;
      2. every voice's accent profile is exactly that long — not a multiple of it;
      3. each voice's span accent uses the SMALLEST modulus that gets it there, since a
         larger one would reach parity too and overshoot on the way. (A voice that
         reaches parity in ONE pass is the exception from dois_36: its smallest is 1,
         an accent that never switches, so it takes its own layer — which still ends
         it after exactly one pass. This piece has no such voice.)

    `compose.parity_point` computes an LCM, which is minimal by construction, and
    `require_first_parity` asserts the voices land on it. Neither of those would notice
    if the definition itself drifted — if the LCM were replaced by some multiple, or the
    modulus chosen loosely. These tests pin the definition, not the arithmetic.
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

    def test_3_the_span_modulus_is_the_smallest_that_reaches_parity(self):
        from accents import required_modulus
        for voice, layer in self.layers.items():
            target = self.parity // self.units[voice]
            chosen = required_modulus(layer, target)
            self.assertIsNotNone(chosen, voice)
            self.assertEqual(self.math.lcm(layer, chosen), target, voice)
            if target == layer:
                # One statement (G): nothing repeats, so no accent has to move. Its third
                # accent takes the whole layer, the only cycle that can be off as well as
                # on without lengthening it (dois_36, tests/test_any_durations.py).
                self.assertEqual(chosen, layer, voice)
                continue
            smaller = [k for k in range(1, chosen)
                       if self.math.lcm(layer, k) == target]
            self.assertEqual(smaller, [],
                             f'{voice} could have used modulus {smaller} instead '
                             f'of {chosen}')

    def test_4_the_weather_never_extends_the_profile(self):
        """A weather accent whose period did not divide the layer would push past it."""
        from accents import derive_weather
        from sieve import true_period
        import config
        weather = config.WEATHER or derive_weather(
            self.base, config.INSTRUMENT_CONFIGS[0]['sieve'], self.layers, quiet=True)
        for label, expression in weather.items():
            period = true_period(expression, quiet=True)
            for voice, layer in self.layers.items():
                self.assertEqual(layer % period, 0,
                                 f'{label} (period {period}) does not divide '
                                 f"{voice}'s {layer}-step layer")
