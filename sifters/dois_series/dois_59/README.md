# dois_59

The current version, and the starting point for a composition: twenty-five seconds of
two percussion voices, derived entirely from one sieve (Xenakis's psappha): their rhythms
and the polyrhythm between them, their accents, their pitch, and the Serum instrument each
plays. A plays the sieve; D plays the same rhythm on a step the sieve's two moduli give, 8
of its steps in the time of 5 of A's, so D states the sieve 8 times while A states it 5,
and the two end together once, at the end. **Every statement is the sieve turned once
more** (Xenakis's metabola of the indices), so no two are alike. In the Live Set each
statement is a clip of its own. Change the sieve in `config.py` and all of it recomputes.

## Start here, in Ableton

1. **Once:** from this folder, `source .venv/bin/activate`, then
   `python3 compose.py --install-serum`. It renders the files, installs the presets and
   wavetables in Serum, and puts the Live Set, `dois_59.als`, in your Ableton project
   (`LIVE_PROJECT` in `config.py`). (A fresh checkout makes the environment first, with
   Python 3.14: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.)
2. **Open `dois_59.als` in Ableton and launch scene 1** (the first row's ▶ in Session
   View). Everything is set: 120 BPM, two tracks, **A** and **D**, Serum on each with its
   preset (`dois_59 A` on track A, `dois_59 D` on track D), the faders at +6 dB, Live's
   top, where the two peak near −3.5 dBFS (measured in Serum). Each track holds one clip
   per statement of its rhythm, down its slots:

   | track | clips | each clip | its bar |
   |---|---|---|---|
   | A | 5, `A 1/5` … `A 5/5` | 40 sixteenths: 10 beats | 40/16, one bar |
   | D | 8, `D 1/8` … `D 8/8` | 40 steps of 5/32 beat: 6.25 beats | 25/16, one bar |

   Each clip launches the next as it ends; the last has none, so both tracks stop at 50
   beats, together: the 25 seconds, once. The arrangement is empty. (Live's transport
   keeps running after the music ends, until you stop it.)
3. **Save it under a name of your own** before you change it. Installing never writes over
   a `dois_59.als` already in the project, but the copy in `live/` is replaced by every
   render.

Solo A for the sieve turning, then add D for the sieve against itself, 8 against 5.

**Change the tempo in `config.py`, not in Live.** Each drum's pitch, ring and strike are
computed from `TEMPO_BPM`: a tempo changed only in Live slows the rhythm and leaves the
drums where they were. Set it in `config.py` and run `compose.py --install-serum` again.

Without the set: drag `mid/dois_59.mid` into a set at 120 BPM (two tracks), and on each
track load Serum and the preset with the track's name, from **User → sifters → dois_59**.

## What you are hearing

| track | voice | attacks per 40 steps | grid | each pass | its drum (fixed) | its notes: they move the filter |
|---|---|---|---|---|---|---|
| A | the psappha sieve (Psappha's line B2) | 27 | sixteenths, 125 ms | turned 16 steps on: the residues of 5 up by one | 86.4 Hz, rings 125 ms | a random walk on its own 27 notes, from key 41 |
| D | A's rhythm on a unit of its own: 8 statements to A's 5 | 27 | 5/8 of a sixteenth, 78 ms | turned 25 steps on: the residues of 8 up by one | 138.2 Hz, rings 78 ms | a walk of its own on A's 27 notes, from key 49 |

**One rhythm at two speeds.** At the start of *Psappha* line B2 plays this sieve (Frontiers
in Psychology, 2020, from the score and sketches); A is that line. D is the sieve itself
moved to another unit of time, one of Xenakis's own transformations of a sieve (the "unit"
metabola). Both units come from the sieve's two moduli, 8 and 5: D's step is A's times
5/8, so 8 of its steps sound in the time of 5 of A's, and D states the sieve 8 times while
A states it 5. They end together where A ends its fifth statement (**parity**), and only
there: 25 seconds.

**The turn.** Each time a voice states the sieve again, the residues of one of its moduli
move up by one: `5@1` becomes `5@2`, and so on. That is Xenakis's metabola of the indices,
and which modulus turns is not chosen: it is the one equal to the voice's number of
statements, so A, stating it 5 times, turns its residues of 5, and D, 8 times, its
residues of 8. Each is home again exactly at parity, where the piece ends. Because 8 and
5 share no factor, moving the residues of 5 by one moves the whole 40-step figure 16 steps
on (and those of 8, 25 steps), so every statement is the same figure entered at another
place:

```
A, statement 1  xx.xx.x.x.xxxxx.xx.xx.xx.x.xxx.x.x.xxxx.
A, statement 2  .x.xxx.x.x.xxxx.xx.xx.x.x.xxxxx.xx.xx.xx
```

A's five statements differ at 14 to 16 of their 40 steps, D's eight at 14 to 26. The gaps
are one or two steps, with a gap of three at three of the joins.

**Where they meet.** Every 625 ms, five of A's steps and eight of D's, the two grids
coincide. They strike together at 19 of the 40 meetings, wherever both turned figures
have a stroke. Between the meetings their strokes interleave, as close as 15.6 ms apart.
In all, 332 onsets in 25 seconds.

**The accents: the weather.** One accent pattern, read off the sieve, lies over both
voices: the four residues of 8 and the two of 5 where the sieve strikes most (8@1, 8@3,
8@4, 8@6; 5@1, 5@3). It lies the same way under every statement, and the figure turns
over it, so the accents fall on different strokes each time (on 9 to 23 of A's 27 strokes,
5 to 27 of D's). Two accents make four states, and the four become velocity: 1, 43, 85
and 127, the rarer state the harder, the same in both voices. Every statement of both
voices plays all four.

**The pitch, as Xenakis made it.** He kept two acts apart: a sieve is a scale outside
time, and a separate procedure orders it in time. **The scale** is built as in his late
works: the semitone is the unit and nothing folds at the octave, so a voice's notes are
the steps of its sieve laid upward from its drum, 40 semitones (3⅓ octaves), 27 of them;
the turn moves the rhythm, not the scale. **The order** is his random walk on a sieve
(*Jonchaies*): each stroke moves to a neighbouring note of the voice's sieve, up or down
by chance, bouncing off its ends, setting out from its middle note. D walks A's notes by a
chance of its own. The chance is fixed, so every render is the same: in 25 seconds A
wanders from 19 semitones above its drum down to the drum, up to 20 and back to 8, over 15
of its 27 notes. **The walk is heard as timbre, not pitch:** the drums keep their pitch
(pitch tracking off), and each note moves the drum's filter instead, a semitone per
semitone, as Xenakis heard his late sieves, as timbres.

**The sound.** Each voice is its own drum: its pitch is its attack rate, four octaves up;
it rings over its median gap between attacks; and each stroke falls 13 semitones (8 + 5,
the sieve's moduli summed) over one step. So A and D are one drum in two sizes, their
pitches standing as their statements do, 5 : 8 (86.4 and 138.2 Hz). A voice's wavetable
has **four FM frames, dull to bright**, one for each accent state: from the voice's first
number alone, a sine, to its last number as deep in FM as the table's bound allows, in
equal steps of brightness. The numbers are read as the notes are, in semitones above the
drum: a harmonic is the voice's when its pitch, to the nearest semitone, lies on the
voice's sieve, so A's (and D's, whose rhythm and so whose table is A's) are harmonics 1,
2, 3, 5, 6, 8 and 9, and its complement's the 4 and 7 that A leaves out. Each frame is an
FM pair: the voice's number just under the step is a sine carrier, modulated by the
lowest number its complement holds. A second oscillator plays the complement's table as a
live FM modulator, gently. The drum goes through **a Moog-style ladder low-pass** (Serum's
MG Low 24, light resonance) that the walk moves and velocity opens. **Velocity drives the
drum's colour, level and FM; the walk drives the filter.**

Measured through Serum (each stroke's first 70 ms), the four accents climb in brightness
and level in both voices: A from 129 Hz to 589, 1,738 and 6,074 Hz (spectral centroid),
−38 to −30 dB; D from 191 to 916, 2,406 and 8,613 Hz, −42 to −35 dB.

## Developing it in Ableton

- **Velocity is the material.** Editing a note's velocity changes its timbre, loudness
  and brightness together. Serum shares the four frames evenly among velocities (1–31
  plays the first, 32–63 the second, 64–95 the third, 96–127 the last), so the four values
  the piece uses each play their own frame, and any velocity you write plays the frame
  whose share it falls in.
- **The cycle is the unit of form.** The piece is one complete cycle; longer forms are
  built here, from cycles. Xenakis's own next step in *Psappha* is a metabola of the
  moduli: from pulse 40 the same lines play the sieve with 8 changed to 7 and 5 to 6 (27
  strokes over 42 steps, agreeing with the original for six pulses and then going its own
  way).
- **A note moves the filter, not the pitch.** Each voice's scale starts on the key
  nearest its drum: A on key 41 (F1 in Ableton's names), D on 49 (C#2). Moving a note up a
  semitone moves the filter's cutoff up a semitone; the drum stays where it is.
- **Abutting notes.** A note fills its step, so about half the notes end on the tick the
  next begins. Serum retriggers them; a device that will not needs `GATE_RATIO = 0.5` in
  `config.py`.

## Changing the piece

Everything specific is in `config.py`: the sieve; the voices, each either a sieve of its
own or another voice's rhythm on a unit of its own (`'relationship': 'unit'`); each
voice's grid (a named duration, a number of ticks, or `'moduli'`: its source's step times
the sieve's smallest modulus over its largest); tempo; the velocity range; the note
length; the walk's chance (`PITCH_WALK_SEED`: another number is another walk, the rhythm
and accents untouched); two chosen numbers for the drums (`KIT_OCTAVES_UP`, `KIT_LEVEL`);
and three for the filter (`FILTER_TYPE`, `FILTER_OCTAVES_UP`, `FILTER_RESONANCE`). Then run
`python3 compose.py --install-serum` and reload the presets.

A setting that cannot work is refused before anything is written, with the reason:

- **a number of statements no turn closes on.** A voice can turn only where its number
  of statements is one of the sieve's moduli (or a product of them) that divides the
  period and shares no factor with the rest of it; one statement needs no turn. D on
  eighths, for instance, makes A state the sieve twice, and no turn of 8 and 5 closes in
  two;
- a weather accent that would push past parity, or a set of voices that no weather lets
  meet every accent state;
- a walk seed that is not a whole number, or drums too high on the keyboard for a scale
  above them;
- `'moduli'` on a voice with no source or a sieve in one modulus;
- any relationship but `'unit'`. Until `dois_58` a voice could also be another's
  complement, shift, retrograde, augmentation, intersection or union, or Euclid's
  `'remainders'`; they are in `archive/dois_58`.

A derived step that is not a whole number of ticks raises the file's resolution instead
(a 7 × 5 sieve's 5/7 renders at 3,360 ticks a quarter note).

## Files

```sh
python3 compose.py                        # render and verify
python3 compose.py --install-serum        # the same, then install in Serum
python3 -B -m unittest discover -s tests  # 142 tests, about 40 seconds
```

| folder | what a render makes |
|---|---|
| `mid/` | `dois_59.mid`: a track per voice, 24,000 ticks (25 s at 120 BPM), each in its own meter, a statement a bar: A 5 bars of 40/16, D 8 of 25/16 |
| `wavetables/` | 4 Serum tables: each voice's, and its complement's (`not A`, `not D`), 4 FM frames, dull to bright |
| `presets/` | 2 Serum presets, `dois_59 A` and `dois_59 D`, one per track: drum, FM pair, filter |
| `live/` | `dois_59.als`: the Live Set, a track per voice, Serum on its preset and a clip per statement in Session View, played once |

Every file is read back and checked before it replaces anything; a failed check leaves the
last render as it was. A render of the same code and settings gives the same bytes, in any
folder.

| module | does |
|---|---|
| `config.py` | the piece: sieve, voices, grids, weather, the walk's seed, drum and filter constants |
| `compose.py` | runs everything below in order |
| `sieve.py` | evaluates sieves, measures their periods, the voices, and the turn |
| `accents.py` | the weather and velocity |
| `pitch.py` | the scale and the walk: each note's key (heard through the filter) |
| `midi.py` | timing (each voice's unit, `'moduli'` derived, and the file's resolution), meter, writing and reading MIDI, staging |
| `wavetable.py` | the Serum wavetables (the FM frames, dull to bright), and installing them |
| `serum.py`, `serum_init.json` | the Serum presets, written in Serum's own format |
| `live.py`, `live_template.als`, `serum_controller.json` | the Live Set, written into a set Live saved itself |
| `check.py` | verifies every file, recomputing what it checks its own way |

## The principles, and how they are held

- **I. A duration states the period.** A voice lasts the period of everything that shapes
  it: its sieve's 40 steps on its own grid, times the statements its turn needs to come
  home, so 24,000 ticks for both. Nothing is padded or cut, and equal lengths are never
  imposed: parity (II) earns them.
- **II. Parity at the first convergence.** 24,000 ticks is the first tick both end
  together, and the piece ends there; the tests prove nothing shorter works, by brute
  force.
- **III. One weather, and nothing repeats identically.** One accent pattern over both
  voices, the only accents; every statement of each is checked to differ (all 5 of A, all
  8 of D).
- **IV. What varies the statements is exactly as long as parity needs.** The turn closes
  exactly at parity: after A's fifth statement (and D's eighth) the next would be the
  first again, and no earlier one is. The modulus that turns is the one equal to the
  number of statements, so nothing is chosen.
- **VII. The engine is general.** Only `config.py` names this piece; the tests render other
  sieves and other grids end to end (7 × 5, 11 × 3, a sieve in three moduli, a third
  voice), and each finds its own weather, turn, units and meter. Another sieve brings its
  own units: 7 × 5 gives D a step of 5/7 of a sixteenth.

Derived, not chosen: every rhythm and its turns; D's unit (the moduli), and so the
polyrhythm and the piece's length; the weather and the velocities, parity, each voice's
meter (a statement a bar), the strike's 13 semitones, each voice's notes (its sieve, from
its drum's key), the wavetables (their numbers from the sieve in semitones, how many
frames, the climb, every frame's FM pair and its depth), each drum's pitch, decay,
modulator and FM depth, and how far velocity opens the filter (the table's climb). Chosen:
the sieve, which voices play and how they relate (Xenakis's own for this sieve; A and D
the author's choice, 2026-11-18), A's grid, tempo, velocity range, gate, the semitone as
the unit (Xenakis's), the walk's chance, the two drum constants, the filter's type,
resonance and place (an octave above each accent's frame), and the faders.

## Known limits

- **The turn narrows which grids work.** A voice must make a number of statements a turn
  can close on (above). With the sieve's 8 and 5 that is 1, 5, 8 or 40; a third voice on
  eighths beside A and D (A 10 statements, D 16) is refused. A voice on 600 ticks, stating
  the sieve once in the 25 s, works.
- **The walk's seed was chosen for A.** Seed 3 keeps A's walk from climbing or falling
  pass after pass, or trilling at an end (`config.py`). D's walk sits on its two lowest
  notes for most of its fifth and sixth statements (20 and 16 of their 27 strokes). 12 is
  the first seed under which both walks pass; it would change both. The turn does not
  touch the walk: it plays the same notes, stroke for stroke, as `dois_58`.
- **The faders are at Live's top.** The two voices peak at −9.5 dBFS with the faders at
  0 dB, so +6 dB, the most Live's faders give, leaves the mix at −3.5 dBFS: louder takes a
  gain stage after the faders.
- The presets are written in Serum 2.1.5's own format, which Xfer does not document. A
  later Serum is expected to open them, but a major update may need the format re-read. A
  preset plays only with its tables installed.
- The Live Set is written into `live_template.als`, a set Live 12.4.6 saved, in a format
  Ableton does not document either. If a later Live ever will not open it, save such a set
  from it and make that the template.
- A frame that is its carrier alone is a sine at that number. The complement's sieve (the
  modulator's table, `not A`) misses every semitone that a harmonic below the 4th lands on,
  so its softest frame is a sine two octaves above the drum.
- Within one period of 40 semitones the harmonic series is sparse, so a voice has few
  numbers (A seven, its complement two): neighbouring frames can share a pair and differ in
  depth, still a full step of brightness apart (1.2 to 1.9 octaves with four frames).
- The FM depth rests on Serum 2.1.5's FM measured in `dois_50`, and the filter's place on
  its cutoff law measured in `dois_53`; a Serum that changes either needs them measured
  again.
- The checks are structural; how it sounds is the composer's to judge.
- `--install-serum` makes Serum's `sifters/dois_59` folders hold exactly what the render
  makes, so versions never mix. Anything else in them, or a preset saved over in Serum, goes
  to the Trash, never away: save your own variations in a folder of your own.

## What dois_59 changed

**The turn instead of the moving accent.** The author asked for velocity "logical and
programmatic, in line with xenakis's approach to rhythm", and for derived variation of the
one rhythm. Fable 5.2 proposed three ways (the turn; each pass keeping only what it shares
with its turn; Xenakis's 8 → 7, 5 → 6 sections) and the author chose the turn.

- **The rhythm turns.** Each statement is the sieve with one modulus's residues moved up
  by one more (16 steps a statement for A, 25 for D). Every statement differs, and each
  voice comes home exactly at parity.
- **The moving accent is gone,** with its residue search (`span.py`, `SPAN_RESIDUES`,
  `--suggest-span`). Its job, telling the restatements apart, is the turn's now, and every
  accent left is a sieve on the moduli, with no search. Velocity has four levels instead
  of eight, and the wavetables four frames.
- **What did not move:** the first statement of each voice, every drum, preset value and
  filter, the walk (stroke for stroke), the 25 s.
- **Simpler.** A voice is a sieve or another voice's rhythm on a unit of its own; the
  other relationships, Euclid's `'remainders'` and the `'held'` note length, unused since
  `dois_58`, are gone, with their tests. The engine went from 4,650 lines to 3,711,
  the tests from 194 to 142.
- **Measured through Serum:** the four accents stay distinct, dull to bright (above); the
  mix peaks at −9.5 dBFS at 0 dB, so the faders stay at +6 dB.

Earlier versions' notes are in their own READMEs, under `archive/`.
