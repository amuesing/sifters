# dois_52

The current version, and the starting point for a composition: twenty seconds of four
pitched percussion voices, derived entirely from one sieve (Xenakis's psappha): their
rhythm, their accents, their pitch, and the Serum instrument each plays. Change the sieve
in `config.py` and all of it recomputes.

## Start here, in Ableton

1. **Once:** from this folder, `source .venv/bin/activate`, then
   `python3 compose.py --install-serum`. It renders the files, installs the presets and
   wavetables in Serum, and puts the Live Set, `dois_52.als`, in your Ableton project
   (`LIVE_PROJECT` in `config.py`). (A fresh checkout makes the environment first, with
   Python 3.14: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.)
2. **Open `dois_52.als` in Ableton and press play.** Everything is set: 120 BPM, 40/16 (one
   bar is one statement of the sieve's 40 steps), four tracks **A, B, C, D** each with its
   clip and Serum on its preset (`dois_52 A` on track A, and so on), the 20-second loop on,
   the faders at −2 dB, where the four peak near −2 dBFS (measured in Serum).
3. **Save it under a name of your own** before you change it. Installing never writes over
   a `dois_52.als` already in the project, but the copy in `live/` is replaced by every
   render.

Without the set: drag `mid/dois_52.mid` into a set at 120 BPM (four tracks), and on each
track load Serum and the preset with the track's name, from **User → sifters → dois_52**.

## What you are hearing

| track | voice | attacks per 40 steps | grid | its drum, the bottom of its scale | its notes |
|---|---|---|---|---|---|
| A | the psappha sieve | 27 | sixteenths | 172.8 Hz (key 53), rings 125 ms | a random walk on its own 27 notes |
| B | the complement of A: every step A leaves out | 13 | sixteenths | 83.2 Hz (key 40), rings 375 ms | a walk of its own on the 13 A leaves out |
| C | A, 13 steps later: a canon | 27 | sixteenths | 172.8 Hz (key 53), rings 125 ms | A's walk, 13 steps later |
| D | where A and C both strike, replayed on triplets | 20 | triplet eighths | 96 Hz (key 43), rings 333 ms | the note A plays at its step |

**The rhythm.** A and B tile every sixteenth between them. D's triplet grid against the
others' sixteenths is a 4:3 polyrhythm; the loop is the first moment all four end
together (**parity**): A, B and C state their 40-step rhythm 4 times, D 3 times.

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
bouncing off its ends, setting out from its middle note. C plays A's walk 13 steps later,
a canon, and D the note A plays at its step, on its own drum. The chance is fixed, so
every render is the same, and every restatement of the rhythm walks somewhere new: in 20
seconds A wanders from 19 semitones above its drum down to the drum and back up to 16,
over 15 of its 27 notes.

**The sound.** Each voice is its own drum: its pitch is its attack rate, five octaves up;
it rings over its median gap between attacks; and each stroke falls 390 cents (13/40 of an
octave) over one step. Its wavetable has **eight FM frames, dull to bright**, one for
each accent: from the voice's first number alone, a sine, to its last number as deep in
FM as the table's bound allows, in equal steps of brightness. Each step is an FM pair from
the sieve: the voice's number that sits just under the step (as a harmonic) is a sine
carrier, and the lowest number its complement holds the sine that modulates it, as deep
as it takes to reach the step. A second oscillator plays the complement's table as a live
FM modulator on top, gently: at the hardest accent it swings the drum's pitch by the
pitch itself.
Every stroke starts at the start of its cycle, so two strokes at one velocity are the
same. **Velocity drives all of it at once:** it picks the frame (the softest accent the
dullest), sets the level, and opens the live FM.

## Developing it in Ableton

- **Velocity is the material.** Editing a note's velocity changes its timbre, loudness
  and brightness together. Serum shares the eight frames evenly among velocities (1-15
  plays the first, 16-31 the second … 112-127 the last), so the eight values the piece
  uses each play their own frame, and any velocity you write plays the frame whose share
  it falls in: brighter as it rises, a step at a time.
- **Form is yours to build.** The code makes the loop; arrangement happens here. One
  reading the sieve itself offers: play the loop 40 times and let voice X sound in pass
  *s* when its rhythm strikes at step *s* (A in 27 passes, B in the 13 A leaves, C in 27,
  D in 20). On its own that gives only four different sections (B and D follow A and C),
  so it needs something else to change between them; `archive/dois_46` wrote it out with
  the old pitch lattice doing that.
- **The keys are ordinary semitones.** Each voice's scale starts on the key nearest its
  drum: A and C on key 53 (F2 in Ableton's names), B on 40 (E1), D on 43 (G1). The
  preset's FINE makes up the difference (A's drum is F2 less 18 cents). Moving a note
  moves it by semitones, and another instrument plays the same keys at nearly the same
  pitch. A note moved off its sieve still plays; it just leaves the sieve.
- **Abutting notes.** A note fills its step, so half of A's and C's notes end on the tick
  the next begins. Serum retriggers them; a device that will not needs
  `GATE_RATIO = 0.5` in `config.py`.

## Changing the piece

Everything specific is in `config.py`: the sieve, how the voices relate (complement,
shift, intersection, union, retrograde, augmentation), each voice's grid, tempo, the
velocity range, the note length, the walk's chance (`PITCH_WALK_SEED`: another number is
another walk, the rhythm and accents untouched), and two chosen numbers for the drums
(`KIT_OCTAVES_UP`, `KIT_LEVEL`). After changing the sieve or a grid, set
`SPAN_RESIDUES = None` so the accents are derived again. Then run
`python3 compose.py --install-serum` and reload the presets.

A setting that cannot work is refused before anything is written, with the reason: an
accent that would push past parity, accents that would leave two restatements identical,
a sieve too sparse to tell its restatements apart, a walk seed that is not a whole
number, drums too high on the keyboard for a scale above them.

## Files

```sh
python3 compose.py                        # render and verify
python3 compose.py --install-serum        # the same, then install in Serum
python3 compose.py --suggest-span         # report on the moving accent, write nothing
python3 -B -m unittest discover -s tests  # 145 tests, about a minute
```

| folder | what a render makes |
|---|---|
| `mid/` | `dois_52.mid`: a track per voice, 19,200 ticks (20 s at 120 BPM), 4 bars of 40/16 |
| `wavetables/` | 8 Serum tables: each voice's, and its complement's (`not A` …), 8 FM frames, dull to bright |
| `presets/` | 4 Serum presets, `dois_52 A` to `dois_52 D`, one per track, each drum on its key |
| `live/` | `dois_52.als`: the Live Set, a track per voice with its clip and Serum on its preset |

Every file is read back and checked before it replaces anything; a failed check leaves the
last render as it was. A render of the same code and settings gives the same bytes, in any
folder.

| module | does |
|---|---|
| `config.py` | the piece: sieve, voices, grids, accents, the walk's seed, drum constants |
| `compose.py` | runs everything below in order |
| `sieve.py` | evaluates sieves, measures their periods, derives the voices |
| `accents.py`, `span.py` | the shared accents, the moving accent, velocity |
| `pitch.py` | the scale and the walk: each note's key |
| `midi.py` | timing, meter, writing and reading MIDI, staging |
| `wavetable.py` | the Serum wavetables (the FM frames, dull to bright), and installing them |
| `serum.py`, `serum_init.json` | the Serum presets, written in Serum's own format |
| `live.py`, `live_template.als`, `serum_controller.json` | the Live Set, written into a set Live saved itself |
| `check.py` | verifies every file, recomputing what it checks its own way |

## The principles, and how they are held

- **I. A duration states the period.** Each voice's rhythm is its sieve's 40 steps on its
  own grid; nothing is padded or cut.
- **II. Parity at the first convergence.** 19,200 ticks is the first tick all four end
  together; the tests prove nothing shorter works, by brute force.
- **III. One weather, and nothing repeats identically.** One accent pattern over every
  voice; every restatement of every voice is checked to differ.
- **IV. The moving accent is exactly as long as parity needs**, on the smallest modulus
  that reaches it (32 for the sixteenths, 3 for the triplets).
- **VII. The engine is general.** Only `config.py` names this piece; the tests render other
  sieves (7 × 5, three moduli 8 × 5 × 3) and other grids end to end.

Derived, not chosen: every rhythm, the accents and their velocities, parity, meter, C's
13-step distance, each voice's notes (its sieve, from its drum's key), the wavetables (how
many frames, the climb, every frame's FM pair and its depth), and each drum's pitch,
decay, strike, modulator and FM depth.
Chosen: the sieve, how the voices relate, the grids, tempo, velocity range, gate, the
semitone as the unit (Xenakis's), the walk's chance, and the two drum constants.

## Known limits

- The presets are written in Serum 2.1.5's own format, which Xfer does not document. A
  later Serum is expected to open them, as it opens older presets, but a major update may
  need the format re-read. A preset plays only with its tables installed.
- The Live Set is written into `live_template.als`, a set Live 12.4.6 saved (four MIDI
  tracks, Serum 2 on each), in a format Ableton does not document either. A later Live opens
  older sets; if one ever will not, save such a set from it and make that the template.
- A frame that is its carrier alone is a sine at that number. B never plays step 1, so
  its softest accent is a sine on harmonic 2, an octave above its drum; C's second accent
  is too. It follows from the sieve, and the frames with FM all keep the drum's pitch.
- The FM depth rests on Serum 2.1.5's FM measured in dois_50 (a swing of 55,850 Hz times
  the depth to the fourth power, for a full-scale modulator); a Serum that changes it
  needs it measured again. The depth is set at the drum, and Serum's FM swings by hertz,
  so a note higher up gets less of it: half an octave up, a ninth at the top of the 40
  semitones.
- Above about 280 Hz the brightest frames' top harmonics pass 22 kHz, and Serum's own
  anti-aliasing takes them out, so a high, hard stroke is a little duller than its frame.
- The walk is chance: its shape is the seed's. Seed 3 is the first that keeps both walks
  from climbing or falling pass after pass, or trilling at an end (`config.py`); others
  are a number away. The loop starts the walk again, so at the loop point A steps from
  where it ended (12) back to its middle note (19).
- The moving accent's residues come from a search; for very large moduli it is a local
  search and may miss the best (it says so). Psappha's are exhaustive.
- The checks are structural; how it sounds is the composer's to judge.
- `--install-serum` makes Serum's `sifters/dois_52` folders hold exactly what the render
  makes, so versions never mix. Anything else in them, or a preset saved over in Serum, goes
  to the Trash, never away: save your own variations in a folder of your own.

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
