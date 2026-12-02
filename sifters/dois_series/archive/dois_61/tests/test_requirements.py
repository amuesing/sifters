"""The three things the author asked for, asserted from the rendered MIDI.

  1. every repeat of every voice is UNIQUE, while it is still the same rhythm;
  2. the ENTIRE velocity profile is expressed — every level, in every voice;
  3. what makes the repeats differ lasts EXACTLY as long as the voices need to end
     together. Not longer, not shorter.

Requirements 1 and 3 have been enforced since dois_27 and dois_32, requirement 2 since
dois_35. Until dois_59 a moving accent made the repeats differ over a rhythm that
repeated exactly; since then the turn does: each statement is the sieve entered at
another of its steps, under a weather that lies the same way under all of them. Since
dois_61 the form is the sieve's table: each voice states the sieve once from every one of
its steps, so requirement 3 reads: both voices end together, each having played every
turn exactly once (one more would repeat a turn, one fewer would leave one out).
"""
import tempfile
import unittest

from test_engine import PROJECT, project_copy, psappha_plans, run, statement_steps, voice_track

PARITY_TICKS = 24000                     # the raw rhythms' first meeting: 8 against 5
PIECE_TICKS = 168600                     # the table: 27 statements of 4,800, 13 of 3,000
STEP_TICKS = {'A': 120, 'B': 75}         # each voice's own step (its drum, its walk)
PASSES = {'A': 5, 'B': 8}                # passes to parity: the modulus each voice turns
LAYER = 40
STATEMENTS = 40                          # one per step of the sieve


class TheThreeRequirements(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        root = project_copy(cls.tmp.name)
        result = run(root)
        assert result.returncode == 0, result.stderr
        cls.root, cls.stdout = root, result.stdout
        cls.plans = psappha_plans()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def velocities_by_step(self, voice):
        track = voice_track(self.root / 'mid' / 'dois_61.mid', voice)
        return {step: velocity for step, (_, velocity) in
                statement_steps(track, self.plans[voice]).items()}

    def statements(self, voice):
        at = self.velocities_by_step(voice)
        return [tuple(at.get(i + LAYER * p, 0) for i in range(LAYER)) for p in range(STATEMENTS)]

    def test_1_every_repeat_is_unique(self):
        for voice in PASSES:
            patterns = self.statements(voice)
            self.assertEqual(len(set(patterns)), STATEMENTS, f'{voice} repeats a statement')

    def test_1b_it_is_the_same_rhythm_turned(self):
        """Each statement is the first one turned, by the turn its place in the table gives
        it: the same figure, entered at another step, not a new rhythm."""
        for voice in PASSES:
            attacks = [[1 if v else 0 for v in pattern] for pattern in self.statements(voice)]
            for p, (attack, (turn, _)) in enumerate(zip(attacks, self.plans[voice])):
                turned = attacks[0][-turn % LAYER:] + attacks[0][:-turn % LAYER]
                self.assertEqual(attack, turned,
                                 f"{voice}'s statement {p + 1} is not its first, turned {turn}")
            self.assertEqual(sorted(turn for turn, _ in self.plans[voice]), list(range(LAYER)))

    def test_2_every_voice_expresses_the_entire_velocity_profile(self):
        table = sorted(int(v) for v in
                       self.stdout.split('velocity table, shared by every voice: ')[1]
                       .splitlines()[0].split())
        self.assertEqual(len(table), 4)
        for voice in PASSES:
            used = sorted(set(self.velocities_by_step(voice).values()))
            self.assertEqual(used, table,
                             f'{voice} is missing {sorted(set(table) - set(used))}')
            for p, pattern in enumerate(self.statements(voice)):    # in every statement
                self.assertEqual(sorted(set(pattern) - {0}), table, (voice, p + 1))

    def test_3_the_variation_lasts_exactly_as_long_as_the_piece(self):
        for voice in PASSES:
            at = self.velocities_by_step(voice)
            self.assertLessEqual(max(at) + 1, STATEMENTS * LAYER, voice)
            track = voice_track(self.root / 'mid' / 'dois_61.mid', voice)
            self.assertLessEqual(max(o + d for o, d, *_ in track), PIECE_TICKS, voice)
            self.assertEqual(sum(LAYER * unit for _, unit in self.plans[voice]), PIECE_TICKS)
            # and it does not close sooner: no run of statements comes round again
            patterns = self.statements(voice)
            for shorter in range(1, STATEMENTS):
                if STATEMENTS % shorter == 0:
                    self.assertNotEqual(patterns, patterns[:shorter] * (STATEMENTS // shorter),
                                        f'{voice} closes after {shorter} statement(s)')


class TheWeatherIsWhatMakesRequirementTwoPossible(unittest.TestCase):

    def test_the_derived_weather_satisfies_it(self):
        """The piece's two voices meet every combination under the densest half of each
        modulus's residues itself, so the rule derives it. (dois_35-57's Psappha line B
        moved the mod-8 accent to 8@5; dois_34's blind choice left B two velocities short.)"""
        with tempfile.TemporaryDirectory() as tmp:
            result = run(project_copy(tmp))
            self.assertIn('mod8 = 8@1|8@3|8@4|8@6, mod5 = 5@1|5@3', result.stdout)
            self.assertIn('A 4/4, B 4/4', result.stdout)


if __name__ == '__main__':
    unittest.main()


class ParityIsTheMinimum(unittest.TestCase):
    """What varies the passes must reach parity at the EARLIEST moment possible, not later.
    (Since dois_61 parity no longer ends the piece; it still gives each voice the modulus
    its statements turn within a row or column of the table, so its definition is pinned.)

    The author's wording: *"the accent sieves should achieve the exact minimum duration
    for all voices to achieve parity... and by parity I mean that voices of different
    durations (because of base durational values of rhythms) end at the exact same
    time."*

    Three separate claims hide in that, and each is tested here:

      1. the parity point is the SMALLEST tick count at which every voice ends together;
      2. every voice's statement is exactly that long — not a multiple of it;
      3. each voice's turn closes exactly there: after its last pass the next would be
         the first again, and no earlier pass is (since dois_61 the turn, not a moving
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
        # The voices that state the rhythm; the shadows ('form') hear the table they make.
        stating = [c for c in voice_configs() if c.get('relationship') != 'form']
        for cfg in voice_configs():
            binary, period = build_binary(cfg, base)
            if cfg in stating:
                base[cfg['name']], layers[cfg['name']] = binary, period
            else:
                base[cfg['name']] = binary
        self.base, self.layers = base, layers
        self.units = {c['name']: compose.get_step_ticks(c) for c in stating}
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
