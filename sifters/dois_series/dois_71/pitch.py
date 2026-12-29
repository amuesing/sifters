"""How a step becomes a note: the sieve as a scale, ordered by the form.

Xenakis kept two acts apart: a sieve is a scale outside time, and a separate procedure
orders it in time. The scale is his; the order, since dois_62, is the form's, and since
dois_63 the form also brings the scale into time.

THE SCALE. As in his late works, the unit is the semitone and the scale is not folded at
the octave: a voice's notes are the steps of its sieve laid out upward from its drum, one
period long (40 semitones for psappha, 3 1/3 octaves), or as far as the keyboard allows.
The scale starts on the MIDI key nearest the drum, so key `root + n` is n semitones above
it and Ableton names the notes by the drum. Since dois_53 the presets do not play the keys
as pitch (tracking off: the drum keeps its pitch); the key moves the filter, a semitone
per semitone, so the order is heard as timbre (serum.py).

THE ORDER (PITCH_ORDER 'form', dois_62) is the form's, after Cage: the whole divided as
each part is. Each voice visits the sieve's table in a fixed order, a statement per cell
(sieve.table_plans): A by rows, B by columns. The stroke cells, in the order the voice's
form visits them, are its notes from the lowest up, and a stroke plays the note of the
sieve step it sounds. So each statement plays the form in small, the same melody entered
at its own step, and a shadow, a step per statement of its source, plays the same order
from far off: the scale climbing once over the piece. No coin, no seed.

THE ARRIVAL (PITCH_ORDER 'arrival', dois_63, Fable 5.2's proposal): the form brings the
scale in as it reaches it. A statement may use only the notes its voice's form has reached
so far, its own cell's included: a stroke plays its own note once that note has arrived,
and otherwise the newest arrival. The notes rise in the order they arrive, so that is the
lower of the two, its own note and the newest: the statement's ceiling. A statement
entering on a rest brings no note. So the first statement plays the lowest note only, and
the last, where every note has arrived, is the first to play the whole melody; a shadow
strikes each new arrival as it comes (its notes are 'form's).

THE CROSSED ARRIVAL (PITCH_ORDER 'crossed', dois_67, Fable 5.2's proposal of 13 December):
each voice keeps its own notes ('form'), but they arrive when its PARTNER's form reaches
them: a note of A's arrives at the tick B begins the slow statement on that note's cell,
and a note of B's when A does. At once, mid-statement: a stroke plays its own note once
that note has arrived, and otherwise the newest arrival, reckoned at the stroke's own
tick. The partner's columns (or rows) bring the notes in rising runs, so each voice's
level rises and falls in waves instead of one climb, and a switch of speed in one voice is
heard in the other: while the partner is fast, nothing arrives. A shadow strikes the note
its source's slow statement brings to the partner: D (B's shadow) the notes A receives, C
the notes B receives.

THE TOLL (SHADOWS 'toll', dois_71, Fable 5.2's proposal of 28 December): a fast statement
brings no note, so there a shadow strikes the last one again (tolled).

Where the table does not apply there is no such order, and THE ORDER is his random walk on a sieve (Jonchaies): each stroke moves to a neighbouring
note of the scale, up or down by chance, bouncing off its ends (his elastic barrier), the
walk setting out from the middle note (from the lowest, it could only rise at first, and
leaned upward: over 500 rolls its last pass sat 5 notes above its first, against 0.2). The chance is fixed: seeded by the voice's own
rhythm and PITCH_WALK_SEED, so a render is always the same, and another seed is another
walk. Every voice walks its sieve's notes by a chance of its own: A its 27, and B, the
same rhythm on another unit, the same 27, its chance adding the units' ratio to the roll.

A note is a degree, a step of the sieve (0 to P-1) in semitones; its key is the voice's
root plus the degree.
"""
import hashlib
import math
import random

import numpy as np

import config
from midi import tempo_bpm, ticks_per_quarter, unit_in_quarters
from sieve import base_of, is_form, voice_configs

MIDI_KEYS = 128
PITCH_ORDERS = ('arrival', 'crossed', 'form', 'walk')    # config.PITCH_ORDER
BY_FORM = ('arrival', 'crossed', 'form')                 # the orders the form gives (the table)
MIDI0_HZ = 8.175798915643707          # MIDI note 0, from which keys are counted


def scale_steps(cfg, note_layers):
    """P, the period of the sieve a voice descends from: its scale's span in semitones."""
    return note_layers[base_of(cfg)['name']]


def kit_octaves(cfg):
    """How many octaves a voice's drum sits above its attack rate: KIT_OCTAVES_UP, and for
    a shadow ('form') SHADOW_OCTAVES_UP more, since its strokes are a whole statement
    apart (A's shadow strikes 40 times slower than A: 1.3 Hz four octaves up)."""
    return config.KIT_OCTAVES_UP + (config.SHADOW_OCTAVES_UP if is_form(cfg) else 0)


def drum_hz(binary, step_seconds, octaves=None):
    """A voice's drum: its attack rate, `octaves` up (KIT_OCTAVES_UP unless given: its tempo
    heard as pitch), and the bottom of its scale."""
    octaves = config.KIT_OCTAVES_UP if octaves is None else octaves
    return int(sum(binary)) / (len(binary) * step_seconds) * 2 ** octaves


def root_key(hz):
    """The MIDI key nearest a drum, where its scale starts; a drum below or above the
    keyboard starts it at the keyboard's end (the keys only move the filter)."""
    return min(MIDI_KEYS - 1, max(0, round(12 * math.log2(hz / MIDI0_HZ))))


def roots(base_binaries, units):
    """{voice: root key}, from each voice's drum."""
    seconds_per_tick = 60 / (tempo_bpm() * ticks_per_quarter())
    return {cfg['name']: root_key(drum_hz(base_binaries[cfg['name']],
                                          units[cfg['name']] * seconds_per_tick,
                                          kit_octaves(cfg)))
            for cfg in voice_configs()}


def reach(note_layers, keys):
    """How many degrees a scale may use: one period, or as far as the keyboard allows
    above the highest drum (the keyboard is the barrier), the same for every voice."""
    return min(min(scale_steps(c, note_layers) for c in voice_configs()),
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


def form_orders(plans):
    """{voice: the cells of the sieve's table in the order its form visits them}: a
    statement's cell is the step it enters the sieve at. A shadow ('form') has its source's
    order. `plans` {voice: [(shift, unit), ...]}, the voices that state the rhythm."""
    found = {}
    for cfg in voice_configs():
        name = cfg['name']
        plan = plans[cfg['derives_from'] if is_form(cfg) else name]
        size = len(plan)
        found[name] = [-shift % size for shift, _ in plan]
    return found


def ordered(binary, order, limit, name):
    """{sieve step: degree} for one voice: the stroke cells in its form's `order` are its
    notes from the lowest up (the sieve's own strokes, in semitones, in reach `limit`)."""
    visited = [int(cell) for cell in order if binary[cell]]
    scale = sorted(visited)
    if scale[-1] >= limit:
        raise ValueError(f"voice {name}: its drum sits too high for its whole scale (the "
                         f"keyboard ends {limit} semitones above the highest drum, and the "
                         f"form orders all {len(scale)} of the sieve's notes, up to "
                         f"{scale[-1]}). Nothing was written.")
    return {cell: scale[rank] for rank, cell in enumerate(visited)}


def arrivals(binary, order, note):
    """The newest note a voice's form has reached at each of its statements, in order
    ('arrival'): the note of the last stroke cell its form has visited, a statement
    entering on a rest adding none; before the first, the lowest note."""
    top, found = min(note.values()), []
    for cell in order:
        if binary[cell]:
            top = note[cell]
        found.append(top)
    return found


def partner_of(name):
    """The other of the two voices that state the rhythm (the table has two); a shadow's,
    its source's partner."""
    walkers = [cfg['name'] for cfg in voice_configs() if not is_form(cfg)]
    by_name = {cfg['name']: cfg for cfg in voice_configs()}
    if is_form(by_name[name]):
        name = by_name[name]['derives_from']
    return next(other for other in walkers if other != name)


def crossed(note, sounding, cells, ticks, partner_cells, partner_ticks, strokes):
    """{step: degree} for one voice under 'crossed': `note` {sieve step: degree} its own
    notes; `sounding` its sounding steps, each sounding the sieve step `cells[step]` at
    tick `ticks[step]`; its partner's statements entering the sieve at `partner_cells`,
    beginning at `partner_ticks`; `strokes` the sieve's binary. A note arrives where the
    partner begins a slow statement (a stroke cell) on its cell."""
    events = [(tick, cell) for tick, cell in zip(partner_ticks, partner_cells) if strokes[cell]]
    arrived, newest, at, found = set(), min(note.values()), 0, {}
    for step in sorted(sounding):
        while at < len(events) and events[at][0] <= ticks[step]:
            arrived.add(events[at][1])
            newest = note[events[at][1]]
            at += 1
        cell = cells[step]
        found[step] = note[cell] if cell in arrived else newest
    return found


def tolled(found, sounding, lowest):
    """A shadow's {step: degree} with its rests filled: each `sounding` step that has no note
    of its own in `found` plays the last one struck, or, before any, the `lowest`."""
    last, filled = lowest, {}
    for step in sorted(sounding):
        last = found.get(step, last)
        filled[step] = last
    return filled


def degrees(velocities, note_layers, base_binaries, keys, heard, orders=None, starts=None):
    """{voice: {step: degree}} for every sounding step of every voice's rhythm
    (`velocities` {voice: its velocities}, 0 where it rests; `heard` {voice: the sieve step
    each of its steps sounds}). A note's degree is the sieve step it sounds; the walk
    orders those steps in time. The scale is the sieve as written: each statement's turn
    is undone before a step is read as a note, so every statement walks the same notes,
    and a shadow's strokes sound the cells they stand for. With `orders` (form_orders,
    where the table applies) the form orders the notes (ordered): each sieve step its one
    note; with 'arrival', never above the newest note its form has reached (arrivals);
    with 'crossed', arriving as its partner's form reaches them (crossed; `starts` {voice:
    each step's start tick}); without, the walk. A shadow's strokes at its source's rests
    (SHADOWS 'toll') play its last note again (tolled)."""
    limit = reach(note_layers, keys)
    found = {}
    for cfg in voice_configs():
        name = cfg['name']
        sounding = [step for step, v in enumerate(velocities[name]) if v]
        period = scale_steps(cfg, note_layers)
        if is_form(cfg):            # the steps that bring a note: the form's strokes
            sounding = [s for s in sounding if base_binaries[name][int(heard[name][s])]]
        if orders is not None:
            binary = base_binaries[name]
            note = ordered(binary, orders[name], limit, name)
            if config.PITCH_ORDER == 'crossed':
                partner = partner_of(name)
                if is_form(cfg):        # the note its source's statement brings the partner
                    note = ordered(base_binaries[partner], orders[partner], limit, partner)
                    found[name] = {step: note[int(heard[name][step]) % period]
                                   for step in sounding}
                    continue
                layer = len(binary)
                found[name] = crossed(
                    note, sounding, [int(h) % period for h in heard[name]], starts[name],
                    orders[partner], starts[partner][::layer][:len(orders[partner])], binary)
                continue
            mine = {step: note[int(heard[name][step]) % period] for step in sounding}
            if config.PITCH_ORDER == 'arrival' and not is_form(cfg):
                tops = arrivals(binary, orders[name], note)
                mine = {step: min(n, tops[step // len(binary)]) for step, n in mine.items()}
            found[name] = mine
            continue
        scale = sorted({int(heard[name][step]) % period
                        for step in sounding} & set(range(limit)))
        if not scale:
            raise ValueError(f"voice {name}: none of its sieve's steps fits on the "
                             f"keyboard above its drum. Nothing was written.")
        rng = random.Random(seed(base_binaries[name], unit_ratio(cfg)))
        found[name] = dict(zip(sounding, walk(scale, len(sounding), rng)))
    for cfg in voice_configs():
        name = cfg['name']
        if is_form(cfg):
            strokes = [step for step, v in enumerate(velocities[name]) if v]
            lowest = int(np.flatnonzero(base_binaries[name])[0])
            found[name] = tolled(found[name], strokes, lowest)
    return found


def check_scale(note_layers, keys, by_form=False):
    """What the scale needs, checked before anything is written. Returns what it is:
    ordered by the form where `by_form` (PITCH_ORDER 'form', 'arrival' or 'crossed', and the table
    applies),
    otherwise walked by chance."""
    if config.PITCH_ORDER not in PITCH_ORDERS:
        raise ValueError(f"PITCH_ORDER = {config.PITCH_ORDER!r}: known orders are "
                         f"{', '.join(repr(o) for o in PITCH_ORDERS)}. Nothing was written.")
    value = config.PITCH_WALK_SEED
    if not by_form and type(value) is not int:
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
            + (f"walked by chance (seed {value})" if not by_form else
               "ordered by the form: each voice's notes rise in the order its form visits "
               "the sieve's steps" + {
                   'arrival': ", and arrive as it reaches them: a statement plays no note "
                              "its form has not reached",
                   'crossed': ", and arrive as its partner's form reaches them, each at "
                              "the tick the partner's slow statement on its cell begins",
               }.get(config.PITCH_ORDER, "")))
