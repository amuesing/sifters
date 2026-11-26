"""The composition's settings. README.md explains what each group means musically.

This file describes the piece; every other file works for any sieve (Principle VII).
"""
TITLE = 'dois_57'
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

# How long a note sounds. 'step' fills its step at GATE_RATIO (1.0 = the whole step, so
# notes abut). 'held' holds every note until the voice's next attack in its pass (a pass
# is a clip in the Live Set, which cannot hold a note into the next), so the sieve's gaps
# become durations and a synth's envelopes and wavetable position have time to move. A
# device that will not retrigger from a zero-length gap needs 'step' below 1.0.
ARTICULATION = 'step'
GATE_RATIO = 1.0

TIME_SIGNATURE = (4, 4)           # fallback only, if no meter fits a period
MAX_METER_NUMERATOR = 99          # Ableton's limit

# THE ACCENTS. Velocity is a property of the accent STATE, so these two settings are what
# the whole velocity profile is built from. None means derived from the sieve:
#
#   WEATHER = None          one accent per modulus the sieve uses, on the half of its
#                           residues the sieve's attacks favour, chosen so that every
#                           voice meets every on/off combination (the whole velocity
#                           profile in every voice). The same field for every voice.
#   SPAN_RESIDUES = None    one residue set per span modulus, derived so the passes parity
#                           forces differ as much as possible: every block half full, the
#                           closest passes furthest apart (see span.py).
#
# Naming either explicitly is checked the same way, BEFORE anything is written.
WEATHER = None

# What the search derives for psappha at these units, pinned so a render does not repeat
# the search; tests/test_derivation.py fails if the search ever disagrees. IF YOU CHANGE
# THE SIEVE OR A BASIC UNIT, set this back to None (`--suggest-span` reports on a set).
SPAN_RESIDUES = {64: (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 13, 15, 16, 17, 19, 22, 23, 24, 25, 26, 28, 30, 31, 35, 36, 37, 45, 46, 50, 51, 60), 40: (0, 1, 4, 6), 25: (0, 1, 7, 8, 9, 11, 14, 20, 22, 23), 16: (0, 1, 2, 3, 4, 5, 6, 7), 3: (0,)}

# THE VOICES, as Xenakis set this sieve's lines at the start of Psappha (lines B2, B1 and
# B3): A is the sieve; B its complement, so that between them they strike every step once;
# C the complement one step early, so it strikes the last stroke of every run of A, just
# before B takes over. D is the sieve itself on a unit of its own, Xenakis's metabola of
# the unit, the unit given by the sieve's moduli ('moduli': its source's step times the
# smallest modulus over the largest, 8 of D's steps in the time of 5 of A's). E stands for
# a voice on every unit Euclid's algorithm goes on to give ('remainders': 8 = 5 + 3,
# 5 = 3 + 2, 3 = 2 + 1, the algorithm that intersects two residue classes): E, F and G
# state the sieve 3, 2 and 1 times while A states it 5 times, on steps of 5/3, 5/2 and 5 of
# A's. So the piece is the sieve against itself at 8, 5, 3, 2 and 1: one cycle of 25 s,
# ending together once, and G's single statement is the piece.
INSTRUMENT_CONFIGS = [
    {
        'name': 'A',
        'sieve': '(8@0|8@1|8@7)&(5@1|5@3)|((8@0|8@1|8@2)&5@0)|((8@5|8@6)&(5@2|5@3|5@4))'
                 '|8@3|8@4|(8@1&5@2)|(8@6&5@1)',
        'duration': 'Sixteenth Note',
    },
    {
        'name': 'B',
        'derives_from': 'A',
        'relationship': 'complement',
        'duration': 'Sixteenth Note',
    },
    {
        'name': 'C',
        'derives_from': 'B',
        'relationship': 'shift',
        'shift_amount': -1,             # one step early, Psappha's B3
        'duration': 'Sixteenth Note',
    },
    {
        'name': 'D',
        'derives_from': 'A',
        'relationship': 'unit',         # the same rhythm, on a unit of its own
        'duration': 'moduli',           # 8 against 5 for psappha: 75 ticks
    },
    {
        'name': 'E',                    # E, F and G for psappha: a voice for every remainder
        'derives_from': 'A',
        'relationship': 'unit',
        'duration': 'remainders',       # 3, 2 and 1 statements: 200, 300 and 600 ticks
    },
]

# PITCH, as Xenakis made it (see pitch.py): the sieve is the scale, in semitones upward
# from each voice's drum over one period, not folded at the octave (40 semitones for
# psappha); a random walk orders it in time, from the middle note, a neighbouring note
# up or down at each stroke, by chance, bouncing off the ends. A walks its 27 notes, B the
# 13 A leaves out, C plays B's walk a stroke early, D walks A's notes by a chance of its
# own. The presets do not play the notes as pitch (tracking off): the walk moves each
# drum's filter, semitone for semitone, over a drum that keeps its pitch. The chance is
# fixed by each voice's rhythm and this number (and, for a voice on a unit of its own, the
# units' ratio): change it to hear another walk. 3 is the first roll
# (0, 1, 2 ...) in which neither A's nor B's walk climbs or falls pass after pass, or
# spends more than half a pass on the two notes at an end (0 climbed, and its last pass
# trilled on A's top two notes); checked again for dois_54's five passes.
PITCH_WALK_SEED = 3

# SERUM WAVETABLES: per voice a table with a frame for each velocity the piece plays,
# dull to bright (see wavetable.py). `--install-serum` copies them into Serum's
# Tables/<SERUM_PROJECT>/<TITLE>, a folder named for the version, so no two versions ever
# share a folder. Installing replaces that folder's files; it never merges.
WAVETABLES = True
WAVETABLE_FRAME_SAMPLES = 2048     # Serum's single-cycle frame length
SERUM_PROJECT = 'sifters'

# SERUM PRESETS: one per voice, named for its track ("dois_57 A"): a drum whose numbers
# come from the voice's own rhythm, frequency-modulated 1:1 by the voice's complement
# table, velocity picking the frame, through a filter the walk moves (see serum.py). The
# complement tables go into wavetables/ beside the voices' own; `--install-serum` installs
# both, and the presets under Presets/User/<SERUM_PROJECT>/<folder>. What is chosen, not
# derived:
SERUM_PRESETS = True
KIT_OCTAVES_UP = 4        # between a voice's attack rate and its drum's pitch: 86.4 Hz for
                          # A (dois_46-52 had 5). With the slower voices of dois_57 the kit
                          # runs from G at 17.3 Hz to D at 138.2 Hz: the author's choice
                          # (2026-11-11) over 5, which would lift G to 34.6 Hz. Measured in
                          # Serum, G's softest strokes are then close to inaudible (README)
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
LIVE_TRACK_GAIN_DB = 1.0   # measured in Serum: at +1 dB the seven voices peak near -2 dBFS
                           # (the four of dois_54-56 took +5 dB)
LIVE_PROJECT = _os.path.expanduser('~/Documents/Production/Ableton/Projects/dois Project')
