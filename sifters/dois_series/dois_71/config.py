"""The composition's settings. README.md explains what each group means musically.

This file describes the piece; every other file works for any sieve (Principle VII).
"""
TITLE = 'dois_71'
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
# Where renders go, a folder per kind of file.
OUTPUT_DIRS = {kind: _os.path.join(_HERE, kind)
               for kind in ('mid', 'wavetables', 'presets', 'live')}
TICKS_PER_QUARTER_NOTE = 480

# THE TEMPO is derived: the tempo at which the fastest step any voice plays lasts
# FASTEST_STEP_SECONDS (midi.tempo_bpm), to the nearest whole BPM. The author found 72 BPM by
# ear, slowing dois_59 down to follow its D (B since dois_60); there that voice's step (5/32
# of a quarter note) lasts 0.130 s, so that is the one number chosen, and any sieve gets the
# tempo that keeps its fastest voice there. A number in TEMPO_BPM overrides it.
FASTEST_STEP_SECONDS = 0.130
TEMPO_BPM = None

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
# What makes each statement different is THE TURN, Xenakis's metabola of the indices:
# the sieve entered at another of its steps (sieve.turn_shift). (dois_22-58 had a third,
# moving accent for this, its residues found by a search.)
WEATHER = None

# THE FORM (dois_60): the sieve's table, after Cage's micro-macrocosmic form, the whole
# divided as each part is (sieve.table_plans). A sieve on two coprime moduli is a table, a
# row per residue of the larger, a column per residue of the smaller (psappha's 8 x 5: 27
# strokes, 13 rests). Each cell is one statement of the sieve, entering it at that step,
# so each voice plays every turn of the sieve once: on sixteenths where the cell is a
# stroke, on the faster unit where it is a rest. A walks the table by rows and B by
# columns, so both fill the same time but change in different places, as Cage's players
# share a structure and displace each other within it. Psappha: 40 statements a voice,
# 4 min 53 s at 72 BPM. Where the table does not apply (not two voices on one rhythm, or
# moduli that are not coprime), each voice states its rhythm to parity, each pass turned,
# as dois_59 did. None asks for that always.
FORM = 'table'

# THE ARRANGEMENTS (dois_66): the orders A and B walk the table in, each the whole piece,
# its pitch, shadows and accents recomputed, so they can be heard side by side and one
# chosen. All are derived; they differ only in which residues turn, and which way
# (sieve.ARRANGEMENTS). 'backward': A by rows, B by columns, the residues moving up, so each
# statement enters the sieve 16 (A) or 25 (B) steps earlier (dois_60 to 63; 14 meetings).
# 'forward': the same read forwards (18 meetings). 'sieve': both moduli turn at every
# statement, so A enters the sieve at its steps in order, 0, 1, 2 ..., and B backwards, and
# the slow and fast statements follow the sieve's own rhythm (23 meetings). 'mixed': A
# forwards, B backwards (10 meetings). The FIRST is the piece's own: mid/<TITLE>.mid and
# the Live Set's first block of scenes; each other is mid/<TITLE> <name>.mid and a block of
# its own further down. Put the one you choose first; name one alone to render only it.
# The author chose 'forward' (2026-12-13); dois_66 keeps all four side by side.
ARRANGEMENTS = ('forward',)

# THE SEAMS (dois_68, Fable 5.2's proposal of 14 December): where a voice of the table
# changes speed, it passes through the units between the moduli instead of jumping
# (sieve.seam_stations). Psappha's slow step is 8 units and its fast step 5 (a unit is 15
# ticks), so a seam passes through 7 and 6, each held 8 steps (the larger modulus),
# mirrored about the barline: into fast, the slow statement's last 8 steps at 7 and the
# fast one's first 8 at 6; into slow, the fast statement's last 8 at 6 and the slow one's
# first 8 at 7. A jump of 60% becomes steps of 12-17% over 2.7 s. Each seam is zero-sum,
# the slow side giving up what the fast side gains, so every length and the common ending
# stay as they were; only a barline at a change of speed moves, by one sixteenth. The one
# thing chosen: that the seams are graded at all. None plays dois_67 note for note.
SEAMS = 'graded'

# THE START (dois_69, Fable 5.2's report of 27 December): where A and B begin their reading
# of the table. The reading itself is unchanged (which statement follows which); only its
# first cell moves, both voices together. 'framed': to where A opens and closes on the
# statements with the fewest fast ones in its first and last row, and, of those, where both
# voices close slow the longest (sieve.framed_offset). Psappha: the reading begins on step
# 36, so A opens on one full row (8@4) and closes on the other (8@3): calm at both ends,
# the fast statements gathering in two waves, the second larger, to a late climax that
# passes from B to A and back. None begins on step 0, as dois_60 to 68 did (dois_68 note
# for note). Chosen 2026-12-27, after the author's listening test and Fable's report.
START = 'framed'

# THE VARIATIONS (dois_71): the framed start chose one of a family. The family is every
# move whose reading opens and closes A on the rows with the fewest fast statements
# (Psappha: the five cells of row 4, steps 4, 12, 20, 28, 36); the longest slow close
# ranks first and is the piece (step 36). 'framed': the rest of the family, each rendered
# whole (mid/<TITLE> from <step>.mid, checked like the piece) and given a pair of tracks
# in the Live Set beside the piece's own ('A from 4', 'B from 4' ...), off, its clips in
# the same slots, so all of it starts with scene 1 and ends together at 4:53. A's sections
# line up across the family to within two sixteenths; B's do not, and B's runs fall early,
# in the middle, late or at both ends. Which sound, and when, is the author's: switch a
# track's activator, or record it into the arrangement. The one thing chosen: that the
# rule's other candidates are heard at all (2026-12-27). None: the piece alone (dois_69
# note for note).
VARIATIONS = 'framed'

# THE SHADOWS AT A REST (dois_71, Fable 5.2's proposal of 28 December): what C and D do when
# the voice they shadow plays a fast statement (a rest of the table), which brings no new
# note. 'toll': they strike again the note they struck last, held through that statement, so
# a run of fast statements is one low note tolled at the fast pace, under the climax too,
# where they used to fall silent. A new note always means a stroke of the form, a repeated
# one a rest. The note, the length and the accent all follow; the one thing chosen: that a
# rest in the form means "nothing new" to a shadow, not "nothing", struck again and not
# tied. None: silent through the fast statements, as dois_61 to 70 (dois_70 note for note).
SHADOWS = 'toll'

# THE VOICES: the sieve against itself, at the two speeds its moduli give. A is the sieve
# (Psappha's line B2), on sixteenths. B is the same rhythm on a unit of its own, Xenakis's
# metabola of the unit, the unit taken from the sieve's moduli ('moduli': its source's step
# times the smallest modulus over the largest): 8 of B's steps in the time of 5 of A's, so
# B states the sieve 8 times while A states it 5. Those two numbers are each voice's turn
# within the table (THE FORM), and the two units are its two speeds: in the table each voice
# plays both, and its own unit tunes its drum and its walk.
# A voice is a sieve of its own, or another voice's rhythm on a unit of its own
# ('relationship': 'unit', with a named 'duration', 'step_ticks', or 'moduli'), or another
# voice's FORM heard as a rhythm ('relationship': 'form', dois_61, Fable 5.2's proposal):
# THE SHADOWS. C is A's form: a step per statement of A's, striking where A's statement is
# slow (where the table's cell is a stroke), held through it, and through the fast ones
# silent or tolling its last note (SHADOWS, above): the sieve one scale up, in A's order, a clip per row of the table. D is B's, in B's
# order, a clip per column. So the duet of A and B up close is a duet of C and D over the
# whole piece, and the form's points are heard: each statement (a shadow's new note, or
# its last again), each row and column (the shadows' clips, and the weather read at their steps),
# and six of the meetings, where C and D strike together. Voices are named A, B, C ... in
# order (the author's rule, dois_60; B was D until dois_59).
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
        'relationship': 'unit',         # the same rhythm, on a unit of its own
        'duration': 'moduli',           # 8 against 5 for psappha: 75 ticks
    },
    {
        'name': 'C',
        'derives_from': 'A',
        'relationship': 'form',         # A's form heard: a stroke per statement of A's
    },
    {
        'name': 'D',
        'derives_from': 'B',
        'relationship': 'form',         # B's form heard
    },
]

# PITCH, as Xenakis made it (see pitch.py): the sieve is the scale, in semitones upward
# from each voice's drum over one period, not folded at the octave (40 semitones for
# psappha); a random walk orders it in time, from the middle note, a neighbouring note
# up or down at each stroke, by chance, bouncing off the ends. A walks its 27 notes, and B
# the same 27 by a chance of its own. The presets do not play the notes as pitch (tracking
# off): the walk moves each drum's filter, semitone for semitone, over a drum that keeps
# its pitch. The chance is fixed by each voice's rhythm and this number (and, for a voice
# on a unit of its own, the units' ratio): change it to hear another walk. 3 is the first
# roll (0, 1, 2 ...) in which A's walk neither climbs nor falls pass after pass, nor spends
# more than half a pass on the two notes at an end (0 climbed, and its last pass trilled
# on A's top two notes); chosen in dois_52. Since dois_59 each pass turns the sieve, and
# the walk is undone of the turn, so it plays the same notes stroke for stroke. B's
# walk fails the second test at 3 (20 and 16 of the 27 strokes of its passes 5 and 6 on
# its two lowest notes); 12 is the first roll in which both walks pass.
PITCH_WALK_SEED = 3

# THE ORDER OF THE NOTES (dois_62): 'form' orders them as the form orders the statements,
# after Cage's micro-macrocosmic form, the whole divided as each part is. Each voice visits
# the sieve's table in a fixed order (THE FORM): A by rows, B by columns. The first stroke
# cell a voice's form visits is its lowest note, the next its next note up, and so on to the
# last, its highest; a stroke always plays the note of the sieve step it sounds. So each
# statement plays the form in small, a melody of falling runs (A's: 1 27 20 14 9 2 23 ...
# of its 27 notes), every statement the same melody entered at its own step, and a shadow,
# striking once a statement, plays the same order from far off: a climb from the lowest
# note to the highest over the whole piece. Nothing is chosen: no coin, no seed. Where the
# table does not apply there is no such order, and the voices walk by chance as below
# ('walk', dois_52-61, Xenakis's random walk; PITCH_WALK_SEED its chance).
#
# 'arrival' (dois_63, Fable 5.2's proposal) is 'form' brought into time: a statement may
# play only the notes its voice's form has reached so far. A stroke plays its own note once
# its cell has been reached, otherwise the newest note reached (the lower of the two: the
# notes rise in the order they arrive); a statement entering on a rest brings nothing new.
# So A and B open in unison on the lowest note, the range grows from the bottom as each
# slow statement brings its note (the note its shadow strikes), and only the last
# statement, at 4:44, where all four voices strike the top note, plays the whole melody.
# The one convention chosen: an unreached stroke takes the newest note, not the nearest.
# 'form' plays dois_62 note for note.
#
# 'crossed' (dois_67, Fable 5.2's proposal of 13 December): each voice keeps its own notes,
# but they arrive as its PARTNER's form reaches them: a note of A's arrives at the tick B
# begins the slow statement on that note's cell, and B's when A does, at once, mid-
# statement. A stroke plays its own note once it has arrived, otherwise the newest arrival.
# B's columns bring A's notes in five rising runs, A's rows bring B's in eight, so the
# levels rise and fall in waves; while one voice is fast nothing arrives in the other, so
# its switches are heard there; the shadows strike what the partner receives (D A's, C
# B's). The unison opening stays; the top note arrives before the end (3:50 in A, 4:12 in
# B, in 'forward'). The one convention chosen, as before: an unreached stroke takes the
# newest arrival. 'arrival' plays dois_66 note for note.
PITCH_ORDER = 'crossed'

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
SHADOW_OCTAVES_UP = 5     # a shadow's drum, by the same rule, would sit below hearing (its
                          # strokes a statement apart: 1.3 Hz for C), so it is lifted by
                          # whole octaves: 5, the one number chosen, puts C at 41.5 Hz and D
                          # at 66.4 (A's and B's drums times 32/40)
KIT_OCTAVES_UP = 4        # between a voice's attack rate on its own unit and its drum's
                          # pitch: at 72 BPM 51.8 Hz for A, 82.9 Hz for B (dois_46-52 had 5;
                          # the author kept 4). The drums follow the tempo, by the author's
                          # choice; a voice keeps one patch for the whole piece.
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
LIVE_TRACK_GAIN_DB = 1.0   # measured in Serum (dois_62): A, B, C and D each peak between -10.7
                           # and -11.9 dBFS at 0 dB, the four together at -4.6; +1 dB keeps the
                           # mix at -3.6 dBFS, the headroom dois_59 to dois_61 had
# Each variation's pair of tracks, and their clips, in a colour of its own (an index into
# Live's clip palette), so the versions are told apart at a glance; the piece's own tracks
# keep the template's (A and B 14, C and D 3). In the family's order (from 4, 12, 20, 28),
# repeating if there are more. A choice of the eye, nothing derived: change them freely.
LIVE_VARIATION_COLORS = (6, 9, 11, 12)
LIVE_PROJECT = _os.path.expanduser('~/Documents/Production/Ableton/Projects/dois Project')
