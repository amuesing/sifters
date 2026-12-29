"""The Ableton Live Set: open it and launch scene 1.

A track per voice, named for it, with Serum 2 on its preset, and its music in Session View:
one clip per statement of its rhythm ('A 1/40' ... 'A 40/40'), each one statement long, its
step times its period (40 sixteenths, or 40 of B's 5/32 quarter notes), shown as one bar of
the clip's own meter wherever Live has a meter that long. Each clip launches the next as it
ends (a follow action, Next, linked to the clip's length: Live times it exactly, outside
the global quantization); the last has none and its loop is off, so it plays out and every
track stops together, the whole cycle played once. The piece's tempo and meter; the
arrangement left empty, its loop off over the cycle; the faders at LIVE_TRACK_GAIN_DB.

THE ARRANGEMENTS (dois_66): where config renders several orders of the form, each is a
block of scenes of its own, one after another down the slots (the piece's own first), the
block's first scene named for its arrangement: launch that scene to hear it.

THE VARIATIONS (dois_70): each variation of the form is a pair of tracks beside the piece's
own ('A from 4', 'B from 4' ...), the pair and its clips in a colour of its own
(LIVE_VARIATION_COLORS), its clips in the same slots from scene 1, so scene 1 launches everything together and all of it ends together. A variation's tracks are off
(the track activator, Mixer/Speaker): the set opens as the piece's own, and switching a
track on or off, live or recorded into the arrangement as automation, is the author's.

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
    copied track needs its own, and so does the track itself;
  - a session clip is the arrangement's MidiClip, unchanged in shape, inside a ClipSlot's
    Value, and every clip-slot list holds one slot per scene; a clip's FollowAction codes
    its action as Live's menu orders it, 4 being Next (the one a new clip offers), and its
    LaunchQuantisation 0 is Global, under which a follow action is exact.
"""
import copy
import gzip
import json
import os
import re
import shutil
import xml.etree.ElementTree as ET

import config
from midi import meter_for, step_starts, tempo_bpm, ticks_per_quarter, voice_notes
from serum import PRODUCT, xfer_container
from wavetable import same_bytes

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, 'live_template.als')
CONTROLLER = os.path.join(HERE, 'serum_controller.json')
DENOMINATORS = (1, 2, 4, 8, 16)       # the meters Live can show
MAX_NUMERATOR = 99
FOLLOW_NEXT, FOLLOW_NONE = 4, 0       # Live's codes: Next, No Action
LAUNCH_GLOBAL = 0                     # a clip's launch quantization: Global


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


def scenes_for(live, count):
    """At least `count` scenes, each with its slot in every clip-slot list: the template's,
    or more copied from its last."""
    scenes = live.find('Scenes')
    lists = list(live.iter('ClipSlotList'))
    while len(scenes) < count:
        scene = copy.deepcopy(scenes[-1])
        scene.set('Id', str(max(int(s.get('Id')) for s in scenes) + 1))
        scenes.append(scene)
        for slots in lists:
            slot = copy.deepcopy(slots[-1])
            slot.set('Id', str(len(slots)))
            slots.append(slot)


def passes_of(notes, starts):
    """A voice's notes, (onset, length, pitch, velocity) in ticks, cut at its statements
    (`starts`: where each begins, and where the last ends): one list per statement, timed
    from its start. A clip ends where its statement does, so a note that would sound past
    it is refused rather than cut."""
    passes = {}
    for onset, length, pitch, velocity in notes:
        index = max(i for i, start in enumerate(starts[:-1]) if start <= onset)
        at, span = onset - starts[index], starts[index + 1] - starts[index]
        if at + length > span:
            raise ValueError(f"a note at tick {onset} lasts {length} ticks, past the end of its "
                             f"{span}-tick statement, where its clip stops. Nothing was written.")
        passes.setdefault(index, []).append((at, length, pitch, velocity))
    return passes


def session_clips(track, name, passes, lengths, meters, offset=0, prototype=None, color=None):
    """The voice's statements, a clip each in the track's first slots, scene 1 on: each one
    statement long (`lengths`, in ticks) in its own meter, named for its place ('A 2/40');
    each but the last launches the next as it ends, and the last, loop off and no follow
    action, plays out and stops. The arrangement keeps no clip: the template's is the shape
    every clip is copied from. An arrangement's block begins at slot `offset`; `color`, if
    given, is every clip's colour (else the template's)."""
    if prototype is None:
        events = track.find('DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events')
        prototype = events.find('MidiClip')
        events.remove(prototype)
    slots = track.findall('DeviceChain/MainSequencer/ClipSlotList/ClipSlot')
    tpq = ticks_per_quarter()
    count = len(lengths)
    for index in range(count):
        beats, meter = lengths[index] / tpq, meters[index]
        clip = copy.deepcopy(prototype)
        clip.set('Id', str(offset + index))
        notes = [(at / tpq, length / tpq, pitch, velocity)
                 for at, length, pitch, velocity in passes.get(index, [])]
        fill_clip(clip, f"{name} {index + 1}/{count}", notes, beats, meter)
        last = index == count - 1
        follow = clip.find('FollowAction')
        for key, value in (('FollowTime', number(beats)), ('IsLinked', 'true'),
                           ('LoopIterations', 1), ('FollowActionA', FOLLOW_NEXT),
                           ('FollowActionB', FOLLOW_NONE), ('FollowChanceA', 100),
                           ('FollowChanceB', 0),
                           ('FollowActionEnabled', 'false' if last else 'true')):
            set_value(follow, key, value)
        set_value(clip, 'LaunchQuantisation', LAUNCH_GLOBAL)
        if color is not None:
            set_value(clip, 'Color', color)
        slots[offset + index].find('ClipSlot/Value').append(clip)
    return prototype


def fill_clip(clip, name, notes, beats, meter):
    """One clip, `beats` long and played once (its loop off): `notes` as (onset, length) in
    beats with pitch and velocity, a key track per pitch."""
    for path, value in (('CurrentStart', 0), ('CurrentEnd', number(beats)),
                        ('Loop/LoopStart', 0), ('Loop/LoopEnd', number(beats)),
                        ('Loop/StartRelative', 0), ('Loop/LoopOn', 'false'),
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
    set_value(mixer, 'Tempo/Manual', tempo_bpm())
    set_value(mixer, 'TimeSignature/Manual', code)
    wanted = {mixer.find('Tempo/AutomationTarget').get('Id'): ('FloatEvent', tempo_bpm()),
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


def clip_starts(voice):
    """Each of a voice's clips' start ticks, and where the voice ends."""
    steps = step_starts(voice.durations)
    return [steps[i] for i in voice.clips] + [steps[-1]]


def block_offsets(blocks):
    """The first slot of each block (an arrangement): each block as tall as its most clips."""
    offsets, at = [], 0
    for _, voices, _ in blocks:
        offsets.append(at)
        at += max(len(voice.clips) for voice in voices)
    return offsets


def write_live_set(blocks, patches, meter, directory, lanes=()):
    """`<TITLE>.als` in `directory`. `blocks` are (arrangement or None, its voices, its
    length in ticks), a block of scenes each (`voices` are compose's); `lanes` are
    (variation label, its voices), a track per voice beside them, off; `patches` each
    voice's Serum patch by name (serum.presets_for). Returns the file names written."""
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
    for _, voices, total_ticks in blocks:
        if any(clip_starts(voice)[-1] != total_ticks for voice in voices):
            raise ValueError(f"the voices' statements do not fill the {total_ticks}-tick piece. "
                             f"Nothing was written.")
    offsets = block_offsets(blocks)
    _, last_voices, _ = blocks[-1]
    scenes_for(live, offsets[-1] + max(len(voice.clips) for voice in last_voices))
    scenes = live.find('Scenes')
    for (label, _, _), offset in zip(blocks, offsets):
        if label:
            set_value(scenes[offset], 'Name', label)
    names = [voice.name for voice in blocks[0][1]]
    extra = [(f"{voice.name} {label}", voice) for label, voices in lanes for voice in voices]
    palette = config.LIVE_VARIATION_COLORS          # a colour per variation, its pair in it
    tints = [palette[number % len(palette)]
             for number, (_, voices) in enumerate(lanes) for _ in voices]
    for _, voice in extra:
        if clip_starts(voice)[-1] != blocks[0][2]:
            raise ValueError(f"a variation's statements do not fill the {blocks[0][2]}-tick "
                             f"piece. Nothing was written.")
    tracks = tracks_for(live, len(names) + len(extra))
    clip_meters = {}
    for position, (name, track) in enumerate(zip(names, tracks)):
        for path in ('Name/UserName', 'Name/EffectiveName', 'Name/MemorizedFirstClipName'):
            set_value(track, path, name)
        prototype = None
        for (_, voices, total_ticks), offset in zip(blocks, offsets):
            voice = voices[position]
            starts = clip_starts(voice)
            notes = voice_notes(voice.notes, voice.velocities, voice.durations, total_ticks)
            lengths = [b - a for a, b in zip(starts, starts[1:])]
            # Each clip's own meter: one bar is one statement, wherever Live has a meter
            # that long.
            meters = [live_meter(meter_for(ticks) or config.TIME_SIGNATURE) for ticks in lengths]
            clip_meters.setdefault(name, set()).update(meters)
            prototype = session_clips(track, name, passes_of(notes, starts), lengths, meters,
                                      offset, prototype)
        load_state(track, patches[name], f"{config.TITLE} {name}")
        set_value(track, 'DeviceChain/Mixer/Volume/Manual', number(gain))
    for (name, voice), track, tint in zip(extra, tracks[len(names):], tints):
        for path in ('Name/UserName', 'Name/EffectiveName', 'Name/MemorizedFirstClipName'):
            set_value(track, path, name)
        set_value(track, 'Color', tint)
        starts = clip_starts(voice)
        notes = voice_notes(voice.notes, voice.velocities, voice.durations, blocks[0][2])
        lengths = [b - a for a, b in zip(starts, starts[1:])]
        meters = [live_meter(meter_for(ticks) or config.TIME_SIGNATURE) for ticks in lengths]
        clip_meters.setdefault(name, set()).update(meters)
        session_clips(track, name, passes_of(notes, starts), lengths, meters, color=tint)
        load_state(track, patches[voice.name], f"{config.TITLE} {voice.name}")
        set_value(track, 'DeviceChain/Mixer/Volume/Manual', number(gain))
        set_value(track, 'DeviceChain/Mixer/Speaker/Manual', 'false')     # off until wanted
    set_tempo_and_meter(live, meter)
    # The arrangement is empty; its loop stays off, set over the whole cycle, as in dois_54.
    beats = blocks[0][2] / ticks_per_quarter()
    for key, value in (('LoopOn', 'false'), ('LoopStart', 0), ('LoopLength', number(beats)),
                       ('LoopIsSongStart', 'false'), ('CurrentTime', 0)):
        set_value(live, f'Transport/{key}', value)

    filename = f"{config.TITLE}.als"
    text = '<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding='unicode') + '\n'
    with open(os.path.join(directory, filename), 'wb') as raw, \
            gzip.GzipFile(fileobj=raw, mode='wb', filename='', mtime=0) as handle:
        handle.write(text.encode('utf-8'))      # mtime 0: the same piece, the same bytes
    counts = {name: len(blocks[0][1][i].clips) for i, name in enumerate(names)}
    counts.update({name: len(voice.clips) for name, voice in extra})
    clips = ', '.join(f"{name} {counts[name]} ("
                      + ", ".join(f"{n}/{d}" for n, d in sorted(clip_meters[name]))
                      + ")" for name in names)
    if extra:
        clips += (f"; {len(extra)} variation tracks, off: "
                  + ", ".join(f"{name} {counts[name]}" for name, _ in extra))
    said = (f"; {len(blocks)} arrangements, a block of scenes each from scene "
            + ", ".join(f"{offset + 1} ({label})" for (label, _, _), offset in zip(blocks, offsets))
            if len(blocks) > 1 else "")
    print(f"  Saved: {filename}  ({len(names) + len(extra)} tracks, Serum on '{config.TITLE} <track>'; "
          f"a clip per statement in Session View: {clips}; scene 1 plays the {number(beats)} "
          f"beats once{said}; {tempo_bpm()} BPM, {meter[0]}/{meter[1]}, faders "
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
