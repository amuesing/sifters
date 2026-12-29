"""Serum 2 presets from the sieve: one for every voice, named for its track.

Each rule was worked out and measured in Serum itself in archive/dois_44_studies (percussion.py,
fm_pairs.py; the FM pair at 1:1 is the one the author chose). Here they are part of the
engine, and the presets are written straight in Serum 2's file format, so a render needs
neither Serum nor any library beyond Python's own.

THE DRUM, one rule for every voice; its own rhythm supplies the numbers:
  body      the voice's own wavetable (FM frames, dull to bright, see wavetable.py)
  pitch     the voice's attack rate, KIT_OCTAVES_UP octaves up: its tempo heard as pitch,
            and fixed: pitch tracking off on both oscillators, so every note plays the
            drum (OCT/SEM/FINE above MIDI note 0, where a non-tracking oscillator sits)
  filter    the note moves the filter instead: FILTER_TYPE with key tracking on, which
            Serum moves an octave per octave of notes (measured). The MIDI file's notes,
            the sieve in semitones in the form's order (pitch.py), so move the cutoff a
            semitone per semitone over a drum that keeps its pitch: the sieve heard as
            timbre, as Xenakis heard his late sieves. Velocity opens it as far as the
            table climbs from its dullest frame to its brightest, so every accent keeps
            its place dull to bright (measured: a filter that did not left the hardest
            accents all alike, and some darker than softer ones); at the voice's root key
            it sits FILTER_OCTAVES_UP above each accent's frame. FILTER_RESONANCE lets it
            sing faintly.
  decay     the voice's median gap between attacks: each stroke rings until the next
  strike    the pitch falls d semitones over one step, d the lattice's diagonal, the sum
            of the sieve's moduli exchanged: 13 = 8 + 5 for psappha (dois_46-52 fell 13/40
            of an octave, from the 40-step octave of dois_43, and in fact 416 cents, the
            amount having been reckoned at ~1.2 semitones a unit; it is 1.28)
  colour    velocity picks the frame, so the accent weather is heard as timbre: the
            softest accent the dullest frame, the hardest the brightest
  weight    velocity takes the level from KIT_LEVEL up to 1
  phase     every stroke starts at the start of its cycle (PHASE 0, RAND 0): Serum's own
            default, a random phase on every note, made two strokes at one velocity sound
            up to half an octave apart, as far as two accents (measured in dois_49)
THE FM PAIR adds a modulator:
  modulator the voice's COMPLEMENT table: every step the voice leaves out, by the same
            table rule. What a voice leaves out modulates what it keeps.
  ratio     1:1, the modulator at the carrier's pitch, following its strike
  depth     an envelope of its own over the median gap, scaled by velocity, so the accent
            weather is heard as brightness; at its peak (velocity 127) a full-scale
            modulator swings the voice's pitch by the pitch itself, down to 0 Hz and never
            through it: index 1 at 1:1, whatever the voice's pitch. Serum's FM swings the
            carrier by a number of HERTZ that rises as the fourth power of the depth
            (SERUM_FM_SWING_HZ below), so a low voice needs less depth than a high one.
            With the pitch fixed, every note gets the same index.

THE FORMAT, read from Serum 2.1.5's own files (undocumented):
  b'XferJson\\0' + uint64 header length + JSON header
  + uint32 payload length + uint32 2 + zstd(payload), the payload the patch as CBOR;
  header['hash'] is the MD5 of the zstd bytes. Every patch starts from Serum's own init
  patch, saved in serum_init.json.

Measured in Serum, not documented: with pitch tracking off the oscillator plays MIDI note
0, 8.18 Hz, and OCT/SEM/FINE move it from there; with tracking on, key k plays
8.18 Hz x 2^(k/12) moved by the same OCT/SEM/FINE, a negative FINE included (exact to 0.001
cent, dois_52). A tuning in the patch (`tuningName`, and `tuningData`, a .tun file's bytes)
retunes the keys exactly (dois_51). Oscillator A goes through filter 1 by default; the MG
Low 24's cutoff, its -12 dB point at no resonance, is 8.865 Hz x 2^(11.185 x the cutoff
value) with key tracking off (within 25 cents, 92 Hz to 936 Hz), and key tracking moves
it 2^((note - 32.35)/12) from there (dois_53, a flat test table at 10 Hz, tracking off).
NOTE and VELO are mod sources 17 and 16, envelopes 2 and 3 are 3 and 4, and a second code
of 16 scales a source by velocity; a coarse-pitch mod amount of 1 moves exactly 1.28
semitones (128 over the full amount: dois_53); a warp amount of 50 is depth 0.5; osc A's 'kFM_OSC' warp takes osc B, which
must be enabled but can be silent; the coarse pitch is continuous (up to +64 semitones).
Measured in dois_50 (a sine carrier, a full-scale sine modulator; the same at every carrier
and modulator pitch and both sample rates): the FM (B) warp swings the carrier by
55,850 Hz x depth^4, from 5.6 Hz at depth 0.10 to 1,429 Hz at 0.40.
"""
import copy
import hashlib
import json
import math
import os
import statistics
import struct
from compression import zstd

import config
from midi import tempo_bpm, ticks_per_quarter
from pitch import drum_hz, kit_octaves, root_key
from sieve import base_moduli, diagonal, voice_configs
from wavetable import climb_range, frame_count, install_files, serum_folder

SERUM_VERSION = ('2.1.5', 11.0)       # the Serum the format and the init patch come from
INIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'serum_init.json')
MIDI0_HZ = 8.175798915643707          # where a non-tracking oscillator sits
SERUM_FM_SWING_HZ = 55850.0           # measured: FM (B) swings the carrier this x depth^4
SEMITONES_PER_AMOUNT = 1.28           # measured: coarse pitch moved per unit of mod amount
FILTER_HZ, FILTER_OCTAVES = 8.865, 11.185   # measured: cutoff = this Hz x 2^(this x value);
                                            # a mod amount of 100 moves the value by 1
KEYTRACK_ANCHOR = 32.35               # measured: the note at which key tracking adds nothing
VELO, ENV2, ENV3_X_VELO = (16, 0), (3, 0), (4, 16)
WT_POS = ('WTOsc', 0, 6, 'kParamTablePos')
WT_POS_B = ('WTOsc', 1, 6, 'kParamTablePos')
WARP = ('WTOsc', 0, 0, 'kParamWarp')
LEVEL = ('Oscillator', 0, 1, 'kParamVolume')
COARSE = ('Oscillator', 0, 6, 'kParamCoarsePit')
COARSE_B = ('Oscillator', 1, 6, 'kParamCoarsePit')
CUTOFF = ('VoiceFilter', 0, 3, 'kParamFreq')
TAGS = ['sifters', 'FM pair', 'Percussion', 'Wavetable']


# ---------------------------------------------------------------- what the sieve gives

def drum(binary, step_seconds, octaves=None):
    """A voice's drum: the numbers its note layer gives the rule above (`octaves` above its
    attack rate: KIT_OCTAVES_UP unless given)."""
    octaves = config.KIT_OCTAVES_UP if octaves is None else octaves
    attacks = [i for i, on in enumerate(binary) if on]
    gaps = [(b - a) % len(binary) or len(binary) for a, b in zip(attacks, attacks[1:] + attacks[:1])]
    hz = drum_hz(binary, step_seconds, octaves)
    return {'attacks': len(attacks), 'attack_rate_hz': hz / 2 ** octaves, 'octaves': octaves,
            'pitch_hz': hz, 'root_key': root_key(hz),
            'decay_s': statistics.median(gaps) * step_seconds, 'step_s': step_seconds}


def pitch_controls(hz):
    """OCT, SEM and FINE above MIDI note 0, where an oscillator sits with pitch tracking
    off, that reach `hz` (OCT goes no higher than +4)."""
    semitones = 12 * math.log2(hz / MIDI0_HZ)
    octave = min(4, int(semitones // 12))
    rest = semitones - 12 * octave
    coarse = int(rest)
    return float(octave), float(coarse), round((rest - coarse) * 100, 2)


def lattice_numbers(cfg):
    """(moduli, diagonal, period) of the sieve a voice descends from."""
    moduli = base_moduli(cfg)
    return moduli, diagonal(moduli), math.prod(moduli)


def strike_semitones(cfg):
    """d semitones, d the lattice's diagonal, or 0 where the sieve has no lattice."""
    _, d, _ = lattice_numbers(cfg)
    return float(d) if d else 0.0


def filter_cutoff(hz, key):
    """The cutoff value at which the filter, key tracking on, sits at `hz` for `key`."""
    return (math.log2(hz) - (key - KEYTRACK_ANCHOR) / 12 - math.log2(FILTER_HZ)) / FILTER_OCTAVES


def fm_depth(pitch_hz):
    """The warp depth at which a full-scale modulator swings the carrier by `pitch_hz`."""
    return (pitch_hz / SERUM_FM_SWING_HZ) ** 0.25


# ------------------------------------------------------------------------- patches

def slot(source, target, amount):
    module, module_id, param_id, name = target
    return {'source': list(source), 'destModuleTypeString': module, 'destModuleID': module_id,
            'destModuleParamID': param_id, 'destModuleParamName': name,
            'plainParams': {'kParamAmount': float(amount)}}


def table_path(title, name):
    """Where Serum finds a table: its labelled folder (`title` is that folder's name)."""
    return f"{config.SERUM_PROJECT}/{title}/{name}.wav"


def from_the_start(wt):
    """The oscillator starts every note at the start of its cycle: PHASE 0, RAND 0."""
    wt.setdefault('plainParams', {}).update(kParamInitialPhase=0.0, kParamRandomPhase=0.0)


def drum_patch(init, title, cfg, numbers, frames):
    """The voice's drum on Serum's init patch, its table `frames` frames long."""
    voice = cfg['name']
    data = copy.deepcopy(init)
    wt = data['Oscillator0']['WTOsc0']
    wt['relativePathToWT'] = table_path(title, voice)
    wt['numFrames'] = frames * config.WAVETABLE_FRAME_SAMPLES
    from_the_start(wt)
    octave, coarse, fine = pitch_controls(numbers['pitch_hz'])
    data['Oscillator0']['plainParams'].update(
        kParamPitchTrack=0.0, kParamOctave=octave, kParamCoarsePit=coarse, kParamFine=fine,
        kParamVolume=config.KIT_LEVEL)
    data['VoiceFilter0']['plainParams'].update(  # filter 1, which osc A goes through
        kParamEnable=1.0, kParamType=config.FILTER_TYPE, kParamKeyTrack=1.0,
        kParamReso=float(config.FILTER_RESONANCE),
        kParamFreq=round(filter_cutoff(numbers['pitch_hz']
                                       * 2 ** (numbers['climb'][0] + config.FILTER_OCTAVES_UP),
                                       numbers['root_key']), 6))
    data['Env0']['plainParams'].update(          # Env 1, the level: one stroke
        kParamAttack=0.0, kParamHold=0.0, kParamDecay=numbers['decay_s'],
        kParamSustain=0.0, kParamRelease=numbers['decay_s'])
    data['Env1']['plainParams'].update(          # Env 2, the strike: one step long
        kParamAttack=0.0, kParamHold=0.0, kParamDecay=numbers['step_s'], kParamSustain=0.0)
    data['ModSlot0'] = slot(VELO, WT_POS, 100.0)
    data['ModSlot1'] = slot(VELO, LEVEL, round(100 * (1 - config.KIT_LEVEL), 6))
    data['ModSlot2'] = slot(ENV2, COARSE, strike_semitones(cfg) / SEMITONES_PER_AMOUNT)
    dullest, brightest = numbers['climb']        # velocity opens the filter as the table climbs
    data['ModSlot6'] = slot(VELO, CUTOFF, round(100 * (brightest - dullest) / FILTER_OCTAVES, 6))
    data['Global0']['plainParams'].update(kParamLimitSameNotePolyphony=1.0)
    return data


def fm_patch(init, title, cfg, numbers, frames):
    """The drum with its complement as an FM modulator at its own pitch."""
    voice = cfg['name']
    data = drum_patch(init, title, cfg, numbers, frames)
    a, b = data['Oscillator0'], data['Oscillator1']
    b['WTOsc1']['relativePathToWT'] = table_path(title, f'not {voice}')
    b['WTOsc1']['numFrames'] = frames * config.WAVETABLE_FRAME_SAMPLES
    from_the_start(b['WTOsc1'])
    b['plainParams'].update({k: a['plainParams'][k] for k in
                             ('kParamPitchTrack', 'kParamOctave', 'kParamCoarsePit', 'kParamFine')},
                            kParamEnable=1.0, kParamVolume=0.0)
    a['WTOsc0']['plainParams'].update(kParamWarpMenu='kFM_OSC', kParamWarp=0.0)
    data['Env2']['plainParams'].update(          # Env 3, the FM depth: the voice's ring
        kParamAttack=0.0, kParamHold=0.0, kParamDecay=numbers['decay_s'], kParamSustain=0.0)
    data['ModSlot3'] = slot(VELO, WT_POS_B, 100.0)
    data['ModSlot4'] = slot(ENV3_X_VELO, WARP, round(100 * fm_depth(numbers['pitch_hz']), 6))
    # The modulator follows the carrier's strike, so the 1:1 holds through it.
    data['ModSlot5'] = slot(ENV2, COARSE_B, data['ModSlot2']['plainParams']['kParamAmount'])
    return data


# -------------------------------------------------------------------------- format

def _head(major, n):
    if n < 24:
        return bytes([major << 5 | n])
    for code, size, fmt in ((24, 1, '>B'), (25, 2, '>H'), (26, 4, '>I'), (27, 8, '>Q')):
        if n < 1 << (8 * size):
            return bytes([major << 5 | code]) + struct.pack(fmt, n)
    raise ValueError(f"{n} is too large for CBOR")


def cbor(value):
    """CBOR (RFC 8949) for what a Serum patch holds: maps, lists, text, numbers, booleans."""
    if value is True:
        return b'\xf5'
    if value is False:
        return b'\xf4'
    if value is None:
        return b'\xf6'
    if isinstance(value, int):
        return _head(0, value) if value >= 0 else _head(1, -1 - value)
    if isinstance(value, float):
        return b'\xfb' + struct.pack('>d', value)
    if isinstance(value, str):
        data = value.encode('utf-8')
        return _head(3, len(data)) + data
    if isinstance(value, (list, tuple)):
        return _head(4, len(value)) + b''.join(cbor(item) for item in value)
    if isinstance(value, dict):
        return _head(5, len(value)) + b''.join(cbor(k) + cbor(v) for k, v in value.items())
    raise TypeError(f"cannot write {type(value).__name__} into a Serum patch")


PRODUCT = {'product': 'Serum2', 'productVersion': SERUM_VERSION[0],
           'url': 'https://xferrecords.com/', 'vendor': 'Xfer Records', 'version': SERUM_VERSION[1]}


def xfer_container(header, patch):
    """Serum 2's container (the format above), with the header's hash filled in. A preset
    file and a host's saved plugin state (live.py) are both one of these."""
    payload = cbor(patch)
    compressed = zstd.compress(payload, level=3)
    header = dict(header, hash=hashlib.md5(compressed).hexdigest())
    text = json.dumps(header, separators=(',', ':')).encode()
    return (b'XferJson\x00' + struct.pack('<Q', len(text)) + text
            + struct.pack('<II', len(payload), 2) + compressed)


def preset_bytes(patch, name, description, tags):
    """A .SerumPreset: the patch with a saved preset's fields, in Serum's container."""
    patch = dict(patch, fileType='SerumPreset', presetName=name, presetAuthor='sifters',
                 presetDescription=description, arpBankDisplayName='', clipBankDisplayName='')
    header = {'fileType': 'SerumPreset', 'presetAuthor': 'sifters',
              'presetDescription': description, 'presetName': name,
              'product': PRODUCT['product'], 'productVersion': PRODUCT['productVersion'],
              'tags': tags, 'url': PRODUCT['url'], 'vendor': PRODUCT['vendor'],
              'version': PRODUCT['version']}
    return xfer_container(header, patch)


# ------------------------------------------------------------------------- writing

def presets_for(base_binaries, units, heard):
    """{name: (patch, description)}, one for every voice: `<folder> <voice>`, the name of
    the track it plays. `heard` is the velocities the piece plays, a frame each."""
    with open(INIT) as handle:
        init = json.load(handle)
    seconds_per_tick = 60 / (tempo_bpm() * ticks_per_quarter())
    title, found, frames = serum_folder(), {}, frame_count(heard)
    for cfg in voice_configs():
        voice = cfg['name']
        numbers = drum(base_binaries[voice], units[voice] * seconds_per_tick, kit_octaves(cfg))
        numbers['climb'] = climb_range(base_binaries[voice], frames)
        what = ('the sieve' if 'sieve' in cfg else
                "its source's form, a stroke a statement" if cfg['relationship'] == 'form'
                else 'the same rhythm on a unit of its own')
        found[f'{title} {voice}'] = (
            fm_patch(init, title, cfg, numbers, frames),
            f"sifters FM pair, for track {voice} of {config.TITLE}'s MIDI. Voice {voice} "
            f"({what}): its own table of {frames} FM frames, dull to bright, at "
            f"{numbers['pitch_hz']:.1f} Hz (its attack rate, {numbers['octaves']} octaves "
            f"up, fixed: pitch tracking off), ringing over its median gap "
            f"({numbers['decay_s']:.3f} s), frequency-modulated 1:1 by its complement (not "
            f"{voice}), the FM decaying over the same gap and swinging the pitch by at most "
            f"the pitch itself; velocity picks the frame, softest the dullest; the note, a "
            f"step of its sieve in semitones from key {numbers['root_key']}, moves an MG Low 24 "
            f"cutoff semitone for semitone, {config.FILTER_OCTAVES_UP} octave(s) above the "
            f"drum at that key. Needs Serum's tables under "
            f"{config.SERUM_PROJECT}/{title}.")
    return found


def presets_folder(presets_root):
    """`Presets/User/<project>/<folder>` inside Serum's presets folder, labelled like the
    tables: `dois_59`."""
    return os.path.join(presets_root, 'Presets', 'User', config.SERUM_PROJECT, serum_folder())


def install_presets(source_dir, filenames, target_dir):
    """Copy the finished presets into Serum's browser, replacing what that one folder
    held, so a preset this render no longer makes cannot linger beside the new ones. A
    preset saved there by hand goes to the Trash, never deleted (see install_files)."""
    parts = os.path.normpath(target_dir).split(os.sep)
    if len(parts) < 4 or parts[-4:-2] != ['Presets', 'User']:
        raise ValueError(f"{target_dir} is not Presets/User/<project>/<version> inside a Serum "
                         f"presets folder; Serum's browser would not list it there")
    return install_files([(os.path.join(source_dir, name), name)
                          for name in filenames if name.endswith('.SerumPreset')],
                         target_dir, '.SerumPreset')


def write_presets(base_binaries, units, heard, directory):
    """Every preset as `<name>.SerumPreset`. Returns the file names."""
    written = []
    for name, (patch, description) in presets_for(base_binaries, units, heard).items():
        filename = f'{name}.SerumPreset'
        with open(os.path.join(directory, filename), 'wb') as handle:
            handle.write(preset_bytes(patch, name, description, TAGS))
        written.append(filename)
        print(f"  Saved: {filename}  (for track {name.split()[-1]})")
    return written
