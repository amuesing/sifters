# Fable 5.2, 2026-12-13: pitch that moves structurally in the 'forward' arrangement

Led to: dois_67: the crossed arrival. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2: sifters, pitch that moves structurally in the 'forward' arrangement, an anchor, canon-like entries

Written by Claude Opus 5.5 on 2026-12-05; revised 2026-12-13 for dois_66 and the author's
choice of its 'forward' arrangement. The author pays for this session from limited usage
credits, so keep it to about **$5**. Spend it on compositional judgment, not on
mechanics:
- read `sifters/dois_series/dois_66/COMPOSITION.md` once, in full. It summarizes the piece
  as it stands (dois_66: dois_63 plus four arrangements of the table) and, under "After
  dois_63", the two versions built and set aside before it;
- read code only in line ranges if you must, and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs or the archive;
- plain Python arithmetic in scratch is enough. Every number below was measured by Opus,
  so you needn't recompute it.

## The task: an evaluation and proposals, nothing built

Answer the questions below and recommend what to build next. Do not edit the repo:
no file in `sifters/`, no README or CONTEXT, no memory, no git, no `--install-serum`. Opus
builds what the author chooses. Stop once you have reported.

## What happened since your last report (3 December)

**dois_63: your recommendation, built as you specified** (`PITCH_ORDER = 'arrival'`). A
stroke plays the lower of its own note and the newest note its form has reached. Your
predictions all held in the file:
- A and B open in unison on note 0;
- the ceilings at the row ends are 3 6 12 16 23 31 33 38, and at the column ends
  6 12 22 29 38;
- A has 36 pitch lines and B 35;
- the first 35 seconds stay within 3 semitones;
- the top note arrives at 4:44 in all four voices.

Through Serum, the first 35 seconds are 1.4 dB quieter and about an octave darker
(centroid 2.8 against 5.4 kHz); this was left uncompensated. The author chose the defaults:
unison, a dark start accepted, the newest note rather than the nearest.

**What the author heard and said** (their words):
- "the voices seem to ascend throughout the composition without much deviation from that
  general upward movement".
- "the shifts between fast and slow occur somewhat randomly".
- "having something that is static against the movement and disjointed voices would be
  helpful to maintaining listenability", and then: "i dont need it to repeat identically or
  to be static, it is just that when a and b start to change it would be helpful to have
  something that keeps the listener anchored to the beat so that the contrast in the change
  of voices a and b will be more pronounced".
- "e should also be somehow programmatic and derived from the sieve".
- Today: "there should be something structural about the way the pitch changes, but i dont
  want it to just be ascending throughout the composition. also, it could be that at other
  structural points we can introduce other voices, similar to a canon."

**Why everything climbs** (Opus's diagnosis, which the author accepted). Three rules point
the same way:
1. Each voice's notes are ranked in the order its form reaches them, so following the form
   means going up.
2. The arrival adds notes in that same order, so the ceiling can only rise.
3. C and D strike each new note as it arrives, so both climb 1→27.

You flagged the shadows' automatic climb in your report, but the arrival made A and B climb
too.

**Why slow and fast sound random** (Opus's account, of dois_63's order, 'backward' in
dois_66). Every switch is fixed: a statement is
slow at a stroke cell and fast at a rest cell, and the voices walk the table backwards
(rows r0, r7, r6 … r1 and columns c0, c4, c3, c2, c1). Read that way, the sequences are:

```
A (rows of 5):     SfSfS ffSfS fSSSS fSSSf SSSSS SSSSS Sffff SfSSS
B (columns of 8):  SfffSSSS ffSSSSff SSSSSSfS ffSSSSfS SSSfSSfS
```

The ear has no reference: the table scrambles the sieve's own order, A switches in groups
of 5 and B in groups of 8, and nothing marks a row or a column. A's clearest stretches are
2:22–3:45 (ten slow statements in a row, rows r4 and r3) and 3:45–4:14 (one slow, then four
fast: row r2).

**dois_64: the beat, voice E (built, then set aside on 10 December; in the Trash).**
- Every statement of A and B begins on a beat of **5 sixteenths** (1.04 s, 281 beats; 281 is
  27×8 + 13×5). It is derived as the greatest common divisor of the statement lengths
  (40 and 25 sixteenths), which is the sieve's smaller modulus.
- A slow statement is 8 beats of 5 steps and a fast one 5 beats of 8, so against E a change
  is heard as 5 against 8 over one pulse.
- E strikes every beat on one note, with A's timbre.
- **Its accents are the form's** (the author's choice when it was built): soft on a plain beat
  (216 beats), loud where A or B begins a statement (50), loudest where both do (15: the
  start and the 14 meetings). Through Serum the plain beats sit 13.5 dB below the accented
  ones, and the two accented kinds peak alike, differing only in brightness.
- Its drum is 122.9 Hz: the rule gives 15.4 Hz, lifted by `BEAT_OCTAVES_UP = 3` octaves,
  the author's choice.
- In the engine the new kind is general: `'relationship': 'beat'` (sieve, midi, check).
  A to D are dois_63's note for note. Tests: 178.

**dois_65: a canon at two speeds (built from dois_63, reverted on 6 December).** The author
proposed "some continuance of the voice while it departs into the faster rhythm". Two
voices replaced the beat: where A turns fast, E set out with A in unison and played the same
statement at A's slow step (same notes under A's ceiling, same accents), 25 of its 40 steps,
stopping as A's next statement began; silent while A was slow. F the same for B. 13
departures each. Through Serum they peaked as A and B do, about 7 dB lower on average.

**dois_66: four arrangements (10 December, built, not committed).** The author asked for "a
few different" arrangements of the structure to choose from. dois_66 renders the whole piece
in four derived orders through the same table, side by side in one Live Set: 'backward'
(dois_63's order, 14 meetings), 'forward' (18), 'sieve' (both moduli turn every statement,
so A's slow and fast statements are the sieve's own rhythm; 23) and 'mixed' (A forwards, B
backwards; 10). COMPOSITION.md has the sequences. **The author prefers 'forward' so far**
(13 December): work from it, and say if another arrangement would serve a proposal better.

**Back to dois_63 (10 December), before dois_66.** The author asked to return to the last version you
worked on, keeping the notes. dois_63 has four voices, A to D; neither the beat nor the
canon is in it. The author has not said why either was set aside, so treat both as open.

## Measurements you can use

All measured by Opus, for **'forward'** unless marked. The rule was checked by reproducing
every 'backward' number of the previous brief exactly.

**'forward', the order.** A walks rows r0, r1 … r7, each across columns c0 … c4; B walks
columns c0 … c4, each down rows r0 … r7. Each statement enters the sieve 16 (A) or 25 (B)
steps *later* than the one before.

```
A (rows of 5):     SSfSf SSSSf Sffff SSSSS SSSSS ffSSS fSSSS fSfSf
B (columns of 8):  SSSSSfff SSfSSfSS fSfSSSSf SSfSSSSS fffSSSSf
```

- A's rows begin at 0:00, 0:35.4, 1:14.0, 1:43.1, 2:24.8, 3:06.5, 3:41.9, 4:20.4; B's
  columns at 0:00, 0:57.3, 1:57.7, 2:55.0, 3:58.5.
- **18 meetings** (A and B begin a statement together); * = both slow, where C and D strike
  together: 0:08.3*, 0:16.7, 0:52.1, 1:14.0, 1:27.5, 2:16.5*, 2:24.8*, 2:33.1*, 2:41.5*,
  2:49.8, 3:11.7, 3:16.9*, 3:25.2*, 3:33.5*, 3:41.9, 4:03.8, 4:39.2*, 4:47.5.
- **New in 'forward': lockstep.** From 2:16.5 to 2:49.8 A and B begin four slow statements
  together in a row, and from 3:16.9 to 3:41.9 three: the two voices move in step at the
  same speed for 25–33 s, each from its own cell. 'backward' never does this for more than
  three. This may be part of what the author hears in it.
- A's longest runs: 10 slow (1:43.1–3:06.5, rows r3 and r4), and one slow then four fast
  (row r2, 1:14.0–1:43.1). It ends `fSfSf` (row r7, 4:20.4–4:52.7): restless, not settled.
- Through Serum the mix peaks at −2.4 dBFS at 0 dB ('backward' −4.6); each voice's RMS is
  within 0.7 dB of 'backward'.

**The climb, in 'forward'.** The arrival rule is unchanged, so it still only rises:
- ceilings at A's row ends 3 10 11 17 25 29 36 38, at B's column ends 6 14 22 33 38;
  the first 35 s stay within 3 semitones; the top note arrives at **4:39.2** in both;
- A's mean note per statement: `0 1 1 3 3 4 5 7 9 9 9 9 9 9 9 10 11 11 13 13 14 15 15 16 17
  17 17 17 18 18 18 18 19 19 19 19 19 19 19 19` (B's the same shape).

**The crossed arrival in 'forward'** (scratch, not built): each voice keeps its own notes,
but A's arrive when B's form reaches their cells, and B's when A's does; a stroke plays
its own note once it has arrived, otherwise the newest arrival.
- A's notes arrive in B's order, five rising runs (B's columns):
  `0 4 11 12 19 | 1 6 13 20 31 37 | 8 14 22 27 33 | 3 10 16 23 28 35 38 | 17 25 29 36`.
- B's in A's order, eight runs (A's rows):
  `0 8 23 | 1 10 16 25 | 3 | 4 11 17 27 35 | 6 12 19 28 36 | 20 29 37 | 13 22 31 38 | 14 33`.
- A's mean note per statement: `0 4 10 10 11 17 17 17 3 6 6 12 17 17 17 24 28 28 10 14 18 20
  23 23 11 13 13 15 17 19 20 20 21 21 21 18 19 19 19 19`.
- B's: `0 8 8 22 22 2 10 15 15 22 5 5 5 5 5 6 11 14 20 25 10 13 16 19 19 22 22 17 20 22 22 16
  18 19 19 20 20 18 19 19`.
- Gentler than in 'backward': A's highest reached note is 37 only at 1:51.5 (in 'backward'
  35 at 0:54), so the waves have more room. The caution stands: the highest note reached
  only rises; the waves come from the newest.
- For comparison, 'backward': A's mean `0 0 0 0 16 24 31 31 33 33 11 11 14 19 25 25 7 9 13
  15 15 18 22 25 25 25 15 17 19 21 23 16 16 16 17 17 18 18 19 19`.

Rejected in scratch: notes "as written" (step n plays n semitones). The range is full within
the first minute and only fills in after that.

**At the beat** (any arrangement): every statement begins on a beat of 5 sixteenths; in a
slow statement the 8 downbeats fall 5 sieve steps apart and read the table's **column**
through its cell, in a fast one the 5 downbeats fall 8 apart and read the **row**.

**The shadows' glides.** Every drum's pitch falls 13 semitones (8 + 5, a number inherited
from dois_15–46's pitch lattice) over one of its steps: a drum's thump for A and B, but C's
and D's step is a whole statement, so each stroke glides down 13 semitones over 8.3 s (C)
or 5.2 s (D). The length is programmatic (the glide spans exactly the slow statement the
stroke marks); the range has no structural reason. You flagged "keep the glide or flat"
on 1 December; it was never decided.

**A history warning about canons.** dois_54–57 had voices as *Psappha* sets the sieve, and
dois_57 grew to seven voices (complement, intersection, Euclid's remainders and others). The
author then pared it to two (dois_58) and holds that voices are few, each "a structural
consequence of the form", named A, B, C … in order, with Opus asking before adding one.
Any proposal for new voices must earn each one.

## Questions

1. **Pitch that moves structurally without simply ascending.** Evaluate the crossed arrival
   as the answer, including the caution above. If something serves better, propose it:
   - a metabola of the order at each section (inversion, a cyclic shift, the order read
     backwards);
   - arrival per row or column instead of per piece;
   - contrary motion (B's ranks inverted);
   - your own.
   Say what the author would hear, at which structural points the contour turns, what
   stays chosen, and whether it is still idiomatic to Xenakis or Cage.
2. **Voices entering at structural points, like a canon.** Should the piece add voices
   at some of its structural points (meetings, row or column starts, the both-slow
   points), and if so:
   - which points;
   - what each new voice is, derived from the sieve (a metabola of the unit, inversion,
     complement, the sieve at another register, a shift);
   - how many (keep it few);
   - how each enters and whether it leaves;
   - how it relates to the shadows;
   - what it does to the pitch plan in question 1.

   Duration states the period: an entering voice must still close where the piece does.
   Or argue that the piece should not grow this way.
3. **An anchor for the switches.** The author wanted the changes between slow and fast to
   stand out against something steady and derived. Two answers were built and set aside:
   the beat (dois_64) and the canon at two speeds (dois_65). Opus's unbuilt refinement of
   the beat: its accent = how many of A and B strike on that beat (soft 46, middle 108,
   loud 127), the table's column or row through each cell made audible; or a beat only
   where A or B strikes (235 of 281). Unbuilt canon variants: the slow voice finishing all
   40 steps (overlapping itself where fast statements come back to back), or entries only
   at structural points. Does the piece need an anchor at all, or would a clearer order
   of the switches (question 1's territory, or reading the table forwards) do the work?
   If it needs one, which, and how many voices does it cost?
4. **The glides** (short). Should C's and D's strokes glide, and if so over what range,
   derived from something they mark (for instance from the note their statement brings to
   the one before it, so the glide joins the pitch plan), or should they hold?
5. **Order.** Of everything above, which one change should the next version be, and why?
   Then name the next one after it.

## Report (then stop)

- An evaluation of where the piece stands as heard (the climb, the switches), in a few
  paragraphs.
- **One recommended next step,** specified closely enough for Opus to build: what changes,
  what is derived and what is chosen, and what the author should hear. Add at most one
  alternative.
- Your answers on the canon-like entries, the anchor and the glides, each short.
- What the build would touch, in a few lines.
- Anything the author should decide that hasn't been asked.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis and to Cage.
- A duration states the period. One accent weather for the voices that state the rhythm.
  Nothing repeats identically.
- The engine is general; only config.py is specific.
- Few voices, each intentional and structural; ask before adding voices.
- Check things as heard, through Serum, when something is built.
- Keep the kit low (KIT_OCTAVES_UP = 4). Keep outputs pared: Session View, one clip per
  statement; the patches are the author's to edit.

## The author's listening notes (optional; add any before running)

- 2026-12-13, on dois_66: "so far i like the forward version". Take 'forward' as the
  working arrangement (A by rows, B by columns, read forwards; 18 meetings): answer the
  pitch question for it, and say if another arrangement would serve your proposal better.
-
````

## What the author asked Fable (2026-12-13)

Read FOR_FABLE.md at the repo root and follow it.

## Fable's report (2026-12-13)

Nothing in the repo was touched; one scratch script reproduced Opus's 'forward' numbers and gave the timings below.

**Recommendation:** the next version should be the crossed arrival in 'forward', rendered alone, with no anchor voice and no new voices.

## Where the piece stands, as heard

- **The climb:** Opus's diagnosis holds in 'forward' too. Every rule points up, so the only large event is "brighter".
- **The switches:** 'forward' already shapes them better than 'backward'. It has long runs (A's ten slow statements, 1:43–3:07) and two lockstep passages.
- **It also contains your "continuance" without extra voices.** Seven times A and B begin together at the two speeds: 0:16.7, 0:52.1, 1:14.0, 1:27.5, 2:49.8, 3:41.9 and 4:03.8. Three of those follow a passage in step: A departs fast at 0:16.7 and 3:41.9, and B at 2:49.8.

## Recommended: the crossed arrival, in 'forward'

**The rule:** each voice keeps its own melody. A note arrives in A at the instant B begins the slow statement on that note's cell, and the reverse. A stroke whose note hasn't arrived plays the newest arrival.

**What you'd hear** (the level the unreached strokes play, in semitones):

| Voice | Rises | Falls at |
|---|---|---|
| A | 0→19, 1→37, 8→33, 3→38, 17→36 | 0:57.3, 2:02.9, 2:55.0, 4:14.2 |
| B | 0→23, 1→25, 3→35, 6→36, 20→37, 13→38, 14→33 | 0:35.4, 1:14.0, 2:24.8, 3:16.9, 3:47.1, 4:25.6 |

- **The opening** is no longer dark for long: A reaches 19 by 0:33.
- **Speed becomes audible in the partner.** While one voice is fast, the other's level holds; while it is slow, the other steps every 8.3 s. B sits at 3 for 29 s (1:14–1:43) while A runs its four fast statements.
- **The lockstep passages become joint rises:** 2:25–2:50 and 3:17–3:42, both levels stepping up together with C and D.
- **The waves fade.** A has 15 of 27 strokes following the level at 2:03, 10 at 2:55 and 3 at 4:14. Motion passes from the statement to the step.
- **The ending changes.** The top note arrives at 3:50 in A and 4:12 in B, not at the end. The piece closes with two complete statements: slow at 4:39.2, then fast at 4:47.5 on the same cell in both voices.
- **The shadows differ:** D strikes what A receives (five rises), C what B receives (seven).

**The caution** (the highest note reached only rises) doesn't matter as heard. Few strokes carry it early; the level is what the ear follows.

**Derived:** everything above. **Chosen:** the "newest" convention, which now makes the waves, and that an arrival acts at once, mid-statement.

**Arrangement:** 'forward' serves this better than 'backward'. Its waves are gentler and its lockstep gives the joint rises.

**No alternative worth building:** contrary motion, arrival per section and a metabola per section each either stay monotone or need hand-picking.

## Canon-like entries

Don't add voices. The piece is already a canon: every stroke cell is stated by both voices, 13 first by each, up to 156 s apart, and at the same moment only at 0:00 and 4:47.5. The crossing sounds it: B states a cell, D strikes its note, A takes it up.

dois_65's two voices cut each statement at 25 of 40 steps and sounded only where the texture was densest.

## An anchor

No anchor voice for now. 'forward' gives runs and lockstep, and the crossing gives each switch a consequence in the other voice. If you still want one after hearing that, restore the beat (one voice), not the canon (two).

## The glides

Hold. A's fall is a strike, over in one step. Stretched across a statement it becomes a bass glissando that follows no plan and moves the one thing meant to stay fixed. Let each shadow fall over one step of the statement it marks (0.21 s), then hold. By the brief's numbers D's glide lasts 5.2 s inside an 8.3 s statement, so it doesn't span its statement now.

## What the build touches

- **`pitch.py`, `compose.py`:** `PITCH_ORDER = 'crossed'`; arrival times from the partner's form, to the stroke.
- **`config.py`:** `ARRANGEMENTS` reduced to 'forward'.
- **`check.py`, tests:** the two arrival sequences, the falls above, the unison opening, the complete statements at 4:39.2 and 4:47.5.
- **Unchanged:** presets, wavetables, clip layout.
- **As heard:** measure the peak through Serum. 'forward' already peaks at −1.4 dBFS, and the joint rises may add to it; lower the faders, not the notes.

## Order

1. The crossed arrival in 'forward'.
2. The shadows' hold, a preset change only.
3. Then judge the anchor by ear.

## For you to decide

1. Should an arrival act mid-statement (my recommendation) or wait for the voice's next statement?
2. Is losing the top note as the final landmark acceptable?
3. Should 'forward' be rendered alone, with dois_66 kept beside it for comparison?
