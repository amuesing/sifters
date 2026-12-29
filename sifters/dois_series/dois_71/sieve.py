"""What the sieve produces: a pattern of steps, and the voices derived from it."""
import functools
import itertools
import math
import re

import music21
import numpy as np

import config

# `M@a|M@b|...`: one modulus, plain residues. Every weather accent has this shape.
SINGLE_MODULUS = re.compile(r'^(\d+)@(\d+)(?:\|\1@(?:\d+))*$')


# ------------------------------------------------------------------- evaluating a sieve

@functools.lru_cache(maxsize=4096)
def _evaluate_music21(expression, span):
    s = music21.sieve.Sieve(expression)
    s.setZRange(0, span - 1)
    binary = np.array(s.segment(segmentFormat='binary'))
    if len(binary) != span:
        raise RuntimeError(f"{expression!r} gave {len(binary)} steps, expected {span}")
    binary.flags.writeable = False
    return binary


@functools.lru_cache(maxsize=65536)
def _evaluate_single_modulus(expression, span):
    """An exact shortcut for one shape of the sieve language, or None for any other.

    The weather's derivation tries many single-modulus expressions, and music21 is by
    far the slowest thing in the program. `tests/test_fast_path.py`
    asserts the two paths agree on every union of every modulus up to 40.
    """
    if not SINGLE_MODULUS.match(expression):
        return None
    terms = expression.split('|')
    modulus = int(terms[0].split('@')[0])
    residues = {int(t.split('@')[1]) % modulus for t in terms}
    binary = np.isin(np.arange(span) % modulus, sorted(residues)).astype(int)
    binary.flags.writeable = False
    return binary


def evaluate(expression, span):
    """The sieve's binary over exactly `span` steps: cached, and read-only so no caller
    can corrupt the next caller's copy."""
    fast = _evaluate_single_modulus(expression, span)
    return fast if fast is not None else _evaluate_music21(expression, span)


def minimal_period(binary):
    """The smallest length the array actually repeats on."""
    array = np.asarray(binary)
    n = len(array)
    for p in range(1, n + 1):
        if n % p == 0 and np.array_equal(array, np.tile(array[:p], n // p)):
            return p
    return n


def nominal_period(expression):
    """The period a sieve DECLARES (for one modulus, the modulus itself)."""
    single = SINGLE_MODULUS.match(expression)
    return int(single.group(1)) if single else music21.sieve.Sieve(expression).period()


@functools.lru_cache(maxsize=65536)
def true_period(expression, quiet=False):
    """The period a sieve's binary ACTUALLY repeats on. `quiet` silences the warning
    for callers trying candidates in bulk."""
    nominal = nominal_period(expression)
    measured = minimal_period(evaluate(expression, nominal))
    if measured != nominal and not quiet:
        print(f"  !! {expression!r} declares modulus {nominal} but truly repeats every "
              f"{measured}. Its residues are reducible; rewrite them or the period "
              f"will be overstated.")
    return measured


# ------------------------------------------------------------------ the sieve's moduli

def sieve_moduli(expression):
    """The moduli the sieve is written in, largest first. The ONE place they are read."""
    return list(_moduli(expression))


@functools.lru_cache(maxsize=1024)
def _moduli(expression):
    """Read from the text, then checked against music21's own parse: the LCM of the
    moduli found must equal the period music21 declares, so a spelling this reader
    misunderstands fails loudly instead of steering the weather and lattice wrongly."""
    found = sorted({int(m) for m in re.findall(r'(\d+)\s*@', expression)}, reverse=True)
    if not found:
        raise ValueError(f"no modulus@residue terms in {expression!r}")
    declared = nominal_period(expression)
    if math.lcm(*found) != declared:
        raise ValueError(f"read moduli {found} from {expression!r}, whose LCM is "
                         f"{math.lcm(*found)}, but music21 parses its period as "
                         f"{declared}; the expression is spelled in a way this reader "
                         f"does not understand")
    return tuple(found)


def diagonal(moduli):
    """The lattice's diagonal, d = sum(P/m) mod P, or None if there is no lattice.

    For pairwise coprime moduli with product P, every step n has a unique address
    (n mod m, ...), and the lattice that EXCHANGES the moduli is linear: it equals d*n
    mod P. For psappha d = 5 + 8 = 13: the drums' strike (13/40
    of an octave). d is always a unit mod P. Moduli that
    share a factor have no lattice.
    """
    moduli = sorted(set(moduli))
    if any(math.gcd(a, b) != 1 for a, b in itertools.combinations(moduli, 2)):
        return None
    period = math.prod(moduli)
    return sum(period // m for m in moduli) % period if period > 1 else None


def source_of(cfg):
    """The voice a derived voice is built from: its `derives_from`."""
    return cfg['derives_from']


def base_of(cfg):
    """The voice with a sieve of its own that `cfg` descends from (itself, if it has one)."""
    by_name = {c['name']: c for c in voice_configs()}
    while 'sieve' not in cfg:
        cfg = by_name[source_of(cfg)]
    return cfg


def base_moduli(cfg):
    """The moduli of the sieve a voice descends from, largest first."""
    return sieve_moduli(base_of(cfg)['sieve'])


# ----------------------------------------------------------------- the voices to render

# How a voice can come from another: 'unit', the source's rhythm unchanged, on a unit of
# its own (its 'duration'), Xenakis's metabola of the unit (Exarchos 2007, 3.5.3): the
# sieve against itself; 'form' (dois_61), the source's FORM heard as a rhythm, one step
# per statement of the source (form_timeline). dois_54-58 also had the complement, shift,
# retrograde, augmentation, intersection, union and Euclid's 'remainders' (archive/).
RELATIONSHIPS = ('unit', 'form')


def is_form(cfg):
    """Whether a voice is another voice's form heard as a rhythm (a shadow)."""
    return cfg.get('relationship') == 'form'


def voice_configs():
    """The voices to render, config.INSTRUMENT_CONFIGS, checked. Every module reads the
    voices here, never from config directly."""
    configs = config.INSTRUMENT_CONFIGS
    names = [c['name'] for c in configs]
    for index, cfg in enumerate(configs):
        if 'sieve' in cfg:
            continue
        if cfg.get('relationship') not in RELATIONSHIPS:
            raise ValueError(f"voice {cfg['name']!r}: unknown relationship "
                             f"{cfg.get('relationship')!r}. Known: {list(RELATIONSHIPS)}. "
                             f"Nothing was written.")
        if source_of(cfg) not in names[:index]:
            raise ValueError(f"voice {cfg['name']!r} derives from "
                             f"{source_of(cfg)!r}, which is not defined before it. "
                             f"Nothing was written.")
    return configs


def build_binary(cfg, base_binaries):
    """One voice's note layer, at its OWN true period: (binary, period). A 'unit' voice
    plays its source's layer unchanged; a 'form' voice reads it too (form_timeline)."""
    if 'sieve' in cfg:
        period = true_period(cfg['sieve'])
        return evaluate(cfg['sieve'], period), period
    binary = base_binaries[source_of(cfg)].copy()
    return binary, len(binary)


def turn_shift(layer, passes, name='a voice'):
    """How many steps each restatement turns a `layer`-step rhythm, so that `passes`
    restatements are all different and the next would be the first again.

    THE TURN is Xenakis's metabola of the indices: at each restatement the residues of ONE
    modulus move up by one, the modulus equal to the number of passes, so the cycle of
    turns closes exactly where the voice's passes do, at parity. Since that modulus shares
    no factor with the rest of the period, moving its residues by one is a rotation of the
    whole layer: by the one shift that is 1 on that modulus and 0 on the rest (for
    psappha's 40 steps, 16 for the residues of 5 and 25 for those of 8). The same
    arithmetic turns two moduli at once where the passes are their product. One pass
    needs no turn. Any other number of passes has no turn that closes on it, and the run
    is refused: a turn that closed sooner would repeat a pass.
    """
    if passes == 1:
        return 0
    rest, over = divmod(layer, passes)
    if over or math.gcd(passes, rest) != 1:
        raise ValueError(
            f"voice {name!r} states its {layer}-step rhythm {passes} times before parity, "
            f"and no turn of the sieve's indices closes in exactly {passes} passes: "
            f"{passes} would have to be one of the sieve's moduli (or a product of them), "
            f"dividing {layer} and sharing no factor with the rest. Change the voice's "
            f"unit so its passes are. Nothing was written.")
    return rest * pow(rest, -1, passes) % layer


def walk_timeline(layer, plan):
    """A voice that states its rhythm, as a timeline: (rhythm, the ticks of each step, the
    sieve step each step sounds, where its statements begin). Every statement is the
    layer turned by its shift, each step on the statement's unit."""
    size = len(layer)
    rhythm = turned_rhythm(layer, plan)
    durations = np.repeat([unit for _, unit in plan], size)
    heard = np.concatenate([(np.arange(size) - shift) % size for shift, _ in plan])
    return rhythm, durations, heard, list(range(0, len(rhythm), size))


# THE SHADOWS AT A REST (config.SHADOWS): silent, or tolling the last note (dois_71).
SHADOWS = (None, 'toll')


def form_timeline(layer, plan, lengths=None, toll=False):
    """THE SHADOW (dois_61): a voice's form heard as a rhythm, the sieve one scale up. Each
    statement of the source (`plan`, [(shift, unit)]) is one step of the shadow, lasting
    that whole statement (`lengths`, its ticks, where the seams have changed them); the
    shadow strikes where the statement enters the sieve on a stroke (where the table's
    cell is a stroke, so on the source's slow statements in THE TABLE) and is silent
    through the rest, or with `toll` strikes there too, its last note again (pitch.tolled).
    Returns (rhythm, ticks of each step, the sieve step each step
    sounds: the cell, where its bars begin: every step)."""
    size = len(layer)
    cells = np.array([-shift % size for shift, _ in plan])
    durations = (np.array([size * unit for _, unit in plan]) if lengths is None
                 else np.array(lengths))
    strikes = np.ones(len(plan), dtype=int) if toll else layer[cells].astype(int)
    return strikes, durations, cells, list(range(len(plan)))


def turned_rhythm(layer, plan):
    """A voice's whole rhythm: its note layer once per statement of its `plan`
    ([(shift, unit), ...]), each turned by its statement's shift."""
    return np.concatenate([np.roll(layer, shift) for shift, _ in plan])


# ------------------------------------------------------------------- the form

def parity_plan(layer, passes, unit, name='a voice'):
    """A voice's statements as dois_59 made them: `passes` of them, to parity, each on the
    voice's own unit and turned once more than the last (turn_shift)."""
    shift = turn_shift(layer, passes, name)
    return [(shift * k % layer, unit) for k in range(passes)]


# THE ARRANGEMENTS (dois_66): the orders two voices may walk the table in, each derived.
# 'backward': each turns one modulus within a group and the other between groups (A by
# rows, B by columns), its residues moving up, so the step it enters at moves back (dois_60
# to 63). 'forward': the same, the residues moving down, so the table is read forwards.
# 'mixed': the first voice forwards, the second backwards. 'sieve': both moduli turn at
# every statement (the shift that is 1 on each), so a voice enters the sieve at its steps
# in order and the slow and fast statements follow the sieve's own rhythm: the first voice
# forwards (0, 1, 2 ...), the second backwards (0, 39, 38 ...).
ARRANGEMENTS = ('backward', 'forward', 'mixed', 'sieve')


def forwards(arrangement, index):
    """Whether the voice at `index` (0 the first) reads the table forwards."""
    return arrangement == 'forward' or (arrangement in ('mixed', 'sieve') and index == 0)


def table_plans(binaries, layers, units, passes, arrangement='backward', start=None,
                family=False):
    """THE TABLE (dois_60): the form of the whole piece read from the sieve's own table.

    A sieve on two coprime moduli is a table, a row for each residue of the larger and a
    column for each residue of the smaller, one cell per step: psappha's 8 x 5 holds its 27
    strokes and 13 rests. Each cell becomes one STATEMENT of the sieve, entering it at
    that cell's step (the statement turned so it starts there), so each voice plays all
    of the sieve's turns, each once. A stroke cell is stated on the slower unit, a rest
    cell on the faster: the rhythm of the piece is the sieve again.

    The two voices walk the table two ways round, so they fill the same time but change
    in different places (Cage's displacement; Third Construction rotates one series among
    its players). Each voice's statements turn, one after another, the modulus it turned
    to reach parity in dois_59 (psappha's A the residues of 5, B those of 8), and each
    group of them the other modulus: A walks the table by rows, B by columns. Which way
    round, and whether both moduli turn at once, is the `arrangement` (ARRANGEMENTS). Where
    the reading begins is the `start` (STARTS): on step 0, or moved by framed_offset; a
    whole number is a move of its own (a variation's). With `family`, returns instead the
    framed start's family of moves, best first (framed_family).

    Returns {voice: [(shift, unit), ...]}, or None with the reason the table does not
    apply: it needs two voices playing one rhythm on two units, whose passes to parity
    are two coprime numbers whose product is the rhythm's length."""
    names = list(binaries)
    if len(names) != 2:
        return None, f"it needs two voices, and there are {len(names)}"
    one, other = names
    if layers[one] != layers[other] or not np.array_equal(binaries[one], binaries[other]):
        return None, "its two voices do not play the same rhythm"
    layer = layers[one]
    if units[one] == units[other]:
        return None, "its two voices share one unit"
    inner = {name: passes[name] for name in names}
    if (math.gcd(inner[one], inner[other]) != 1 or inner[one] * inner[other] != layer
            or 1 in inner.values()):
        return None, (f"the voices' passes to parity, {inner[one]} and {inner[other]}, are "
                      f"not two coprime numbers whose product is the {layer}-step rhythm")
    slow, fast = max(units.values()), min(units.values())
    stroke = binaries[one]
    if arrangement not in ARRANGEMENTS:
        raise ValueError(f"arrangement {arrangement!r}: known arrangements are "
                         f"{', '.join(map(repr, ARRANGEMENTS))}. Nothing was written.")
    if start not in STARTS and not (isinstance(start, int) and 0 <= start < layer):
        raise ValueError(f"START = {start!r}: known starts are "
                         f"{', '.join(map(repr, STARTS))}. Nothing was written.")
    readings = {}
    for index, name in enumerate(names):
        outer = inner[other if name == one else one]
        step, group = turn_shift(layer, inner[name], name), turn_shift(layer, outer, name)
        if arrangement == 'sieve':          # both moduli at every statement: the shift 1
            shifts = [(step + group) * i % layer for i in range(layer)]
        else:
            shifts = [(group * g + step * k) % layer
                      for g in range(outer) for k in range(inner[name])]
        if forwards(arrangement, index):
            shifts = [-shift % layer for shift in shifts]
        readings[name] = shifts
    if isinstance(start, int):              # a variation's move (framed_family)
        offset = start
    else:
        offset = framed_offset(readings, stroke, inner[one], layer) if start == 'framed' else 0
    plans = {name: [((shift - offset) % layer, slow if stroke[(offset - shift) % layer] else fast)
                    for shift in shifts] for name, shifts in readings.items()}
    if family:
        return framed_family(readings, stroke, inner[one], layer), None
    return plans, None


# THE START (dois_69, Fable 5.2's report of 27 December): where both voices' reading of the
# table begins. None: on step 0 (dois_60 to 68). 'framed': moved, both voices together, to
# where the form is framed by calm (framed_offset).
STARTS = (None, 'framed')


def framed_family(readings, stroke, group, layer):
    """The moves of both voices' reading of the table ({voice: its shifts, in order}) that
    open and close the piece calm, best first: the framed start and its variations. Every
    cell moves by the same amount, so the reading itself (which cell follows which) is
    Cage's, unchanged; only its first cell changes. Fable's two criteria, both counts over
    the table, so another sieve finds its own:
    1. the family: the moves with the fewest fast statements in the first voice's first
       and last group (`group` statements: its passes, a row of the table). Psappha's are
       the five cells of row 4, so A opens on one full row (8@4) and closes on the other
       (8@3), the sieve's two unconditional terms;
    2. their rank: the longest slow close first, both voices' closing runs of slow
       statements added (psappha: A 6 and B 4 on step 36, against 5 and 1 for the other
       four); still tied, the smaller move.
    The first is the framed start (framed_offset); the rest are its VARIATIONS. A
    statement's cell becomes its cell plus the move."""
    first = next(iter(readings))

    def slow(name, offset):
        return [bool(stroke[(offset - shift) % layer]) for shift in readings[name]]

    def closing(run):
        return next((k for k, is_slow in enumerate(reversed(run)) if not is_slow), len(run))

    def edges(offset):
        opening = slow(first, offset)
        return opening[:group].count(False) + opening[-group:].count(False)

    fewest = min(edges(offset) for offset in range(layer))
    family = [offset for offset in range(layer) if edges(offset) == fewest]
    return sorted(family, key=lambda offset: (-sum(closing(slow(name, offset))
                                                    for name in readings), offset))


def framed_offset(readings, stroke, group, layer):
    """The framed start: the first of framed_family."""
    return framed_family(readings, stroke, group, layer)[0]


# THE VARIATIONS (dois_70): None, or 'framed', the framed start's family beyond its first
# (framed_family), each rendered whole and given a pair of tracks in the Live Set, off.
VARIATIONS = (None, 'framed')


# THE SEAMS (dois_68, Fable 5.2's proposal of 14 December): None, a voice jumping from one
# speed to the other at the barline (dois_60 to 67), or 'graded', passing through the
# units between them.
SEAMS = (None, 'graded')


def seam_stations(slow, fast, moduli, layer):
    """The speeds a seam of the table passes through, between its slow and fast steps:
    (the slow side's, the fast side's, how many steps each is held).

    The table's two steps are the sieve's two moduli in one unit (psappha: 8 and 5 units of
    15 ticks, 120 and 75), and the STATIONS are the whole units between them (7 and 6:
    105 and 90 ticks), each held for as many steps as the larger modulus (8), the
    smallest group that keeps every bar a whole number of the slow step's units. They lie
    mirrored about the barline: those nearer the slow step on the slow statement's side
    (7), those nearer the fast on the fast statement's (6), a middle one on both. So each
    seam is ZERO-SUM: the slow side gives up exactly what the fast side gains, and every
    length stays as it was. Moduli a unit apart have no station and no seam. Refused where
    the stations would take more than half a statement, since a single statement can have
    a seam at each end."""
    larger, smaller = max(moduli), min(moduli)
    unit = slow // larger
    if slow != larger * unit or fast != smaller * unit:
        raise ValueError(f"SEAMS = 'graded': the table's steps, {slow} and {fast} ticks, are "
                         f"not its moduli, {larger} and {smaller}, in one unit, so there are "
                         f"no units between them to pass through. Set SEAMS = None. Nothing "
                         f"was written.")
    between = list(range(larger - 1, smaller, -1))
    slow_side = [step * unit for step in between[:(len(between) + 1) // 2]]
    fast_side = [step * unit for step in between[len(between) // 2:]]
    if 2 * len(slow_side) * larger > layer:
        raise ValueError(f"SEAMS = 'graded': the {len(between)} units between the moduli "
                         f"{larger} and {smaller}, each held {larger} steps, would take "
                         f"{len(slow_side) * larger} steps on each side of a seam, more than "
                         f"half the {layer}-step statement. Set SEAMS = None. Nothing was "
                         f"written.")
    return slow_side, fast_side, larger


def graded(durations, plan, layer, stations):
    """A voice's step `durations` with each seam graded (seam_stations): wherever its
    statements (`plan`) change speed, the end of the outgoing statement and the start of
    the incoming one pass through the stations, in order from the old speed to the new,
    each held for its steps. Into fast: the slow side's stations falling, then the fast
    side's; into slow, the same mirrored."""
    slow_side, fast_side, hold = stations
    found = np.array(durations).copy()
    for k in range(1, len(plan)):
        before, after = plan[k - 1][1], plan[k][1]
        if before == after:
            continue
        outgoing, incoming = ((slow_side, fast_side) if before > after
                              else (fast_side[::-1], slow_side[::-1]))
        barline = k * layer
        for i, ticks in enumerate(outgoing):
            start = barline - (len(outgoing) - i) * hold
            found[start:start + hold] = ticks
        for i, ticks in enumerate(incoming):
            start = barline + i * hold
            found[start:start + hold] = ticks
    return found
