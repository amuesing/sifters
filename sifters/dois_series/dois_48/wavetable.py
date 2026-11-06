"""Serum wavetables from the sieve: every frame states one period, in its own register.

A single cycle has a harmonic series and the sieve has a period, so a frame can state
that period once, as harmonics:

    frame i reads the sieve from position i + 1 (h = 1 .. P) and sounds it from
    harmonic c + 1 upward, where the CUT is c = d * i mod P: harmonic c + h sounds, at
    full strength, when position i + h is in the voice's sieve; every other is silent.

Every member of the sieve sounds once in every frame. The reading gives 40 different
frames (the sieve's 40 rotations); the cut gives each its own REGISTER, which the ear
hears as brightness: cut 0 starts at the fundamental, cut 39 at harmonic 40. d is the
lattice's diagonal (13 for psappha, see sieve.diagonal), so neighbouring frames sit 13
harmonics apart: the step-to-step move of the sieve's own lattice, heard as timbre. A
sieve whose moduli share a factor has no lattice; its cuts then go in order (d = 1).

The bound is two periods, harmonic 2P - 1 (79 for psappha). With pitch tracking off,
Serum plays the oscillator at MIDI note 0, 8.18 Hz, and OCT +4 takes it to 130.8 Hz;
harmonic 79 stays under Nyquist up to about 276 Hz.

One gain for the whole table: every frame has the same number of equal-strength
harmonics, so one gain set by the loudest peak keeps every frame at the same RMS, and
VELO changes colour, not loudness. Equal strength and one starting phase are the
conventions; the sieve supplies presence and absence.

128 frames, because notes and velocities run 0-127: with NOTE or VELO at its default
line, value v sits exactly on frame v. Beside each voice's table, its complement's (every
step the voice leaves out, by the same rule): the preset's FM modulator.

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
from sieve import ancestral_moduli, diagonal

SAMPLE_RATE = 44100           # irrelevant to a wavetable's pitch; WAV needs one
PEAK = 0.95                   # headroom below full scale, for the loudest frame
MIDI_VALUES = 128             # notes and velocities, 0..127: one frame each


def serum_marker():
    """The 'clm ' text: frame size, no blending (0), NOT a factory table (0)."""
    return f"<!>{config.WAVETABLE_FRAME_SAMPLES} 00000000 wavetable (www.xferrecords.com)"


def frame_order(cfg, period):
    """d: how far apart neighbouring frames' cuts are. The lattice's diagonal when it is
    a unit modulo the voice's period, otherwise 1."""
    d = diagonal(ancestral_moduli(cfg, config.INSTRUMENT_CONFIGS))
    if d is None or math.gcd(d, period) != 1:
        return 1
    return d


def harmonics_for(rhythm, order, i):
    """Frame i's harmonics: the sieve read from i + 1, sounded from just above the cut."""
    period = len(rhythm)
    start = (order * i) % period
    return [start + h for h in range(1, period + 1) if rhythm[(i + h) % period]]


def frame_for(rhythm, order, i):
    """One single cycle before the table's gain: its harmonics, equal strength, in phase."""
    samples = config.WAVETABLE_FRAME_SAMPLES
    t = 2 * np.pi * np.arange(samples) / samples
    wave = np.zeros(samples)
    for m in harmonics_for(rhythm, order, i):
        wave += np.sin(m * t)
    return wave


def integer_frames(rhythm, order):
    """Frames for 0 .. 127 under ONE gain, so every frame keeps the same RMS."""
    frames = [frame_for(rhythm, order, i) for i in range(MIDI_VALUES)]
    gain = PEAK / max(np.max(np.abs(frame)) for frame in frames)
    return [gain * frame for frame in frames]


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


def write_wavetables(base_binaries, prefix, directory):
    """Every voice's table, and its complement's. Returns the file names written."""
    written = []
    configs = {cfg['name']: cfg for cfg in config.INSTRUMENT_CONFIGS}
    for name in base_binaries:
        rhythm = [int(x) for x in base_binaries[name]]
        period = len(rhythm)
        if 2 * period - 1 > config.WAVETABLE_FRAME_SAMPLES // 2 - 1:
            raise ValueError(f"{name}'s {period}-step period needs harmonics up to "
                             f"{2 * period - 1}, more than a "
                             f"{config.WAVETABLE_FRAME_SAMPLES}-sample frame holds "
                             f"without aliasing")
        order = frame_order(configs[name], period)
        table = integer_frames(rhythm, order)
        filename = f"{prefix}_wavetable_{name}.wav"
        write_wav(os.path.join(directory, filename), table)
        written.append(filename)
        how = (f"registers {order} harmonics apart — the lattice's diagonal" if order != 1
               else "cuts in order — this sieve's moduli share a factor, so it has no "
                    "lattice diagonal")
        print(f"  Saved: {filename}  ({MIDI_VALUES} frames, one per note or velocity value; "
              f"{period} cuts, {how}; harmonics 1-{2 * period - 1})")

        if config.SERUM_PRESETS:
            # The voice's complement, by the same rule: the FM pairs' modulator.
            filename = f"{prefix}_wavetable_not_{name}.wav"
            write_wav(os.path.join(directory, filename),
                      integer_frames([1 - x for x in rhythm], order))
            written.append(filename)
            print(f"  Saved: {filename}  (its complement: every step {name} leaves out, by the "
                  f"same rule)")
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
    """The folder in Serum's menus, named for the version (`dois_48`), so no two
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
    """`dois_48_wavetable_A.wav` -> `A.wav`, `dois_48_wavetable_not_A.wav` -> `not A.wav`."""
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
