"""Render each track of a sifters MIDI file through Serum 2 on its own preset, offline, and
measure the mix: per-track and summed sample peaks at 0 dB, so the Live Set's faders can be
set from what Serum actually plays.

    tools/.venv/bin/python -B tools/hear.py <version folder> [voices...] [--mid=<name>]

--mid names the MIDI file in mid/ (without .mid), e.g. --mid="dois_66 forward" for one of
dois_66's arrangements; by default <TITLE>.mid.

Recipe from memory (2026-11-11): raw_state = the plugin's own state with its <IComponent>
swapped for juce_encode(live.processor_state(patch)); leave 1 s after loading a state
before the music (Serum sounds a decaying tone for ~300 ms after a state load).
"""
import os
import re
import struct
import sys

import mido
import numpy as np
import pedalboard

ROOT = os.path.abspath(sys.argv[1])
MID = next((a.split('=', 1)[1] for a in sys.argv[2:] if a.startswith('--mid=')), None)
sys.path.insert(0, ROOT)
os.chdir(ROOT)
import config               # noqa: E402
import check                # noqa: E402
import live                 # noqa: E402

ALPHABET = ".ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+"
SERUM = "/Library/Audio/Plug-Ins/VST3/Serum2.vst3"
RATE = 48000
LEAD = 1.0                  # seconds of silence after the state load


def juce_encode(data):
    bits = int.from_bytes(data, 'little')
    chars = ((len(data) * 8) + 5) // 6
    return f"{len(data)}." + ''.join(ALPHABET[(bits >> (6 * i)) & 63] for i in range(chars))


def with_patch(raw, patch):
    length = struct.unpack('<I', raw[4:8])[0]
    xml = raw[8:8 + length].decode('utf-8')
    blob = live.processor_state(patch)
    xml = re.sub(r'<IComponent>.*?</IComponent>',
                 lambda m: f'<IComponent>{juce_encode(blob)}</IComponent>', xml, flags=re.S)
    text = xml.encode('utf-8')
    return b'VC2!' + struct.pack('<I', len(text)) + text + b'\x00'


def track_messages(path, name):
    mid = mido.MidiFile(path)
    # seconds per tick, from the file's own tempo (dois_60 derives it; config may say None)
    micro = next(m.tempo for t in mid.tracks for m in t if m.type == 'set_tempo')
    tempo = micro / 1e6 / mid.ticks_per_beat
    for track in mid.tracks:
        if track.name != name:
            continue
        t, out = 0, []
        for msg in track:
            t += msg.time
            if msg.type in ('note_on', 'note_off'):
                out.append(msg.copy(time=LEAD + t * tempo))
        return out, LEAD + t * tempo
    raise KeyError(name)


def render(name, plugin, base_state):
    header, patch = check.read_preset(os.path.join(ROOT, 'presets',
                                                   f"{config.TITLE} {name}.SerumPreset"))
    plugin.raw_state = with_patch(base_state, patch)
    messages, end = track_messages(os.path.join(ROOT, 'mid', f"{MID or config.TITLE}.mid"), name)
    audio = plugin.process(messages, duration=end + 2.0, sample_rate=RATE, num_channels=2,
                           buffer_size=512, reset=True)
    return audio[:, int(LEAD * RATE):]


def dbfs(x):
    peak = float(np.max(np.abs(x)))
    return 20 * np.log10(peak) if peak > 0 else float('-inf')


if __name__ == '__main__':
    voices = ([a for a in sys.argv[2:] if not a.startswith('--')]
              or [cfg['name'] for cfg in __import__('sieve').voice_configs()])
    plugin = pedalboard.load_plugin(SERUM, plugin_name="Serum 2")
    base = plugin.raw_state
    rendered = {}
    for v in voices:
        rendered[v] = render(v, plugin, base)
        print(f"  {v}: peak {dbfs(rendered[v]):6.2f} dBFS at 0 dB, "
              f"RMS {20 * np.log10(np.sqrt(np.mean(rendered[v] ** 2))):6.2f} dBFS")
    n = min(a.shape[1] for a in rendered.values())
    mix = sum(a[:, :n] for a in rendered.values())
    print(f"  mix of {'+'.join(voices)}: peak {dbfs(mix):6.2f} dBFS at 0 dB")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'renders')
    os.makedirs(out, exist_ok=True)              # audio as numpy arrays, 48 kHz stereo
    stem = MID or config.TITLE
    np.save(os.path.join(out, f"{stem}_mix.npy"), mix)
    for v, a in rendered.items():
        np.save(os.path.join(out, f"{stem}_{v}.npy"), a)
