"""Steps to MIDI, and back again."""
import contextlib
import math
import os
import shutil
import tempfile
from fractions import Fraction

import mido
import numpy as np

import config
from sieve import base_moduli, base_of, is_form, source_of, true_period, voice_configs

MAX_TICKS_PER_QUARTER = 32767         # the most a MIDI file's header can hold


# ------------------------------------------------------------------ where files go
#
# Each kind of file has its own folder (config.OUTPUT_DIRS), chosen by its extension.
# Renders go to a STAGING folder first and only move into those folders once every file
# has been written AND verified, so a failed or interrupted run moves nothing.
KINDS = {'.mid': 'mid', '.wav': 'wavetables', '.SerumPreset': 'presets', '.als': 'live'}
_staging = None


def kind_of(filename):
    """'mid', 'wavetables' or 'presets'. A name without an extension is MIDI."""
    return KINDS[os.path.splitext(filename)[1] or '.mid']


def output_dir(kind='mid'):
    """Where files of this kind are being written or read right now."""
    return os.path.join(_staging, kind) if _staging else config.OUTPUT_DIRS[kind]


STAGING_PREFIX = '.staging-'


def clear_stale_staging(home):
    """Remove earlier staging folders that hold no files, only their empty subfolders.

    A render removes its own staging folder, but a sync service (iCloud's Documents
    folder is one) has been seen to put the emptied skeleton back afterwards. A folder
    with any file in it is left alone: it is not provably ours to throw away."""
    for entry in os.scandir(home):
        if entry.is_dir() and entry.name.startswith(STAGING_PREFIX):
            if not any(files for _, _, files in os.walk(entry.path)):
                shutil.rmtree(entry.path, ignore_errors=True)


@contextlib.contextmanager
def staged_output():
    """Render into a staging folder beside the output folders, one subfolder per kind
    (same filesystem, so committing is a rename). Leaving without `commit_staged`
    throws the staged files away."""
    global _staging
    home = os.path.dirname(config.OUTPUT_DIRS['mid'])
    os.makedirs(home, exist_ok=True)
    clear_stale_staging(home)
    _staging = tempfile.mkdtemp(prefix=STAGING_PREFIX, dir=home)
    for kind in config.OUTPUT_DIRS:
        os.makedirs(os.path.join(_staging, kind))
    try:
        yield
    finally:
        staged, _staging = _staging, None
        shutil.rmtree(staged, ignore_errors=True)


def commit_staged(filenames):
    """Move the verified renders into their folders, replacing only our own files.

    `os.replace` is atomic per file, and every byte was written and verified before the
    first one moves.
    """
    if _staging is None:
        raise RuntimeError('commit_staged() outside staged_output()')
    ours = {name if os.path.splitext(name)[1] else f"{name}.mid" for name in filenames}
    moved = dict.fromkeys(config.OUTPUT_DIRS, 0)
    for name in sorted(ours):
        kind = kind_of(name)
        staged = os.path.join(_staging, kind, name)
        final = os.path.join(config.OUTPUT_DIRS[kind], name)
        if os.path.exists(staged):
            os.makedirs(config.OUTPUT_DIRS[kind], exist_ok=True)
            os.replace(staged, final)
            moved[kind] += 1
        elif os.path.exists(final):
            os.remove(final)          # we own the name but did not produce it this run
    kept = sorted(entry.name for folder in config.OUTPUT_DIRS.values() if os.path.isdir(folder)
                  for entry in os.scandir(folder)
                  if entry.is_file() and not entry.name.startswith('.')
                  and entry.name not in ours)
    print(f"\n  {sum(moved.values())} file(s) moved into place, every one verified: "
          + ", ".join(f"{n} into {kind}/" for kind, n in moved.items() if n))
    if kept:
        print(f"  leaving {len(kept)} other file(s) there untouched: {', '.join(kept)}")


# ------------------------------------------------------------------- timing and meter

def unit_in_quarters(cfg):
    """A voice's step, in quarter notes. An unknown duration name raises rather than
    defaulting. `'moduli'` derives it (moduli_unit). A 'form' voice's own step is one
    statement of its source: the source's step times its rhythm's length."""
    if is_form(cfg):
        by_name = {c['name']: c for c in voice_configs()}
        return unit_in_quarters(by_name[source_of(cfg)]) * true_period(base_of(cfg)['sieve'])
    if 'step_ticks' in cfg:
        return Fraction(cfg['step_ticks'], config.TICKS_PER_QUARTER_NOTE)
    if 'duration' not in cfg:
        raise KeyError(f"voice {cfg.get('name')!r} sets neither 'duration' nor "
                       f"'step_ticks'")
    duration = cfg['duration']
    if duration == 'moduli':
        return moduli_unit(cfg)
    if duration not in config.DURATION_MULTIPLIER_KEY:
        raise KeyError(f"voice {cfg.get('name')!r}: unknown duration {duration!r}. "
                       f"Known: {sorted(config.DURATION_MULTIPLIER_KEY)} and 'moduli'. A "
                       f"triplet or other non-power-of-two grid can set 'step_ticks'.")
    return Fraction(config.DURATION_MULTIPLIER_KEY[duration]).limit_denominator(1 << 20)


def moduli_unit(cfg):
    """The step the sieve's own moduli give a voice, set against its source's: its
    source's step times the smallest modulus over the largest. For psappha 8 of its steps
    in the time of 5 of its source's, so it states the rhythm 8 times while the source
    states it 5, and the two end together there. This is the faster of the two ways
    round, and on its source's layer the shorter cycle."""
    if 'derives_from' not in cfg:
        raise ValueError(f"voice {cfg.get('name')!r}: 'moduli' sets a voice's step against "
                         f"its source's, so it needs 'derives_from'. Nothing was written.")
    by_name = {c['name']: c for c in voice_configs()}
    moduli = set(base_moduli(cfg))
    if len(moduli) < 2:
        raise ValueError(f"voice {cfg['name']!r}: its sieve is written in one modulus "
                         f"{sorted(moduli)}, so there are no two moduli to set against each "
                         f"other. Give it a named duration. Nothing was written.")
    return unit_in_quarters(by_name[source_of(cfg)]) * Fraction(min(moduli), max(moduli))


_RESOLUTION = {}


def ticks_per_quarter():
    """The MIDI file's resolution: TICKS_PER_QUARTER_NOTE, raised by the least whole factor
    that puts every voice's step on a whole number of ticks (a 7 x 5 sieve's 5:7 needs 7)."""
    key = (config.TICKS_PER_QUARTER_NOTE, repr(config.INSTRUMENT_CONFIGS),
           repr(config.DURATION_MULTIPLIER_KEY))
    if key not in _RESOLUTION:
        base = config.TICKS_PER_QUARTER_NOTE
        scale = math.lcm(*[(unit_in_quarters(c) * base).denominator
                           for c in voice_configs()])
        if base * scale > MAX_TICKS_PER_QUARTER:
            raise ValueError(f"the voices' steps need {base * scale} ticks per quarter note "
                             f"to be whole, and MIDI holds at most {MAX_TICKS_PER_QUARTER}. "
                             f"Nothing was written.")
        _RESOLUTION[key] = base * scale
    return _RESOLUTION[key]


def tempo_bpm():
    """The piece's tempo: TEMPO_BPM where config names one; otherwise DERIVED, the tempo at
    which the fastest step any voice plays lasts FASTEST_STEP_SECONDS, to the nearest
    whole beat per minute (psappha's B, 5/32 of a quarter note, at 0.130 s: 72 BPM)."""
    if config.TEMPO_BPM:
        return config.TEMPO_BPM
    fastest = min(unit_in_quarters(cfg) for cfg in voice_configs())
    return round(60 * fastest / config.FASTEST_STEP_SECONDS)


def get_step_ticks(cfg):
    """Ticks per step, at the file's resolution (ticks_per_quarter)."""
    ticks = unit_in_quarters(cfg) * ticks_per_quarter()
    assert ticks.denominator == 1, ticks
    return int(ticks)


def meter_for(bar_ticks, denominators=(16, 8, 4, 32, 2, 64, 1)):
    """A meter whose bar is exactly `bar_ticks`, or None."""
    for den in denominators:
        beat_ticks = (4 * ticks_per_quarter()) / den
        if beat_ticks != int(beat_ticks):
            continue
        beat_ticks = int(beat_ticks)
        if bar_ticks % beat_ticks == 0:
            numerator = bar_ticks // beat_ticks
            if 1 <= numerator <= config.MAX_METER_NUMERATOR:
                return numerator, den
    return None


# ------------------------------------------------------------------- writing MIDI

def append_header(track, name, meter, provenance=None):
    track.append(mido.MetaMessage('track_name', name=name, time=0))
    if provenance:
        track.append(mido.MetaMessage('text', text=provenance, time=0))
    numerator, denominator = meter
    track.append(mido.MetaMessage('time_signature', numerator=numerator,
                                  denominator=denominator, time=0))
    track.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(tempo_bpm()), time=0))


def gate_ticks(step_ticks):
    """How long a note sounds: GATE_RATIO of the step (1.0 fills it, so notes
    abut; below 1.0 leaves the gap a device that will not retrigger needs)."""
    return max(1, min(int(round(step_ticks * config.GATE_RATIO)), step_ticks))


def step_starts(durations):
    """Where each step starts, in ticks, and (last) where the voice ends."""
    return [0, *np.cumsum([int(d) for d in durations]).tolist()]


def voice_notes(notes_per_step, velocities, durations, total_ticks):
    """Every note a voice plays, as (onset tick, length in ticks, pitch, velocity): the one
    list both the MIDI file and the Live Set's clips are written from. Step i lasts
    `durations[i]` ticks; the voice must fill `total_ticks` exactly, never stretched or
    cut."""
    starts = step_starts(durations)
    if len(durations) != len(velocities) or starts[-1] != total_ticks:
        raise ValueError(f"{len(durations)} steps end at tick {starts[-1]}, not at the "
                         f"piece's {total_ticks}; a voice would be cut")
    notes = []
    for idx in np.flatnonzero(velocities):
        for pitch in notes_per_step[idx]:
            notes.append((starts[idx], gate_ticks(int(durations[idx])), int(pitch),
                          int(velocities[idx])))
    return notes


def voice_events(notes_per_step, velocities, durations, total_ticks, channel=0):
    """Absolute-time (tick, kind, pitch, velocity, channel); kind 1 = on, 0 = off."""
    events = []
    for on_tick, length, pitch, velocity in voice_notes(notes_per_step, velocities,
                                                        durations, total_ticks):
        events.append((on_tick,          1, pitch, velocity, channel))
        events.append((on_tick + length, 0, pitch, 0, channel))
    return events


def make_track(name, events, total_ticks, meters, provenance=None):
    """A track: its header, then its notes. `meters` is [(tick, (numerator, denominator))],
    the first at tick 0: a time signature wherever the meter changes."""
    track = mido.MidiTrack()
    append_header(track, name, meters[0][1], provenance)
    changes = [(tick, -1, meter) for tick, meter in meters[1:]]
    # note_off sorts ahead of note_on at the same tick, so a retriggered pitch releases
    # before it strikes again; a meter change goes ahead of both.
    prev = 0
    for item in sorted(changes + [(e[0], e[1], e) for e in events], key=lambda x: x[:2]):
        abs_tick, kind = item[0], item[1]
        if kind == -1:
            numerator, denominator = item[2]
            track.append(mido.MetaMessage('time_signature', numerator=numerator,
                                          denominator=denominator, time=abs_tick - prev))
        else:
            _, _, pitch, vel, chan = item[2]
            track.append(mido.Message('note_on' if kind == 1 else 'note_off', channel=chan,
                                      note=pitch, velocity=vel, time=abs_tick - prev))
        prev = abs_tick
    if prev > total_ticks:
        raise ValueError(f"track {name!r} has events past its {total_ticks}-tick end")
    # Padded to the true boundary, so a host reads the clip's real length.
    track.append(mido.MetaMessage('end_of_track', time=total_ticks - prev))
    return track


def save_tracks(tracks, filename, total_ticks, meter, note=''):
    if not tracks:
        print(f"  Skipped {filename}: no tracks")
        return
    mid = mido.MidiFile(ticks_per_beat=ticks_per_quarter())
    mid.tracks.extend(tracks)
    numerator, denominator = meter
    bar_ticks = numerator * (4 * ticks_per_quarter()) // denominator
    warning = "" if total_ticks % bar_ticks == 0 else "  <-- NOT whole bars, host will pad"
    try:
        mid.save(os.path.join(output_dir(), f"{filename}.mid"))
        print(f"  Saved: {filename}.mid  ({total_ticks} ticks = "
              f"{total_ticks / bar_ticks:g} bars of {numerator}/{denominator}{note})"
              f"{warning}")
    except OSError as e:
        raise RuntimeError(f"could not save {filename}: {e}") from e


# ------------------------------------------------------------------- reading MIDI back

def read_track(path, track_index=None, pitch=None, channel=None):
    """(notes, hanging, overlaps) for a file, one track, pitch or channel; each note is
    (onset, duration, pitch, velocity). Sounding notes are keyed by (channel, pitch),
    so two voices sharing a pitch in the merged file are never confused."""
    notes, hanging, overlaps = [], [], []
    for i, track in enumerate(mido.MidiFile(path).tracks):
        if track_index is not None and i != track_index:
            continue
        t, open_notes = 0, {}
        for msg in track:
            t += msg.time
            key = (msg.channel, msg.note) if msg.type in ('note_on', 'note_off') else None
            if msg.type == 'note_on' and msg.velocity > 0:
                if key in open_notes:
                    overlaps.append((msg.note, t))
                open_notes[key] = (t, msg.velocity)
            elif msg.type in ('note_off', 'note_on') and key in open_notes:
                onset, vel = open_notes.pop(key)
                if ((pitch is None or msg.note == pitch)
                        and (channel is None or msg.channel == channel)):
                    notes.append((onset, t - onset, msg.note, vel))
        hanging.extend(open_notes)
    return sorted(notes), hanging, overlaps


def track_meta(path):
    """[(name, (num, den), tempo, end_tick)] per track."""
    out = []
    for track in mido.MidiFile(path).tracks:
        t, name, sig, tempo = 0, None, None, None
        for msg in track:
            t += msg.time
            if msg.type == 'track_name':
                name = msg.name
            elif msg.type == 'time_signature':
                sig = (msg.numerator, msg.denominator)
            elif msg.type == 'set_tempo':
                tempo = msg.tempo
        out.append((name, sig, tempo, t))
    return out

