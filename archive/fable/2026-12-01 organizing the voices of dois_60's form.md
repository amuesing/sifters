# Fable 5.2, 2026-12-01: organizing the voices of dois_60's form

Led to: dois_61: the shadows C and D. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2 — sifters: how to organize the voices of dois_60's form

Written by Claude Opus 5.5 on 2026-12-01. The author pays for this session from limited
usage credits ($8/$40 per MTok): about $11 is left, and this session's budget is about
**$5**. Spend it on compositional judgment, not on mechanics:
- read line ranges, not whole files, and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs or the archive (the thread is
  summarized below);
- plain Python arithmetic in scratch is enough.

## The task: an evaluation and proposals, nothing built

The author asks you to evaluate the conversation so far and find **the best way to organize
the voices**, and **what makes sense compositionally and structurally**, including **how to
delineate the structural points** of the form. Do not edit the repo: no file in `sifters/`,
no README/CONTEXT, no memory, no git, no `--install-serum`. Opus builds what the author
chooses. Stop once you have reported.

## The thread, briefly (the author's words in quotes)

1. **Voices.** dois_57 had seven voices: A, B and C were Psappha's three lines on this sieve (B2;
   B1 = the complement; B3 = the complement one step early), D the sieve on a 5/8 unit, and
   E, F, G slower statements at Euclid's remainders of 8 and 5. "too many to follow", so
   dois_58 kept **A and D**. Now: "i like having fewer voices, but at the same time it is
   nice to have some variety. i did also like d and e ... it would be important to maintain
   the organization and compositional structure that we are now exploring. a new voice
   shouldnt be introduced just because, it should be introduced in a programmatic and
   structural way."
2. **dois_59:** each statement is the sieve turned (the metabola of the indices); velocity
   is the weather alone (8@1|3|4|6, 5@1|3; 4 levels).
3. **Cage.** "i am interested in self similar forms where micro structures are reflected in
   the macro structure ... influenced by john cage, especially three constructions",
   "durations first, then content", and "different voices can occupy the same durational
   unit at different times ... each voice occupies the same overall duration but can
   displace each other where each change actually occurs". The tempo may change; the
   drums follow the tempo; each voice counts its own statements as units.
4. **dois_60 (built 2026-11-30 from your decisions, not committed):** the form is the
   sieve's 8 × 5 table. Each cell is a statement entering the sieve at that step: slow
   (sixteenths, 8.3 s) where the sieve strikes, fast (5/8, 5.2 s) where it rests. A walks
   the table by rows (5 statements a row), D by columns (8 a column); 40 statements each,
   4 min 53 s at 72 BPM (tempo derived from a 0.130 s fastest step). The author: "i like
   the result".
5. **The patches** are departure points the author edits ("you should keep the same patch
   throughout and i will update it"). The Live Set is Session View, a clip per statement:
   "i like how each clip represents one repetition or iteration of the sieve per voice".
6. **Planned, not built:** the metabola chain (8,5) → (7,6) → (6,7) → (5,8) as A B A′,
   now as later movements, each with its own table (7 × 6: 5 min 49 s); and your rules
   for any sieve.

## The structural points Opus found (dois_60, at 72 BPM)

- **Statements:** 40 a walk. A's slow/fast order:
  `●○●○● ○○●○● ○●●●● ○●●●○ ●●●●● ●●●●● ●○○○○ ●○●●●` (8 rows of 5); D's:
  `●○○○●●●● ○○●●●●○○ ●●●●●●○● ○○●●●●○● ●●●○●●○●` (5 columns of 8).
- **Sections:** A's rows begin at 0, 35.4, 67.7, 106.3, 141.7, 183.3, 225.0, 254.2 s; D's
  columns at 0, 57.3, 111.5, 175.0, 232.3 s. They fall together only at the end, 292.7 s.
- **Meetings:** A and D begin a statement together 14 times: 8.3, 13.5, 40.6, 67.7,
  106.3, 111.5, 119.8, 128.1, 136.5, 166.7, 175.0, 249.0, 262.5, 284.4 s. Some fall on a
  section boundary of one voice (67.7 and 106.3 on A's rows; 111.5 and 175.0 on D's).
- **The diagonal (F, proposed):** the table's third walk, turning both moduli at once (turn
  k = k); its slow/fast order is the sieve read backward. It begins together with A and D
  at 7 of the 14 meetings: 8.3, 13.5, 166.7, 175.0, 249.0, 262.5, 284.4 s.
- A timeline of all this is published for the author:
  https://claude.ai/code/artifact/255e80bc-c662-4c3d-9215-2573ad178b10

## What Opus proposed (judge it; improve or replace it)

The author asked to "try out all three and pick and choose each's articulation and
expression to delineate structural moments". Opus's plan (dois_61), with the author's
choices: placement **derived by default with the full material available** (the default in
the clip chain, the full version in scene rows 41–80); articulation **derived as a start,
edited by the author**.

| | E: the sieve at the scale of the form | B: the complement | F: the diagonal |
|---|---|---|---|
| Rhythm | one stroke per statement of A's | the 13 steps the sieve leaves out, in A's statements | the sieve turned one step a statement |
| Default | on A's 27 slow statements, held a statement | in A's 13 fast statements, short | in its 17 statements that begin with A's or D's |
| Drum | A's (the usual rule gives 1.3 Hz) | about 25 Hz by the usual rule | A's |

Opus's own doubts:
- Five voices may be too many again.
- E and F borrow A's drum, and B's drum is very low.
- F's placement (17 statements) is a compromise.
- Every voice still marks only A's or the meetings' structure, never D's sections.

## Questions

1. **Evaluate the arc.** Is dois_60's table form compositionally sound as the basis of the
   piece? What does it do well, and what is weak (for example D no longer always the faster
   voice; neighbouring turns close to each other; the 5:8 heard only part of the time)?
2. **The best organization of the voices.** How many, which, and why, given the author's
   wish for few voices, variety, and voices introduced structurally. Consider E, B, F
   above; dois_57's voices (Psappha's B1 and B3, the Euclid speeds); or none, delineating
   by articulation alone. Each voice should answer a structural level or relation of the
   form, not add colour.
3. **Delineating the structural points.** What should mark statements, sections (A's rows,
   D's columns) and meetings: new voices, changes of articulation or expression in A and D
   (velocity, the filter, the patch, note length), silence, or a mix? Derive the marks;
   say which are chosen.
4. **The movements.** How the 7 × 6, 6 × 7 and 5 × 8 movements (A B A′) relate to the voices
   and the points. Should the organization carry across movements, or change at them?
5. **Practicalities.** The Live Set (Session View, a clip per statement, one patch per voice
   edited by the author); what the author should be able to pick and choose in Ableton.

## Report (then stop)

- An evaluation in a few paragraphs: what works, what does not.
- **One recommended organization:** the voices, what each delineates, its default placement
  and articulation, and how the points are marked, with a small text picture of the piece.
  Plus at most one alternative.
- What the build would touch, in a few lines, and what it would cost to build on Opus
  (free) vs on Fable.
- Anything the author should decide that we have not asked.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis, and now
  Cage.
- A duration states the period; one accent weather for all voices; nothing repeats
  identically.
- The engine is general; only config.py is specific (Principle VII).
- Few voices, each intentional and structural; ask before adding voices.
- Check as heard, through Serum, when something is built.
- Keep the kit low (KIT_OCTAVES_UP = 4). Pared outputs; Session View clips, one per
  statement; the patches are the author's to edit.
````

## What the author asked Fable (2026-12-01)

Read FOR_FABLE.md at the top of the repo and do what it asks: an evaluation and proposals only, tested in scratch, with no edits to the repo. I'm on limited credits, and this session has about $5. Stop once you've reported.

## Fable's report (2026-12-01)

**I recommend adding two slow "shadow" voices, C and D, that play the form itself, and not adding the complement or the diagonal.** This is arithmetic only: nothing was rendered or heard, and the repo is untouched.

## Evaluation of dois_60

**What works:**
- The table is a real self-similar form: every statement, speed and order comes from the sieve.
- Both voices fill the same time and change in different places, as you asked.
- Nothing repeats.

**What is weak:**
- **The structure is there but nothing sounds it.** A new row sounds like any other new statement, and the meetings pass unmarked.
- **A and B are now equals.** They differ in drum pitch and order, and run at the same speed about 64% of the time.
- **The accents ignore the form.** The weather shapes each stroke, but nothing shapes a statement or a section.

## Recommended: four voices

| Voice | What it plays | What it brings out |
|---|---|---|
| **A** | the sieve, by rows (as now) | the small scale |
| **B** | the sieve, by columns (as now) | the small scale |
| **C** | A's shadow: one stroke at the start of each of A's slow statements, silent through the fast ones | A's statements and rows |
| **D** | B's shadow: the same for B | B's statements and columns |

```
A rows   ●○●○● ○○●○● ○●●●● ○●●●○ ●●●●● ●●●●● ●○○○○ ●○●●●   C strikes on each ●
B cols   ●○○○●●●● ○○●●●●○○ ●●●●●●○● ○○●●●●○● ●●●○●●○●      D strikes on each ●
```

- **Why these two:** C and D are the sieve one scale up, in the two orders. The duet of A and B at the small scale is mirrored by a duet of C and D at the large scale.
- **A slow layer:** each shadow has 27 strokes in 4 min 53 s. Together they give 48 onsets, between 1 and 13.5 s apart, typically about 5 s.
- **Statements** are marked by a shadow's stroke, and its silence is the sieve's rest.
- **Sections** are marked two ways. In Live, C's clips are A's 8 rows and D's are B's 5 columns. And the existing weather, read at each shadow's own step, gives every row the same accent shape and every column another. That shape is subtle.
- **Meetings** are marked when C and D strike together, which happens 6 times: at 0, 111.5, 119.8, 128.1, 166.7 and 284.4 s. Of the other 9 meetings, 7 get one shadow and 2 get none, because one or both statements there are fast.
- **Articulation falls out of the existing drum rule:** each stroke rings for a whole statement. Both shadows reach all four velocities.
- **Drums:** the usual rule puts them below hearing, so I lift them by whole octaves: C to 41.5 Hz and D to 66.4 Hz. The number of octaves is the one chosen value.

**Not now: the complement and the diagonal.** Both are dense and made of the same material, so they add density more than structure, and five voices would be hard to follow again.

## One alternative: no new voices

Read the weather at the scale of the form and let it move each statement's register: 8 semitones up where the accent on 8 is on, 5 where the accent on 5 is on. A's rows would then shift by 8 and B's columns by 5, heard through the filter. It could also be added to the four-voice plan later if the sections still don't read.

## The movements

- **The organization carries across:** each movement's table gives its own rows, columns and shadows, and the patches hold.
- **The tempo rule changes the tempo at each movement:** 72, 99, 99 and 72 BPM. That gives 4:53, 4:14, 4:14 and 4:59, about 18 minutes in all.

## The build

- **What it touches:** a new voice kind, the form of another voice, with a step length per step; the octave lift; C's and D's clips by section; the checker's own version; and tests.
- **Cost:** free on Opus. On Fable it would be about $8–12, more than you have left.

## Decisions for you

1. Both shadows, or only one?
2. Are 41.5 and 66.4 Hz right as starting drums?
3. The drum rule makes each shadow stroke fall 13 semitones over a whole statement, an 8-second glide. Keep it as a starting point, or start flat?
4. Should the tempo change at the movements, as the rule gives?
