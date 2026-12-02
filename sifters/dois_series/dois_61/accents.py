"""The weather, and the velocity each note is given."""
import itertools
import math
from fractions import Fraction

import numpy as np

import config
from sieve import evaluate, sieve_moduli

WEATHER_SEARCH_LIMIT = 500_000      # whole weathers derive_weather tries before cutting


def duplicate_passes(velocities, note_layer):
    """Which pairs of a voice's passes came out identical (Principle III): empty when
    every restatement differs."""
    count = len(velocities) // note_layer
    passes = [tuple(velocities[i * note_layer:(i + 1) * note_layer]) for i in range(count)]
    return [(i + 1, j + 1) for i in range(count) for j in range(i + 1, count)
            if passes[i] == passes[j]]


def states_met(rhythm, firing, labels):
    """How many of the weather's on/off combinations a voice's attacks meet, over its
    whole statement (`rhythm`: every pass, each with its turn)."""
    return len({tuple(bool(firing[label][step]) for label in labels)
                for step in np.flatnonzero(rhythm)})


def derive_weather(base_binaries, expression, note_layers, rhythms):
    """The shared accent field, read off the sieve: one accent per modulus it uses.

    For modulus m, the half of the residues the sieve's attacks FAVOUR (densest first,
    ties to the lower residue): the sieve's own bias, made audible. Among those choices
    only weathers under which every voice meets every on/off combination qualify, so the
    whole velocity profile can sound in every voice (`rhythms`: each voice's whole
    statement); of those, the one the sieve favours most across all moduli at once. If
    none qualifies the run is refused.

    Each accent's period is its modulus, which divides the note layer, so the weather
    is STATIC: it lies the same way under every pass, and the sieve turns over it.
    """
    moduli = sieve_moduli(expression)
    first = next(iter(base_binaries.values()))
    for m in moduli:
        for name, period in note_layers.items():
            if period % m:
                raise ValueError(
                    f"the sieve is written in modulus {m} but voice {name} closes on "
                    f"{period} steps, which {m} does not divide, so an accent on {m} "
                    f"would not be static. Give WEATHER explicitly for this sieve.")

    choices, counts = {}, {}
    for m in moduli:
        counts[m] = {r: int(first[r::m].sum()) for r in range(m)}
        choices[m] = sorted(itertools.combinations(range(m), max(1, m // 2)),
                            key=lambda rs: (-sum(counts[m][r] for r in rs), rs))

    labels = [f'mod{m}' for m in moduli]
    full = 1 << len(labels)                  # every on/off combination

    def expressions(pick):
        return {f'mod{m}': "|".join(f"{m}@{r}" for r in rs) for m, rs in zip(moduli, pick)}

    def reach(pick):
        found = {}
        for name, rhythm in rhythms.items():
            firing = {label: evaluate(expr, len(rhythm))
                      for label, expr in expressions(pick).items()}
            found[name] = states_met(rhythm, firing, labels)
        return found

    def favour(pick):
        return (-sum(counts[m][r] for m, rs in zip(moduli, pick) for r in rs), pick)

    # Large moduli have too many half-sized choices to try (two moduli of 20 give 34
    # billion); then each keeps only its densest few, and a refusal says so.
    total = math.prod(len(choices[m]) for m in moduli)
    bounded = total > WEATHER_SEARCH_LIMIT
    if bounded:
        keep = max(1, int(WEATHER_SEARCH_LIMIT ** (1 / len(moduli))))
        choices = {m: ranked[:keep] for m, ranked in choices.items()}
    for pick in sorted(itertools.product(*(choices[m] for m in moduli)), key=favour):
        if all(got == full for got in reach(pick).values()):
            return expressions(pick)

    densest = tuple(choices[m][0] for m in moduli)
    short = {name: f"{got}/{full}" for name, got in reach(densest).items() if got < full}
    searched = (f"the densest {keep} half-sized choice(s) per modulus — the full set "
                f"is {total:,}, too many to try, so this is NOT a proof" if bounded
                else f"every half-sized choice per modulus, {total:,} in all")
    raise ValueError(
        f"no weather lets every voice's attacks meet every on/off combination of the "
        f"accents, so the whole velocity profile cannot sound in every voice. Searched "
        f"{searched}. Under the densest weather these voices can reach only: "
        f"{short}. Name a WEATHER in config.py that does, or change the sieve or the "
        f"voices. Nothing was written.")


def create_accent_binaries(accent_dict, span):
    """Accent masks across the voice's FULL span."""
    return {label: evaluate(pattern, span) for label, pattern in accent_dict.items()}


def levels_from_weights(weights):
    """Every accent state ranked by summed rarity, velocities spaced evenly across it.

    Exact fractions, never floats: check.py rebuilds this table independently, and
    floats once ordered two near-equal states differently on an 11x3 sieve.
    """
    states = range(1 << len(weights))
    by_rarity = sorted(states, key=lambda code: (
        sum((w for bit, w in enumerate(weights) if code >> bit & 1), Fraction(0)), code))
    reach = config.MAX_VELOCITY - config.MIN_VELOCITY
    return {code: round(config.MIN_VELOCITY + Fraction(reach * rank, len(by_rarity) - 1))
            for rank, code in enumerate(by_rarity)}


def shared_velocity_levels(fields):
    """ONE velocity table for the whole piece, so a state means one velocity everywhere.
    `fields` {voice: {accent: its mask across the voice's span}}."""
    orders = {tuple(bins) for bins in fields.values()}
    if len(orders) != 1:
        raise ValueError(f"voices order the weather differently ({orders}); one "
                         f"table cannot mean the same thing in each")

    def rarity(arr):
        return Fraction(len(arr) - int(arr.sum()), len(arr))

    weights = []
    for label in orders.pop():
        seen = {rarity(fields[name][label]) for name in fields}
        if len(seen) != 1:
            raise ValueError(f"weather accent {label!r} has different densities per voice "
                             f"({seen}); it is not static and cannot be shared")
        weights.append(seen.pop())
    return levels_from_weights(weights)


def step_velocities(binary, accent_binaries, levels):
    """A velocity for every sounding step, zero where the voice is silent. It depends on
    which accents fire (the STATE) and never on pitch."""
    binary = np.asarray(binary)
    n = len(binary)
    for label, arr in accent_binaries.items():
        if len(arr) != n:
            raise RuntimeError(f"accent {label!r} has {len(arr)} steps, voice has {n}")
    code = np.zeros(n, dtype=int)
    for bit, arr in enumerate(accent_binaries.values()):
        code += (1 << bit) * arr.astype(int)
    on = binary.astype(bool)
    velocities = np.zeros(n, dtype=int)
    velocities[on] = [levels[c] for c in code[on]]
    return velocities


def velocities_of(field, levels):
    """A voice's velocities, given its accent field and the piece's shared table."""
    return step_velocities(field['rhythm'], field['accents'], levels)


def notes_for_steps(velocities, note_at):
    """Which note sounds at each step. Velocities are never below 1, so a non-zero
    velocity is exactly a sounding step."""
    return [[note_at(step)] if velocity else [] for step, velocity in enumerate(velocities)]
