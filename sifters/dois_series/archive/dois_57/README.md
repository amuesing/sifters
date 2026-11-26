# dois_57

The current version, and the starting point for a composition: twenty-five seconds of
seven percussion voices, derived entirely from one sieve (Xenakis's psappha): their rhythms
and the polyrhythm between them, their accents, their pitch, and the Serum instrument each
plays. The piece is one statement of its own sieve: the slowest voice states it once, the
others 2, 3, 5 and 8 times, and all of them end together once, at the end. In the Live Set
each statement is a clip of its own, so the repetitions can be counted, and each clip's
length is its voice's step times the sieve's 40. Change the sieve in `config.py` and all of
it recomputes, the number of voices included.

## Start here, in Ableton

1. **Once:** from this folder, `source .venv/bin/activate`, then
   `python3 compose.py --install-serum`. It renders the files, installs the presets and
   wavetables in Serum, and puts the Live Set, `dois_57.als`, in your Ableton project
   (`LIVE_PROJECT` in `config.py`). (A fresh checkout makes the environment first, with
   Python 3.14: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.)
2. **Open `dois_57.als` in Ableton and launch scene 1** (the first row's ▶ in Session
   View). Everything is set: 120 BPM, seven tracks **A** to **G**, Serum on each with its
   preset (`dois_57 A` on track A, and so on), the faders at +1 dB, where the seven peak
   near −2 dBFS (measured in Serum). Each track holds one clip per statement of its rhythm,
   down its slots:

   | track | clips | each clip | its bar |
   |---|---|---|---|
   | A, B, C | 5, `A 1/5` … `A 5/5` | 40 sixteenths: 10 beats | 40/16, one bar |
   | D | 8, `D 1/8` … `D 8/8` | 40 steps of 5/32 beat: 6.25 beats | 25/16, one bar |
   | E | 3, `E 1/3` … `E 3/3` | 40 steps of 5/12 beat: 16⅔ beats | none (it shows 4/4) |
   | F | 2, `F 1/2`, `F 2/2` | 40 steps of 5/8 beat: 25 beats | 50/8, one bar |
   | G | 1, `G 1/1` | 40 steps of 5/4 beat: 50 beats, the piece | 50/4, one bar |

   Each clip launches the next as it ends (a follow action, Next, linked to the clip's
   length, which Live times exactly); the last has none, so every track stops at 50 beats,
   together: the 25 seconds, once. Every clip is one bar of its own meter, so a clip that is
   not exactly one bar long is not its pass; only E's cannot be shown so, because no time
   signature has a bar of 16⅔ beats. The arrangement is empty. (Live's transport keeps
   running after the music ends, until you stop it.)
3. **Save it under a name of your own** before you change it. Installing never writes over
   a `dois_57.als` already in the project, but the copy in `live/` is replaced by every
   render.

Each speed is a track, so the piece can be heard a layer at a time: solo G for the sieve at
the pace of the piece, then add F, E, A and D to hear it at 2, 3, 5 and 8 times that.

**Change the tempo in `config.py`, not in Live.** Each drum's pitch, ring and strike are
computed from `TEMPO_BPM`: a tempo changed only in Live slows the rhythm and leaves the
drums where they were. Set it in `config.py` and run `compose.py --install-serum` again.

Without the set: drag `mid/dois_57.mid` into a set at 120 BPM (seven tracks), and on each
track load Serum and the preset with the track's name, from **User → sifters → dois_57**.

## What you are hearing

| track | voice | attacks per 40 steps | grid | its drum (fixed) | its notes: they move the filter |
|---|---|---|---|---|---|
| A | the psappha sieve (Psappha's line B2) | 27 | sixteenths, 125 ms | 86.4 Hz, rings 125 ms | a random walk on its own 27 notes, from key 41 |
| B | the complement of A: every step A leaves out (B1) | 13 | sixteenths | 41.6 Hz, rings 375 ms | a walk of its own on the 13 A leaves out, from key 28 |
| C | B one step early (B3) | 13 | sixteenths | 41.6 Hz, rings 375 ms | B's walk, a stroke early |
| D | A's rhythm on a unit of its own: 8 statements to A's 5 | 27 | 5/8 of a sixteenth, 78 ms | 138.2 Hz, rings 78 ms | a walk of its own on A's 27 notes, from key 49 |
| E | the same, 3 statements | 27 | 5/3 of a sixteenth, 208 ms | 51.8 Hz, rings 208 ms | a walk of its own on A's notes, from key 32 |
| F | the same, 2 statements | 27 | 5/2 sixteenths, 312 ms | 34.6 Hz, rings 312 ms | a walk of its own on A's notes, from key 25 |
| G | the same, 1 statement: the piece | 27 | 5 sixteenths, 625 ms | 17.3 Hz, rings 625 ms | a walk of its own on A's notes, from key 13 |

**The voices, as Xenakis set this sieve.** At the start of *Psappha* line B2 plays the
sieve, B1 its complement and B3 the complement one pulse early (Frontiers in Psychology,
2020, from the score and sketches); A, B and C are those three lines. A and B strike every
sixteenth once between them, meshing like gears, and C, inside A, strikes the last stroke
of every run of A, just before B takes over: the figure A, A with C, B comes eight times a
statement. D is the sieve itself moved to another unit of time, one of Xenakis's own
transformations of a sieve (the "unit" metabola), and E, F and G are that transformation
again, on the units the sieve goes on to give.

**The sieve against itself, and the cycle.** Every unit comes from the sieve's two
moduli, 8 and 5. D sets them against each other: 8 of its steps in the time of 5 of A's,
so it states the sieve 8 times while A states it 5 times. Euclid's algorithm, the one that
intersects two residue classes and so lies under every sieve, goes on from there:
8 = 5 + 3, 5 = 3 + 2, 3 = 2 + 1. E, F and G take those remainders and state the sieve 3, 2
and 1 times in the same span, on steps of 5/3, 5/2 and 5 sixteenths. All of them end
together where A ends its fifth statement (**parity**), and G only there: 25 seconds. So
the piece is one statement of its own sieve, at G's pace, inside which the same sieve is
stated 2, 3, 5 and 8 times; every statement is whole, and nothing ends together before
the end. For moduli with no common factor the algorithm always ends on 1, so any such
sieve brings a voice that states it once. The five strike together three times: at the
start, at the exact middle (12.5 s) and at 19.4 s.

**The accents.** One accent pattern, read off the sieve, lies over every voice, and one
moving accent makes each restatement different, so the rhythm repeats while the music
never does. The accents become velocity, one of eight values (1, 19, 37 … 127), and the
same accents give the same velocity in every voice.

**The pitch, as Xenakis made it.** He kept two acts apart: a sieve is a scale outside
time, and a separate procedure orders it in time. **The scale** is built as in his late
works: the semitone is the unit and nothing folds at the octave, so a voice's notes are
the steps of its sieve laid upward from its drum, 40 semitones (3⅓ octaves). A has 27 of
them, B the 13 A leaves out. **The order** is his random walk on a sieve (*Jonchaies*):
each stroke moves to a neighbouring note of the voice's sieve, up or down by chance,
bouncing off its ends, setting out from its middle note. C plays B's walk a stroke
early, and D walks A's notes by a chance of its own. The chance is fixed, so every render is the
same, and every restatement of the rhythm walks somewhere new: in 25 seconds A wanders
from 19 semitones above its drum down to the drum, up to 20 and back to 8, over 15 of its
27 notes. **The walk is heard as timbre, not pitch** (since `dois_53`): the drums keep their
pitch (pitch tracking off), and each note moves the drum's filter instead, a semitone per
semitone, as Xenakis heard his late sieves, as timbres.

**The sound.** Each voice is its own drum: its pitch is its attack rate, four octaves up;
it rings over its median gap between attacks; and each stroke falls 13 semitones (8 + 5,
the sieve's moduli summed) over one step. So the five voices that state the sieve are one
drum in five sizes, and their pitches stand as their statements do, 1 : 2 : 3 : 5 : 8 over
G's 17.3 Hz (17.3, 34.6, 51.8, 86.4 and 138.2 Hz): in semitones above G's key 0, 12, 19,
28 and 36, every one a step of A's sieve read as a scale. The slower the voice the longer
it rings, and the slower its stroke falls: G's 13 semitones take 625 ms. A voice's wavetable has **eight FM
frames, dull to bright**, one for each accent: from the voice's first number alone, a
sine, to its last number as deep in FM as the table's bound allows, in equal steps of
brightness. The numbers are read as the notes are, in semitones above the drum: a
harmonic is the voice's when its pitch, to the nearest semitone, lies on the voice's
sieve, so A's numbers within the sieve's 40 semitones (and D's, E's, F's and G's, whose
rhythm and so whose table is A's) are harmonics 1, 2, 3, 5, 6, 8 and 9, B's the 4 and 7 that A leaves out, and C's 6 and 9. Each step is an FM pair: the voice's number just
under the step is a sine carrier, and the lowest number its complement holds the sine
that modulates it, as deep as it takes to reach the step; every frame keeps within two
periods (harmonic 98). A second oscillator plays the complement's table as a live FM
modulator on top, gently: at the hardest accent it swings the drum's pitch by the pitch
itself. The drum goes through **a Moog-style ladder low-pass** (Serum's MG Low 24, light
resonance) that the walk moves and velocity opens, as far as the table climbs, so every
accent keeps its place dull to bright wherever the walk is (measured in Serum); low in the
walk the drum is darker, high in it the frames come through whole. Every stroke starts at
the start of its cycle, so two strokes at one velocity are the same. **Velocity drives
the drum's colour, level and FM; the walk drives the filter.**

## Developing it in Ableton

- **Velocity is the material.** Editing a note's velocity changes its timbre, loudness
  and brightness together. Serum shares the eight frames evenly among velocities (1-15
  plays the first, 16-31 the second … 112-127 the last), so the eight values the piece
  uses each play their own frame, and any velocity you write plays the frame whose share
  it falls in: brighter as it rises, a step at a time.
- **The cycle is the unit of form.** The piece is one complete cycle; longer forms are
  built here, from cycles. Xenakis's own next step in *Psappha* is a metabola: from pulse
  40 the same lines play the sieve with its moduli changed, 8 to 7 and 5 to 6 (27 strokes
  over 42 steps, agreeing with the original for six pulses and then going its own way).
- **A note moves the filter, not the pitch.** Each voice's scale starts on the key
  nearest its drum: A on key 41 (F1 in Ableton's names), B and C on 28 (E0), D on 49 (C#2),
  E on 32 (G#0), F on 25 (C#0), G on 13 (C#-1).
  Moving a note up a semitone moves the filter's cutoff up a semitone; the drum stays where
  it is. Another instrument would play the same keys as pitches near the drums'. A note
  moved off its sieve still plays; it just leaves the sieve.
- **Abutting notes.** A note fills its step, so half the notes of A, D, E, F and G end on
  the tick the next begins. Serum retriggers them; a device that will not needs
  `GATE_RATIO = 0.5` in `config.py`.

## Changing the piece

Everything specific is in `config.py`: the sieve, how the voices relate (complement,
shift, intersection, union, retrograde, augmentation, unit), each voice's grid (a named
duration, a number of ticks, `'moduli'`: its source's step times the sieve's smallest
modulus over its largest, or `'remainders'`: one voice for every remainder Euclid's
algorithm leaves between those two, named from the entry's own name on), tempo, the
velocity range, the note length, the walk's chance (`PITCH_WALK_SEED`: another number is
another walk, the rhythm and accents untouched), two chosen numbers for the drums
(`KIT_OCTAVES_UP`, `KIT_LEVEL`), and three for the filter (`FILTER_TYPE`,
`FILTER_OCTAVES_UP`, `FILTER_RESONANCE`). After changing the sieve or a grid, set
`SPAN_RESIDUES = None` so the accents are derived again. Then run
`python3 compose.py --install-serum` and reload the presets.

A setting that cannot work is refused before anything is written, with the reason: an
accent that would push past parity, accents that would leave two restatements identical,
a sieve too sparse to tell its restatements apart, a walk seed that is not a whole
number, drums too high on the keyboard for a scale above them, `'moduli'` or
`'remainders'` on a voice with no source or a sieve in one modulus, a sieve in three
moduli whose slowest voices cannot meet every accent state (take the `'remainders'` voice
out for such a sieve). A derived step that is not a whole number of ticks
raises the file's resolution instead (a 7 × 5 sieve's 5/7 renders at 3,360 ticks a quarter
note).

## Files

```sh
python3 compose.py                        # render and verify
python3 compose.py --install-serum        # the same, then install in Serum
python3 compose.py --suggest-span         # report on the moving accent, write nothing
python3 -B -m unittest discover -s tests  # 179 tests, about two and a half minutes
```

| folder | what a render makes |
|---|---|
| `mid/` | `dois_57.mid`: a track per voice, 24,000 ticks (25 s at 120 BPM), each in its own meter, a statement a bar: A, B and C 5 bars of 40/16, D 8 of 25/16, F 2 of 50/8, G 1 of 50/4 (E, whose statement no meter can bar, takes D's 25/16) |
| `wavetables/` | 14 Serum tables: each voice's, and its complement's (`not A` …), 8 FM frames, dull to bright |
| `presets/` | 7 Serum presets, `dois_57 A` to `dois_57 G`, one per track: drum, FM pair, filter |
| `live/` | `dois_57.als`: the Live Set, a track per voice, Serum on its preset and a clip per pass in Session View, played once |

Every file is read back and checked before it replaces anything; a failed check leaves the
last render as it was. A render of the same code and settings gives the same bytes, in any
folder.

| module | does |
|---|---|
| `config.py` | the piece: sieve, voices, grids, accents, the walk's seed, drum and filter constants |
| `compose.py` | runs everything below in order |
| `sieve.py` | evaluates sieves, measures their periods, derives the voices, and lists the voices to render (`'remainders'` written out by Euclid's algorithm) |
| `accents.py`, `span.py` | the shared accents, the moving accent, velocity |
| `pitch.py` | the scale and the walk: each note's key (heard through the filter) |
| `midi.py` | timing (each voice's unit, `'moduli'` and `'remainders'` derived, and the file's resolution), meter, writing and reading MIDI, staging |
| `wavetable.py` | the Serum wavetables (the FM frames, dull to bright), and installing them |
| `serum.py`, `serum_init.json` | the Serum presets, written in Serum's own format |
| `live.py`, `live_template.als`, `serum_controller.json` | the Live Set, written into a set Live saved itself |
| `check.py` | verifies every file, recomputing what it checks its own way |

## The principles, and how they are held

- **I. A duration states the period.** A voice lasts the period of everything that shapes
  it: its sieve's 40 steps on its own grid, times the moving accent that makes each
  restatement different, so 24,000 ticks for all seven. Nothing is padded or cut, and equal
  lengths are never imposed: parity (II) earns them. Since `dois_57` the piece's own length
  is such a period: G states the sieve once, on a step of 5 sixteenths, and that statement
  is the piece.
- **II. Parity at the first convergence.** 24,000 ticks is the first tick all seven end
  together, and the piece ends there; the tests prove nothing shorter works, by brute
  force. With G, principles I and II are one fact: the first moment every voice ends is
  the end of one statement of the sieve.
- **III. One weather, and nothing repeats identically.** One accent pattern over every
  voice; every restatement of every voice is checked to differ (all 5 of A, B and C, all
  8 of D, E's 3 and F's 2; G has only the one).
- **IV. The moving accent is exactly as long as parity needs**, on the smallest modulus
  that reaches it: 25 for the sixteenths and 64 for D's steps (the sieve's moduli squared:
  A must pass 5 times and D 8, and the period 40 holds one 5 and one 8 already), 3 for E's
  three statements, 16 for F's two. G states its rhythm once, so nothing of its has to
  move: its third accent takes its whole 40-step layer. One per grid since `dois_54`, so
  voices that strike together on one grid always carry one velocity; with five grids the
  one forced exception to "one weather" now takes four forms.
- **VII. The engine is general.** Only `config.py` names this piece; the tests render other
  sieves and other grids end to end. Another sieve brings its own voices: 7 × 5 leaves
  Euclid 2 and 1, so it renders with six. A sieve in three moduli (8 × 5 × 3) renders with
  the four written-out voices and is refused with the slowest ones (Known limits).

Derived, not chosen: every rhythm; D's unit, and E's, F's and G's (the moduli, and what
Euclid's algorithm leaves between them), and so the polyrhythm, how many voices there are
and the piece's length;
the accents, the moving accent's moduli and the velocities, parity,
each voice's meter (a statement a bar), the strike's 13 semitones, each voice's notes (its
sieve, from its drum's key), the wavetables (their numbers from the sieve in semitones, how many frames,
the climb, every frame's FM pair and its depth), each drum's pitch, decay, modulator and
FM depth, and how far velocity opens the filter (the table's climb).
Chosen: the sieve, how the voices relate (Xenakis's own for this sieve), A's grid,
tempo, velocity range, gate, the
semitone as the unit (Xenakis's), the walk's chance, the two drum constants, and the
filter's type, resonance and place (an octave above each accent's frame).

## Known limits

- **G's drum is 17.3 Hz, below hearing, and its softest strokes are close to inaudible.**
  The kit runs from G to D's 138.2 Hz by the author's choice of the lower setting
  (`KIT_OCTAVES_UP = 4`, 2026-11-11). Measured through Serum, G's softest accent is about
  19 dB (A-weighted) under A's softest, and 12 of its 27 strokes fall on its two faintest
  accents; from its third accent up its partials carry it, and its brightest strokes are
  the loudest in the piece. F's softest accent (4 strokes, a sine at 34.6 Hz) is faint on
  small speakers. `KIT_OCTAVES_UP = 5` lifts every drum an octave (G to 34.6 Hz, each of
  its strokes heard), at a cost measured the same way: D's two brightest accents then pass
  16 kHz and come out equally bright in the upper part of its walk.
- **Seven voices are dense:** 643 strokes in 25 seconds, 25.7 a second (dois_56's four had
  481). The tracks are there to be muted.
- **A sieve in three moduli cannot carry the slowest voices.** Three shared accents and a
  moving one make sixteen accent states, and no weather lets a voice that states its
  rhythm once or twice meet them all, so the run refuses and says which voices. Take the
  `'remainders'` entry out of `config.py` for such a sieve; it then renders as before.
- **E's clips are not one bar.** Its statement is 16⅔ beats (40 steps of 5/12 of a beat),
  and every time signature's beat holds a factor that is not in it. Its clips are exactly
  that long and show 4/4; its MIDI track takes D's 25/16, which its length fills in whole
  bars.
- The presets are written in Serum 2.1.5's own format, which Xfer does not document. A
  later Serum is expected to open them, as it opens older presets, but a major update may
  need the format re-read. A preset plays only with its tables installed.
- The Live Set is written into `live_template.als`, a set Live 12.4.6 saved (four MIDI
  tracks, Serum 2 on each), in a format Ableton does not document either. A later Live opens
  older sets; if one ever will not, save such a set from it and make that the template.
  The follow actions' codes (4 is Next, launch quantization 0 is Global) are read from sets
  Live saved, and their timing from Live 12's manual: a follow action fires exactly at the
  clip's end unless the clip's own quantization is set to a value.
- A clip cannot hold a note into the next clip, so with `ARTICULATION = 'held'` a note is
  held to the voice's next attack or the end of its pass, whichever comes first, in the MIDI
  file as in the set. The piece plays `'step'`, where every note is one step long.
- A frame that is its carrier alone is a sine at that number. B's sieve misses every
  semitone that a harmonic below the 4th lands on, so its first number is harmonic 4 and
  its softest accent a sine two octaves above its drum. It follows from the sieve, and the
  frames with FM all keep the drum's pitch.
- Within one period of 40 semitones the harmonic series is sparse, so a voice has few
  numbers (A seven, B and C two): several neighbouring frames share a pair and differ in
  depth, still a full step of brightness apart (0.38 octave for C's closest, 0.51 to 1.23
  for the others). A very short sieve can leave a voice none at all (a 12-step sieve's
  complement, missing the fundamental): it is refused, with nothing written.
- The FM depth rests on Serum 2.1.5's FM measured in dois_50 (a swing of 55,850 Hz times
  the depth to the fourth power, for a full-scale modulator); a Serum that changes it
  needs it measured again.
- The filter's place rests on Serum 2.1.5's cutoff law, measured in dois_53 (within 25
  cents from 92 Hz to 936 Hz; F's and G's filters sit below that). Measured again
  through Serum for all seven voices, over each stroke's whole ring: every accent of every
  voice climbs, at the lowest, the middle and the highest key of its walk. The closest are
  C's two softest low in its walk (0.04 octave: they differ in level more than in
  colour), then D's and A's (0.11 and 0.12); E's, F's and G's are all at least 0.24 apart.
- The walk is chance: its shape is the seed's. Seed 3 is the first that keeps both walks
  from climbing or falling pass after pass, or trilling at an end, over dois_54's five
  passes (`config.py`); others are a number away. The walks of D, E, F and G, each rolled
  by a chance of its own, had no part in that choice: D sits on its two lowest notes for
  most of its fifth and sixth passes and reaches 14 of its 27 notes; E stays in the upper
  half of its scale (11 notes, 16 to 31 semitones above its drum), F reaches 15 notes and
  G, with 27 strokes in all, 8.
- The moving accent's residues come from a search: exhaustive for 25, 16 and 3, a local
  search for D's 64 and G's 40 that says it may have missed the best. Five passes leave
  each pair fewer steps to differ at than dois_53's four: the closest passes anywhere
  (C's) differ at 6 steps. E's three differ at 16 strokes or more, and F's two at every
  stroke.
- The checks are structural; how it sounds is the composer's to judge.
- `--install-serum` makes Serum's `sifters/dois_57` folders hold exactly what the render
  makes, so versions never mix. Anything else in them, or a preset saved over in Serum, goes
  to the Trash, never away: save your own variations in a folder of your own.

## What dois_57 changed

**Three more voices, at the speeds Euclid's algorithm gives, so the piece is one statement
of its own sieve.** A, B, C and D are `dois_56`'s note for note, and their tables byte for
byte; E, F and G are new, and the faders moved.

- **E, F and G.** One entry in `config.py`, `'duration': 'remainders'`, stands for a voice
  on every unit Euclid's algorithm leaves between the sieve's largest and smallest modulus:
  8 = 5 + 3, 5 = 3 + 2, 3 = 2 + 1. They play A's rhythm on steps of 5/3, 5/2 and 5
  sixteenths, stating it 3, 2 and 1 times while A states it 5 times and D 8. Parity is where
  it was, 24,000 ticks, 25 seconds; G's one statement fills it.
- **One drum in five sizes.** A drum is its voice's attack rate four octaves up, so the
  five stand as 1 : 2 : 3 : 5 : 8 over G's 17.3 Hz, and those five pitches are steps 0,
  12, 19, 28 and 36 of A's sieve read in semitones. E, F and G share A's table, ring one
  of their own steps (208, 312 and 625 ms), and walk A's notes each by its own chance.
- **The engine.** `sieve.voice_configs()` lists the voices to render and every module
  reads them there, so a sieve with other moduli brings its own: 7 × 5 renders with six
  voices (Euclid leaves 2 and 1). A voice's step is its source's times the smallest modulus
  over the statements it makes (`midi.moduli_unit`). A statement no meter can bar (E's 16⅔
  beats) takes the ensemble's bar in the MIDI file.
- **Checked another way.** The check reads the voices from `config.py` itself, finding the
  remainders by repeated subtraction, and counts each voice's statements from its track's
  own onsets: "A 5, D 8, E 3, F 2, G 1". A writer that gives E four statements is refused,
  as is the entry on a sieve in one modulus. 179 tests, 21 of them new.
- **Measured through Serum.** The seven voices peak at −2.95 dBFS with the faders at 0 dB,
  so the faders are at +1 dB (dois_56's +5 dB would clip). Every accent of every voice
  climbs dull to bright at the lowest, middle and highest key of its walk. G's drum is
  below hearing and its softest strokes are close to inaudible: the author chose to keep
  the low kit (Known limits).
- **Change the tempo in `config.py`.** The README now says so: the drums are computed from
  it, and a tempo changed only in Live leaves them behind.

## What dois_56 changed

**D walks by a chance of its own; every track in its own meter; Principle I restated.** A,
B and C are `dois_55`'s note for note, and every table byte for byte; only D's notes and the
MIDI tracks' meters changed.

- **D's passes no longer repeat.** `dois_54` had D read A's walk stroke by stroke, "at its
  own pace", and D has 216 strokes to A's 135, so the reading wrapped: D's passes 6, 7 and
  8 played exactly the notes of 1, 2 and 3, and only their velocities differed (14 of 27
  strokes). Principle III held to the letter and not to the ear. Now a unit metabola walks
  its source's notes by a chance of its own, the roll taking the units' ratio (5/8) with
  the rhythm and `PITCH_WALK_SEED`; A, B and C roll as before. D's eight passes are all
  different, the closest two at 14 keys and 21 of 27 strokes in key or velocity.
- **A statement a bar, in every track.** The MIDI file gave every track 25/16, D's
  statement, because that bar divides every voice's full length, so A's bars cut its own
  statements. Now each track's meter is its own statement (A, B and C 40/16, D 25/16), as
  the Live Set's clips already had it; the Live Set's song meter stays 25/16, the shortest.
- **Principle I, as practised.** Its text said equal track lengths are not a goal, while
  Principles II to IV make equal length the definition of the piece. It now says what the
  code does: a voice lasts the period of everything that shapes it, rhythm times moving
  accent, which parity earns rather than imposes. And the moving accent's moduli, 25 and
  64, are named for what they are: the sieve's own moduli squared, so the one forced
  exception to "one weather" is itself derived from the sieve.
- **Checked another way.** The check's own reading of the walk rolls a unit metabola's
  coin with the units' ratio, and reads no note of D from A. A test holds D's passes apart
  and its line apart from A's; another grows the Live Set's scenes past the template's 40
  for a voice that needs them. 158 tests.

## What dois_55 changed

**The Live Set holds a clip per pass, in Session View.** The music is `dois_54`'s, note for
note (the MIDI file's every note and its tables, byte for byte); only the set is new.

- **A clip per pass.** `dois_54` put each voice's 25 seconds in one arrangement clip.
  Now each track holds a clip for every statement of its rhythm, `A 1/5` to `A 5/5` and
  `D 1/8` to `D 8/8`, so the number of clips is the number of restatements parity asks of
  that voice, and each clip is one pass: its step times the sieve's 40 (10 beats for A, B
  and C, 6.25 for D), shown as one bar of the clip's own meter, 40/16 and 25/16. This is
  how the author's own `100926dois.als` held the music, in Session View, where each
  repetition can be seen; that set held the whole cycle in one clip per track.
- **Played once, by follow actions.** Scene 1 starts every track; each clip launches the
  next as it ends (Next, linked to its length; Live times it exactly) and the last plays
  out and stops, every track at 50 beats. A clip does not loop, so a pass can never repeat
  identically.
- **Checked another way.** The check finds each voice's pass for itself, its step from
  `config.py` and the fewest steps its track in the MIDI file repeats in, then holds the
  set to it: one clip per pass in slots 1 onward, each one pass long and one bar of its
  meter, named for its place, holding exactly that pass's notes; the chain of follow
  actions, the last stopping; nothing in the arrangement. A missing pass, a clip of another
  length, a broken chain, a looping clip and a clip left in the arrangement are each
  caught. 157 tests.
- **Held notes keep to their pass.** A clip stops its notes when the next launches, so
  `'held'` now holds a note to the next attack or the end of its pass, in the MIDI file as
  in the set; `'step'`, which the piece plays, is unchanged.

## What dois_54 changed

**The voices as Xenakis set this sieve, a polyrhythm from its moduli, and one cycle that
ends.** Over `dois_53`'s 20 seconds A and B keep every onset, length and key they had
(their tables too, byte for byte; D's table is A's); C, D, the length, the accents'
moving part, and so the velocities, and the Live Set's ending changed.

- **C is Psappha's third line.** Xenakis's own score of *Psappha* sets this sieve's first
  three lines as the sieve, its complement, and the complement one pulse early; A and B
  already were the first two. C, A shifted 13 steps since `dois_15` (the old pitch
  lattice's diagonal), doubled 20 of A's strokes and 7 of B's at a borrowed distance. Now
  it is B one step early, inside A, on the last stroke of every run of A.
- **D is the sieve on its own unit, and the unit comes from the sieve.** D was A & C
  replayed on triplets, a 4:3 chosen in `config.py`; 40 of its 60 strokes fell between
  sixteenths, and only 10 where A and C met. Now D is A's rhythm on a step of the sieve's
  smallest modulus over its largest (`'moduli'`), 8 against 5: the polyrhythm is the
  sieve's own, and the piece's length follows from it.
- **One cycle, played once.** 25 seconds, the first moment all four end together: A, B
  and C state their rhythm 5 times, D 8. The Live Set no longer loops (the loop is set
  over the cycle, off); the bar is 25/16, D's statement.
- **The engine.** A voice's step can be `'moduli'`, and the file's resolution rises when a
  derived step needs it, so other sieves keep working: 7 × 5 renders at 3,360 ticks a
  quarter note, and the 11 × 3 sieve, refused while D was A & C, now renders. The moving
  accent takes one modulus per grid (the LCM of what its voices need), which a fifth voice
  on A's grid with another layer showed was missing.
- **Checked another way.** The check reads the file's own resolution, works out each
  voice's step itself (D's from the moduli it finds in the sieve), holds C to B's walk a
  stroke early at all 65 notes and inside A, and the Live Set to playing once. A writer that
  puts D the other way round (8/5, the 40-second cycle) is refused, as is a set that loops.
  Snapshots hold A and B. The walk's seed was checked again over five passes: still 3.
  Measured in Serum: every voice's accents climb dull to bright at every place in the walk;
  the Live Set plays sample for sample like the presets; faders at +5 dB, the mix peaking
  at −2.1 dBFS. 150 tests.

## What dois_53 changed

**The patch rebuilt around a fixed, lower drum, and the tables read the sieve as the notes
do; the same rhythm, accents and walk.** Every note of `dois_53.mid` has the onset, length
and velocity it had in `dois_52.mid`, and the walk is the same; the keys are 12 lower, as
the drums are.

- **Pitch tracking off; the walk moves a filter.** The author asked for the note as a
  modulation source rather than pitch. Every note now plays the drum, and the walk's
  semitones move an MG Low 24's cutoff semitone for semitone (Serum's key tracking,
  measured an octave per octave with tracking off). With the pitch fixed, the live FM
  gives every note the same index, and no frame's harmonics pass 8.5 kHz.
- **The filter keeps the accents.** Placed an octave above the drum alone, it left seven
  of A's eight accents within a tenth of an octave of each other, measured in Serum, and
  20 dB quieter.
  So velocity also opens it, by exactly as many octaves as the table climbs, and at the
  root key it sits an octave above each accent's frame: the accents climb at every point
  of the walk (A: 0.26 to 5.19 octaves at the walk's foot, 0.25 to 5.54 at its top), and
  the walk darkens or opens the whole range.
- **The drums an octave lower** (`KIT_OCTAVES_UP` 4): A and C 86.4 Hz, B 41.6 Hz, D 48 Hz.
  One more would put B at 20.8 Hz, below where pitch is heard.
- **The tables read the sieve in semitones.** Until `dois_52` a table's numbers were the
  sieve read as harmonic numbers (step 13 was harmonic 13), the sieve in hertz, while the
  notes read it in semitones. Now a harmonic is the voice's when its pitch above the drum,
  to the nearest semitone, lies on the voice's sieve; the operators keep within one period
  of semitones and the spectrum within two (harmonic 98, where it was 79). Every table still
  climbs dull to bright in equal steps, its neighbours 0.51 to 1.23 octave apart, and the
  last frame is now exactly the voice's last number at its deepest (rounding had let it
  fall back to another number since `dois_50`).
- **The strike in semitones.** It fell 13/40 of an octave, a remnant of the 40-step octave
  of `dois_43`, and in fact 416 cents, not 390: the coarse-pitch amount is 1.28 semitones a
  unit (measured), not ~1.2. It now falls 13 semitones, d steps of the sieve's own unit.
- **Faders at +3 dB.** The lower, filtered drums peak lower; at +3 dB the four peak near
  −2 dBFS (−2.2), measured in Serum.
- **Checked another way.** The check reads the tables' numbers in semitones with code of
  its own, holds each preset's filter to the cutoff law and its velocity opening to the
  climb of the checker's own ladder, and refuses a filter that velocity opens too little.
  Long sieves search 64 depths at a time to the first crossing (the same answers, the
  three-moduli test 60 s down to 27). 146 tests.

## What dois_52 changed

**Pitch as Xenakis made it; the same rhythm, accents and wavetables.** Every note of
`dois_52.mid` has the onset, length and velocity it had in `dois_51.mid`, and the tables are
byte for byte `dois_51`'s; only the notes' keys changed.

- **The semitone, and no octave.** `dois_51` squeezed the sieve's 40 steps into one octave,
  30 cents each, an idea from this project's first version (`archive/sifters_orig`), not
  from Xenakis. His late sieves use the semitone as the unit and run past the octave, so
  each voice's sieve now spans 40 semitones up from its drum, in ordinary tuning: no tuning
  file, and Ableton's keys are the notes.
- **A random walk orders it.** `dois_51` played each voice's sieve straight up, once a
  statement (as the opening of *Mists* does). Xenakis's own way to a line that does not
  simply climb is a walk on the sieve's notes (*Jonchaies*): one neighbouring note up or
  down per stroke, by chance, bouncing off the ends, from the middle note. Steered by the
  accents instead of chance, the walk stayed in 6 of A's 27 notes; started from the
  lowest note, it leaned upward (over 500 rolls its last pass sat 5 notes above its
  first, against 0.2 from the middle). The canon and intersection keep reading A: C plays
  A's walk 13 steps later, D the note A plays at its step.
- **Each drum on its key.** The scale starts on the MIDI key nearest each drum, and FINE
  makes up the rest (Serum takes a negative FINE exactly), so every drum number is what
  it was. Measured through Serum: every key each voice plays lands within 0.003 cent.
- **Faders at −2 dB.** The mix peaks 0.3 dB lower than `dois_51`'s; at −2 dB the four peak
  near −2 dBFS (−1.8), measured in Serum.
- **Checked another way.** The check walks every voice again with an implementation of
  its own, then holds the files to what the coin cannot change: every note on its sieve
  above its drum's key, each walk moving one note of its sieve at a time from the middle,
  C at all 108 notes A's degree from 13 steps before, D A's degree at its step. The
  presets are read back for tracking on, no tuning file, and each drum on its key; three
  ways of breaking one are refused. 145 tests.

## What dois_51 changed

**Pitch, from the sieve; the same rhythm, accents and wavetables.** Every note of
`dois_51.mid` has the onset, length and velocity it had in `dois_50.mid`; only its key
changed, and the tables are byte for byte `dois_50`'s.

- **The sieve as a scale.** Each voice's octave is cut into the period of its sieve, and a
  note sounds the step of the octave its step of time descends from (`pitch.py`), so the
  relationships between the voices are heard in pitch: B fills the steps A leaves, C is
  A's line 13 steps later and meets A a major third away, D keeps the steps they share.
  The pitch lattice of `dois_15` to `dois_46` (13*n* mod 40, in semitones) came from the
  period's two moduli rather than the sieve: every step of A's line leapt more than an
  octave, and A and C met in unison at all 80 of their meetings. Any sieve now gives its
  own scale, with any number of moduli: the 8 × 5 × 3 test sieve plays 120 steps of 10
  cents.
- **The presets play it.** Pitch tracking on in both oscillators, and the scale written
  into each preset the way Serum keeps a loaded tuning file, with key 0 on the drum's
  pitch, so every drum number is what it was. Measured through Serum: every key each voice
  plays lands within 0.003 cent of its step.
- **Faders at −2.5 dB.** Notes on different keys ring over one another, so the mix peaks
  0.4 dB higher than `dois_50`'s; at −2.5 dB the four peak at −2 dBFS again, measured in
  Serum.
- **Checked another way.** The check finds each note's key by a recursion of its own, then
  holds the relationships as heard between the tracks: A plays exactly its own steps, C
  at each of its 108 notes the key A played 13 steps before, D the key A plays at the same
  step. It reads each preset's tuning back key by key, and two new ways of breaking a
  preset are refused. 144 tests.

## What dois_50 changed

**New wavetables and three changes to the presets; the same rhythm and accents.**
`dois_50.mid` is `dois_49.mid` message for message (the provenance stamp aside).

- **Fewer frames, dull to bright.** Serum's guide recommends few frames, ordered dull to
  bright, and the author wanted that, derived from the sieve, over `dois_49`'s 128 frames
  each as far from the others as it could be: variety, but for its own sake. Now there is one frame for each velocity the
  piece plays, eight, and Serum puts each on a frame of its own. They climb in equal steps
  of brightness (where a frame's energy sits on average) from the voice's first number
  alone to its last number at its deepest, so the softest accent is the dullest frame and
  the hardest the brightest. Since brightness is a mean, frames a step apart must move
  their energy at least that far: neighbours sit 0.46-0.93 octave apart in the tables, and
  0.54-0.92 as heard through Serum, where `dois_49`'s accents came within 0.21 and zig-zagged.
- **Each frame an FM pair, read up the voice.** The carrier is the voice's number just
  under the frame's step (else the next up that can reach it, else the next down), the
  modulator its complement's lowest coprime number, the depth the first that meets the
  step. Both searches go a quarter radian at a time, so the check, which predicts every
  frame by Bessel's series, finds the same one; eight ways of breaking a table are refused.
- **Every stroke from the start of its cycle.** Serum's default, inherited from its init
  patch, started both oscillators at a random phase on every note, so the carrier met its
  modulator differently each time: in `dois_49` two strokes at one velocity sounded up to
  half an octave apart, as far as two accents. PHASE 0 and RAND 0 on both oscillators
  make them identical.
- **Gentle live FM, derived from the pitch.** Measured: Serum's FM swings the carrier by
  55,850 Hz × depth⁴, whatever the pitch. `dois_49`'s chosen depth of 1.0 swung it far
  beyond hearing, so every loud stroke began as a burst in which the frame hardly mattered.
  Now, at velocity 127, it swings each voice's pitch by the pitch itself (index 1 at 1:1):
  23.6% for A and C, 19.6% for B, 20.4% for D. `FM_PEAK_DEPTH` is gone from `config.py`.
- **A render takes about a second**, and the tests about a minute (134), where `dois_49`'s
  128 frames took 15 seconds on a large sieve and the tests 100.

## What dois_49 changed

**New FM wavetables; the same rhythm, accents and presets.** `dois_49.mid` is
`dois_48.mid` message for message (the provenance stamp aside); what changed is every
frame of every table.

- **Every frame is an FM pair.** `dois_48`'s frames were each a run of equal harmonics,
  one period of the sieve in its own register: 40 different frames, repeated round the
  128. Now each frame is a sine carrier at one of the voice's numbers, phase-modulated by
  a sine at a coprime number of its complement ("what a voice leaves out modulates what it
  keeps", the presets' rule, now inside each frame), as deep as the two-period bound
  allows (0.5 to 73 radians). Coprime, so every frame keeps the drum's pitch.
- **Each frame is a departure.** A voice has 206 to 251 such pairs; the table takes them
  in furthest-point order, each the pair furthest from every frame before it, measured as
  the distance in octaves one frame's energy must move to become the other's. All 128
  frames differ, and the eight velocities the piece plays take the first eight picks: they
  sit at least 0.77 to 0.95 octave from one another, where `dois_48`'s came within
  0.08-0.17. Through Serum, with its live FM and envelopes on top, the accent strokes sit
  on average 1.2-1.7 octaves apart, against about 0.65.
- **Louder.** FM frames are dense rather than spiky, so a stroke sounds 5 dB louder and
  the mix 12 dB louder on average. The set's faders go from +6 dB to −2 dB, which puts the
  four voices' peak back near −2 dBFS, as measured in Serum.
- **Checked another way.** The writer computes each FM wave and measures it; the check
  predicts every frame by Bessel's series (Jacobi-Anger), finds each pair's depth by a
  search of its own, reads the played velocities from the MIDI file, and confirms that
  each frame is the furthest from those before it. Seven ways of breaking a table are
  refused in the tests.

## What dois_48 changed

The same music: `dois_48.mid` is `dois_47.mid` message for message, the tables are byte for
byte the same, and Serum plays the presets sample for sample like `dois_47`'s. What changed is
what you work with:

- **Nothing of yours is deleted.** Installing used to delete everything else in the
  version's Serum folders, a preset you had saved there included. It now moves those to the
  Trash, and copies every file before touching Serum, so a failed install changes nothing.
- **Augmentation works.** A voice derived by `augmentation` crashed the render; retrograde,
  union and augmentation now each render end to end in the tests.
- **The stamp sees the init patch.** Editing `serum_init.json` changed every preset but not
  the provenance stamp; it is now part of it.
- **Plain messages.** A mistake in `config.py` is told as a message, not a Python traceback,
  and `compose.py install-serum` (no dashes) is refused instead of quietly installing
  nothing.
- **Its own environment**, `.venv` in this folder, and the tests no longer copy it into
  every throwaway project (they took four times as long).
- **A Live Set, ready to play** (`live/dois_48.als`, a 14th file): a track per voice, its
  clip at bar 1, Serum on its preset, the tempo, meter and loop set. It follows the sieve
  like everything else: a fifth voice gets a fifth track. `--install-serum` puts it in
  your Ableton project, never over a set of that name already there. The check reads it
  back and holds every note to the MIDI file and every value of every Serum patch to the
  presets; in Serum, each track's stored state plays sample for sample like its preset.
  128 tests.

## What dois_47 changed

- **One starting point.** A render makes 13 files: one MIDI file with a track per voice,
  the 8 tables, and one preset per track, the FM pair at 1:1 that the author chose from
  study 6. Through these presets, which do not play pitch, the lattice and canon sets
  sounded exactly like the static set, and the 13'20" forms had only four different
  sections among their forty. The pitch lattice, the canon set, the forms, the tuning
  files, the sweep tables and sidecars, the other presets, the per-voice and ensemble MIDI
  files, and the second piece, `eight_five`, are gone from the engine. All of it is in
  [`../archive/dois_46`](../archive/dois_46/README.md), which still renders it.
- **More general.** Without the lattice's two-moduli requirement, a sieve in three moduli
  now renders (tested).
- **Same bytes in any folder.** The provenance stamp had hashed the project's folder path,
  so identical music got a different stamp in every checkout.
- **Mistyped options are refused** (`--install` once rendered and installed nothing), a
  Python older than 3.14 is told why it cannot run, and every render ends with what to
  open in Ableton.
- **Proven:** `dois_47.mid` is `dois_46`'s static set message for message, and the tables
  and presets are `dois_46`'s byte for byte and value for value; Serum plays the presets
  sample for sample like `dois_46`'s. 107 tests.

Earlier versions are in [`../archive/`](../archive/); `dois_46`'s README documents the
lattice, canon, form and tuning, and `dois_44`'s records each change from `dois_31` on.
