# dois_62: where the piece stands, and how it is made

*1 December 2026*

---

## Part 1. Where we are

### The piece today

**dois_62** is about 4 minutes 53 seconds of four percussion voices at 72 BPM. Everything in
it is derived from one sieve: Iannis Xenakis's sieve from line B2 of *Psappha*.

| Voice | What it is | What you hear |
|---|---|---|
| **A** | The sieve itself | 40 statements of the sieve, walked through the sieve's table by rows |
| **B** | A's rhythm on a step 5/8 as long | The same 40 statements, walked by columns |
| **C** | A's shadow: A's form heard as a rhythm | One long stroke for each slow statement of A's; a slow climb over the piece |
| **D** | B's shadow | The same for B |

**Status:**
- Built and checked: all 162 tests pass.
- Installed: the tables and presets in Serum, `dois_62.als` in the dois Project.
- Not yet committed. dois_61 is still beside it, to go into the archive when dois_62 is
  committed.

**Git:**
- dois_61 is committed (edfd64c) and dois_60 archived (4974466). Nothing is pushed yet.
- Untracked: `tools/` (the script that measures levels through Serum) and `FOR_FABLE.md`.

### What dois_62 changed

The notes now follow the form. Before, a seeded coin chose whether each note went up or
down (Xenakis's random walk). Now the order in which each voice walks the sieve's table
also orders its notes, so nothing in the pitch is chosen. Rhythm, form, tempo, accents
and sound are unchanged. Setting `PITCH_ORDER = 'walk'` in `config.py` gives back dois_61
note for note.

### What to listen for now

- **Does the new pitch sound alive or static?** Every statement plays one melody, starting
  from its own point.
- **Do C and D make the structure clearer, or crowd it?**
- **The shadows' long glides:** each stroke falls 13 semitones over a whole statement.

### Next steps

1. **Listen** and compare dois_62 with dois_61 in the dois Project.
2. **If the pitch sounds static:** add a cellular automaton after Xenakis's *Horos*. It would
   decide which notes sound in each statement, with the form still ordering them.
3. **Commit dois_62** and archive dois_61 once you're happy. Push when you want to.
4. **The larger form:** further movements on 7 × 6, 6 × 7 and 5 × 8 tables (the A B A′
   chain), possibly with a tempo change between them.
5. **Any sieve:** Fable's proposed rules for making the table work with sieves it doesn't
   fit yet.

---

## Part 2. How the piece is made

### The rules the piece follows

These were set over the course of the project, mostly as answers to problems we heard.

1. **Derive, don't choose.** Every musical decision should follow from the sieve. Where a
   number has to be chosen, it is named and kept to a minimum.
2. **Durations state the sieve's periodicity.** The piece lasts as long as its form is
   made of, with nothing padded or cut.
3. **One accent pattern for all voices,** and no statement repeats another exactly.
4. **The program is general.** Only `config.py` names this piece. Change the sieve and
   everything recomputes.
5. **Few voices, each with a structural reason.** A voice is added only because the form
   requires it, and voices are named A, B, C … in order.
6. **Check things as they are heard,** through Serum, not just as numbers in a file.

### 1. The source: one sieve

A sieve is a rule for picking points out of a line: here, which of 40 steps sound. This one
is from *Psappha* (1975), line B2:

```
(8@0|8@1|8@7)&(5@1|5@3) | ((8@0|8@1|8@2)&5@0) | ((8@5|8@6)&(5@2|5@3|5@4))
| 8@3 | 8@4 | (8@1&5@2) | (8@6&5@1)
```

It is built from two moduli, **8 and 5**, so it repeats every 8 × 5 = **40 steps**. It
strikes on **27** of them and rests on **13**:

```
step:  0         10        20        30
       xx.xx.x.x.xxxxx.xx.xx.xx.x.xxx.x.x.xxxx.
```

**The table.** Because 8 and 5 share no factor, each step has a unique pair of remainders:
its remainder after dividing by 8 and after dividing by 5. That lays the 40 steps out as
a table: a row for each remainder of 8 and a column for each remainder of 5. Each cell
below shows its step number; ● is a stroke and ○ a rest.

```
          col 0   col 1   col 2   col 3   col 4
row 0     ● 0     ●16     ○32     ● 8     ○24
row 1     ●25     ● 1     ●17     ●33     ○ 9
row 2     ●10     ○26     ○ 2     ○18     ○34
row 3     ●35     ●11     ●27     ● 3     ●19
row 4     ●20     ●36     ●12     ●28     ● 4
row 5     ○ 5     ○21     ●37     ●13     ●29
row 6     ○30     ● 6     ●22     ●38     ●14
row 7     ○15     ●31     ○ 7     ●23     ○39
```

The rest of the piece grows out of this table.

### 2. Two voices from one rhythm

- **A is the sieve itself,** on sixteenth notes.
- **B is A's rhythm on a step of its own,** 5/8 as long as A's. That ratio comes from the
  sieve's two moduli (smallest over largest), so 8 of B's steps take the time of 5 of A's.
  This is one of Xenakis's own transformations of a sieve: the same pattern on a different
  unit of time.

Played straight, A gets through the sieve 5 times in exactly the time B gets through it 8
times (25 seconds at 120 BPM). Those two numbers, 5 and 8, became each voice's path
through the table.

*Earlier versions had more voices:* seven in dois_57, after the ways *Psappha* itself sets
this sieve, plus Euclid's remainders. You found that too many, and dois_58 pared them back
to these two.

### 3. The turn: each statement different

A statement is one pass through the sieve's 40 steps. If every statement started at step
0, each would be identical. Instead, **each statement enters the sieve at a different
step** (since dois_59, Fable's proposal). This is Xenakis's transformation of the
indices: shifting the residues of one modulus by one. So the rhythm is always the sieve,
but each statement begins somewhere else in it, and its accents fall on different strokes.

### 4. The form: the sieve's table

**The idea** comes from John Cage's *Constructions*, where the durations are fixed first
and the whole is divided in the same proportions as each part. Here that becomes: **every
step of the sieve becomes a whole statement of the sieve.**

- The table has 40 cells, so each voice plays **40 statements**, one entering the sieve at
  each cell.
- A statement is **slow** (A's step, 8.3 s) where its cell is a stroke, and **fast** (B's
  step, 5.2 s) where its cell is a rest. So the speed of the statements is the sieve's
  rhythm again, one scale up: 27 slow and 13 fast.
- Both voices play both speeds, so each lasts 27 × 8.3 + 13 × 5.2 seconds: exactly
  **4:53**.

**Two paths through the same table** (after Cage's idea that players share one structure
but displace each other within it):

- **A walks by rows:** 8 sections of 5 statements, rows 0, 7, 6, 5 … 1, each row read
  backward from its first cell.
- **B walks by columns:** 5 sections of 8 statements.

```
A (rows of 5):     ●○●○● ○○●○● ○●●●● ○●●●○ ●●●●● ●●●●● ●○○○○ ●○●●●
section starts:    0:00  0:35  1:08  1:46  2:22  3:03  3:45  4:14

B (columns of 8):  ●○○○●●●● ○○●●●●○○ ●●●●●●○● ○○●●●●○● ●●●○●●○●
section starts:    0:00     0:57     1:51     2:55     3:52
```

**Where they meet:** A and B start a statement at the same moment 14 times after the
opening, at 0:08, 0:14, 0:41, 1:08, 1:46, 1:51, 2:00, 2:08, 2:16, 2:47, 2:55, 4:09, 4:22
and 4:44. Apart from the start, their sections only line up at the end.

So the sieve's shape is heard at three scales:

| Scale | Length | Decided by the sieve |
|---|---|---|
| Step | 0.13 or 0.21 s | stroke or rest: the rhythm |
| Statement | 5.2 or 8.3 s | the cell's stroke or rest: slow or fast |
| Section | 29–64 s | a row (A) or a column (B) of the table |

### 5. The tempo

You had been slowing the piece down by ear to follow the fast voice, and settled on 72
BPM. That fixed one number: **the fastest step lasts 0.130 s.** The tempo is derived from
it: 60 × (the fastest step in quarter notes) ÷ 0.130, rounded to 72 BPM. Any other sieve
gets the tempo that keeps its fastest step at 0.130 s.

### 6. The accents

There's one accent pattern for every voice, derived from the sieve: one accent per
modulus, placed on the remainders where the sieve's strokes fall most often (8@1, 8@3,
8@4, 8@6 and 5@1, 5@3). Two accents give four states, which become four velocities: **1,
43, 85 and 127**, the rarer states the harder. The pattern stays fixed while each statement
turns over it, so the accents land on different strokes each time. Every statement of
every voice plays all four.

### 7. The pitch

Pitch is two separate decisions, as Xenakis kept them: a **scale** outside time, and an
**order** in time.

**The scale (Xenakis, since dois_52).** The sieve's 27 strokes, read as semitones above
each voice's drum. It isn't folded at the octave, so it spans 40 semitones (3⅓ octaves)
with the sieve's gaps:

```
0 1 3 4 6 8 10 11 12 13 14 16 17 19 20 22 23 25 27 28 29 31 33 35 36 37 38
```

**The order (Cage, since dois_62).** Each voice walks the table in a fixed order. The first
stroke cell it reaches gets the lowest note, the second the next note up, and so on to the
27th, which gets the highest. A stroke then always plays the note of the sieve step it
falls on.

For A: step 0 is reached first, so it's the lowest note. Step 8 is reached second, so
it's the next note up. Step 1 is reached last, so it's the highest. A statement plays the
steps in time order, and neighbouring steps were reached at very different points in the
form, so the melody leaps and falls in runs:

```
A, by rows:     1 27 20 14 9 2 23 22 16 11 6 3 26 19 13 8 4 24 21 15 10 5 25 18 17 12 7
B, by columns:  1 27 15 8 24 10 4 26 19 13 6 22 21 9 2 17 11 5 20 14 7 23 16 3 25 18 12
                (note numbers, 1 = lowest, 27 = highest, stroke by stroke)
```

- **Up close,** each statement plays the form in miniature.
- **From far off,** the shadows play the same relationship the other way round: C strikes
  once per slow statement, in exactly the order the form reaches the stroke cells, so it
  plays notes 1, 2, 3 … 27, one slow climb over the piece.

**How it's heard.** The drums keep their pitch. Each note moves the drum's filter
instead, one semitone of cutoff per semitone of note, so pitch is heard as brightness, as
Xenakis treated his late sieves.

**Roads not taken:**
- **The coin walk (dois_52–61).** Its seed (3) wasn't derived, and the better seed (12) was
  found by hand.
- **Dividing the octave into 40 parts (one per step).** It would only squeeze the same
  melody into one octave of filter movement, and dois_51 had already tried it. Worth
  revisiting if a voice ever plays actual pitch.
- **The cellular automaton (*Horos*).** Kept as the next step, for development over the
  piece if the self-similar melody turns out static.

### 8. The shadows: the form made audible

A and B fill the form, but in dois_60 its structure wasn't heard: nothing marked a row, a
column or a meeting. Asked how voices could be added "in a programmatic and structural
way", Fable proposed the shadows (dois_61):

- **C is A's form heard as a rhythm.** Each of A's statements is one step of C. C strikes
  where A's statement is slow and holds the stroke through it, and it is silent through
  the fast ones. That's 27 strokes: the sieve one scale up, in A's order.
- **D is the same for B.**
- **In the Live Set,** C's 8 clips are A's rows and D's 5 clips are B's columns.
- **C and D strike together** where both voices begin a slow statement at once: 0:00,
  1:51, 2:00, 2:08, 2:47 and 4:44.

So the duet of A and B up close is a duet of C and D across the whole piece.

### 9. The sound

Each voice plays its own Serum drum, every value computed from its rhythm:

- **Pitch:** the voice's rate of strokes on its own step, four octaves up. That gives A
  51.8 Hz and B 82.9 Hz, in the ratio 5:8. The shadows strike a whole statement apart, so
  they sit five octaves up: C 41.5 Hz, D 66.4 Hz.
- **The strike:** each stroke's pitch falls 13 semitones (8 + 5, the moduli summed) over
  one step.
- **Timbre:** four FM wavetable frames, dull to bright, one per accent. The frames' numbers
  are harmonics whose pitch lands on the sieve when read in semitones (1, 2, 3, 5, 6, 8 and
  9 for A). The modulator is the voice's complement, the harmonics it leaves out (4 and 7).
- **Filter:** a Moog-style ladder low-pass. The notes move it, and velocity opens it
  further.
- **Velocity** drives colour, level, FM depth and brightness together, so the accents are
  heard as timbre.

### 10. The Live Set

In Session View, one track per voice:

- **A and B:** 40 clips each, one per statement.
- **C:** 8 clips, one per row of A's table.
- **D:** 5 clips, one per column of B's.

Scene 1 starts them all. Each clip launches the next in its own track, and the last one
stops. The tracks change clips at different moments, so a row of the grid isn't a moment
in the piece. The faders are at +1 dB, measured through Serum: the mix peaks at −3.6
dBFS.

---

## Part 3. Derived and chosen

| Derived from the sieve | Chosen |
|---|---|
| Every rhythm and its turns | The sieve itself (*Psappha* B2) |
| B's step (5/8, from the moduli) | That the voices are A and B, plus their shadows |
| The form: the table, both paths, slow and fast | The idea of the form (Cage) |
| The length, 4:53 | A's step written as a sixteenth (it only affects notation) |
| The tempo, from the fastest step | The fastest step: 0.130 s, found by ear |
| The accents and velocities | The velocity range (1–127) |
| The scale and its order | The semitone as the unit (Xenakis); the order's idea (Cage) |
| The meters, the 13-semitone strike, the FM frames and depths | Drum octaves (4, shadows 5), the filter type, its resonance and placement |
| Each drum's pitch and decay | Conventions that could go either way: stroke = slow; the direction of the turns; A the source and B derived |

---

## Part 4. How we got here

| Version | Date | What changed |
|---|---|---|
| dois_15–46 | Oct 2026 | Pitch from a lattice (13 × *n* mod 40): from the moduli, not a Xenakis technique |
| dois_47–50 | early Nov | No pitch; FM wavetable frames, dull to bright, derived |
| dois_51 | Nov | The sieve played straight up, squeezed into a 40-step octave |
| dois_52 | 8 Nov | Pitch as Xenakis made it: the sieve in semitones, a random walk |
| dois_53 | Nov | Drums keep their pitch; the notes move a filter |
| dois_54–57 | 8–11 Nov | Voices as *Psappha* sets the sieve; Session View clips; seven voices by dois_57 |
| dois_58 | 18 Nov | Pared to two voices, A and D, at your request |
| dois_59 | 26 Nov | The turn: each statement the sieve entered at another step (Fable) |
| dois_60 | 30 Nov | The form is the sieve's table (Cage); the tempo derived; D renamed B |
| dois_61 | 1 Dec | The shadows, C and D: the form heard (Fable) |
| dois_62 | 1 Dec | The notes in the form's order: pitch self-similar, nothing chosen |

---

## Part 5. Open questions and known limits

- **Pitch:** is one melody per voice, rotated, enough? If not, the cellular automaton is
  next.
- **The shadows:** are both needed? Are their glides and drum pitches right?
- **Larger form:** the movements on 7 × 6, 6 × 7 and 5 × 8 tables (A B A′), and whether the
  tempo changes between them.
- **The table only works for two voices on a sieve of two coprime moduli.** Anything else
  falls back to dois_59's form, and the shadows are refused.
- **Some of C's and D's clips show 4/4,** because their real meter is longer than Live can
  display. The notes are exact.
- **B's, C's and D's wavetables are identical to A's,** since they share A's rhythm.
- **Statements entering on a rest** begin their melody like the statement entering at the
  next stroke. With the rhythm, all 40 still differ.

---

## Sources

- Xenakis, *Psappha* (1975), line B2. The sieve's reading is from the score and sketches
  (*Frontiers in Psychology*, 2020).
- Xenakis, *Formalized Music*, on sieves. Dimitrios Exarchos, *Iannis Xenakis and Sieve
  Theory* (2007).
- Peter Hoffmann, "Cellular Automata", iannis-xenakis.org, on *Horos* (1986).
- John Cage, *First*, *Second* and *Third Construction*: the micro-macrocosmic rhythmic
  structure.
