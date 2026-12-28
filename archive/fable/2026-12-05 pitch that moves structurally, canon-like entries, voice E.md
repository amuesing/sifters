# Fable 5.2, 2026-12-05: pitch that moves structurally, canon-like entries, voice E

Led to: dois_64 and dois_65, both set aside. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2: sifters, pitch that moves structurally, canon-like entries, and voice E

Written by Claude Opus 5.5 on 2026-12-05. The author pays for this session from limited
usage credits, so keep it to about **$5**. Spend it on compositional judgment, not on
mechanics:
- read `sifters/dois_series/dois_64/COMPOSITION.md` once, in full. It summarizes the piece
  as it now stands, dois_63 and dois_64 included;
- read code only in line ranges if you must, and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs or the archive;
- plain Python arithmetic in scratch is enough. Every number below was measured by Opus,
  so you needn't recompute it.

## The task: an evaluation and proposals, nothing built

Answer the three questions below and recommend what to build next. Do not edit the repo:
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

**Why slow and fast sound random** (Opus's account). Every switch is fixed: a statement is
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

**dois_64: the beat, voice E (built, not committed).**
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

## Measurements you can use

**At the beat, the voices play the table's rows and columns** (verified on all 40 of A's
statements in the file). In a slow statement the 8 downbeats fall 5 sieve steps apart, so
they read the **column** through that statement's cell. In a fast statement the 5 downbeats
fall 8 apart, so they read the **row** through its cell. Over the piece, A and B both strike
on 127 beats, one of them on 108, and neither on 46. The first 40 beats, as the number of
the two striking: `2.2.22.2.1211121221211222.21.212211121.1`.

**The crossed arrival, measured in scratch, not built.** Opus proposed it as the fix for the
climb. Each voice keeps its dois_62 notes and melody, but A's notes arrive when *B's* form
reaches their cells, and B's when A's form does. An unreached stroke takes the newest
arrival.
- A's notes arrive in B's order:
  `0 17 25 33 35 | 8 13 19 27 | 1 4 10 14 20 28 36 | 11 16 22 29 37 | 3 6 12 23 31 38`
  (five rising runs, one per column of B).
- B's notes arrive in A's order:
  `0 13 31 | 14 33 | 8 16 23 35 | 10 17 25 | 1 11 19 27 36 | 3 12 20 28 37 | 4 | 6 22 29 38`
  (eight runs, one per row of A).
- The mean note of each of A's 40 statements, in time:
  `0 0 0 0 16 24 31 31 33 33 11 11 14 19 25 25 7 9 13 15 15 18 22 25 25 25 15 17 19 21 23 16
  16 16 17 17 18 18 19 19`. Waves that settle into the whole melody; under dois_63 the same
  measure rises steadily 0→19.
- B's: `0 0 13 13 13 29 29 14 14 30 30 10 16 21 30 30 13 17 22 22 9 14 18 21 25 25 13 16 18
  20 22 22 16 16 16 17 17 18 19 19`.
- It keeps the unison opening and the complete statement at 4:44. D would strike the notes
  A receives and C those B receives, so D rises in 5 waves and C in 8, which is your
  alternative coming out of the same rule.
- A caution: the maximum of the reached notes still only rises (A reaches 35 by its 5th
  arrival, about a minute in). The waves come from the newest note, which most strokes
  take early on.

Rejected in scratch: notes "as written" (step n plays n semitones). The range is full within
the first minute and only fills in after that.

**Structural points** (times at 72 BPM):
- A's rows begin at 0:00, 0:35, 1:08, 1:46, 2:22, 3:03, 3:45 and 4:14; B's columns at 0:00,
  0:57, 1:51, 2:55 and 3:52.
- The 14 meetings, where A and B begin a statement together: 0:08.3, 0:13.5, 0:40.6,
  1:07.7, 1:46.2, 1:51.5, 1:59.8, 2:08.1, 2:16.5, 2:46.7, 2:55.0, 4:09.0, 4:22.5 and
  4:44.4. At 0:00, 1:51.5, 1:59.8, 2:08.1, 2:46.7 and 4:44.4 both voices start slow, and
  C and D strike together.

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
   - how it relates to the shadows and to E;
   - what it does to the pitch plan in question 1.

   Duration states the period: an entering voice must still close where the piece does.
   Or argue that the piece should not grow this way.
3. **Voice E, Opus's proposal.** E would keep striking every beat (the anchor), but its accent
   would become **how many of A and B strike on that beat** (soft 46, middle 108, loud 127),
   replacing the accents on statement starts. Slow statements would still begin loud (their
   cell is a stroke) and fast ones soft unless the other voice strikes. That is the sieve
   on the beat: the table's column or row through each cell, made audible, which gives a
   third level of the same structure. The alternative is that E strikes only where A or B
   does (235 of 281 beats). Evaluate both. Does one keep the anchor the author asked for?
   Should E's note or register also be derived (it has one fixed note, 3 chosen octaves),
   for instance following the pitch plan of question 1 or staying as the fixed point
   against it?
4. **Order.** Of everything above, which one change should dois_65 be, and why? Then name
   the next one after it.

## Report (then stop)

- An evaluation of where the piece stands as heard (the climb, the switches, E), in a few
  paragraphs.
- **One recommended next step,** specified closely enough for Opus to build: what changes,
  what is derived and what is chosen, and what the author should hear. Add at most one
  alternative.
- Your answers on the canon-like entries and on E, each short.
- What the build would touch, in a few lines.
- Anything the author should decide that hasn't been asked.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis and to Cage.
- A duration states the period. One accent weather for the voices that state the rhythm
  (E's accents are the form's, at the author's choice). Nothing repeats identically.
- The engine is general; only config.py is specific.
- Few voices, each intentional and structural; ask before adding voices.
- Check things as heard, through Serum, when something is built.
- Keep the kit low (KIT_OCTAVES_UP = 4). Keep outputs pared: Session View, one clip per
  statement; the patches are the author's to edit.

## The author's listening notes (optional; add any before running)

-
````

## What the author asked Fable (2026-12-05)

Read FOR_FABLE.md at the top of the repo and do what it asks: an evaluation and proposals only, with no edits to the repo. I'm on limited credits, and this session has about $5. Stop once you've reported.

## Fable's report (2026-12-05)

Nothing in the repo was touched; one scratch script checked the timings below.

**Recommendation:** dois_65 should be the crossed arrival, with E left exactly as it is and no new voices yet.

## Where the piece stands, as heard

- **The climb:** Opus's diagnosis is right. My dois_63 rule fixed the static sweep by making everything a single ramp, so the only large-scale event is "brighter".
- **The switches:** the table scrambles the sieve's order, so slow and fast can't be predicted by ear. E makes each switch legible as 5 against 8, but it can't make the sequence sound ordered.
- **E:** a steady pulse that is loud at statement starts is what you asked for. I have no listening notes on it, so I assume it works.

## Recommended: the crossed arrival

**The rule:** each voice keeps its dois_62 melody. A note arrives in A at the instant B begins the slow statement on that note's cell, and the reverse for B. A stroke whose note hasn't arrived plays the newest arrival.

**What you'd hear in A** (level of the unreached strokes, in semitones):

| Time | A's level | Strokes still following it |
|---|---|---|
| 0:00–0:24 | 0, in unison with B | 26 of 27 |
| 0:24–0:49 | rises 17, 25, 33, 35 | 22 |
| 1:07.7 | falls to 8, then rises to 27 | 21 |
| 1:51.5 | falls to 1, then rises to 36 | 17 |
| 3:05 | falls to 11, then rises to 37 | 10 |
| 3:52 | falls to 3, then rises to 38 at 4:44 | 5 |

- **B** does the same in eight shorter waves, falling at the first slow statement of each of A's rows: 0:46, 1:13, 1:51.5, 2:22, 3:03 and 3:45, with a seventh, barely audible turn at 4:14.
- **1:51.5** is the strongest turn: A falls to 1 and B to 10 together, where C and D strike together.
- **The dark opening** shrinks from over a minute to 24 seconds.
- **The shadows** stop climbing in parallel: D strikes each note A receives, so it rises five times, and C eight times.
- **The landmarks stay:** the unison opening and the complete statement at 4:44.

**The caution holds, and I'd accept it.** The waves fade as the melody fills in, so the last 100 seconds are close to dois_62's full melody. Motion passes from the statement scale to the step scale. Listen for whether the ending feels static before changing anything.

**Derived:** everything. **Chosen:**
- **The "newest" convention.** It now does the work: by my reasoning (not measured), "nearest" would give the full range within a minute and no waves.
- **Immediate effect.** The arrival acts mid-statement.

**Still idiomatic:** Cage's players sharing one structure, displaced; Xenakis's scale outside time, ordered in time.

**No alternative worth building:**
- **Contrary motion:** two monotone lines instead of one.
- **Arrival per section:** only 1 to 5 notes each time.
- **A metabola per section:** someone would have to pick which operation goes where.

## Canon-like entries

Don't add voices in dois_65. The piece is already a canon:

- Every cell is stated twice, once by each voice.
- Of the other 25 stroke cells, B states 12 first and A 13, up to 205 seconds apart.
- They state the same cell at the same moment only at 0:00 and 4:44.4.

The crossed arrival makes that audible: B states a cell, D sounds its note, and A's line takes it up from then on.

A late-entering voice can't both state the form and close with the piece. It would need truncating, or a step of 0.081 s, below your 0.130 s floor.

If you later want one more voice, the only one I'd consider is a third path through the table, the diagonal. It is the sieve's own order of slow and fast, so it would also unscramble the switches. It would be a sixth full-time voice, so hear the crossing first.

## Voice E

Keep it as built.

- **Opus's count accent** makes E softest on the 46 beats where neither A nor B strikes. Those are the beats where E alone carries the pulse. It also drops the cue at statement starts.
- **Striking only with A or B** removes those 46 beats altogether.
- **E's note** should stay fixed. Under the crossing it is the reference the waves are heard against.

## What the build touches

- **`pitch.py` and `compose.py`:** a third value, `PITCH_ORDER = 'crossed'`. Arrival times come from the partner's form and take effect to the stroke; a stroke simultaneous with an arrival already has it.
- **Shadows:** same rule ("the note its statement brings"), so their notes change with no new code path.
- **`check.py` and tests:** the two arrival sequences in the brief, the unison opening, the complete statement at 4:44.4, and the falls at the times above.
- **Unchanged:** E, presets, wavetables, clip layout.
- **As heard:** measure 0:41–1:08 through Serum against dois_64. Nearly all of A's strokes sit at 33 to 35 semitones there.
- **`COMPOSITION.md`:** section 7.

## Order

1. dois_65: the crossed arrival.
2. Then judge the last 100 seconds by ear; that decides whether the next change is to the ending or to the movements.

## For you to decide

1. Should an arrival act mid-statement (my recommendation) or wait for the voice's next statement?
2. C and D lose their single long climb for 8 and 5 short rises. Is that welcome?
