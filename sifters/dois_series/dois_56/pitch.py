"""How a step becomes a note: the sieve as a scale, walked by chance, as Xenakis did.

Xenakis kept two acts apart: a sieve is a scale outside time, and a separate procedure
orders it in time. Both come from him here.

THE SCALE. As in his late works, the unit is the semitone and the scale is not folded at
the octave: a voice's notes are the steps of its sieve laid out upward from its drum, one
period long (40 semitones for psappha, 3 1/3 octaves), or as far as the keyboard allows.
The scale starts on the MIDI key nearest the drum, so key `root + n` is n semitones above
it and Ableton names the notes by the drum. Since dois_53 the presets do not play the keys
as pitch (tracking off: the drum keeps its pitch); the key moves the filter, a semitone
per semitone, so the walk is heard as timbre (serum.py).

THE ORDER is his random walk on a sieve (Jonchaies): each stroke moves to a neighbouring
note of the scale, up or down by chance, bouncing off its ends (his elastic barrier), the
walk setting out from the middle note (from the lowest, it could only rise at first, and
leaned upward: over 500 rolls its last pass sat 5 notes above its first, against 0.2). The chance is fixed: seeded by the voice's own
rhythm and PITCH_WALK_SEED, so a render is always the same, and another seed is another
walk. Where a voice comes from another, it reads that voice's walk, as heard:

    the base sieve (A)     walks its own 27 notes
    a complement (B)       walks the 13 notes A leaves out, by a chance of its own
    a shift (C)            plays its source's walk shifted: B's, a stroke early
    a unit (D)             walks A's notes by a chance of its own: the metabola changes
                           the unit, so its chance adds the units' ratio to the roll
                           (until dois_56 it read A's walk stroke by stroke, and with more
                           strokes than A it wrapped: three of its passes repeated three)
    a retrograde plays its source's walk backwards, an augmentation slower; wherever a
    voice's source is silent at the step its note comes from (a complement, part of a
    union), the voice walks on its own.

A note is a degree, the sieve step it sounds (0 to P-1); its key is the voice's root plus
the degree.
"""
import hashlib
import math
import random

import config
from midi import ticks_per_quarter, unit_in_quarters
from sieve import shift_amount, sources_of

MIDI_KEYS = 128
MIDI0_HZ = 8.175798915643707          # MIDI note 0, from which keys are counted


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
    """P, the period of the sieve a voice descends from: its scale's span in semitones."""
    return note_layers[base_of(cfg)['name']]


def drum_hz(binary, step_seconds):
    """A voice's drum: its attack rate, KIT_OCTAVES_UP octaves up (its tempo heard as
    pitch), and the bottom of its scale."""
    return int(sum(binary)) / (len(binary) * step_seconds) * 2 ** config.KIT_OCTAVES_UP


def root_key(hz):
    """The MIDI key nearest a drum, where its scale starts; a drum below or above the
    keyboard starts it at the keyboard's end (the keys only move the filter)."""
    return min(MIDI_KEYS - 1, max(0, round(12 * math.log2(hz / MIDI0_HZ))))


def roots(base_binaries, units):
    """{voice: root key}, from each voice's drum."""
    seconds_per_tick = 60 / (config.TEMPO_BPM * ticks_per_quarter())
    return {cfg['name']: root_key(drum_hz(base_binaries[cfg['name']],
                                          units[cfg['name']] * seconds_per_tick))
            for cfg in config.INSTRUMENT_CONFIGS}


def reach(note_layers, keys):
    """How many degrees a scale may use: one period, or as far as the keyboard allows
    above the highest drum (the keyboard is the barrier), the same for every voice."""
    return min(min(scale_steps(c, note_layers) for c in config.INSTRUMENT_CONFIGS),
               MIDI_KEYS - max(keys.values()))


def unit_ratio(cfg):
    """A voice's unit over its base sieve's: 1 for every voice but a unit metabola's."""
    return unit_in_quarters(cfg) / unit_in_quarters(base_of(cfg))


def seed(binary, ratio=1):
    """The walk's chance, fixed by the voice's rhythm and PITCH_WALK_SEED, and by its
    unit where that differs from its base sieve's (a unit metabola rolls its own)."""
    text = f"{config.PITCH_WALK_SEED} {''.join(str(int(x)) for x in binary)}"
    if ratio != 1:
        text += f" x{ratio}"
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], 'big')


def walk(scale, strokes, rng):
    """Degrees for `strokes` strokes: from the middle note of `scale` (sorted; the lower
    of two), one note up or down each time by a fair coin, bouncing off the ends."""
    at, out = (len(scale) - 1) // 2, []
    for stroke in range(strokes):
        if stroke and len(scale) > 1:
            at += 1 if rng.random() < 0.5 else -1
            if at < 0 or at >= len(scale):
                at -= 2 * (1 if at >= len(scale) else -1)
        out.append(scale[at])
    return out


def read_back(cfg, step, span):
    """Where, in its first source's statement (`span` steps), a voice's note at `step`
    comes from; None for an augmentation's off-beat."""
    relationship = cfg['relationship']
    if relationship == 'shift':
        return (step - shift_amount(cfg, config.INSTRUMENT_CONFIGS)) % span
    if relationship == 'retrograde':
        return (span - 1 - step) % span
    if relationship == 'augmentation':
        return step // cfg['factor'] % span if step % cfg['factor'] == 0 else None
    if relationship == 'unit':
        return None                      # another unit: no stroke of the source is its own
    return step % span


def degrees(velocities, note_layers, base_binaries, keys):
    """{voice: {step: degree}} for every sounding step of every voice's statement
    (`velocities` {voice: its statement's velocities}, 0 where it rests)."""
    limit = reach(note_layers, keys)
    found = {}
    for cfg in config.INSTRUMENT_CONFIGS:
        name = cfg['name']
        sounding = [step for step, v in enumerate(velocities[name]) if v]
        mine = {}
        if 'sieve' not in cfg:
            source = sources_of(cfg)[0]
            theirs, span = found[source], len(velocities[source])
            for step in sounding:
                at = read_back(cfg, step, span)
                if at is not None and at in theirs:
                    mine[step] = theirs[at]
        own = [step for step in sounding if step not in mine]
        if own:
            period = scale_steps(cfg, note_layers)
            scale = sorted({source_step(cfg, step, note_layers) % period for step in own}
                           & set(range(limit)))
            if not scale:
                raise ValueError(f"voice {name}: none of its sieve's steps fits on the "
                                 f"keyboard above its drum. Nothing was written.")
            rng = random.Random(seed(base_binaries[name], unit_ratio(cfg)))
            mine.update(zip(own, walk(scale, len(own), rng)))
        found[name] = mine
    return found


def check_scale(note_layers, keys):
    """What the scale needs, checked before anything is written. Returns what it is."""
    value = config.PITCH_WALK_SEED
    if type(value) is not int:
        raise ValueError(f"PITCH_WALK_SEED must be a whole number, got {value!r}. Nothing "
                         f"was written.")
    for name, key in keys.items():
        if not 0 <= key < MIDI_KEYS:
            raise ValueError(f"voice {name}: its drum is off the keyboard (key {key}). "
                             f"Nothing was written.")
    limit = reach(note_layers, keys)
    if limit < 2:
        raise ValueError(f"the drums sit too high for a scale above them (key "
                         f"{max(keys.values())}). Nothing was written.")
    return (f"the sieve in semitones from each drum, {limit} of them "
            f"({', '.join(f'{n} from key {k}' for n, k in keys.items())}), "
            f"walked by chance (seed {value})")
