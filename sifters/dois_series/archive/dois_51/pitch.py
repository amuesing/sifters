"""How a step becomes a note: the sieve as a scale, its period spanning an octave.

Xenakis's sieves were scales before they were rhythms: one rule says which steps of time
sound and which steps of pitch exist. Here each voice's octave is cut into the period of
the sieve it descends from (40 steps for psappha, 30 cents each), and a note sounds the
step of the octave that its step of time descends from:

    key = source step mod P        key 0 is the voice's drum (serum.py), key n is n steps up

So each voice plays its sieve's own steps, and the relationships are heard in pitch:

    the base sieve (A)     its own steps: the 27 of 40 its sieve keeps
    a complement (B)       keeps the step: exactly the 13 that A leaves out
    a shift (C)            reads back by its distance: A's line, 13 steps later, so where
                           the two meet they sound 13 steps apart, 390 cents, close to a
                           pure major third (27 steps, 810 cents, where the octave wraps)
    an intersection (D)    keeps the step: only the steps A and C share
    a retrograde reflects, an augmentation divides; a voice made of several follows the
    first.

Every voice climbs its scale once a period and starts again at the bottom. The one choice
is how far the period reaches, PITCH_PERIOD_CENTS: an octave. The scale travels inside
every preset as a tuning file (serum.py); measured in Serum, key k lands exactly
k x 1200/P cents above key 0.
"""
import config
from sieve import shift_amount, sources_of

MIDI_KEYS = 128
CENTS_REFERENCE_HZ = 8.1757989156437073336     # MIDI note 0: where a tuning file counts from


def base_of(cfg):
    """The voice with a sieve of its own that `cfg` descends from, by first sources."""
    by_name = {c['name']: c for c in config.INSTRUMENT_CONFIGS}
    while 'sieve' not in cfg:
        cfg = by_name[sources_of(cfg)[0]]
    return cfg


def source_step(cfg, step, note_layers):
    """The step of the base sieve a voice's note at `step` descends from.

    A shift reads back by its distance, a retrograde reflects, an augmentation divides.
    A complement, intersection or union keeps the step (following its FIRST source).
    """
    by_name = {c['name']: c for c in config.INSTRUMENT_CONFIGS}
    current, at = cfg, step
    while 'sieve' not in current:
        source = by_name[sources_of(current)[0]]
        relationship = current['relationship']
        if relationship == 'shift':
            at -= shift_amount(current, config.INSTRUMENT_CONFIGS)
        elif relationship == 'retrograde':
            at = note_layers[source['name']] - 1 - at
        elif relationship == 'augmentation':
            at //= current['factor']
        current = source
    return at


def scale_steps(cfg, note_layers):
    """P, a voice's steps to the octave: the period of the sieve it descends from."""
    return note_layers[base_of(cfg)['name']]


def key_at(cfg, note_layers):
    """The key each step of a voice sounds."""
    period = scale_steps(cfg, note_layers)
    return lambda step: source_step(cfg, step, note_layers) % period


def check_scale(note_layers):
    """What the scale needs, checked before anything is written. Returns what it is."""
    cents = config.PITCH_PERIOD_CENTS
    if isinstance(cents, bool) or not isinstance(cents, (int, float)) or not cents > 0:
        raise ValueError(f"PITCH_PERIOD_CENTS must be a positive number of cents, got "
                         f"{cents!r}. Nothing was written.")
    reads = []
    for cfg in config.INSTRUMENT_CONFIGS:
        period = scale_steps(cfg, note_layers)
        if period > MIDI_KEYS:
            raise ValueError(f"voice {cfg['name']}: the sieve it descends from has a "
                             f"{period}-step period, and MIDI has {MIDI_KEYS} keys, so its "
                             f"scale cannot be played. Nothing was written.")
        offset = source_step(cfg, 0, note_layers)
        reads.append(cfg['name'] if offset == 0 else f"{cfg['name']} {-offset} steps later")
    periods = sorted({scale_steps(c, note_layers) for c in config.INSTRUMENT_CONFIGS})
    return (" and ".join(f"{p} steps to {cents:g} cents ({cents / p:g} a step)" for p in periods)
            + f"; read at the step each note descends from: {', '.join(reads)}")


def tuning_name(period):
    """What Serum shows for the scale (Global > TUN FILE)."""
    return f"{config.TITLE} {period} steps"


def tun_bytes(period):
    """The scale as an AnaMark .tun (User Guide p. 320): every key in cents above MIDI note
    0's 8.1758 Hz, key k at k x PITCH_PERIOD_CENTS / P. Serum reads [Exact Tuning]
    (measured: given both, its values win over [Tuning]'s whole cents), and the preset's
    OCT/SEM/FINE move key 0 up to the voice's drum."""
    step = config.PITCH_PERIOD_CENTS / period
    lines = [f"; {tuning_name(period)}: the sieve's period across "
             f"{config.PITCH_PERIOD_CENTS:g} cents",
             "; Written by sifters. Key 0 is the voice's drum, set by its preset.",
             "",
             "[Tuning]"]
    lines += [f"note {k}={round(k * step)}" for k in range(MIDI_KEYS)]
    lines += ["", "[Exact Tuning]", f"BaseFreq={CENTS_REFERENCE_HZ:.16f}"]
    lines += [f"note {k}={k * step:.6f}" for k in range(MIDI_KEYS)]
    return ("\n".join(lines) + "\n").encode('ascii')
