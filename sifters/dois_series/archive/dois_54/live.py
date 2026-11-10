"""The Ableton Live Set: open it and press play.

A track per voice, named for it, with its clip at bar 1 and Serum 2 on its preset; the
piece's tempo and meter; the whole cycle played once (the loop off, set over it); the
faders at LIVE_TRACK_GAIN_DB.

The set is written into live_template.als, a set Live 12.4.6 saved itself (the author's dois
Project: four MIDI tracks, each Serum 2), so the file keeps Live's own shape and only values
change. A piece with more voices copies a track; one with fewer drops the rest. What this
relies on, read from Live's own files (Ableton does not document the format):

  - a VST3's state is two hex blocks, ProcessorState and ControllerState. For Serum 2 each
    is an Xfer container (serum.xfer_container): the patch, with `component: processor`,
    and Serum's controller state (serum_controller.json, as Serum reported it) carrying
    the preset's name, which Serum shows;
  - tempo and meter are each a Manual value AND the main track's one envelope event, and
    the meter is coded (numerator - 1) + 99 * log2(denominator): 4/4 is 201, 40/16 is 435;
  - note times and lengths are in beats, written at full double precision (a derived unit,
    such as 5/32 of a beat, needs every digit);
  - the ids of the tags `pointee_tag` names share one numbering, below NextPointeeId: a
    copied track needs its own, and so does the track itself.
"""
import copy
import gzip
import json
import os
import re
import shutil
import xml.etree.ElementTree as ET

import config
from midi import ticks_per_quarter, voice_notes
from serum import PRODUCT, xfer_container
from wavetable import same_bytes

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, 'live_template.als')
CONTROLLER = os.path.join(HERE, 'serum_controller.json')
DENOMINATORS = (1, 2, 4, 8, 16)       # the meters Live can show
MAX_NUMERATOR = 99


# ---------------------------------------------------------------------- small values

def number(x):
    """A number as Live writes it: integers bare, everything else exact."""
    x = float(x)
    return str(int(x)) if x.is_integer() else repr(x)


def meter_code(numerator, denominator):
    return (numerator - 1) + 99 * (denominator.bit_length() - 1)


def live_meter(meter):
    """The meter Live will show: the piece's, or config's fallback when Live has none like it."""
    numerator, denominator = meter
    if denominator in DENOMINATORS and 1 <= numerator <= MAX_NUMERATOR:
        return meter
    print(f"  !! Live has no {numerator}/{denominator} meter; the set uses "
          f"{config.TIME_SIGNATURE[0]}/{config.TIME_SIGNATURE[1]} (TIME_SIGNATURE)")
    return config.TIME_SIGNATURE


def set_value(element, path, value):
    found = element.find(path)
    if found is None:
        raise KeyError(f"live_template.als has no {path}")
    found.set('Value', str(value))


def hex_block(blob, indent):
    """Hex as Live lays it out: 80 characters a line, one tab deeper than the tag."""
    text = blob.hex().upper()
    return ('\n' + ''.join(indent + '\t' + text[i:i + 80] + '\n' for i in range(0, len(text), 80))
            + indent)


# ------------------------------------------------------------------------ Serum's state

def processor_state(patch):
    """The patch as a host saves a loaded Serum: the processor's container."""
    return xfer_container(dict(component='processor', **PRODUCT),
                          dict(patch, component='processor'))


def controller_state(preset_name):
    """Serum's controller state, named for the preset."""
    with open(CONTROLLER) as handle:
        template = json.load(handle)
    return xfer_container(dict(template['header'], presetName=preset_name),
                          dict(template['patch'], presetName=preset_name))


def load_state(track, patch, preset_name):
    preset = track.find('DeviceChain/DeviceChain/Devices/PluginDevice/PluginDesc/'
                        'Vst3PluginInfo/Preset/Vst3Preset')
    for tag, blob in (('ProcessorState', processor_state(patch)),
                      ('ControllerState', controller_state(preset_name))):
        element = preset.find(tag)
        indent = re.match(r'\n(\t*)\t', element.text).group(1)
        element.text = hex_block(blob, indent)
    set_value(preset, 'Name', preset_name)


# ------------------------------------------------------------------------------ tracks

def pointee_tag(tag):
    """The tags whose ids share the set's one numbering (NextPointeeId)."""
    return (tag in ('AutomationTarget', 'ModulationTarget', 'Pointee')
            or tag.endswith('ModulationTarget') or tag.startswith('ControllerTargets.'))


def tracks_for(live, count):
    """`count` MIDI tracks: the template's, dropping the extra or copying them in turn,
    each copy with ids of its own."""
    holder = live.find('Tracks')
    template = [t for t in holder if t.tag == 'MidiTrack']
    if len(template) != len(holder):
        raise ValueError("live_template.als must hold MIDI tracks only")
    tracks = template[:count]
    for extra in template[count:]:
        holder.remove(extra)
    next_id = int(live.find('NextPointeeId').get('Value'))
    track_id = max(int(t.get('Id')) for t in template)
    device_id = max(int(d.get('Id')) for d in live.iter('PluginDevice'))
    while len(tracks) < count:
        track = copy.deepcopy(template[len(tracks) % len(template)])
        track_id, device_id = track_id + 1, device_id + 1
        track.set('Id', str(track_id))
        track.find('DeviceChain/DeviceChain/Devices/PluginDevice').set('Id', str(device_id))
        for element in track.iter():
            if 'Id' in element.attrib and pointee_tag(element.tag):
                element.set('Id', str(next_id))
                next_id += 1
        holder.append(track)
        tracks.append(track)
    set_value(live, 'NextPointeeId', next_id)
    return tracks


def fill_clip(track, name, notes, beats, meter):
    """The track's one clip, at bar 1 of the arrangement: `notes` as (onset, length) in
    beats with pitch and velocity, a key track per pitch."""
    clip = track.find('DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events/MidiClip')
    for path, value in (('CurrentStart', 0), ('CurrentEnd', number(beats)),
                        ('Loop/LoopStart', 0), ('Loop/LoopEnd', number(beats)),
                        ('Loop/StartRelative', 0), ('Loop/LoopOn', 'true'),
                        ('Loop/OutMarker', number(beats)), ('Loop/HiddenLoopStart', 0),
                        ('Loop/HiddenLoopEnd', number(beats)), ('Name', name)):
        set_value(clip, path, value)
    clip.set('Time', '0')
    for signature in clip.iter('RemoteableTimeSignature'):
        set_value(signature, 'Numerator', meter[0])
        set_value(signature, 'Denominator', meter[1])
    keytracks = clip.find('Notes/KeyTracks')
    template = keytracks[0]
    prototype = template.find('Notes')[0]
    for old in list(keytracks):
        keytracks.remove(old)
    note_id = 1
    for index, pitch in enumerate(sorted({pitch for _, _, pitch, _ in notes})):
        keytrack = copy.deepcopy(template)
        keytrack.set('Id', str(index))
        events = keytrack.find('Notes')
        for old in list(events):
            events.remove(old)
        for onset, length, note, velocity in notes:
            if note == pitch:
                event = copy.deepcopy(prototype)
                event.attrib.update(Time=number(onset), Duration=number(length),
                                    Velocity=str(velocity), OffVelocity='0', NoteId=str(note_id))
                events.append(event)
                note_id += 1
        set_value(keytrack, 'MidiKey', pitch)
        keytracks.append(keytrack)
    set_value(clip, 'Notes/NoteIdGenerator/NextId', note_id)


# --------------------------------------------------------------------------- the set

def set_tempo_and_meter(live, meter):
    mixer = live.find('MainTrack/DeviceChain/Mixer')
    code = meter_code(*meter)
    set_value(mixer, 'Tempo/Manual', config.TEMPO_BPM)
    set_value(mixer, 'TimeSignature/Manual', code)
    wanted = {mixer.find('Tempo/AutomationTarget').get('Id'): ('FloatEvent', config.TEMPO_BPM),
              mixer.find('TimeSignature/AutomationTarget').get('Id'): ('EnumEvent', code)}
    for envelope in live.findall('MainTrack/AutomationEnvelopes/Envelopes/AutomationEnvelope'):
        target = envelope.find('EnvelopeTarget/PointeeId').get('Value')
        if target in wanted:
            kind, value = wanted.pop(target)
            events = envelope.find('Automation/Events')
            if len(events) != 1 or events[0].tag != kind:
                raise ValueError(f"live_template.als: the {kind} envelope is not one event")
            events[0].set('Value', str(value))
    if wanted:
        raise ValueError("live_template.als has no tempo or meter envelope")


def write_live_set(voices, patches, total_ticks, meter, directory):
    """`<TITLE>.als` in `directory`. `voices` are compose's, `patches` each voice's Serum
    patch by name (serum.presets_for). Returns the file names written."""
    with gzip.open(TEMPLATE) as handle:
        root = ET.parse(handle).getroot()
    live = root.find('LiveSet')
    gain = 10 ** (config.LIVE_TRACK_GAIN_DB / 20)
    fader_top = float(live.find('Tracks/MidiTrack/DeviceChain/Mixer/Volume/MidiControllerRange/Max')
                      .get('Value'))
    if gain > fader_top:
        raise ValueError(f"LIVE_TRACK_GAIN_DB = {config.LIVE_TRACK_GAIN_DB}: Live's faders reach "
                         f"+6 dB. Nothing was written.")
    meter = live_meter(meter)
    beats = total_ticks / ticks_per_quarter()
    for voice, track in zip(voices, tracks_for(live, len(voices))):
        for path in ('Name/UserName', 'Name/EffectiveName', 'Name/MemorizedFirstClipName'):
            set_value(track, path, voice.name)
        notes = [(onset / ticks_per_quarter(), length / ticks_per_quarter(),
                  pitch, velocity)
                 for onset, length, pitch, velocity in voice_notes(
                     voice.notes, voice.velocities, voice.step_ticks, total_ticks)]
        fill_clip(track, voice.name, notes, beats, meter)
        load_state(track, patches[voice.name], f"{config.TITLE} {voice.name}")
        set_value(track, 'DeviceChain/Mixer/Volume/Manual', number(gain))
    set_tempo_and_meter(live, meter)
    # The piece is one cycle: it plays once (the loop off, set over the whole cycle, so
    # switching it on in Live repeats exactly that).
    for key, value in (('LoopOn', 'false'), ('LoopStart', 0), ('LoopLength', number(beats)),
                       ('LoopIsSongStart', 'false'), ('CurrentTime', 0)):
        set_value(live, f'Transport/{key}', value)

    filename = f"{config.TITLE}.als"
    text = '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding='unicode') + '\n'
    with open(os.path.join(directory, filename), 'wb') as raw, \
            gzip.GzipFile(fileobj=raw, mode='wb', filename='', mtime=0) as handle:
        handle.write(text.encode('utf-8'))      # mtime 0: the same piece, the same bytes
    print(f"  Saved: {filename}  ({len(voices)} tracks, {', '.join(v.name for v in voices)}: "
          f"each its clip and Serum on '{config.TITLE} <track>'; {config.TEMPO_BPM} BPM, "
          f"{meter[0]}/{meter[1]}, plays its {number(beats)} beats once, faders "
          f"{config.LIVE_TRACK_GAIN_DB:+g} dB)")
    return [filename]


# ------------------------------------------------------------------------ installing

def install_live_set(source_dir, filenames, project):
    """Copy the set into an Ableton project folder, never over a set already there: one
    with that name may hold the author's work. Returns what happened, in words."""
    if not project or not os.path.isdir(project):
        return (f"no Ableton project folder at {project!r} (LIVE_PROJECT); open the set "
                f"from live/ instead")
    said = []
    for name in filenames:
        if not name.endswith('.als'):
            continue
        source, target = os.path.join(source_dir, name), os.path.join(project, name)
        if not os.path.exists(target):
            shutil.copyfile(source, target)
            said.append(f"Live Set installed: {target}")
        elif same_bytes(source, target):
            said.append(f"Live Set already in place, unchanged: {target}")
        else:
            said.append(f"kept your {name} in {project} (it differs from this render: it may "
                        f"hold your work); this render's is live/{name}")
    return "\n  ".join(said)
