# dois_71

The current version, and the starting point for a composition: almost five minutes of four
percussion voices, derived entirely from one sieve (Xenakis's psappha): their rhythms and
the polyrhythm between them, the form of the whole piece, its tempo, the accents, the pitch,
and the Serum instrument each voice plays. **The form is the sieve again** (after Cage's
micro-macrocosmic form, the whole divided as each part is): every step of the sieve
becomes a whole statement of it, slow where the sieve strikes and fast where it rests. **A
and B** walk that form two ways round, by rows and by columns, filling the same time but
changing in different places. **C and D are their shadows**: the form itself heard as a
rhythm, one long stroke for each slow statement of A's (C) and of B's (D), and the last
note struck again for each fast one (dois_71, Fable's proposal), so the sieve
sounds at two scales at once and the form's turning points are heard. **The notes follow
the form too** (dois_62): each statement plays the form in small as a melody, and C and D
play it from far off, one slow climb over the whole piece. **And the form brings them in**
(dois_63): a statement plays only the notes its form has reached so far, so A and B open
in unison on the lowest note and the whole melody is heard only in the last statement.
**The form is walked forwards** (dois_66 rendered four orders side by side; the author
chose `'forward'`). **And each voice's notes arrive as the other's form reaches them**
(dois_67, Fable's proposal): A and B open in unison, then their levels rise and fall in
waves, each voice's slow statements bringing the other its notes. **And the speeds change
by degrees** (dois_68, Fable's proposal): where A or B changes speed, it passes through
the two speeds between slow and fast instead of jumping, over about 2.7 s around the
barline. **And the reading begins where the form is framed** (dois_69, Fable's
proposal): both voices start their reading of the table on step 36, so A opens on one full
row and closes on the other, the sieve's two plainest terms. The piece is calm at both
ends, and the fast statements gather in two waves, the second larger, to a late climax
passed from B to A and back. **And its variations wait beside it** (dois_70): the start
was chosen from a family, the five cells of row 4 that all frame the piece; the other four
are rendered whole, and each has a pair of tracks in the Live Set, switched off, for you to
bring in and out by ear. In the Live Set each statement is a clip of its own. Change the sieve in `config.py` and all of it recomputes.
The voices are named A, B, C … in order.

## Start here, in Ableton

1. **Once:** from this folder, `source .venv/bin/activate`, then
   `python3 compose.py --install-serum`. It renders the files, installs the presets and
   wavetables in Serum, and puts the Live Set, `dois_71.als`, in your Ableton project
   (`LIVE_PROJECT` in `config.py`). (A fresh checkout makes the environment first, with
   Python 3.14: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.)
2. **Open `dois_71.als` in Ableton and launch scene 1** (the first row's ▶ in Session
   View). Everything is set: 72 BPM, four tracks, **A**, **B**, **C** and **D**, Serum on
   each with its preset (`dois_71 A` on track A, and so on), the faders at +1 dB, where the
   mix peaks at −3.1 dBFS (measured in Serum). A and B each hold 40 clips, one per
   statement of the sieve, down their slots, `A 1/40` … `A 40/40`:

   | a clip is | when the sieve, at that clip's step, | its length | its bar |
   |---|---|---|---|
   | slow: 40 sixteenths | strikes (27 clips) | 10 beats, 8.3 s | 40/16 |
   | fast: 40 steps of 5/32 beat | rests (13 clips) | 6.25 beats, 5.2 s | 25/16 |

   A clip at a change of speed is a sixteenth or two shorter (slow: 38/16 or 39/16) or
   longer (fast: 26/16 or 27/16): the seam (below). The set's own meter is 1/16, the only
   bar all of them are made of.

   C holds 8 clips, one per row of the table as A plays it (`C 1/8` …), and D 5, one per
   column as B plays it: each clip a section of its source. Each clip launches the next as
   it ends; the last has none, so every track stops at 351.25 beats, together: 4 min 53 s,
   once. The tracks' clips do not line up row for row: that is the form (below). The
   arrangement is empty. (Live's transport keeps running
   after the music ends, until you stop it.)

   **The variations** are eight more tracks, after D: `A from 4`, `B from 4`, `A from 12`,
   `B from 12`, `A from 20`, `B from 20`, `A from 28`, `B from 28`, switched **off** (each
   track's activator, the round button with its number). Each pair has a colour of its own,
   track and clips: from 4, 12, 20 and 28 in Live's colours 6, 9, 11 and 12
   (`LIVE_VARIATION_COLORS` in `config.py`; change them freely), while the piece's own tracks
   keep the template's (A and B 14, C and D 3). Their clips are in the same slots,
   so scene 1 launches them with everything else and they all end together at 4:53;
   switched off, they play silently. Switch one on to hear it; record into the arrangement
   (Arrangement Record, then switch tracks on and off as you listen) and your choices are
   kept as automation you can edit.
3. **Save it under a name of your own** before you change it. Installing never writes over
   a `dois_71.als` already in the project, but the copy in `live/` is replaced by every
   render.

Solo A, then B, then both: the same 40 statements in two orders. Then C and D alone: the
same form, slowed to one stroke a statement. Then all four.

**Using the variations.** All five readings share A's form: A's rows hold 0 | 2 1 3 | 2 1 4
| 0 fast statements in every one, and A's sections begin within two sixteenths of each
other, so **switch A at the start of one of A's sections** (with each of C's clips) and the
change is almost seamless. B differs more, and that is what each variation offers: where
B's runs fall.

| variation | A's longest run | B's runs of three or more | A's highest note first in |
|---|---|---|---|
| the piece (from 36) | A 31–34 | **late**: B 28–31, 34–36 | clip 40 |
| from 4 | A 33–35 | **early**: B 4–7, 10–12 | clip 31 |
| from 12 | A 31–33 | **middle**: B 20–23, 26–28 | clip 31 |
| from 20 | A 32–35 | **at both ends**: B 2–4, 36–39 | clip 32 |
| from 28 | none longer than two | **early-middle**: B 12–15, 18–20 | clip 32 |

B's sections do not line up across the variations, so switch B at the start of a clip. Keep
a variation's A and B together where you can: each voice's notes arrive as its own partner
brings them, so A from 4 over the piece's B plays notes its B did not bring (it still
sounds; the link is loosened). C and D always show the piece's own form. **Layering is
loud:** one variation pair on top of the piece brings the mix to about 0 dBFS at the
faders' +1 dB (measured in Serum, −0.03 to +1.0), all twelve tracks to +6.9; pull the
faders down when you layer.

**The tempo is derived.** It is the tempo at which the fastest step in the piece lasts
`FASTEST_STEP_SECONDS`, 0.130 s, the speed you found by ear when you slowed dois_59 to 72
BPM to follow its D (now B). Each drum's pitch, ring and strike follow it. To change it, change that
number (or set `TEMPO_BPM`) in `config.py` and run `compose.py --install-serum` again; a
tempo changed only in Live slows the rhythm and leaves the drums where they were.

Without the set: drag `mid/dois_71.mid` into a set at 72 BPM (four tracks), and on each
track load Serum and the preset with the track's name, from **User → sifters → dois_71**.

## What you are hearing

**One rhythm at two speeds.** At the start of *Psappha* line B2 plays this sieve, 27
strokes in 40 steps (Frontiers in Psychology, 2020, from the score and sketches). Both
speeds come from its two moduli, 8 and 5: the slow step is a sixteenth, the fast one 5/8 of
it (Xenakis's "unit" metabola), so 8 fast statements take the time of 5 slow ones.

**The turn.** A statement can enter the sieve at any of its 40 steps: the same figure,
started elsewhere (Xenakis's metabola of the indices: moving the residues of 5 up by one
moves the whole figure 16 steps on, those of 8, 25 steps). There are 40 turns, and every
one is a different statement:

```
turn 0   xx.xx.x.x.xxxxx.xx.xx.xx.x.xxx.x.x.xxxx.
turn 16  .x.xxx.x.x.xxxx.xx.xx.x.x.xxxxx.xx.xx.xx
```

**The form: the sieve's table.** Because 8 and 5 share no factor, the sieve's 40 steps lay
out as a table, a row for each residue of 8 and a column for each residue of 5, each step
in exactly one cell:

```
            columns: the residues of 5
rows:       ● ● ○ ● ○        ● the sieve strikes at this step: a slow statement
the         ● ● ● ● ○        ○ it rests: a fast statement
residues    ● ○ ○ ○ ○
of 8        ● ● ● ● ●
            ● ● ● ● ●
            ○ ○ ● ● ●
            ○ ● ● ● ●
            ○ ● ○ ● ○
```

Each cell is one statement of the sieve, entering it at that cell's step: 40 statements a
voice, every turn of the sieve once, 27 slow and 13 fast. The sieve's rhythm, strokes and
rests, becomes the rhythm of the whole piece. This is Cage's micro-macrocosmic form (his
*Constructions*: the whole divided in the same proportions as each part), with the sieve
as the proportions.

**Two voices, one form, two orders.** In Cage's *Third Construction* the players share
one structure and each plays it rotated, so their changes fall in different places. Here
**A walks the table by rows** (5 statements a row, 8 rows) and **B by columns** (8 a
column, 5 columns), both **forwards**: each statement enters the sieve a turn later than
the one before. The order is not chosen: each voice's statements turn, one after
another, the modulus it turned in dois_59 to reach parity (A stated the sieve 5 times in
B's 8, so A's residues of 5 move within a row; B's residues of 8 within a column), and the
other modulus moves from row to row, or column to column. **Where the reading begins**
(dois_69, `START = 'framed'`): every cell moves by the same amount, both voices together,
so the reading stays the same and only its first cell changes. It begins where A's first and
last rows hold the fewest fast statements, and, of those starts, where both voices close
slow the longest: step 36, so A reads rows 4, 5, 6, 7, 0, 1, 2, 3, opening on one full row
(8@4) and closing on the other (8@3). Both voices play the same 40 cells, so they last
exactly as long, but their sections differ:

| | its sections, in seconds at 72 BPM |
|---|---|
| A, 8 rows of 5 | 41.5, 35.8, 38.5, 32.3, 35.2, 38.3, 29.4, 41.7 |
| B, 5 columns of 8 | 60.4, 57.3, 63.5, 54.2, 57.3 |

By clip (Session View), the shape:

```
A  SSSSS fSSSf SSSSf SfSff SfSfS SSSfS ffffS SSSSS     (rows of 5; S slow, f fast)
B  SfSSSSfS SSSffSfS SSSSSSfS SSSffffS SfffSSSS          (columns of 8)
```

- **Calm opening:** A 1–5 slow; A 1 and B 1 together on the lowest note.
- **The build:** single fast clips, A 6, 10, 15 and B 2, 7, 15, with a pair at B 12–13.
- **Unrest:** A 17–24 alternates (fast at 17, 19–20, 22, 24); then a lull, A 25–28 and
  B 16–22 slow.
- **The climax, a relay:** B 28–31 fast, then A 31–34, then B 34–36.
- **The return:** A 35–40 and B 37–40 slow; clips 38, 39 and 40 begin together.

Each voice is slow for 27 statements and fast for 13, so B is no longer always the faster:
much of the time the two run at one speed, and in the rest one is at 8 against the other's
5. Clips 1, 20, 38, 39 and 40 begin together, and 2, 11, 12, 31, 32 and 37 a sixteenth
apart; A and B strike together 402 times; in all, 1,758 onsets.

**The seams** (dois_68, Fable's proposal). The slow step is 8 units of 15 ticks and the fast
5: the sieve's moduli. Where a voice changes speed it passes through the whole units
between, 7 and 6 (105 and 90 ticks), each held for 8 steps (the larger modulus), mirrored
about the barline: into fast, the slow statement's last 8 steps at 7, then the fast one's
first 8 at 6; into slow, the fast statement's last 8 at 6, then the slow one's first 8 at
7. A jump of 60% becomes steps of 12 to 17% over 13 sixteenths (2.7 s). A single fast
statement, most of them, becomes an arch: 8 steps speeding up, 24 at full speed (3.1 s),
8 slowing down. Each seam is zero-sum, the slow side giving up one sixteenth and the fast
side gaining it, so every length stays: only a barline at a change of speed moves, a
sixteenth earlier into fast and later into slow. Where A and B began a statement together
and only one changed speed, or they changed opposite ways, they now begin a sixteenth or
two apart, and C and D, which strike together where both begin a slow statement, flam by
0.21 s (in dois_69 at 1:17.1 and 4:19.4). `SEAMS = None` jumps, as dois_67 did.

**The accents: the weather.** One accent pattern, read off the sieve, lies over both
voices: the four residues of 8 and the two of 5 where the sieve strikes most (8@1, 8@3,
8@4, 8@6; 5@1, 5@3). It lies the same way under every statement, and the figure turns
over it, so the accents fall on different strokes each time. Two accents make four states,
and the four become velocity: 1, 43, 85 and 127, the rarer state the harder, the same in
both voices. Every one of the 40 statements of both voices plays all four. Any two
statements of a voice differ at 12 or more of their 40 steps.

**The pitch: Xenakis's scale, in the form's order** (dois_62). Xenakis kept two acts
apart: a sieve is a scale outside time, and a separate procedure orders it in time. **The
scale** is his, as in his late works: the semitone is the unit and nothing folds at the
octave, so a voice's notes are the steps of its sieve laid upward from its drum, 40
semitones (3⅓ octaves), 27 of them. **The order** comes from the form, after Cage, the
whole divided as each part is. Each voice visits the sieve's table in a fixed order, A by
rows and B by columns; the first stroke cell its form visits is its lowest note, the next
its next note up, and so on to its highest. A stroke always plays the note of the sieve
step it sounds. So **up close** each statement plays the form in small, a melody of rising
runs (A's, as note numbers 1 to 27: 1 5 12 18 22, 3 8 10 16 20 25, 2 6 13 14 23 27 …;
B's, by columns, another), every statement the same melody entered at its own step; and **from far off** C
and D, striking once a statement, play the same order the other way round: the scale
climbing once, lowest to highest, over the whole piece. Nothing is chosen: no coin, no seed.
**The scale arrives, crossed** (dois_67, Fable's proposal): each voice keeps its own
notes, but a note of A's arrives when **B** begins the slow statement on its cell, and a
note of B's when **A** does. A stroke plays its own note once it has arrived, and the newest
arrival otherwise. So A and B open in unison on the lowest note, and the newest arrival is
not always the highest: when the partner enters a new row or column its first notes are
low ones, and the level **falls**: A's 4 times (A 8, 16, 25, 33), B's 6 (B 7, 11, 16, 20,
25, 35). While one voice runs fast, the other receives nothing and holds: in the climax A
holds through B's run (A 27–32) and B through A's (B 29–33). In the closing lockstep (clips
37–40) they rise together, and **the top note arrives only in clip 40, in both voices**:
the last statement is the first and only one to play the whole melody. **The
shadows strike what the partner receives:** D, one stroke a slow statement of B's, strikes
the note of A's that statement brings, and C the note of B's that A brings, so C and D no
longer climb once over the piece: each rises and falls with what its partner brings. (`PITCH_ORDER = 'arrival'` is dois_66's forward, each voice's notes
brought by its own form; `'form'` plays every statement whole, as dois_62 did.)
**The notes are heard as timbre, not pitch:** the drums keep their pitch (pitch tracking
off), and each note moves the drum's filter instead, a semitone per semitone, as Xenakis
heard his late sieves, as timbres. Where the table does not apply there is no such order,
and the voices walk by chance as dois_52 to dois_61 did (Xenakis's random walk, from the
middle note, a neighbour at a time; `PITCH_ORDER = 'walk'` asks for it always).

**The sound.** Each voice is its own drum: its pitch is its attack rate on its own step,
four octaves up; it rings over one of its steps; and each stroke falls 13 semitones (8 + 5,
the sieve's moduli summed) over one step. So A and B are one drum in two sizes, standing
5 : 8: 51.8 Hz for A, 82.9 Hz for B, at 72 BPM (the drums follow the tempo, by the
author's choice). A voice keeps its one patch for the whole piece, on slow and fast
statements alike. A voice's wavetable has **four FM frames, dull to bright**, one for each
accent state: from the voice's first number alone, a sine, to its last number as deep in FM
as the table's bound allows, in equal steps of brightness. The numbers are read as the
notes are, in semitones above the drum: a harmonic is the voice's when its pitch, to the
nearest semitone, lies on the voice's sieve, so A's (and B's, whose rhythm and so whose
table is A's) are harmonics 1, 2, 3, 5, 6, 8 and 9, and its complement's the 4 and 7 that
A leaves out. Each frame is an FM pair: the voice's number just under the step is a sine
carrier, modulated by the lowest number its complement holds. A second oscillator plays the
complement's table as a live FM modulator, gently. The drum goes through **a Moog-style
ladder low-pass** (Serum's MG Low 24, light resonance) that the notes move and velocity
opens. **Velocity drives the drum's colour, level and FM; the notes drive the filter.**

The wavetables are byte for byte dois_59's, whose four accents measured through Serum
climb in brightness and level in both voices (A's spectral centroid 129, 589, 1,738 and
6,074 Hz at 86.4 Hz; −38 to −30 dB); in dois_60 the drums sit 0.74 octave lower.

**The shadows: the form heard** (dois_61, Fable 5.2's proposal). A and B fill the form, but
nothing in them says where a row ends or where the two orders meet. C and D say it. **C is
A's form as a rhythm:** one step per statement of A's, a long stroke where A's statement is
slow (where the table's cell is a stroke), held through the whole statement, on a new note:
27 of them in 4 min 53 s, the sieve one scale up, in A's order. At a fast statement, which
brings no note, C strikes its last one again (`SHADOWS = 'toll'`, dois_71): 13 repeats, so
a run of fast statements is one low note tolled at the fast pace. **D is
B's**, in B's order. So the duet of A and B up close is mirrored by a duet of C and D over
the whole piece. The form's points become audible:

| point | how it is heard |
|---|---|
| a statement | its shadow strikes a new note, or its last again where the form rests |
| a row (A) or column (B) | a clip of C or D each; the weather, read at the shadow's own step, shapes each row alike and each column alike |
| a meeting | C and D strike together, 5 times: the opening, and clips 20, 38, 39 and 40 |

Between them the shadows strike at 75 moments; seven pairs flam, a sixteenth or two apart
(near C's strokes 2, 7, 11, 12, 31, 32 and 37). Each
shadow's drum follows the same rule as A's and B's (its attack rate, its ring, its strike),
which with strokes a statement apart would sit below hearing (1.3 Hz), so it is lifted by
whole octaves, `SHADOW_OCTAVES_UP = 5`, the one number chosen: **C at 41.5 Hz, D at 66.4 Hz**,
A's and B's drums times 32/40. By the rule a stroke rings for its whole statement (8.3 s for
C, 5.2 for D) and falls 13 semitones over it, a slow glide down: a starting point to edit.
The complement and the table's diagonal were also considered and left out (Fable): both
add density more than structure.

## Developing it in Ableton

- **Velocity is the material.** Editing a note's velocity changes its timbre, loudness
  and brightness together. Serum shares the four frames evenly among velocities (1–31
  plays the first, 32–63 the second, 64–95 the third, 96–127 the last), so the four values
  the piece uses each play their own frame, and any velocity you write plays the frame
  whose share it falls in.
- **A clip is a statement, a row (or column) of the table at a time.** A's clips go 5 to a
  row, B's 8 to a column, each read from its first cell backward (each turn moves the
  figure on, so the step it enters at moves back), so slow (●) and fast (○) fall:

  ```
  A  ●○●○● ○○●○● ○●●●● ○●●●○ ●●●●● ●●●●● ●○○○○ ●○●●●     8 rows of 5
  B  ●○○○●●●● ○○●●●●○○ ●●●●●●○● ○○●●●●○● ●●●○●●○●     5 columns of 8
  ```
- **The patches are departure points.** Each voice keeps one patch for the whole piece,
  slow and fast statements alike, so an edit to it carries through.
- **What comes next, as Xenakis did it:** in *Psappha* the same lines go on to play the
  sieve with 8 changed to 7 and 5 to 6. With the table that becomes a second movement (the
  7 × 6 sieve's own table: 5 min 49 s at 72 BPM), then 6 × 7 and 5 × 8, an A B A′ of
  movements. Not built yet.
- **A note moves the filter, not the pitch.** Each voice's scale starts on the key
  nearest its drum: A on key 32 (G#0 in Ableton's names), B on 40 (E1). Moving a note up a
  semitone moves the filter's cutoff up a semitone; the drum stays where it is.
- **Abutting notes.** A note fills its step, so about half the notes end on the tick the
  next begins. Serum retriggers them; a device that will not needs `GATE_RATIO = 0.5` in
  `config.py`.

## Changing the piece

Everything specific is in `config.py`: the sieve; the voices, each either a sieve of its
own or another voice's rhythm on a unit of its own (`'relationship': 'unit'`); each
voice's grid (a named duration, a number of ticks, or `'moduli'`: its source's step times
the sieve's smallest modulus over its largest); the form (`FORM`) and the orders it is
walked in (`ARRANGEMENTS`: `'forward'` here, or `'backward'`, `'sieve'`, `'mixed'`,
several rendering side by side, the first the piece's own); its seams (`SEAMS`:
`'graded'` or `None`); where the reading begins (`START`: `'framed'` or `None`, step 0);
the variations beside it (`VARIATIONS`: `'framed'` or `None`);
the tempo
(`FASTEST_STEP_SECONDS`, or `TEMPO_BPM`); the velocity range; the note
length; the notes' order (`PITCH_ORDER`: `'crossed'`, `'arrival'`, `'form'`, or `'walk'` by chance, with
`PITCH_WALK_SEED` its chance: another number is another walk, the rhythm and accents
untouched); two chosen numbers for the drums (`KIT_OCTAVES_UP`, `KIT_LEVEL`);
and three for the filter (`FILTER_TYPE`, `FILTER_OCTAVES_UP`, `FILTER_RESONANCE`). Then run
`python3 compose.py --install-serum` and reload the presets.

**The form** is the sieve's table wherever it applies: two voices playing one rhythm on two
units, whose statements to parity are two coprime numbers that multiply to the rhythm's
length (psappha's 5 and 8, of 40; a 7 × 5 sieve's 5 and 7, of 35; an 11 × 3 sieve's 3 and
11). Anywhere else (a third voice, a sieve whose moduli share a factor) the render says
so and each voice states its rhythm to parity, each statement turned, as dois_59 did;
`FORM = None` asks for that always.

A setting that cannot work is refused before anything is written, with the reason:

- **(outside the table) a number of statements no turn closes on.** A voice can turn only where its number
  of statements is one of the sieve's moduli (or a product of them) that divides the
  period and shares no factor with the rest of it; one statement needs no turn. B on
  eighths, for instance, makes A state the sieve twice, and no turn of 8 and 5 closes in
  two;
- a weather accent that would push past parity, or a set of voices that no weather lets
  meet every accent state;
- an unknown `PITCH_ORDER`, a walk seed that is not a whole number (when the voices walk),
  or drums too high on the keyboard for a scale above them;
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
python3 -B -m unittest discover -s tests  # 230 tests, about four minutes
```

| folder | what a render makes |
|---|---|
| `mid/` | `dois_71.mid`, the piece, and `dois_71 from 4.mid` … `from 28.mid`, its variations, each whole: a track per voice, 168,600 ticks (4 min 53 s at 72 BPM), a statement a bar, the meter changing with it: 40/16 slow, 25/16 fast, 38/16 or 39/16 and 26/16 or 27/16 at a seam |
| `wavetables/` | 8 Serum tables: each voice's, and its complement's (`not A` … `not D`), 4 FM frames, dull to bright (B's, C's and D's are A's, the same sieve) |
| `presets/` | 4 Serum presets, `dois_71 A` … `dois_71 D`, one per track: drum, FM pair, filter |
| `live/` | `dois_71.als`: the Live Set, a track per voice, Serum on its preset and a clip per statement in Session View, played once; then a pair of tracks per variation, off |

Every file is read back and checked before it replaces anything; a failed check leaves the
last render as it was. A render of the same code and settings gives the same bytes, in any
folder. `check.py` rebuilds the table its own way (each statement's turn found by its
residues) and holds every note of the file to it.

| module | does |
|---|---|
| `config.py` | the piece: sieve, voices, grids, form, tempo, weather, the walk's seed, drum and filter constants |
| `compose.py` | runs everything below in order |
| `sieve.py` | evaluates sieves, measures their periods, the voices, the turn, and the form (the table) |
| `accents.py` | the weather and velocity |
| `pitch.py` | the scale and its order (the form's, or the walk): each note's key (heard through the filter) |
| `midi.py` | timing (each voice's unit, `'moduli'` derived, the file's resolution, the derived tempo), meter, writing and reading MIDI, staging |
| `wavetable.py` | the Serum wavetables (the FM frames, dull to bright), and installing them |
| `serum.py`, `serum_init.json` | the Serum presets, written in Serum's own format |
| `live.py`, `live_template.als`, `serum_controller.json` | the Live Set, written into a set Live saved itself |
| `check.py` | verifies every file, recomputing what it checks its own way |

## The principles, and how they are held

- **I. A duration states the period.** The piece lasts what its form is made of and no
  more: the sieve's table, 27 statements on the slow step and 13 on the fast, the same for
  both voices, 168,600 ticks. Nothing is padded or cut.
- **II. Parity, at the first convergence, gives each voice its turn.** The raw rhythms
  first end together at 24,000 ticks, A after 5 statements and B after 8; those two numbers
  are the moduli each voice turns within a row or column of the table. The tests prove
  nothing shorter works, by brute force. Since dois_60 parity no longer ends the piece:
  the table does, where both voices finish together by construction.
- **III. One weather, and nothing repeats identically.** One accent pattern over both
  voices, the only accents; every statement of each is checked to differ (all 40).
- **IV. What varies the statements lasts exactly as long as the piece.** Each voice plays
  every turn of the sieve once: one more statement would repeat a turn, one fewer would
  leave one out.
- **VII. The engine is general.** Only `config.py` names this piece; the tests render other
  sieves and other grids end to end (7 × 5, 11 × 3, a sieve in three moduli, a third
  voice), each finding its own weather, turn, units, meter, form and tempo, and the form
  falling back where the table does not apply. Switched off (`FORM = None`, `TEMPO_BPM =
  120`) with the shadows taken out, it plays dois_59 note for note; with `PITCH_ORDER =
  'form'` dois_63 plays dois_62 note for note, and with `'walk'` dois_61; with
  `PITCH_ORDER = 'arrival'` dois_67 plays dois_66's forward note for note; with
  `SEAMS = None` dois_68 plays dois_67 note for note; with `START = None` dois_69 plays
  dois_68 note for note; with `VARIATIONS = None` dois_70 plays dois_69 note for note; with `SHADOWS = None` dois_71 plays dois_70 note
  for note.

Derived, not chosen: every rhythm and its turns; B's unit (the moduli), and so the
polyrhythm; the form (the table, each voice's order through it, which statements are slow
and which fast) and so the piece's length; the tempo (from the fastest step); the weather
and the velocities, each statement's meter, the strike's 13 semitones, each voice's notes
(its sieve, from its drum's key) and their order (the form's), the wavetables (their numbers from the sieve in
semitones, how many frames, the climb, every frame's FM pair and its depth), each drum's
pitch, decay, modulator and FM depth, and how far velocity opens the filter. Chosen: the
sieve, which voices play and how they relate (Xenakis's own for this sieve; A and B the
author's choice, 2026-11-18), A's grid, the fastest step (0.130 s, by ear), the form's
idea (Cage's, 2026-11-30), the velocity range, gate, the semitone as the unit (Xenakis's),
the order's idea (Cage's, 2026-12-01), the start's two criteria (Fable's, 2026-12-27:
calm first and last rows, then the longest slow close; the step itself is derived), the
two drum constants, the filter's type, resonance and place, and the
faders.

## Known limits

- **The table needs two voices on one rhythm** whose statements to parity are coprime and
  multiply to its length. A third voice, or a sieve whose moduli share a factor, falls
  back to dois_59's form (each voice to parity, each statement turned), where a voice must
  make a number of statements a turn can close on: with 8 and 5, 1, 5, 8 or 40.
- **Some statements are close relatives.** Every turn is played, neighbours included, so
  the closest two statements of a voice differ at 12 of their 40 steps (dois_59's five and
  eight turns, chosen far apart, differed at 14 or more).
- **The Live Set's rows do not line up.** Each track is one unbroken chain of 40 clips of
  two lengths; a row of the Session View is not a moment of the piece.
- **Every statement plays the one melody,** entered at its own step, at its own speed. In
  pitch alone the 13 statements that enter on a rest begin as the one entering at the next
  stroke does (27 ways in); with the rhythm, opening on the rest, all 40 still differ. If
  it sounds static, the next step considered is a cellular automaton (Xenakis's *Horos*)
  choosing which notes are alive in each statement, the form still ordering them.
- **The walk's seed was chosen for dois_52's 25 s of A,** and is used only where the table
  does not apply (or `PITCH_ORDER = 'walk'`); B's walk fails one of its tests at 3.
- **Decided, not built:** Fable's rules for any sieve (an even turn where no turn of one
  modulus closes; a sieve's real moduli where its pattern repeats early; skipping chain
  steps with equal moduli; a sine frame where no FM pair exists), and the 7 × 6, 6 × 7 and
  5 × 8 movements.
- **The faders are at +1 dB.** Each voice peaks between −10.7 and −12.0 dBFS at 0 dB, the
  four together at −4.1 (dois_69); +1 dB leaves the mix at −3.1 dBFS. A variation's pair
  peaks as the piece's A and B do (A −10.9, B −11.65, the pair −6.3 to −6.9 at 0 dB), but
  layered on the piece the mix reaches about 0 dBFS: the faders are for you to lower.
- **The shadows need the table.** Where it does not apply (a third voice stating the rhythm,
  a sieve whose moduli share a factor, `FORM = None`) the render is refused, saying so: take
  the `'form'` voices out of config for that setting.
- **Some of C's and D's clips are in 4/4.** A row or column is often longer than any meter
  Live can show (155 sixteenths, say), so those clips take 4/4; their notes are exact.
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
- `--install-serum` makes Serum's `sifters/dois_71` folders hold exactly what the render
  makes, so versions never mix. Anything else in them, or a preset saved over in Serum, goes
  to the Trash, never away: save your own variations in a folder of your own.

## What dois_71 changed

**The toll** (Fable 5.2's proposal of 28 December, built by Opus the same day). Opus had
measured that the climax was the quietest stretch of the piece: the rule that makes A and B
fast is the rule that silenced C and D, so the low voices left just as the speed gathered.

- **`SHADOWS = 'toll'`** (`sieve.form_timeline`, `pitch.tolled`): at a fast statement of its
  source, which brings no new note, a shadow strikes its last note again and holds it
  through that statement. C and D now have 40 strokes each: the 27 they had, unchanged, and
  13 repeats. A repeated note always means a rest of the form.
- **The climax is three tolls in relay:** D on one note through B 27-31, C through A 30-34,
  D again through B 33-36.
- **C and D strike together** at clips 1, 20, 38, 39 and 40 (20 is new).
- **Through Serum** (mix RMS at 0 dB): the climax, B 28-36, goes from -26.6 to -23.9 dBFS,
  now above the return (-24.8, unchanged) and the lull before it (A 25-28, -25.3). The mix
  still peaks at -4.1 dBFS, so the faders stay at +1 dB.
- **Chosen:** that a rest means "nothing new" to a shadow and not "nothing", struck again
  and not tied. Everything else follows. **Lost:** the silences in C and D.
- **Weighed and set aside:** the shadows striking only on fast statements, on the
  complement's scale (it lost the unison opening and the four-voice ending, and needed
  three more choices); accents that follow the form (the soft top note stays, a quiet
  summit after the climax).
- Unchanged: A, B, the accents, the sound and the length. `SHADOWS = None` plays dois_70
  note for note. Tests: 230 (`tests/test_toll.py`; copies pinned to older settings switch
  the toll off).

## What dois_70 changed

**The variations** (2026-12-27). The author: "i was thinking of the possibility of have
multiple versions of a and b to transition between given the narrative building of the
piece … I could use my intuition to select when each is being articulated", then "would
you designate a primary version, and then create variations on the form?" and "is there a
programmatic wa[y] that you are choosing the variations?"

- **`VARIATIONS = 'framed'`** (`sieve.framed_family`): the framed start's first criterion
  picks a family, every move with the fewest fast statements in A's first and last rows
  (psappha: the five cells of row 4); the second ranks it (the longest slow close, then
  the smaller move). The first is the piece (step 36); the other four (4, 12, 20, 28) are
  the variations. Nothing is added: they are the candidates the rule set aside. The one
  thing chosen is that they are heard at all. Another sieve finds its own family.
- Each variation is rendered whole, `mid/dois_70 from <step>.mid`, and checked like the
  piece (`check.expected_moves`, `variation_of`, `expected_variations`: the family
  reckoned again from the voices' slow and fast strings). In the Live Set each has a
  pair of tracks after D, off (Mixer/Speaker), its clips in scene 1's slots; the checker
  holds each to its file and refuses one left on.
- **Found on the way:** in the variations a note of A's can arrive partway through A's last
  clip (B's last slow statement begins a sixteenth later, after a seam), so not every note
  is heard as its own in the last clip; the checker's form-order check now reads each step
  once its note has arrived (`arrived_steps`) instead of the last clip only. A plays 26 of
  its 27 notes as its own in each variation.
- Unchanged: the piece is dois_69 note for note (verified), and `VARIATIONS = None` renders
  dois_69's piece alone. Tests: 218 (`tests/test_variations.py`; copies that read from
  step 0 switch the variations off).
- **A colour per variation** (asked for after the first build): each pair of tracks and its
  clips in its own colour, `LIVE_VARIATION_COLORS = (6, 9, 11, 12)`, an index into Live's
  palette chosen by eye, nothing derived; the checker holds every track and clip to it.

## What dois_69 changed

**The framed start** (Fable 5.2's report of 2026-12-27, built by Opus the same day). The
author wanted the changes of speed "more intentional, to make it seem more like a
traditonal narrative form rather than something so experimental", while "the programmatic
nature of this is very important". In a listening test (A 11–16 and B 5–9 against A
35–40) the runs felt more intentional than the alternation. Two orders were measured: the
reading moved to a new start, and an arch (rows sorted calm to busy to calm, fast clips
gathered to the peak). Fable chose the first: the arch needs two rules and a shape from
outside, gives up Cage's reading and scrambles the pitch (the unison opening lost, A's
level falling 14 times, the top note by A 17). No third reading did better.

- **`START = 'framed'`** (`sieve.framed_offset`): every cell of both voices' reading moved
  by one amount, chosen by two counts over the table: (1) the fewest fast statements in
  A's first and last rows; (2) of those, the longest slow close, both voices added (A 6 and
  B 4, against 5 and 1); still tied, the smallest move. Psappha: step 36 (row 4, column
  1). Another sieve finds its own. `check.py` reckons it its own way (`expected_start`,
  from the voices' slow and fast strings) and refuses a file read from the wrong start.
- **As predicted by Fable, every number held:** A
  `SSSSSfSSSfSSSSfSfSffSfSfSSSSfSffffSSSSSS`, B
  `SfSSSSfSSSSffSfSSSSSSSfSSSSffffSSfffSSSS`; the unison opening (both on step 36); clips
  1, 20, 38, 39, 40 together and 2, 11, 12, 31, 32, 37 a sixteenth apart; the highest note
  first in clip 40 in both voices; each of B's columns opens and closes slow; 4:53.
- Unchanged: the statements, the turn from clip to clip, the seams, the notes' rule, the
  sound. `START = None` plays dois_68 note for note. Tests: 208
  (`tests/test_start.py`; the engine's reference and the dois_68 pins in
  `tests/test_crossed.py` and `tests/test_seams.py` use `START = None`).

## What dois_68 changed

**The graded seams** (Fable 5.2's proposal of 2026-12-14, built by Opus 2026-12-20). The
author: "the sudden change from fast to slow elements in voices a and b … feels a bit
jarring … i do like the concept of these changes, but what can we do to smooth out these
changes". Fable's diagnosis: the jump itself (1.6× at once, unprepared) and the brevity
(14 of 18 fast passages a single statement, two jumps 5 s apart); not the accents and not
simultaneity (3 of 34 switches coincide). Overlap was weighed and set aside: it adds
strokes where the density already jumps, and as voices it is dois_65 again.

- **`SEAMS = 'graded'`** (`sieve.seam_stations`, `sieve.graded`): for moduli m1 > m2, the
  unit is the slow step over m1, the stations the whole units between the moduli, each
  held m1 steps, mirrored about the barline, a middle station on both sides; none where
  the moduli differ by 1; refused where a side would take more than half a statement.
  The shadows' steps follow their source's statements, now of graded lengths.
- **As predicted by Fable, every number held:** all 34 seam times; bars of 25, 26, 27, 38,
  39, 40 sixteenths (A 2, 5, 6, 4, 9, 14; B 2, 5, 6, 1, 15, 11); every voice still 168,600
  ticks; 11 exact meetings after the opening; C and D flam at 2:16.5 and 4:39.2. The
  crossed arrival follows the moved barlines: A's third fall at 2:55.2 (was 2:55.0), B's at
  1:14.2, 3:17.6 and 3:48.8 (was 1:14.1, 3:17.5, 3:47.1: the arrival is 0.2 s later, after
  a stroke, and the next strokes play their own notes).
- The set's meter is 1/16 (was 5/16), the only bar every bar is made of.
- `check.py` reckons the seams its own way (`expected_seams`: the multiples of the two
  steps' common measure between them, by which speed each is nearer) and holds every onset
  and the Live Set to them; a seam played as a jump fails. `SEAMS = None` plays dois_67
  note for note (verified). Tests: 198 (`tests/test_seams.py`; the engine's reference pins
  `SEAMS = None`).

## What dois_67 changed

**The crossed arrival, in `'forward'`** (Fable 5.2's proposal of 2026-12-13, built by Opus
the same day). The author, having heard dois_66's four arrangements: "so far i like the
forward version". In dois_63's arrival each voice's notes climbed steadily, one a slow
statement, and the sound brightened evenly across the piece.

- **`ARRANGEMENTS = ('forward',)`:** the piece is the forward order alone: one MIDI file,
  40 scenes. dois_66 keeps all four side by side.
- **`PITCH_ORDER = 'crossed'`** (`pitch.crossed`, `pitch.partner_of`): each voice keeps its
  own notes in its own form's order, but a note arrives at the tick its **partner** begins
  the slow statement on that cell. A stroke plays its own note once arrived, otherwise the
  newest arrival, reckoned stroke by stroke. A shadow strikes the note its source's partner
  receives: D, A's notes in B's order; C, B's in A's.
- **As heard:** the unison opening is kept (A reaches 19 within 34 seconds); A's level
  changes 25 times and falls 4, B's falls 6; B holds through A's four fast statements; the
  top note at 3:50 (A) and 4:12 (B); the whole melody only in the last statement. Through
  Serum the mix peaks at −2.9 dBFS at 0 dB, the faders unchanged at +1 dB.
- **Unchanged:** the glides of C and D (13 semitones over a step); Fable's next step is to
  make them fall quickly and hold. `check.py` reckons the crossing its own way (bisecting
  the partner's statement starts) and holds every stroke and every shadow to it; broken on
  purpose (one note moved a fifth) it fails. The engine's other tests pin the reference,
  four arrangements and `'arrival'` (`tests/test_engine.project_copy(reference=True)`).
  Tests: 187 (`tests/test_crossed.py`).

## What dois_66 changed

**The arrangements** (2026-12-10), at the author's request: "it would be helpful to have a
few different ones so that i can select the one that is best suited to the composition".
Forked from dois_63; dois_64 (a steady beat) and dois_65 (a canon at two speeds) were built
and set aside, and are described in `COMPOSITION.md`.

- **`ARRANGEMENTS`** in `config.py`, `sieve.ARRANGEMENTS` in the engine: `'backward'`,
  `'forward'`, `'mixed'`, `'sieve'`. `sieve.table_plans` walks the table in the one asked
  for: which residues turn at each statement (one modulus within a group and the other
  between groups, or both at once for `'sieve'`) and which way (up, so the step entered
  moves back, or down). Nothing chosen beyond the four names and their order.
- **Each arrangement is the whole piece** (`compose.arrange`): its form, timelines,
  weather, accents, meters and scale worked out before anything is written, then its own
  MIDI file, verified. The first is `dois_66.mid`, and note for note dois_63's; the others
  are `dois_66 <name>.mid`. The wavetables and presets are shared, since they come from the
  sieve and the units, not the order.
- **One Live Set, a block of scenes each** (`live.block_offsets`): blocks 40 scenes tall,
  from scenes 1, 41, 81 and 121, the first scene of each named for its arrangement.
- `check.py` reckons each file's order its own way (`arrangement_of` reads it from the
  file's name, the residues moved as the arrangement says) and holds the Live Set to every
  file, block by block. Without the table there is one order only, and one file. Tests:
  180 (`tests/test_arrangements.py`).

## What dois_63 changed

**The scale arrives in the form's order** (Fable 5.2's proposal, 2026-12-03, built by Opus
2026-12-04). In dois_62 every statement played the whole melody, the same sweep each time.

- **`PITCH_ORDER = 'arrival'`:** a statement may play only the notes its voice's form has
  reached so far. A stroke plays its own note once its cell has been reached, otherwise
  the newest note reached (`pitch.arrivals`): the lower of the two, since the notes rise
  in the order they arrive. A slow statement brings its note, a fast one none. The shadows
  are unchanged: each strikes the note its source's slow statement brings.
- **As heard:** A and B open in unison on the lowest note; the ceiling at the end of A's
  rows is 3, 6, 12, 16, 23, 31, 33, 38 semitones, of B's columns 6, 12, 22, 29, 38; all
  four voices reach the top note first at 4:44, in the only complete statement. 36 and 35
  pitch lines, against 27. Through Serum the first 35 seconds are 1.4 dB quieter and about
  an octave darker than dois_62's (centroid 2.8 against 5.4 kHz), left uncompensated; the
  peaks and faders (+1 dB) are unchanged.
- `check.py` reckons the arrival its own way and holds the files to it: the last statement
  in the form's order, each statement's ceiling never falling, every stroke its own note
  or the ceiling, the shadows striking each arrival. Tests: 171.
- **Chosen:** only that an unreached stroke takes the newest note, not the nearest.
  `PITCH_ORDER = 'form'` is dois_62, note for note.

dois_62 made the notes follow the form. The author asked for pitch from the sieve, not random, and
nonlinear; of a cellular automaton (Xenakis's *Horos*) and Cage's self-similarity carried
into pitch, Opus recommended the second first, alone, as the one wholly derived (2026-12-01).

- **`PITCH_ORDER = 'form'`:** the stroke cells, in the order a voice's form visits them, are
  its notes from the lowest up (`pitch.form_orders`, `pitch.ordered`). The coin and its seed
  play no part where the table applies; where it does not, the voices walk, and the render
  says so.
- `check.py` reckons the order its own way and holds the files to it: every sieve step one
  note, no two steps the same note, the notes rising in the order the form reaches them.
  Broken on purpose (the notes falling, two swapped, the sieve's own order) it catches each.
- **What did not move:** the rhythm, the form, the tempo, the weather, the velocities, the
  wavetables; the presets but for their words. `PITCH_ORDER = 'walk'` is dois_61, note for
  note.

dois_61 added the shadows, C and D: each voice's form heard as a rhythm, a long stroke for
each slow statement of A's and of B's (Fable 5.2's proposal). dois_60 made the form the sieve's table (A by rows, B by columns, 40 statements, 4 min 53 s),
derived the tempo from the fastest step, and named the voices in order. dois_59 made each
statement the sieve turned, in place of the moving accent. Earlier versions' notes are in
their own READMEs, under `archive/`.
