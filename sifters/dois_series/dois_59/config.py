"""The composition's settings. README.md explains what each group means musically.

This file describes the piece; every other file works for any sieve (Principle VII).
"""
TITLE = 'dois_59'
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
# Where renders go, a folder per kind of file.
OUTPUT_DIRS = {kind: _os.path.join(_HERE, kind)
               for kind in ('mid', 'wavetables', 'presets', 'live')}
TICKS_PER_QUARTER_NOTE = 480
TEMPO_BPM = 120

# Named durations in quarter notes. A triplet or other grid sets 'step_ticks' instead, and
# 'moduli' derives a voice's step from its sieve (see the voices below). The MIDI file's
# resolution is TICKS_PER_QUARTER_NOTE, raised if a derived step needs it (midi.py).
DURATION_MULTIPLIER_KEY = {
    'Whole Note':         4,
    'Half Note':          2,
    'Quarter Note':       1,
    'Eighth Note':        0.5,
    'Sixteenth Note':     0.25,
    'Thirty-Second Note': 0.125,
}

# Velocity is a synth-control value; 0 would mean note-off.
MIN_VELOCITY = 1
MAX_VELOCITY = 127

# How long a note sounds: GATE_RATIO of its step (1.0 = the whole step, so notes abut).
# A device that will not retrigger from a zero-length gap needs it below 1.0.
GATE_RATIO = 1.0

TIME_SIGNATURE = (4, 4)           # fallback only, if no meter fits a period
MAX_METER_NUMERATOR = 99          # Ableton's limit

# THE ACCENTS. Velocity is a property of the accent STATE, and the accents are the WEATHER.
# None means derived from the sieve: one accent per modulus the sieve uses, on the half of
# its residues the sieve's attacks favour, chosen so that every voice meets every on/off
# combination (the whole velocity profile in every voice). The same field for every voice,
# lying the same way under every pass. A WEATHER named here is checked the same way,
# BEFORE anything is written.
#
# What makes each pass different is THE TURN (sieve.turn_shift), Xenakis's metabola of
# the indices: each time a voice restates the sieve, the residues of one modulus move up
# by one, the modulus equal to the number of statements parity gives the voice. For
# psappha A's 5 statements turn the residues of 5 and D's 8 those of 8, so each is home
# again exactly at parity, and no statement repeats another. (dois_22-58 had a third,
# moving accent for this, its residues found by a search.)
WEATHER = None

# THE VOICES: the sieve against itself, at the two speeds its moduli give. A is the sieve
# (Psappha's line B2), on sixteenths. D is the same rhythm on a unit of its own, Xenakis's
# metabola of the unit, the unit taken from the sieve's moduli ('moduli': its source's step
# times the smallest modulus over the largest): 8 of D's steps in the time of 5 of A's, so
# D states the sieve 8 times while A states it 5, and the two end together once, at 25 s.
# A voice is a sieve of its own, or another voice's rhythm on a unit of its own
# ('relationship': 'unit', with a named 'duration', 'step_ticks', or 'moduli').
INSTRUMENT_CONFIGS = [
    {
        'name': 'A',
        'sieve': '(8@0|8@1|8@7)&(5@1|5@3)|((8@0|8@1|8@2)&5@0)|((8@5|8@6)&(5@2|5@3|5@4))'
                 '|8@3|8@4|(8@1&5@2)|(8@6&5@1)',
        'duration': 'Sixteenth Note',
    },
    {
        'name': 'D',
        'derives_from': 'A',
        'relationship': 'unit',         # the same rhythm, on a unit of its own
        'duration': 'moduli',           # 8 against 5 for psappha: 75 ticks
    },
]

# PITCH, as Xenakis made it (see pitch.py): the sieve is the scale, in semitones upward
# from each voice's drum over one period, not folded at the octave (40 semitones for
# psappha); a random walk orders it in time, from the middle note, a neighbouring note
# up or down at each stroke, by chance, bouncing off the ends. A walks its 27 notes, and D
# the same 27 by a chance of its own. The presets do not play the notes as pitch (tracking
# off): the walk moves each drum's filter, semitone for semitone, over a drum that keeps
# its pitch. The chance is fixed by each voice's rhythm and this number (and, for a voice
# on a unit of its own, the units' ratio): change it to hear another walk. 3 is the first
# roll (0, 1, 2 ...) in which A's walk neither climbs nor falls pass after pass, nor spends
# more than half a pass on the two notes at an end (0 climbed, and its last pass trilled
# on A's top two notes); chosen in dois_52. Since dois_59 each pass turns the sieve, and
# the walk is undone of the turn, so it plays the same notes stroke for stroke. D's
# walk fails the second test at 3 (20 and 16 of the 27 strokes of its passes 5 and 6 on
# its two lowest notes); 12 is the first roll in which both walks pass.
PITCH_WALK_SEED = 3

# SERUM WAVETABLES: per voice a table with a frame for each velocity the piece plays,
# dull to bright (see wavetable.py). `--install-serum` copies them into Serum's
# Tables/<SERUM_PROJECT>/<TITLE>, a folder named for the version, so no two versions ever
# share a folder. Installing replaces that folder's files; it never merges.
WAVETABLES = True
WAVETABLE_FRAME_SAMPLES = 2048     # Serum's single-cycle frame length
SERUM_PROJECT = 'sifters'

# SERUM PRESETS: one per voice, named for its track ("dois_59 A"): a drum whose numbers
# come from the voice's own rhythm, frequency-modulated 1:1 by the voice's complement
# table, velocity picking the frame, through a filter the walk moves (see serum.py). The
# complement tables go into wavetables/ beside the voices' own; `--install-serum` installs
# both, and the presets under Presets/User/<SERUM_PROJECT>/<folder>. What is chosen, not
# derived:
SERUM_PRESETS = True
KIT_OCTAVES_UP = 4        # between a voice's attack rate and its drum's pitch: 86.4 Hz for
                          # A, 138.2 Hz for D (dois_46-52 had 5; the author kept 4)
KIT_LEVEL = 0.35          # the level at the softest accent; velocity takes it to 1
FILTER_TYPE = 'MgL24'     # Serum's MG Low 24, a Moog-style ladder low-pass, 24 dB/octave
FILTER_OCTAVES_UP = 1     # at the voice's root key the cutoff sits this far above each
                          # accent's frame (velocity opens it as the table climbs): for the
                          # softest, an octave above the drum, where dois_52 sounded the walk
FILTER_RESONANCE = 25.0   # percent: light, so the filter faintly sings the walk
# The FM depth is derived since dois_50: at velocity 127 it swings each voice's pitch by
# the pitch itself (serum.py); dois_49's chosen depth of 1.0 swung it far past hearing.

# THE LIVE SET: live/<TITLE>.als, ready to open and launch scene 1: a track per voice, named
# for it, Serum on its preset, and in Session View a clip per pass of its rhythm, each one
# pass long and launching the next, the last stopping (see live.py); TEMPO_BPM and the
# shared meter. `--install-serum` also copies it into LIVE_PROJECT, an Ableton project
# folder, never over a set of that name already there.
LIVE_SET = True
LIVE_TRACK_GAIN_DB = 6.0   # measured in Serum: the two voices peak at -9.5 dBFS at 0 dB
                           # (dois_59, its four accents), so the faders sit at Live's top,
                           # +6 dB (-3.5 dBFS)
LIVE_PROJECT = _os.path.expanduser('~/Documents/Production/Ableton/Projects/dois Project')
