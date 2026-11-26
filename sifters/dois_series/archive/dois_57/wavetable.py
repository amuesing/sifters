"""Serum wavetables from the sieve: a few FM frames, dull to bright, read up the voice.

A frame is one cycle of two-operator FM, a sine carrier at harmonic c whose phase a sine
at harmonic m pushes by up to I radians:

    sin(c t + I sin m t)

The sieve supplies the operators, read as the notes read it (pitch.py): in semitones
above the drum, not folded at the octave, as Xenakis built his late sieves. A harmonic
belongs to a voice when its pitch above the fundamental, to the nearest semitone, is a step
of the voice's sieve: harmonic 3 sounds 19 semitones up, so it is A's (19 is in A's sieve),
and harmonic 4, 24 up, is B's. The voice's numbers are its harmonics within one period of
semitones (40 for psappha: A's are 1 2 3 5 6 8 9, B's the 4 and 7 that A leaves out), and
every frame keeps within two periods (harmonic 98): the most two operators of one period
reach. (Until dois_53 the sieve was read in harmonic numbers, step n as harmonic n: the
sieve in hertz, while the notes read it in semitones.)

HOW MANY. One frame for each velocity the piece plays, that is for each accent state of
the weather: eight for psappha. Serum shares a table's frames evenly among velocities
(measured: of N frames, velocity v plays frame vN/127, rounded down, 127 the last), so
the softest accent plays the first frame and the hardest the last, and no frame goes
unheard.

THE CLIMB: dull to bright, in equal steps. A frame's brightness is where its energy sits
on average, in octaves above the fundamental. The climb starts at the voice's first
number alone, a sine: the dullest the voice can be. It ends as bright as its last number
can go, as deep as its pair allows: the first index at which more than 0.1% of the energy
would pass the two-period bound (the rest is cut). Between them the frames step up evenly, as
Serum's guide advises (few frames, dull to bright), and since brightness is a mean, two
frames one step apart must move their energy at least that far: no two sound alike.

EACH FRAME is an FM pair from the sieve, met exactly on its step:
  carrier    the voice's number that sits just under the step (an octave up is one
             octave of brightness); if its FM cannot reach the step, the next number up
             that can, drawn down to it, and failing that the next number down;
  modulator  the lowest number of its complement that shares no factor with it: what a
             voice leaves out modulates what it keeps, the rule of the presets' FM pair
             (serum.py), here inside every frame. Coprime, so a frame with FM repeats once
             a cycle and the drum keeps the pitch its rhythm gives it (a carrier alone is
             a sine at its own number: B's first number is 4, so its softest accent is a
             sine two octaves above its drum);
  depth      the first index at which the frame's brightness meets its step.
Both searches go a quarter radian at a time and then halve, so that a second
implementation (check.py) finds the same crossing.

One level: every frame is set to the same RMS, so VELO changes colour, not loudness, and
one gain puts the table's loudest peak at PEAK (Serum plays a table's frames at their
written levels, measured). Beside each voice's table, its complement's by the same rule
(so "not A" is B's table): the preset's FM modulator.

A table has no pitch of its own: the preset plays its cycle at the drum's pitch, fixed
(pitch tracking off; the walk moves the filter instead, serum.py), so the bound, harmonic
98, stays below 8.5 kHz on the highest drum. Serum anti-aliases its own playback (guide
p. 38), so the bound is the engine's rule, not something Serum needs.

Written as Serum 2 writes its own: 32-bit float, mono, 2048 samples a frame, and a
'clm ' chunk asking for no blending, with Serum's factory flag clear.
"""
import json
import math
import os
import shutil
import struct
import tempfile

import numpy as np

import config

SAMPLE_RATE = 44100           # irrelevant to a wavetable's pitch; WAV needs one
PEAK = 0.95                   # headroom below full scale, for the loudest frame
TOP_VELOCITY = 127            # MIDI velocities run 0..127
KEEP = 0.999                  # the share of a frame's energy that stays within the bound
OVERSAMPLE = 8                # the FM is computed this far past the bound, then cut
STEP = 0.25                   # the searches go a quarter radian at a time, then halve
MET = 1e-9                    # octaves: a brightness this close to its step meets it


def serum_marker():
    """The 'clm ' text: frame size, no blending (0), NOT a factory table (0)."""
    return f"<!>{config.WAVETABLE_FRAME_SAMPLES} 00000000 wavetable (www.xferrecords.com)"


# ------------------------------------------------------------------- how many frames

def serum_frame(velocity, count):
    """The frame Serum plays at `velocity` in a table of `count` frames, VELO on WT POS
    at 100% (measured in Serum 2.1.5 on a nine-frame table)."""
    return min(velocity * count // TOP_VELOCITY, count - 1)


def frame_count(heard):
    """One frame per velocity the piece plays, each of which Serum must put on a frame of
    its own, in order."""
    played = sorted({v for v in heard if 0 < v <= TOP_VELOCITY})
    if not played:
        raise ValueError("the piece plays no notes, so there is no frame to hear")
    landed = [serum_frame(v, len(played)) for v in played]
    if landed != list(range(len(played))):
        raise ValueError(f"the velocities {played} land on frames {landed} of a "
                         f"{len(played)}-frame table: Serum would play two accents alike")
    return len(played)


# ------------------------------------------------------------------- the FM pairs

def step_of(harmonic):
    """The sieve step a harmonic sounds on: its pitch above the fundamental, to the
    nearest semitone (no harmonic but the octaves lies on one exactly, none half-way)."""
    return round(12 * math.log2(harmonic))


def bound(period):
    """The highest harmonic within two periods of the sieve in semitones, the most two
    operators of one period reach, and within a frame (below half its samples)."""
    top = config.WAVETABLE_FRAME_SAMPLES // 2 - 1
    return max(h for h in range(1, top + 1) if step_of(h) < 2 * period)


def numbers(rhythm):
    """The voice's numbers: the harmonics whose nearest semitone above the fundamental is a
    step of its sieve, within one period (or half the bound, if the frame cuts the bound
    short), lowest first."""
    period = len(rhythm)
    reach = min(period, step_of(bound(period)) / 2)
    return [h for h in range(1, bound(period) + 1)
            if step_of(h) < reach and rhythm[step_of(h) % period]]


def complement(rhythm):
    return [1 - x for x in rhythm]


def usable(rhythm):
    """The voice's numbers that have a coprime number in its complement, lowest first."""
    others = numbers(complement(rhythm))
    found = [c for c in numbers(rhythm) if any(math.gcd(c, m) == 1 for m in others)]
    if not found:
        raise ValueError(f"a voice with numbers {numbers(rhythm)} and complement {others} "
                         f"has no coprime pair to make an FM frame from")
    return found


def modulator(carrier, rhythm):
    """The lowest number of the voice's complement that shares no factor with `carrier`."""
    return next(m for m in numbers(complement(rhythm)) if math.gcd(carrier, m) == 1)


def fm_spectra(pairs, depths, limit):
    """Each pair's FM cycle, measured: its sine amplitudes at harmonics 0 .. N/2, computed
    at OVERSAMPLE times the bound so that nothing folds back below it."""
    n = 1 << math.ceil(math.log2(OVERSAMPLE * (limit + 1)))
    t = 2 * np.pi * np.arange(n) / n
    c, m = (np.array(x, dtype=float)[:, None] for x in zip(*pairs))
    waves = np.sin(c * t + np.asarray(depths, dtype=float)[:, None] * np.sin(m * t))
    return -np.fft.rfft(waves, axis=1).imag / (n / 2)


def kept(pairs, depths, limit):
    """The share of each pair's energy within harmonics 1 .. limit."""
    power = fm_spectra(pairs, depths, limit) ** 2
    return power[:, 1:limit + 1].sum(axis=1) / power[:, 1:].sum(axis=1)


def deepest(pair, limit):
    """The pair's deepest index: the first at which its energy within `limit` falls below
    KEEP, a quarter radian at a time and then halved back to the crossing."""
    done = 0
    while True:
        grid = STEP * np.arange(done + 1, done + 65)
        holds = kept([pair] * len(grid), grid, limit) >= KEEP
        if not holds.all():
            j = int(np.argmin(holds))
            low, high = (grid[j - 1] if j else 0.0), grid[j]
            break
        done += 64
    for _ in range(24):
        middle = (low + high) / 2
        low, high = (middle, high) if kept([pair], [middle], limit)[0] >= KEEP else (low, middle)
    return float(low)


# ------------------------------------------------------------------- dull to bright

def brightness(lines):
    """Where each frame's energy sits on average, in octaves above the fundamental."""
    power = lines ** 2
    return power @ np.log2(np.arange(1, lines.shape[1] + 1)) / power.sum(axis=1)


def lit(pair, depths, limit):
    return brightness(fm_spectra([pair] * len(depths), depths, limit)[:, 1:limit + 1])


def meeting(pair, target, top, limit):
    """The first index in 0 .. top at which the pair's brightness meets `target`, from
    below or above, a quarter radian at a time and then halved; None if it never does."""
    side = np.sign(lit(pair, [0.0], limit)[0] - target)
    if abs(lit(pair, [0.0], limit)[0] - target) <= 1e-12:
        return 0.0
    grid = np.append(STEP * np.arange(1, int(top / STEP) + 1), top)
    j = None
    for start in range(0, len(grid), 64):                     # 64 at a time, to the first
        away = lit(pair, grid[start:start + 64], limit) - target
        met = (np.sign(away) != side) | (np.abs(away) <= MET)  # MET: the last step is its
        if met.any():                                          # own number's top, to rounding
            j = start + int(np.argmax(met))
            break
    if j is None:
        return None
    low, high = (grid[j - 1] if j else 0.0), grid[j]
    for _ in range(24):
        middle = (low + high) / 2
        if np.sign(lit(pair, [middle], limit)[0] - target) == side:
            low = middle
        else:
            high = middle
    return float(high)


def climb(rhythm, count, limit):
    """(pairs, depths, targets): `count` steps of brightness from the voice's first number
    alone to its last at its deepest, each met by the number just under it (else the next
    up, else the next down), over its complement's lowest coprime number."""
    carriers = usable(rhythm)
    tops = {}

    def top(c):
        if c not in tops:
            tops[c] = deepest((c, modulator(c, rhythm)), limit)
        return tops[c]
    last = (carriers[-1], modulator(carriers[-1], rhythm))
    start, end = math.log2(carriers[0]), lit(last, [top(last[0])], limit)[0]
    if count > 1 and end <= start:
        raise ValueError(f"the voice cannot climb from dull to bright: its last number at its "
                         f"deepest sits {end:.2f} octaves up, its first alone {start:.2f}")
    targets = [start + (end - start) * k / max(count - 1, 1) for k in range(count)]
    pairs, depths = [], []
    for target in targets:
        under = max(i for i, c in enumerate(carriers) if math.log2(c) <= target + 1e-12)
        for i in [under, *range(under + 1, len(carriers)), *range(under - 1, -1, -1)]:
            pair = (carriers[i], modulator(carriers[i], rhythm))
            depth = meeting(pair, target, top(pair[0]), limit)
            if depth is not None:
                break
        else:
            raise ValueError(f"no number of the voice can meet the step {target:.2f} octaves up")
        pairs.append(pair)
        depths.append(depth)
    return pairs, depths, targets


def cycles(lines):
    """One cycle per pair from its sine amplitudes 1 .. limit, each at unit RMS."""
    samples = config.WAVETABLE_FRAME_SAMPLES
    spectrum = np.zeros((len(lines), samples // 2 + 1), dtype=complex)
    spectrum[:, 1:lines.shape[1] + 1] = -1j * lines * (samples / 2)
    waves = np.fft.irfft(spectrum, n=samples, axis=1)
    return waves / np.sqrt((waves ** 2).mean(axis=1, keepdims=True))


def moves(powers, one):
    """How far, in octaves, `one` frame's energy must move to become each of `powers`'
    (the earth mover's distance along log2 of the harmonic number)."""
    widths = np.diff(np.log2(np.arange(1, powers.shape[1] + 1)))
    return np.abs(np.cumsum(powers - one, axis=1))[:, :-1] @ widths


_CLIMBS = {}


def climb_range(rhythm, count):
    """(dullest, brightest): where a table's first and last frames sit, in octaves above
    the drum (the presets' filter opens with velocity by the difference)."""
    key = (tuple(int(x) for x in rhythm), count)
    if key not in _CLIMBS:
        _, _, targets = climb(list(key[0]), count, bound(len(rhythm)))
        _CLIMBS[key] = (targets[0], targets[-1])
    return _CLIMBS[key]


def fm_table(rhythm, heard):
    """(frames under ONE gain, report): one frame per velocity the piece plays, dull to
    bright in equal steps, each an FM pair from the voice and its complement."""
    limit = bound(len(rhythm))
    pairs, depths, targets = climb(rhythm, frame_count(heard), limit)
    _CLIMBS[(tuple(int(x) for x in rhythm), frame_count(heard))] = (targets[0], targets[-1])
    lines = fm_spectra(pairs, depths, limit)[:, 1:limit + 1]
    waves = cycles(lines)
    gain = PEAK / np.abs(waves).max()
    powers = lines ** 2 / (lines ** 2).sum(axis=1, keepdims=True)
    steps = [float(moves(powers[[k + 1]], powers[k])[0]) for k in range(len(pairs) - 1)]
    return [gain * wave for wave in waves], {
        'pairs': pairs, 'depths': depths, 'brightness': list(brightness(lines)), 'steps': steps}


def describe(report):
    lights, steps = report['brightness'], report['steps'] or [0.0]
    pairs = ' '.join(f"{c}/{m}" for c, m in report['pairs'])
    return (f"{len(lights)} FM frames, dull to bright ({pairs}; depth "
            f"0-{max(report['depths']):.1f} rad): {lights[0]:.1f} to {lights[-1]:.1f} octaves "
            f"up, neighbours {min(steps):.2f}-{max(steps):.2f} octave apart")


def write_wav(path, frames):
    """Mono 32-bit float, frames back to back, laid out as Serum 2 writes its own."""
    data = np.concatenate(frames).astype('<f4').tobytes()
    marker = serum_marker().encode()
    if len(marker) % 2:
        marker += b'\0'
    fmt = struct.pack('<HHIIHH', 3, 1, SAMPLE_RATE, SAMPLE_RATE * 4, 4, 32)
    chunks = (b'fmt ' + struct.pack('<I', len(fmt)) + fmt
              + b'clm ' + struct.pack('<I', len(marker)) + marker
              + b'data' + struct.pack('<I', len(data)) + data)
    with open(path, 'wb') as handle:
        handle.write(b'RIFF' + struct.pack('<I', 4 + len(chunks)) + b'WAVE' + chunks)


def write_wavetables(base_binaries, heard, prefix, directory):
    """Every voice's table, and its complement's. `heard` is the velocities the piece
    plays. Returns the file names written."""
    written, made = [], {}

    def table(rhythm):
        if tuple(rhythm) not in made:        # "not A" is B's rhythm: one table, made once
            made[tuple(rhythm)] = fm_table(rhythm, heard)
        return made[tuple(rhythm)]

    for name in base_binaries:
        rhythm = [int(x) for x in base_binaries[name]]
        if bound(len(rhythm)) > config.WAVETABLE_FRAME_SAMPLES // 2 - 1:
            raise ValueError(f"{name}'s {len(rhythm)}-step period needs harmonics up to "
                             f"{bound(len(rhythm))}, more than a "
                             f"{config.WAVETABLE_FRAME_SAMPLES}-sample frame holds "
                             f"without aliasing")
        frames, report = table(rhythm)
        filename = f"{prefix}_wavetable_{name}.wav"
        write_wav(os.path.join(directory, filename), frames)
        written.append(filename)
        print(f"  Saved: {filename}  ({describe(report)}; {name}'s numbers over its "
              f"complement's)")

        if config.SERUM_PRESETS:
            # The voice's complement, by the same rule: the FM pairs' modulator.
            frames, report = table(complement(rhythm))
            filename = f"{prefix}_wavetable_not_{name}.wav"
            write_wav(os.path.join(directory, filename), frames)
            written.append(filename)
            print(f"  Saved: {filename}  (its complement's numbers over {name}'s; "
                  f"{describe(report)})")
    return written


# ---------------------------------------------------------------- installing into Serum

SERUM_PREFS = os.path.expanduser('~/Library/Preferences/Serum2Prefs.json')
SERUM_DEFAULT = '/Library/Audio/Presets/Xfer Records/Serum 2 Presets'


def serum_presets_folder(prefs_path=SERUM_PREFS):
    """The presets folder THIS Serum uses, read from its own preferences: a user can
    move it from the installer's /Library default (this user's lives in Documents)."""
    try:
        with open(prefs_path) as handle:
            path = json.load(handle).get('Serum Presets Path', '')
    except (OSError, ValueError):
        return SERUM_DEFAULT
    return path.rstrip('/') or SERUM_DEFAULT


def serum_folder():
    """The folder in Serum's menus, named for the version (`dois_57`), so no two
    versions' files ever share a folder."""
    return config.TITLE


def serum_tables_folder(presets=None):
    """`Tables/<project>/<folder>`: one `sifters` folder in Serum's menu, a labelled folder
    inside it, at the same depth as Serum 2's own `Tables/S2 Tables/Analog`."""
    return os.path.join(presets or serum_presets_folder(), 'Tables',
                        config.SERUM_PROJECT, serum_folder())


TRASH = os.path.expanduser('~/.Trash')


def to_trash(path):
    """Move a file to the Trash under a free name: never deleted, so it can be put back."""
    os.makedirs(TRASH, exist_ok=True)
    stem, extension = os.path.splitext(os.path.basename(path))
    target, n = os.path.join(TRASH, stem + extension), 2
    while os.path.exists(target):
        target, n = os.path.join(TRASH, f"{stem} {n}{extension}"), n + 1
    shutil.move(path, target)
    return target


def same_bytes(one, other):
    with open(one, 'rb') as a, open(other, 'rb') as b:
        return a.read() == b.read()


def install_files(pairs, target_dir, extension):
    """Install `(source path, installed name)` pairs into one folder of ours, so that the
    folder holds exactly what this render makes and versions never mix (the author's rule).

    Every file is copied into a staging folder beside the target first, so a failed copy
    leaves Serum as it was. Nothing is deleted: a file of this kind the render no longer
    makes, or one of ours that has been changed since (a preset saved over in Serum), is
    moved to the Trash before the new files move in. Returns the installed names."""
    parent = os.path.dirname(os.path.normpath(target_dir))
    os.makedirs(parent, exist_ok=True)
    staging = tempfile.mkdtemp(prefix='.sifters-install-', dir=parent)
    try:
        for source, name in pairs:
            shutil.copyfile(source, os.path.join(staging, name))
        os.makedirs(target_dir, exist_ok=True)
        new = {name for _, name in pairs}
        trashed = []
        for name in sorted(os.listdir(target_dir)):
            path = os.path.join(target_dir, name)
            if not name.endswith(extension) or not os.path.isfile(path):
                continue
            if name not in new or not same_bytes(path, os.path.join(staging, name)):
                to_trash(path)
                trashed.append(name)
        for _, name in pairs:
            os.replace(os.path.join(staging, name), os.path.join(target_dir, name))
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    if trashed:
        print(f"  moved to the Trash from {os.path.basename(target_dir)}/ (not made by this "
              f"render, or changed since): {', '.join(trashed)}")
    return [name for _, name in pairs]


def installed_name(filename):
    """`dois_57_wavetable_A.wav` -> `A.wav`, `dois_57_wavetable_not_A.wav` -> `not A.wav`."""
    stem = os.path.splitext(filename)[0].removeprefix(f"{config.TITLE}_wavetable_")
    return stem.replace('_', ' ') + '.wav'


def install_into_serum(source_dir, filenames, target_dir):
    """Copy finished wavetables into Serum's `Tables/<project>/<folder>`, replacing what
    that folder held (see install_files). Only `compose.py --install-serum` calls this;
    nothing else writes outside the project."""
    parts = os.path.normpath(target_dir).split(os.sep)
    if len(parts) < 3 or parts[-3] != 'Tables':
        raise ValueError(f"{target_dir} is not Tables/<project>/<version> inside a Serum "
                         f"presets folder; Serum would not list it where it belongs")
    return install_files([(os.path.join(source_dir, name), installed_name(name))
                          for name in filenames if name.endswith('.wav')], target_dir, '.wav')
