"""Serum wavetables from the sieve: every frame an FM pair, and each one a departure.

A frame is one cycle of two-operator FM, a sine carrier at harmonic c whose phase a sine
at harmonic m pushes by up to I radians:

    sin(c t + I sin m t)

The sieve supplies the operators. A number n of the voice's period P is harmonic n
(0 is P), so every operator sits within one period of harmonics, 1 .. P:

  carrier    one of the voice's own numbers;
  modulator  one of its complement's: what a voice leaves out modulates what it keeps,
             the rule of the presets' FM pair (serum.py), here inside every frame;
  coprime    c and m share no factor, so the frame repeats exactly once a cycle and the
             drum keeps the pitch its rhythm gives it;
  depth      as deep as the pair can go: the first index at which more than 0.1% of the
             frame's energy would pass harmonic 2P - 1. That is the two-period bound every
             sifters table keeps (the highest sum of two operators), and the rest is cut.

THE DEPARTURE. Every such pair is a candidate (206 to 251 for psappha's voices), and the
table takes them in furthest-point order: each frame is the candidate furthest from
every frame chosen before it. Far means how far, in octaves, one frame's energy would
have to move to become the other's (the earth mover's distance on a log-frequency axis),
so brightness, spread and where the energy sits all count. The first pick is the lowest
pair: the voice's lowest number over the lowest coprime number of its complement.

WHERE THEY SIT. Velocity picks the frame (serum.py), and a piece plays only the
velocities its accent table gives, eight for psappha. Those frames take the first picks,
lowest velocity first, so every accent state sounds as far from every other as the
candidates allow; the other frames take the rest in order. A voice with fewer candidates
than frames goes round them again.

One level: every frame is set to the same RMS, so VELO changes colour, not loudness, and
one gain puts the table's loudest peak at PEAK. 128 frames, because notes and velocities
run 0-127: with NOTE or VELO at its default line, value v sits exactly on frame v. Beside
each voice's table, its complement's by the same rule (so "not A" is B's table): the
preset's FM modulator.

With pitch tracking off, Serum plays the oscillator at MIDI note 0, 8.18 Hz, and OCT +4
takes it to 130.8 Hz; harmonic 79 stays under Nyquist up to about 276 Hz.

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
MIDI_VALUES = 128             # notes and velocities, 0..127: one frame each
KEEP = 0.999                  # the share of a frame's energy that stays within the bound
OVERSAMPLE = 8                # the FM is computed this far past the bound, then cut


def serum_marker():
    """The 'clm ' text: frame size, no blending (0), NOT a factory table (0)."""
    return f"<!>{config.WAVETABLE_FRAME_SAMPLES} 00000000 wavetable (www.xferrecords.com)"


# ------------------------------------------------------------------- the FM pairs

def bound(period):
    """Two periods of harmonics, the highest sum of two operators: 2P - 1."""
    return 2 * period - 1


def operators(rhythm):
    """The voice's numbers as harmonics, 1 .. P (0 is P), lowest first."""
    period = len(rhythm)
    return sorted(n or period for n in range(period) if rhythm[n])


def candidates(rhythm):
    """Every (carrier, modulator): one of the voice's numbers over a coprime number of its
    complement's, lowest first."""
    return [(c, m) for c in operators(rhythm) for m in operators([1 - x for x in rhythm])
            if math.gcd(c, m) == 1]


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


def deepest(pairs, limit):
    """Each pair's depth: the first index at which its energy within `limit` falls below
    KEEP, found by doubling and then halving the interval. Below that the share only
    falls (every sideband past the bound is still growing), so the first is the one."""
    low = np.zeros(len(pairs))
    high = np.full(len(pairs), 1 / 16)
    going = np.arange(len(pairs))                # the pairs whose `high` still holds
    while len(going):
        holds = kept([pairs[i] for i in going], high[going], limit) >= KEEP
        going = going[holds]
        low[going] = high[going]
        high[going] *= 2
    for _ in range(24):
        middle = (low + high) / 2
        holds = kept(pairs, middle, limit) >= KEEP
        low, high = np.where(holds, middle, low), np.where(holds, high, middle)
    return low


def cycles(lines):
    """One cycle per pair from its sine amplitudes 1 .. limit, each at unit RMS."""
    samples = config.WAVETABLE_FRAME_SAMPLES
    spectrum = np.zeros((len(lines), samples // 2 + 1), dtype=complex)
    spectrum[:, 1:lines.shape[1] + 1] = -1j * lines * (samples / 2)
    waves = np.fft.irfft(spectrum, n=samples, axis=1)
    return waves / np.sqrt((waves ** 2).mean(axis=1, keepdims=True))


# ------------------------------------------------------------------- the departure

def moves(powers, one):
    """How far, in octaves, `one` frame's energy must move to become each of `powers`'
    (the earth mover's distance along log2 of the harmonic number)."""
    widths = np.diff(np.log2(np.arange(1, powers.shape[1] + 1)))
    return np.abs(np.cumsum(powers - one, axis=1))[:, :-1] @ widths


def furthest_first(powers, count):
    """Indices into `powers`: the first, then each time the one furthest from all those
    already chosen."""
    chosen = [0]
    nearest = moves(powers, powers[0])
    while len(chosen) < min(count, len(powers)):
        nearest[chosen] = -1
        pick = int(np.argmax(nearest))
        chosen.append(pick)
        nearest = np.minimum(nearest, moves(powers, powers[pick]))
    return chosen


def slots(heard):
    """Frame numbers in the order they take the picks: the velocities the piece plays
    first, lowest first, then every other frame."""
    heard = sorted({v for v in heard if 0 <= v < MIDI_VALUES})
    return heard + [k for k in range(MIDI_VALUES) if k not in heard]


def fm_table(rhythm, heard):
    """(frames under ONE gain, report): the voice's pairs at their depths, in departure
    order, the first picks on the frames the piece plays."""
    limit = bound(len(rhythm))
    pairs = candidates(rhythm)
    if not pairs:
        raise ValueError(f"a voice with numbers {operators(rhythm)} and complement "
                         f"{operators([1 - x for x in rhythm])} has no coprime pair to "
                         f"make an FM frame from")
    depths = deepest(pairs, limit)
    lines = fm_spectra(pairs, depths, limit)[:, 1:limit + 1]
    powers = lines ** 2 / (lines ** 2).sum(axis=1, keepdims=True)
    waves = cycles(lines)
    picks = furthest_first(powers, MIDI_VALUES)
    order = [picks[j % len(picks)] for j in range(MIDI_VALUES)]
    frames = [None] * MIDI_VALUES
    for slot, pick in zip(slots(heard), order):
        frames[slot] = waves[pick]
    gain = PEAK / max(np.max(np.abs(frame)) for frame in frames)
    played = order[:len({v for v in heard if 0 <= v < MIDI_VALUES})]
    apart = min((moves(powers[[a]], powers[b])[0] for i, a in enumerate(played)
                 for b in played[i + 1:]), default=0.0)
    return [gain * frame for frame in frames], {
        'pairs': len(pairs), 'distinct': len(picks), 'depths': (depths.min(), depths.max()),
        'played': len(played), 'apart': apart}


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


def describe(report):
    low, high = report['depths']
    every = ('all different' if report['distinct'] >= MIDI_VALUES
             else f"{report['distinct']} different, then round again")
    return (f"{MIDI_VALUES} FM frames, {every}: {report['pairs']} pairs, depth "
            f"{low:.2f}-{high:.1f} rad; the {report['played']} velocities the piece plays "
            f"sit at least {report['apart']:.2f} octave apart")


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
            frames, report = table([1 - x for x in rhythm])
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
    """The folder in Serum's menus, named for the version (`dois_49`), so no two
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
    """`dois_49_wavetable_A.wav` -> `A.wav`, `dois_49_wavetable_not_A.wav` -> `not A.wav`."""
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
