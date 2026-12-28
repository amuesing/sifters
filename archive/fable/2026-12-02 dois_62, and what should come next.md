# Fable 5.2, 2026-12-02: dois_62, and what should come next

Led to: dois_63: the arrival. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2 — sifters: dois_62, and what should come next

Written by Claude Opus 5.5 on 2026-12-01. The author pays for this session from limited
usage credits, so keep it to about **$5**. Spend it on compositional judgment, not on
mechanics:
- read `sifters/dois_series/dois_62/COMPOSITION.md` once, in full: it is the summary of
  the piece and how it is made;
- read code only in line ranges if you must, and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs or the archive;
- plain Python arithmetic in scratch is enough.

## The task: an evaluation and proposals, nothing built

Evaluate dois_62 and propose **the next step**. Do not edit the repo: no file in
`sifters/`, no README or CONTEXT, no memory, no git, no `--install-serum`. Opus builds
what the author chooses. Stop once you have reported.

## What has happened since your last report

**dois_61 (committed):** your shadows, built by Opus.
- C hears A and D hears B: one stroke per slow statement of the source, held through it.
- C's clips are A's rows and D's are B's columns.
- Opus's picks on your open decisions: both shadows; drums by the usual rule plus 5 octaves
  (C 41.5 Hz, D 66.4 Hz); the 13-semitone strike stretched over a statement.
- C and D strike together 6 times: 0:00, 1:51, 2:00, 2:08, 2:47 and 4:44.

**dois_62 (committed, a5fc2ea): the notes follow the form.** The author asked "is the
structure derived from the sieve?" and "what doesn't come from the sieve?", and learned
that the pitch walk's coin seed (3) wasn't derived. Better seeds had been found by hand
(12). They then asked:

- "wouldnt it make more sense to use micro tones? and divide the octave by the periodicity
  of the sieve?" Opus advised keeping semitones. The notes move a filter over a fixed
  drum, so 40-EDO only squeezes the same line into one octave; dois_51 had tried it, and
  Xenakis kept a fixed unit with no octave repeat. 40-EDO is parked until a voice plays
  real pitch.
- "is there a nonlinear way of organizing pitch that is based on the sieve and is not
  random". Opus offered two options:
  - **Cage's self-similarity carried into pitch:** the order in which a voice walks the
    table orders its notes.
  - **A cellular automaton after Xenakis's *Horos*** (details below).

  Opus recommended the first, alone, as fully derived. The author agreed and chose not to
  consult you before building ("cheap to hear").

**How dois_62's pitch works** (COMPOSITION.md, section 7):
- The stroke cells, in the order a voice's form reaches them, are its notes from the
  lowest up. A stroke always plays its sieve step's note.
- A's statement melody, as ranks 1–27:
  1 27 20 14 9 2 23 22 16 11 6 3 26 19 13 8 4 24 21 15 10 5 25 18 17 12 7.
- B's (by columns): 1 27 15 8 24 10 4 26 19 13 6 22 21 9 2 17 11 5 20 14 7 23 16 3 25 18 12.
- Every statement plays its voice's one melody, entered at its own step. That gives only
  27 distinct pitch lines per voice: a statement entering on a rest begins like the one
  entering at the next stroke. With the rhythm included, all 40 still differ.
- **C and D both climb the same scale**, note 1 to 27, once over the piece, displaced.

**The automaton, as Opus ran it in scratch:**
- *Horos*'s rule: totalistic, 5 states, neighbourhood of three. The sum of three cells maps
  through 4200410 (read right to left), giving states 0 (silent), 1, 2 and 4 as colours;
  3 is never produced. One seed cell.
- Opus's mapping: 27 cells (the scale notes) with silent edges, the seed on the middle
  note, one row per statement.
- Live notes per statement, 1 to 40:
  1 3 4 7 7 7 11 12 4 6 8 14 14 14 20 20 7 4 4 6 8 4 10 12 12 8 8 12 20 14 7 7 9 7 13 11
  11 15 15 15.
- That shape: grows to the full range by statement 14, empties to the edges around 17–25,
  shrinks to the middle around 31–32, then regrows. No row repeats in 40.
- Proposed use: a stroke plays its own note if that note is alive in the current row,
  otherwise the nearest live note. The colours would be unused.
- Chosen parts: the seed's placement, the edges, the mapping. The rule is Xenakis's.

**Not built:**
- the movements on 7 × 6, 6 × 7 and 5 × 8 tables (the A B A′ chain), and whether the tempo
  changes between them;
- your rules for making the table work with any sieve.

## Questions

1. **Evaluate dois_62's pitch** as composition. Is "the form as melody" sound? What is
   weak: one melody rotated, 27 openings, C and D playing the same climb, all of it heard
   as filter movement rather than pitch? Is the self-similarity actually audible?
2. **Pitch development.** Should something develop the pitch over the piece? If so, is the
   *Horos* automaton right, and exactly how:
   - which cells, and what seed (could the first row be derived from the sieve?);
   - one row per statement, per section, or per step;
   - what the colours do;
   - what happens when a row is nearly empty.

   Or is there a better derived developer? For example, the order itself transformed at
   each section by a metabola; C and D given different lines; or nothing, because rotation
   is the point. Name everything that would remain chosen.
3. **The larger form.** Do the 7 × 6, 6 × 7 and 5 × 8 movements still make sense now that
   pitch, form and shadows all come from the table? How would each carry into them, would
   the tempo change, and how long would the whole be?
4. **The next version.** Of everything above, which one change should dois_63 be, and why?

## Report (then stop)

- An evaluation in a few paragraphs: what works and what doesn't.
- **One recommended next step**, specified closely enough for Opus to build: what changes,
  what is derived and what is chosen, and what you'd expect the author to hear. Add at most
  one alternative.
- A short view on the movements: order, length, tempo, and what carries across.
- What the build would touch, in a few lines.
- Anything the author should decide that hasn't been asked.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis, and to Cage.
- A duration states the period; one accent pattern for all voices; nothing repeats
  identically.
- The engine is general; only config.py is specific.
- Few voices, each intentional and structural; ask before adding voices.
- Check things as heard, through Serum, when something is built.
- Keep the kit low (KIT_OCTAVES_UP = 4). Keep outputs pared; Session View, one clip per
  statement; the patches are the author's to edit.

## The author's listening notes (optional; add any before running)

-
````

## What the author asked Fable (2026-12-03)

Read FOR_FABLE.md at the top of the repo and do what it asks: an evaluation and proposals only, with no edits to the repo. I'm on limited credits, and this session has about $5. Stop once you've reported.

## Fable's report (2026-12-03)

Nothing in the repo was touched; the arithmetic was done in scratch.

**Recommendation:** dois_63 should let the form bring the scale into time. A statement may use only the notes the form has reached so far. The *Horos* automaton should stay parked.

## Evaluation of dois_62

- **What works:** the order is fully derived, and it makes the moduli audible at the step scale for the first time. A's "melody" is a falling brightness ramp every 8 steps, and B's every 5 steps.
- **It is a ramp, not a melody.** A's ramp lasts 1.67 s in slow statements and 1.04 s in fast ones; B's lasts 1.04 s and 0.65 s. The turn only shifts that ramp against the accents, so every statement sounds like the same sweep. That is the static quality, more than the 27 openings.
- **The self-similarity is on paper only.** Up close the shape is a sawtooth; from far off it is a straight climb. The climb is also automatic: the notes were numbered in the form's order, so playing them back in that order gives 1 to 27 whatever the sieve. That is why C and D play the same line.
- **Heard as brightness, yes.** The filter moves from about 104 to 930 Hz over A's drum, so contour and register are audible and the scale's one- and two-semitone gaps are not. Opus was right to park 40-EDO.

## Recommended: the scale arrives in the form's order

**The rule:** a stroke plays its own note if the voice's form has already reached that note's cell. Otherwise it plays the newest note reached. Fast statements add nothing.

This is the automaton's job (a set of live notes per statement), done by the table itself.

| | Top note at each section's end, in semitones above the drum |
|---|---|
| A (8 rows) | 3, 6, 12, 16, 23, 31, 33, 38 |
| B (5 columns) | 6, 12, 22, 29, 38 |

**What you'd hear:**
- **Opening:** A and B play the first statement in complete unison on the lowest note: rhythm and accents only, through the FM frames.
- **Through the piece:** the ramp grows from the bottom, as a flat top with a lengthening fall. A's and B's tops stay within 4 semitones of each other throughout.
- **Each slow statement** begins on its new note, the same note its shadow strikes and holds. C and D become each voice's ceiling instead of a parallel climb.
- **At 4:44** all four voices strike the top note for the first time. The last statement is the only complete melody: A's 8-ramp against B's 5-ramp on one rhythm.
- **Distinct pitch lines** rise from 27 to 36 for A and 35 for B; with the rhythm, all 40 statements still differ.

**Derived:** everything above. **Chosen:** only the convention that an unreached stroke takes the nearest reached note.

**The risk:** the first 35 seconds stay within 3 semitones and the first 1:08 within 6. The opening will be dark and quieter than anything since dois_53.

**The one alternative:** the shadows read their partner's order, C taking B's and D taking A's. C then rises in 8 ramps, one per row, and D in 5, one per column. That makes sections audible and C differ from D, but A and B stay static.

## Why not the automaton

- **Foreign rule:** it comes from *Horos*, not from this sieve, and its growing and emptying cuts across the rows and columns.
- **More chosen parts than listed:** the 7-digit code leaves sums 7 to 12 undefined. Reading them as 0, I could not reproduce Opus's counts (my run dies at statement 18).
- **A sieve seed fails:** on 40 cyclic cells seeded with the sieve itself, the same reading dies in 3 rows.

## The movements

- **Timing:** wait until dois_63 is heard. Four movements would be four dark-to-complete arcs.
- **Order:** 8 × 5, 7 × 6, 6 × 7, 5 × 8 still makes sense, and everything recomputes per table.
- **Tempo:** the existing rule keeps the fastest step at 0.130 s. That gives about 99 BPM for the middle movements, with slow and fast statements nearly alike (6.4 s and 5.5 s). That flattening is the contrast.
- **Length:** roughly 4:15 for each middle movement if the stroke density holds, so about 18 minutes in all. I did not compute the middle sieves.

## What the build touches

- **`pitch.py` and `compose.py`:** a stroke's note takes the statement's ceiling.
- **`config.py`:** one switch, so dois_62 stays reproducible.
- **`check.py` and tests:** the first statement all on the lowest note, the last complete, each slow statement's first stroke matching its shadow, the top note first at 4:44.
- **`COMPOSITION.md`:** section 7.
- **Unchanged:** presets, wavetables, clips, and the shadows' notes.
- **As heard:** measure the first and last 35 seconds through Serum and report the difference without compensating.

## For you to decide

1. Is the unison opening of A and B welcome? I would keep it.
2. Is a dark, quiet first minute acceptable as the price of the arc?
3. For the movements, later: one patch per voice for the whole piece, or drums recomputed at each tempo?
