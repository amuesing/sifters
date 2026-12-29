# dois_71: where the piece stands, and how it is made

*28 December 2026*

---

## Part 1. Where we are

### The piece today

**dois_71** is about 4 minutes 53 seconds of four percussion voices at 72 BPM. Everything in
it is derived from one sieve: Iannis Xenakis's sieve from line B2 of *Psappha*.

| Voice | What it is | What you hear |
|---|---|---|
| **A** | The sieve itself | 40 statements of the sieve, walked forwards through the sieve's table by rows; its notes brought by B |
| **B** | A's rhythm on a step 5/8 as long | The same 40 statements, walked forwards by columns; its notes brought by A |
| **C** | A's shadow: A's form heard as a rhythm | One long stroke for each statement of A's: a slow one on the note of B's it brings, a fast one on the same note again |
| **D** | B's shadow | The same for B: the note of A's each slow statement of B's brings |

The table is walked **forwards**, the arrangement you chose from dois_66's four ("so far i
like the forward version"). Each voice's notes now **arrive crossed**: a note of A's
arrives when B begins the slow statement on its cell, and B's when A does (Fable's
proposal of 13 December). And A and B now **change speed by degrees**: at each change they
pass through the two speeds in between, over about 2.7 s (Fable's proposal of 14
December). And the reading of the table now **begins where the form is framed** (Fable's
report of 27 December): on step 36, so the piece opens and closes calm and the fast
statements gather in two waves to a late climax, passed from B to A and back. **Beside
it wait its variations**: the start was chosen from a family of five, every cell of row 4;
the other four are rendered whole and given a pair of tracks each in the Live Set,
switched off, for you to bring in and out by ear.

**Status:**
- Built and checked: all 230 tests pass. Installed: the tables and presets in Serum,
  `dois_71.als` in the dois Project.
- Committed 28 December. Every earlier version, dois_70 (the piece without the toll)
  included, is in the archive. dois_64 and dois_65 are in the Trash; what they taught is under
  "After dois_63" below.

**Git:**
- Everything to dois_70 is committed and pushed to GitHub (28 December).

### What dois_71 changed

You asked whether Fable could help develop the form, after Opus measured that the climax
was the quietest stretch of the piece: C and D fell silent whenever A and B ran fast.

**The toll** (`SHADOWS = 'toll'`, Fable's proposal of 28 December): on a fast clip of A's, C
strikes its last note again; D does the same for B. A run of fast clips becomes one low
note tolled underneath it. A new note in C or D still means a slow clip, a repeated one a
fast clip.

- **The climax is now a relay of three tolls:** D through B 27–31, C through A 30–34, D
  through B 33–36.
- **Measured through Serum:** the climax rises from −26.6 to −23.9 dBFS and is now the
  loudest section, about 1 dB above the return (−24.8, unchanged). Peaks are the same.
- **Kept:** the unison opening, the four-voice ending on the top note, A, B, the accents
  and the sound.
- **Lost:** the silences in C and D. If the lows start to feel like a metronome, `SHADOWS =
  None` gives back dois_70 note for note.

**Listen** (Fable's list): clip 31 on all four tracks (is the hole filled?); C 7 with A
31–35 (a floor, or does it nag?); A 35 and B 37 (does the return still land?); A 25–28
against A 31–34 (still a lull, then a climax?).

### What dois_70 changed

You wanted "multiple versions of a and b to transition between", chosen by your intuition
as the narrative builds, with a primary version and variations on the form, chosen
programmatically.

**The variations are the framed start's family.** Fable's first criterion (A's first and
last rows hold the fewest fast statements) is met by exactly five starts, every cell of
row 4: steps 4, 12, 20, 28 and 36. The second criterion (the longest slow close) ranks
step 36 first: that is the piece, dois_69. The other four are its variations. Nothing is
added; the one thing chosen is that the rule's other candidates are heard
(`VARIATIONS = 'framed'`).

**What they share, and what they vary:**
- **Shared, the form:** A's rows hold 0 | 2 1 3 | 2 1 4 | 0 fast statements in all five, and
  A's sections begin within two sixteenths of each other: switch A at a section's start
  (with each of C's clips) and the seam is almost inaudible.
- **Varied, the surface:** where B's runs fall. From 4: early (B 4–7, 10–12). From 12: in
  the middle (B 20–23, 26–28). From 20: at both ends (B 2–4, 36–39). From 28: early-middle
  (B 12–15, 18–20). The piece: late (B 28–31, 34–36). Only the piece saves A's highest
  note for clip 40 (the variations reach it in clip 31 or 32).

**In the Live Set:** eight more tracks after D (`A from 4`, `B from 4` … `B from 28`), off,
their clips in the same slots, so scene 1 starts everything and all of it ends together at
4:53. Switch a track's activator to bring a variation in; record into the arrangement to
keep your choices as automation. Keep a variation's A and B together where you can: each
voice's notes arrive as its own partner brings them. C and D always show the piece's form.

**Levels:** each variation's pair peaks like the piece's A and B. Layered on the piece, one
pair brings the mix to about 0 dBFS at the faders' +1 dB, all twelve tracks to +6.9: pull
the faders down when you layer.

**Verified:** all five files pass every check; the piece is dois_69 note for note; each
variation track holds its own file's notes and is off; `VARIATIONS = None` is dois_69.

### What dois_69 changed

You liked dois_68 very much, but wanted the changes of speed "more intentional, to make it
seem more like a traditonal narrative form rather than something so experimental", and
"the programmatic nature of this is very important to me". In a listening test, by clip,
the runs (A 11–16, B 5–9) felt more intentional than the alternation (A 35–40).

**The diagnosis:** the order of slow and fast is the table read in its numbering, row by
row (A) and column by column (B): strict, but nothing in it builds. Each row's number of
fast statements is fixed by the sieve (A's rows 0–7: 2 1 4 0 0 2 1 3; B's columns 0–4:
3 2 3 1 4); only the order is free.

**Two candidates, measured** (in scratch, on dois_68's engine):
- **Cage's reading started elsewhere:** the same reading, begun on another cell.
- **An arch:** rows sorted calm, busy, calm, the fast clips gathered to the peak. Its climax
  was clearer (A 22–27 with B 21–27), but it took two rules and a shape from outside, gave
  up Cage's reading, and scrambled the pitch: the unison opening lost, A's notes falling
  14 times, the top note by A 17.

**Fable's report** (27 December; `archive/fable/`): build the first. The shape is already
in the sieve: A's rows read from the full row give 0 | 2 1 3 | 2 1 4 | 0 fast, calm, a
wave, a larger wave, calm. No third reading does better (A must read whole rows, and the
only cuts of the cycle that are calm at both ends lie between the two full rows). Fable
also corrected my rule: "the first such step" was a choice dressed as a rule; its second
criterion replaces it and lands on the same cell. The canon at the peak: not alongside. No
change of speed at all: the reading already gives it at both ends.

**What changed: `START = 'framed'`.** Every cell of both voices' reading moves by one
amount, so the reading itself is unchanged, chosen by two counts over the table:
1. the fewest fast statements in A's first and last rows;
2. of those, the longest slow close, both voices added (A 6 and B 4, against 5 and 1).

Psappha: the reading begins on step 36 (row 4, column 1), so A reads rows 4, 5, 6, 7, 0, 1,
2, 3, opening on one full row (8@4) and closing on the other (8@3). Another sieve finds its
own start. `START = None` plays dois_68 note for note (verified).

**The shape, by clip** (every number as Fable predicted, verified in the file):

```
A  SSSSS fSSSf SSSSf SfSff SfSfS SSSfS ffffS SSSSS
B  SfSSSSfS SSSffSfS SSSSSSfS SSSffffS SfffSSSS
```

- **Opening:** A 1 and B 1 in unison on the lowest note; A 1–5 slow.
- **Build:** single fast clips, A 6, 10, 15 and B 2, 7, 15, a pair at B 12–13.
- **Unrest:** A 17–24 alternates; then a lull, A 25–28 and B 16–22 slow.
- **Climax, a relay:** B 28–31, then A 31–34, then B 34–36. Each holds its level through
  the other's run.
- **Return:** A 35–40 and B 37–40 slow; clips 38, 39, 40 begin together, and C and D strike
  together on each.
- **Ending:** the highest note sounds for the first time in clip 40, in both voices.
- Meetings: clips 1, 20, 38, 39, 40 exactly, and 2, 11, 12, 31, 32, 37 a sixteenth apart.
  The level falls at A 8, 16, 25, 33 and B 7, 11, 16, 20, 25, 35. C and D flam at 1:17.1
  and 4:19.4.
- Through Serum the mix peaks at −4.1 dBFS at 0 dB (−3.1 at the faders' +1 dB; dois_68:
  −2.9), each voice as before (−10.7 to −12.0). Faders unchanged.

### What dois_68 changed

You found the switches between slow and fast in A and B jarring, in every version: "i do
like the concept of these changes, but what can we do to smooth out these changes to make
them feel less abrupt?" You also wondered whether more overlap would help.

**What Fable found** (14 December):
- **The cause** is the jump itself and how short the fast passages are. The pulse changes
  by 1.6× from one stroke to the next, with nothing to prepare it, and 14 of the 18 fast
  passages are a single statement, so you get a cut out and a cut back within 5 seconds.
- **Not the accents** (they restart at every barline, and the 22 barlines per voice without
  a change of speed don't jar) and **not simultaneity**: only 3 of the 34 switches fall at
  the same moment, so staggering more can't help.
- **Not overlap:** carrying the old speed under the new adds strokes exactly where the
  density already jumps, and as separate voices it would be dois_65 again.

**What changed: the seams are graded** (`SEAMS = 'graded'`). Measured in the piece's
smallest unit (15 ticks), the slow step is 8 and the fast step 5, the sieve's moduli. At a
change of speed the voice now passes through 7 and 6, each for 8 steps, either side of the
barline:

```
into fast:   ... 8 8 8 | 7 7 7 7 7 7 7 7 || 6 6 6 6 6 6 6 6 | 5 5 5 ...
into slow:   ... 5 5 5 | 6 6 6 6 6 6 6 6 || 7 7 7 7 7 7 7 7 | 8 8 8 ...
                         end of one statement   start of the next
```

- Each step of change is 12–17% instead of 60%, spread over 13 sixteenths (2.7 s).
- **Derived:** the in-between speeds are the whole units between the moduli; 8 steps is
  the larger modulus. The only thing chosen is grading the seams at all.
- **A single fast statement** becomes an arch: 8 steps speeding up, 24 at full speed
  (3.1 s), 8 slowing down, 5.6 s in all instead of 5.2.
- **Nothing gets longer:** the slow side of each seam gives up a sixteenth and the fast side
  gains it, so A and B still end together at 4:53.
- **The drift:** a barline where the speed changes moves by a sixteenth (earlier into fast,
  later into slow). Where A and B began a statement together and only one changed speed,
  they now begin a sixteenth or two apart: 7 of the 18 meetings. C and D strike 0.21 s
  apart at 2:16.5 and 4:39.2 instead of together. You accepted this (20 December).
- **Unchanged:** the statements and their order, the notes and the crossed arrival (which
  follows the moved barlines: a few falls come a fifth of a second later), the accents,
  the sound and the glides. `SEAMS = None` gives back dois_67 note for note.
- Through Serum the mix still peaks at −2.9 dBFS at 0 dB; faders unchanged at +1 dB. The
  Live Set's meter is now 1/16, since bars of 25, 26 and 27 sixteenths share only the
  sixteenth.

### What dois_67 changed

**Forward alone.** `ARRANGEMENTS = ('forward',)`: one MIDI file, 40 scenes. dois_66 keeps
all four side by side for comparison.

**The crossed arrival** (`PITCH_ORDER = 'crossed'`). In dois_63's arrival each voice's own
form brought its notes, one a slow statement, so the level only climbed and the brightness
rose evenly over the piece. Fable's diagnosis: that was the "only climbing" you heard. Now
each voice keeps its own notes in its own order, but its **partner** delivers them:

- A note of A's arrives at the tick B begins the slow statement on that note's cell; B's
  when A does. A stroke plays its own note once it has arrived, and the newest arrival
  otherwise.
- The newest arrival is not always the highest. When the partner starts a new row or
  column, its first notes are low ones for the other voice, and **the level falls**: A's 4
  times (0:57, 2:03, 2:55, 4:15), B's 6 (0:36, 1:14, 2:25, 3:17, 3:47, 4:26).
- **While one voice runs fast, the other holds:** a fast statement brings nothing, so
  through A's four fast statements (1:14–1:43) B stays on one level.
- **In lockstep they rise together** (2:16–2:50 and 3:17–3:42), each bringing the other a
  note at every slow statement.
- **The shadows strike what the partner receives:** D, one stroke a slow statement of B's,
  strikes the note of A's that statement brings; C the note of B's that A brings. So C and
  D no longer climb once, displaced; each rises and falls with its partner's form. This was
  Fable's earlier "alternative" (C takes B's order, D takes A's), now built.
- **Kept:** the unison opening (A reaches 19 semitones within 34 seconds); the whole melody
  only in the last statement (4:47); the top note arrives at 3:50 in A, 4:12 in B. The
  rhythm, form, tempo, accents, sound and glides are dois_66's forward, untouched:
  `PITCH_ORDER = 'arrival'` gives it back note for note.
- Through Serum the mix peaks at −2.9 dBFS at 0 dB (−1.9 at the faders' +1 dB).

### What dois_66 changed

You asked for "a few different" arrangements of the structure "so that i can select the
one that is best suited to the composition". The table stays the same: the same 27 slow and
13 fast statements for each voice, the same length, the same ending together. What changes
is the order A and B walk it in. All four orders are derived; they differ only in which
residues turn at each statement, and which way.

| scene | arrangement | how A and B walk the table | A and B begin together |
|---|---|---|---|
| 1 | **backward** | A by rows, B by columns, each statement starting 16 (A) or 25 (B) steps earlier: dois_63's order, note for note | 14 times |
| 41 | **forward** | the same, read forwards: each statement starting 16 or 25 steps later | 18 times |
| 81 | **sieve** | both moduli turn at every statement, so A enters the sieve at its steps in order (0, 1, 2 …) and B backwards (0, 39, 38 …) | 23 times |
| 121 | **mixed** | A forwards, B backwards | 10 times |

Read as slow (S) and fast (f) statements:

```
backward  A SfSfSffSfSfSSSSfSSSfSSSSSSSSSSSffffSfSSS   B SfffSSSSffSSSSffSSSSSSfSffSSSSfSSSSfSSfS
forward   A SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf   B SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf
sieve     A SSfSSfSfSfSSSSSfSSfSSfSSfSfSSSfSfSfSSSSf   B SfSSSSfSfSfSSSfSfSSfSSfSSfSSSSSfSfSfSSfS
mixed     A SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf   B SfffSSSSffSSSSffSSSSSSfSffSSSSfSSSSfSSfS
```

- **backward and forward** have long stretches: up to 10 or 11 slow statements in a row in
  A, and up to 4 fast.
- **sieve** is the most recognizable as the sieve: A's slow and fast statements are the
  sieve's own strokes and rests, in order, Cage's whole-as-part at its most literal. But it
  switches constantly and never has two fast statements in a row, so there is little
  contrast between long and short stretches.
- **mixed** keeps the voices furthest apart: they begin a statement together only 10 times.
- **Everything else follows the order:** the pitch (each voice's notes arrive in the order
  its form reaches them), the shadows C and D, and the accents are recomputed for each.
  So the four are four versions of the piece, not one piece reshuffled.

To keep one, put its name first in `ARRANGEMENTS` in `config.py`, or name it alone.
dois_67 names `'forward'` alone.

### What dois_63 changed

The scale now arrives in the form's order (Fable's proposal, 3 December). dois_62 ordered
the notes by the form, but every statement played the whole melody, so each sounded like
the same sweep. Now a statement may play only the notes its form has reached so far: a
stroke plays its own note once that note has arrived, and otherwise the newest note to
arrive. A slow statement brings one new note; a fast one brings none. Rhythm, form, tempo,
accents and sound are unchanged. `PITCH_ORDER = 'form'` in `config.py` gives back dois_62
note for note.

### What to listen for now

**The variations first** (dois_70): launch scene 1 and, as it plays, switch `B from 4` on
for its early runs (B 4–7, 10–12), or `B from 12` for runs in the middle (B 20–23, 26–28),
then back to the piece's B for the late climax. Try A at the start of one of A's sections.
Record a pass into the arrangement. Then note what felt rough: those notes become the next
brief for Fable.

From dois_69:

By clip, in Session View (solo a voice and launch its clip; each launches the next):
- **A 17–24 first** (Fable's advice): the alternation you found least story-like, now in
  the middle. Does it read as unrest before the climax, or still as random?
- **The climax, B 28–31 → A 31–34 → B 34–36:** a relay rather than both at once. Strong
  enough, or thin? (If thin, the arch is the fallback.)
- **The return, A 35–40 and B 37–40:** the lockstep close, C and D striking with each of
  clips 38–40, the top note at last in clip 40.
- **B's brightness against its speed:** B is brightest early (around B 6) but fastest late;
  the two tell different stories until the end.

### Next steps

1. **Play the variations** (dois_70) and record a pass; then a Fable brief from what you
   ran into (the notes when pairs are mixed, whether C and D should follow what sounds, the
   family itself). Also listen to dois_69 against dois_68: does the order now build?
2. **The hold** (Fable's step): C's and D's strikes fall their 13 semitones over 0.21 s
   and then hold the note, instead of gliding the whole step. The seams add a reason: slow
   statements now last 38 to 40 sixteenths, so a glide timed in the preset no longer spans
   each one exactly.
3. **Then judge the anchor:** whether the piece still wants a fixed reference. Fable
   advises no new voices.
4. **Push** dois_71 to GitHub.
5. **The larger form** (7 × 6, 6 × 7, 5 × 8 tables) and **any sieve**, as before. The seams
   already work for any two coprime moduli whose in-between speeds fit in half a statement
   (7 × 5 does; 11 × 3 is refused).

### After dois_63: what we heard, tried and learned (5–10 December)

**What you heard** (your words):
- "the voices seem to ascend throughout the composition without much deviation from that
  general upward movement".
- "the shifts between fast and slow occur somewhat randomly".
- You wanted "something that keeps the listener anchored to the beat so that the contrast
  in the change of voices a and b will be more pronounced", not necessarily static or
  identical, and "programmatic and derived from the sieve".
- "there should be something structural about the way the pitch changes, but i dont want it
  to just be ascending … at other structural points we can introduce other voices, similar
  to a canon".
- And: "some continuance of the voice while it departs into the faster rhythm".

**Why everything climbs.** Three rules point the same way:
1. Each voice's notes are ranked in the order its form reaches them, so following the form
   means going up.
2. The arrival adds notes in that same order, so the ceiling can only rise.
3. C and D strike each new note as it arrives, so both climb from the lowest to the highest.

**Why slow and fast sound random.** The switches are strict but the rule can't be heard:
- **The order is arithmetic, not rhythm.** Each voice turns one modulus within a group and
  the other between groups (Part 2, sections 3 and 4). A's statement in row *i*, column *j*
  enters the sieve at step −(25*i* + 16*j*) mod 40; B's the same with rows and columns
  swapped. Neighbouring statements start 16 (A) or 25 (B) steps apart, never on adjacent
  steps, so the sieve's own sequence of strokes and rests never comes through as a
  sequence of slow and fast.
- A switches in groups of 5, B in groups of 8, and nothing marks a row or a column.
- Read in groups: `A  SfSfS ffSfS fSSSS fSSSf SSSSS SSSSS Sffff SfSSS` and
  `B  SfffSSSS ffSSSSff SSSSSSfS ffSSSSfS SSSfSSfS`. A's clearest stretches are 2:22–3:45
  (ten slow) and 3:45–4:14 (one slow, four fast).
- What's chosen in the order: starting on step 0, and the direction of the turn (residues
  up, so start points move back). The other direction would read the table forwards
  (r0, r1, r2 …), an equally derived order.

**The beat (built as dois_64, set aside).** Every statement of A and B begins on a beat of
5 sixteenths (1.04 s, 281 beats): the longest span both statement lengths (40 and 25
sixteenths) are whole numbers of, the sieve's smaller modulus. A slow statement is 8 beats
of 5 steps, a fast one 5 beats of 8, so against the beat a switch is 5 against 8.
- E struck every beat on one note, with A's timbre, the drum at 122.9 Hz (the rule's 15.4 Hz
  lifted 3 octaves, your choice). Accents from the form: soft on 216 plain beats, loud on
  50 where A or B begins a statement, loudest on 15 where both do. Through Serum the plain
  beats sat 13.5 dB below the accents; E peaked at −13.6 dBFS, the mix at −4.4.
- **Found on the way:** at the beat, the voices play the table's rows and columns. In a slow
  statement the 8 downbeats fall 5 steps apart and read the column through its cell; in a
  fast one the 5 downbeats fall 8 apart and read the row. A and B both strike on 127 beats,
  one of them on 108, neither on 46.
- Proposed, not built: E's accent = how many of A and B strike on the beat (46/108/127), the
  table's rows and columns made audible; or E striking only where A or B does (235 beats).

**The canon at two speeds (built as dois_65, reverted 6 December).** Your "continuance"
idea, built as two voices replacing the beat:
- Where A turns fast, E set out with it in unison and played the same statement at A's
  *slow* step: the same notes under A's ceiling, the same accents. 25 slow steps fill a fast
  statement exactly, so E played A's first 25 of 40 steps and stopped as A's next statement
  began; silent while A was slow. F did the same for B. 13 departures each, 215 strokes; E
  and F departed together at 0:08.3 and 1:46.2. A mensuration canon (Ockeghem's *Missa
  prolationum*, Nancarrow's tempo canons); nothing chosen.
- Through Serum E and F peaked as A and B do (−11.0, −11.65 dBFS), about 7 dB lower on
  average; the mix at −4.6 dBFS.
- Variants not built: the slow voice finishing all 40 steps (it would overlap itself where
  fast statements come back to back, 3:53–4:09); entries only at structural points (row and
  column starts, or the 14 meetings); the canon beside the beat (seven voices).

**The crossed arrival (measured in scratch, not built).** The proposed fix for the climb: A's
notes arrive when *B's* form reaches their cells, and B's when A's does.
- A's notes arrive in B's order, five rising runs:
  `0 17 25 33 35 | 8 13 19 27 | 1 4 10 14 20 28 36 | 11 16 22 29 37 | 3 6 12 23 31 38`.
  B's in A's order, eight runs:
  `0 13 31 | 14 33 | 8 16 23 35 | 10 17 25 | 1 11 19 27 36 | 3 12 20 28 37 | 4 | 6 22 29 38`.
- A's mean note per statement becomes waves (`0 0 0 0 16 24 31 31 33 33 11 11 14 19 25 25 7 9
  13 …`) instead of a steady rise 0→19. It keeps the unison opening and the whole melody at
  4:44. D would rise in 5 waves and C in 8 (Fable's alternative, from the same rule).
- Caution: the highest note reached still only rises (A reaches 35 about a minute in); the
  waves come from the newest note.
- Rejected in scratch: notes "as written" (step *n* plays *n* semitones): the range is full
  within a minute.

**Structural points, for reference** (72 BPM): A's rows begin at 0:00, 0:35, 1:08, 1:46,
2:22, 3:03, 3:45, 4:14; B's columns at 0:00, 0:57, 1:51, 2:55, 3:52. The 14 meetings: 0:08.3,
0:13.5, 0:40.6, 1:07.7, 1:46.2, 1:51.5, 1:59.8, 2:08.1, 2:16.5, 2:46.7, 2:55.0, 4:09.0, 4:22.5,
4:44.4 (both slow, and C and D together, at 0:00, 1:51.5, 1:59.8, 2:08.1, 2:46.7, 4:44.4).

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

That is dois_63's backward order. dois_67 walks it **forwards**:

```
A (rows of 5):     ●●○●○ ●●●●○ ●○○○○ ●●●●● ●●●●● ○○●●● ○●●●● ○●○●○
section starts:    0:00  0:35  1:14  1:43  2:25  3:07  3:42  4:20

B (columns of 8):  ●●●●●○○○ ●●○●●○●● ○●○●●●●○ ●●○●●●●● ○○○●●●●○
section starts:    0:00     0:57     1:58     2:55     3:58
```

They meet 18 times after the opening: 0:08, 0:17, 0:52, 1:14, 1:28, 2:16, 2:25, 2:33,
2:41, 2:50, 3:12, 3:17, 3:25, 3:33, 3:42, 4:04, 4:39 and 4:47. From 2:16 to 2:50, and from
3:17 to 3:42, they move in lockstep, beginning slow statements together.

dois_69 begins the same reading on **step 36** (`START = 'framed'`), every cell moved by
the same amount, so A opens on row 4 and closes on row 3, the two full rows:

```
A (rows of 5):     ●●●●● ○●●●○ ●●●●○ ●○●○○ ●○●○● ●●●○● ○○○○● ●●●●●
section starts:    0:00  0:41  1:17  1:56  2:28  3:03  3:42  4:11

B (columns of 8):  ●○●●●●○● ●●●○○●○● ●●●●●●○● ●●●○○○○● ●○○○●●●●
section starts:    0:00     1:00     1:58     3:01     3:55
```

They meet at clips 1, 20, 38, 39 and 40, and come within a sixteenth at 2, 11, 12, 31, 32
and 37. The last three clips are a lockstep close.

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

(These are dois_63's, walked backward; walked forward, as dois_67 is, A's last statement
plays rising runs: 1 5 12 18 22, 3 8 10 16 20 25, 2 6 13 14 23 27, 4 11 17 21 26, 7 9 15 19
24.)

- **Up close,** each statement plays the form in miniature.
- **From far off,** the shadows play the same relationship the other way round: C strikes
  once per slow statement, in exactly the order the form reaches the stroke cells, so it
  plays notes 1, 2, 3 … 27, one slow climb over the piece.

**The arrival (Fable, since dois_63).** The order above says which note each stroke plays,
but in dois_62 every statement played all 27 from the start. Now the form also brings the
scale into time: a statement may play only the notes its voice's form has reached so far.
A slow statement enters the sieve on a stroke and brings that stroke's note; a fast one
enters on a rest and brings nothing. A stroke whose note hasn't arrived yet plays the
newest note that has. Since the notes rise in the order they arrive, that is simply the
lower of the stroke's own note and the newest note: each statement has a ceiling.

- **A and B open in unison** on the lowest note: the first statement has only note 1.
- **The ceiling rises** with each slow statement. At the end of A's rows it is 3, 6, 12, 16,
  23, 31, 33 and 38 semitones; at the end of B's columns, 6, 12, 22, 29 and 38.
- **Each slow statement begins on its new note,** the note its shadow strikes, so C and D
  sound each voice's ceiling.
- **Only the last statement is complete,** at 4:44, where all four voices strike the top
  note for the first time.
- A plays 36 different pitch lines and B 35, against 27 in dois_62. With the rhythm, all 40
  statements still differ.

**The crossed arrival (Fable, since dois_67).** The same, but each voice's notes are
brought by its partner's form: a note of A's arrives when B begins the slow statement on
its cell, B's when A does. The notes no longer arrive in rising order, so the newest
arrival can be lower than the last, and the level falls: A's 4 times, B's 6. A fast
statement of the partner's brings nothing, so a voice holds while the other runs fast.
Each shadow strikes the note its source's slow statement brings to the partner: D plays
A's notes in B's order, C B's in A's. The opening unison and the single complete
statement at the end are kept.

The one convention chosen: a stroke not yet reached takes the *newest* note, not the
nearest one. Newest gives a flat ceiling that steps up; nearest would keep strokes closer
to their own notes.

**How it's heard.** The drums keep their pitch. Each note moves the drum's filter
instead, one semitone of cutoff per semitone of note, so pitch is heard as brightness, as
Xenakis treated his late sieves.

**Roads not taken:**
- **The coin walk (dois_52–61).** Its seed (3) wasn't derived, and the better seed (12) was
  found by hand.
- **Dividing the octave into 40 parts (one per step).** It would only squeeze the same
  melody into one octave of filter movement, and dois_51 had already tried it. Worth
  revisiting if a voice ever plays actual pitch.
- **The cellular automaton (*Horos*).** Considered for developing the pitch over the
  piece. Fable advised against it: its rule comes from *Horos*, not from this sieve, and its
  growth and emptying cut across the rows and columns. The arrival does the same job from
  the table itself.

### 8. The shadows: the form made audible

A and B fill the form, but in dois_60 its structure wasn't heard: nothing marked a row, a
column or a meeting. Asked how voices could be added "in a programmatic and structural
way", Fable proposed the shadows (dois_61):

- **C is A's form heard as a rhythm.** Each of A's statements is one step of C. C strikes
  where A's statement is slow and holds the stroke through it, and it is silent through
  the fast ones until dois_70. That's 27 strokes: the sieve one scale up, in A's order.
  Since dois_71 it strikes its last note again at each fast one, 13 more.
- **D is the same for B.**
- **In the Live Set,** C's 8 clips are A's rows and D's 5 clips are B's columns.
- **C and D strike together** where both voices begin a slow statement at once: in
  dois_63's backward order at 0:00, 1:51, 2:00, 2:08, 2:47 and 4:44; in dois_67's forward
  at 0:00, 0:08, 2:16, 2:25, 2:33, 2:41, 3:17, 3:25, 3:33 and 4:39.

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

That is one block of scenes, 40 tall. There are four blocks, one per arrangement, from
scenes 1, 41, 81 and 121, each block's first scene named for it. Scene 1 starts the first. Each clip launches the next in its own track, and the last one
stops. The tracks change clips at different moments, so a row of the grid isn't a moment
in the piece. The faders are at +1 dB, measured through Serum: the mix peaks at −3.6
dBFS in backward, −1.4 in forward, −2.0 in sieve and −1.6 in mixed (more strokes coincide
where the voices meet more often). Each voice's average level is within 0.7 dB across the
four, so they sound about equally loud.

---

## Part 3. Derived and chosen

| Derived from the sieve | Chosen |
|---|---|
| Every rhythm and its turns | The sieve itself (*Psappha* B2) |
| B's step (5/8, from the moduli) | That the voices are A and B, plus their shadows |
| The form: the table, both paths, slow and fast; the four arrangements | The idea of the form (Cage); which arrangements to render, and which is first |
| The length, 4:53 | A's step written as a sixteenth (it only affects notation) |
| The tempo, from the fastest step | The fastest step: 0.130 s, found by ear |
| The accents and velocities | The velocity range (1–127) |
| The scale, its order and its arrival | The semitone as the unit (Xenakis); the order's idea (Cage); an unreached stroke takes the newest note |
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
| dois_63 | 4 Dec | The scale arrives in the form's order: a dark unison opening, complete at 4:44 (Fable) |
| dois_64, 65 | 5–6 Dec | A steady beat; a canon at two speeds. Both set aside (see "After dois_63") |
| dois_66 | 10 Dec | Four arrangements of the table, side by side in the Live Set, to choose from |
| dois_67 | 13 Dec | Forward alone; the scale arrives crossed, each voice's notes brought by the other (Fable) |
| dois_68 | 20 Dec | The seams graded: each change of speed passes through the speeds between (Fable) |
| dois_69 | 27 Dec | The reading framed: begun on step 36, calm at both ends, a late climax passed between the voices (Fable) |
| dois_70 | 27 Dec | The variations: the framed start's family, four more pairs of A and B in the Live Set, off, for you to bring in by ear |
| dois_71 | 28 Dec | The toll: on a fast clip C and D strike their last note again, so the climax keeps its low voices (Fable) |

---

## Part 5. Open questions and known limits

- **Pitch:** does the arrival sound like an arc, or is the opening too dark for too long
  (the first 1:08 stays within 6 semitones)?
- **C and D glide the whole step** (13 semitones over 8.3 s or 5.2 s), so their notes are
  heard as sweeps more than as notes. Fable's hold is the next step.
- **The variations:** mixing a variation's A with another's B loosens the notes' link (each
  voice's notes come from its own partner); should C and D follow what sounds rather than
  the piece? Is row 4's family the most useful one?
- **The framed start:** does A 17–24 read as unrest or as randomness? Is the relay climax
  strong enough, or is the arch (measured, set aside) wanted after all? In B, brightness
  peaks early and speed late.
- **The seams** are graded the same way everywhere; whether some should stay a jump (say,
  where both voices change together) is open.
- **The shadows:** are both needed? Are their glides and drum pitches right?
- **Larger form:** the movements on 7 × 6, 6 × 7 and 5 × 8 tables (A B A′), and whether the
  tempo changes between them.
- **The table only works for two voices on a sieve of two coprime moduli.** Anything else
  falls back to dois_59's form, and the shadows are refused.
- **Some of C's and D's clips show 4/4,** because their real meter is longer than Live can
  display. The notes are exact.
- **B's, C's and D's wavetables are identical to A's,** since they share A's rhythm.
- **A fast statement** plays the same ceiling as the slow one before it. With the rhythm,
  all 40 still differ.

---

## Sources

- Xenakis, *Psappha* (1975), line B2. The sieve's reading is from the score and sketches
  (*Frontiers in Psychology*, 2020).
- Xenakis, *Formalized Music*, on sieves. Dimitrios Exarchos, *Iannis Xenakis and Sieve
  Theory* (2007).
- Peter Hoffmann, "Cellular Automata", iannis-xenakis.org, on *Horos* (1986).
- John Cage, *First*, *Second* and *Third Construction*: the micro-macrocosmic rhythmic
  structure.
