# Brief for Fable 5.2: sifters, a narrative shape for the changes of speed

Written by Claude Opus 5.5 on 2026-12-26, for dois_68. The author pays for this session from
limited usage credits, so keep it to about **$5**. Spend it on compositional judgment, not
on mechanics:
- read `sifters/dois_series/dois_68/COMPOSITION.md` once, Part 2 §4 (the form) and §7 (the
  pitch) only;
- read code only in line ranges if you must (`sieve.py` `table_plans`, `pitch.py`
  `form_orders` and `crossed`), and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs, the archive or earlier briefs;
- plain Python arithmetic in scratch is enough. Every number below was measured by Opus on
  dois_68's own engine (the order patched in a scratch script, nothing else changed), so
  you needn't recompute it.

## The task: an evaluation and a proposal, nothing built

Answer the questions below and recommend one thing to build. Do not edit the repo: no file
in `sifters/`, no README or CONTEXT, no memory, no git, no `--install-serum`. Opus builds
what the author chooses. Stop once you have reported.

## What happened since your last report (14 December)

**dois_68: your graded seams, built.** Every prediction held in the file: the 34 seam
times, the bar counts (25/26/27 and 38/39/40 sixteenths), 11 exact meetings, the C/D flams
at 2:16.5 and 4:39.2. `SEAMS = None` gives back dois_67 note for note. The author: "I do
like this new version very much." The hold is not built.

## What the author wants now (their words)

- "im looking for a way to make the speeding up and slowing more intentional, to make it
  seem more like a traditonal narrative form rather than something so experimental"
- "the programmatic nature of this is very important to me" (said after hearing how
  Cage's table reading works: "i do think it is cool how this works").
- Their own ideas: a version where the parts don't change speed at all, or a canon in which
  the voice that speeds up keeps a copy of itself at the old speed. (That canon was
  dois_65, reverted 6 December; you noted on 14 December that overlap adds strokes exactly
  where the density already jumps.)
- **A listening test, by clip** (Session View; each clip launches the next): A 11→16 (one
  slow, four fast, slow) and B 5→9 (three fast between slows) against A 35→40 (slow and
  fast alternating every clip). Asked whether the runs feel more intentional and
  story-like than the alternation, the author said **yes**.
- **Refer to clips, not times**, in anything the author will read: "it would be more
  useful to listen from where each clip is instead of the timing of it". A and B have 40
  clips each (`A 1/40` …, one per statement), C 8 (A's rows), D 5 (B's columns).

## The diagnosis (Opus)

The order of slow and fast is the table read row by row (A) and column by column (B) in
its numbering: strict, but nothing in it builds. The material is fixed by the sieve: per
row of the 8 × 5 table, A's fast (rest) cells are **2 1 4 0 0 2 1 3** (rows 0–7); per
column, B's are **3 2 3 1 4** (columns 0–4). Only the order is free.

## The candidates, measured

S = slow clip, f = fast; clip 1 first. "Both fast" = seconds when A and B are fast at once.
"Meetings" = statement starts A and B share. Falls = clips where the mean note of a clip
drops more than 2 semitones from the clip before.

**0. dois_68 as it is (forward, from step 0)**
- A `SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf`
- B `SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf`
- 12 meetings; both fast 17.1 s, in six scraps. Notes: unison opening; A falls at clips 8,
  9, 18, 19, 24, 25; B at 5, 11, 21, 28, 32; the highest note (38) first in A 32, B 35.

**1. Cage's reading started on step 4** (rows 4, 5, 6, 7, 0, 1, 2, 3 for A)
- The rule: start where A's reading opens on one full row (●●●●●, the sieve's 8@3/8@4) and
  closes on the other; step 4 is the first such step. Nothing else changes, both voices
  shift together. Row counts in order: A **0 2 1 3 2 1 4 0**, B **2 3 1 4 3**.
- A `SSSSSfSSSfSSSSfSfSffSfSfSSSSfSffffSSSSSS`: fast A 6, 10, 15, 17, 19–20, 22, 24, 29,
  **31–34**, then slow to the end.
- B `SfSSSSfSSSSffSfSSSSSSSfSSSSffffSSfffSSSS`: fast B 2, 7, 12–13, 15, 23, **28–31**,
  **34–36**, then slow.
- A late climax (B's runs and A's back to back, about three quarters in), a calm close;
  the middle still single fast clips. 5 meetings (the opening, one mid, the last three);
  both fast 15.2 s.
- Notes: **the unison opening is kept** (both start on cell 4); A falls at 8, 9, 16, 17,
  26, 34; B at 7, 11, 16, 17, 20, 21, 25, 35, 36; **the highest note first in clip 40 for
  both**: the whole melody only at the very end. B's mean note peaks early (30 at B 6)
  while its speed peaks late.
- Of all 160 readings (4 arrangements × 40 start steps), only those whose reading of A
  opens and closes on a row with no fast cell were kept; forward and 'mixed' from steps 4,
  12, 20, 28, 36 all give A the counts above (they differ inside rows and in B); backward
  from 5, 13, 21, 29, 37 gives A **0 4 1 2 3 1 2 0** (an early peak).

**2. The arch, fast gathered toward the peak**
- Two rules: (a) the rows (A) and columns (B) sorted by their fast count and dealt
  alternately to the front and the back (organ-pipe), giving A **0 1 2 3 4 2 1 0** and B
  **1 3 4 3 2**; (b) inside a row, the fast cells last before the peak and first after it.
- A `SSSSSSSSSfSSSffSSfffSffffffSSSfSSSSSSSSS`: A 1–9 slow, A 10, 14–15, 18–20, **22–27**,
  31, then slow.
- B `SSSSSSSfSSSSSfffSSSSfffffffSSSSSffSSSSSS`: B 1–7 slow, B 8, 14–16, **21–27**, 33–34,
  then slow.
- A shared climax (A 22–27 with B 21–27), about 55–65% in; both fast 42.5 s, most of it
  there. 17 meetings: the first 7 clips and the last 5 in lockstep.
- Without rule (b) (rows as read): A `SSSSSSSSSfSSfSffSfSfSffffffSSSfSSSSSSSSS`, B
  `SSfSSSSSSSSSSffffffSSSSffSfSSSSfSSfSSfSS`; 6 meetings, both fast 27.3 s: blurred.
- Notes: **the unison opening is lost**: A starts on row 3 and B on column 3, different
  cells, so under 'crossed' each voice's first note is high (A's first clip averages 16, B's
  14). A falls 14 times (2, 3, 5, 7, 9, 10, 12, 16, 17, 19, 28, 29, 32, 35), B 11; the
  highest note already in A 17, B 16. C and D open on 14 and 16, not 0. The pitch story is
  scrambled.
- It gives up Cage's reading inside the table (clips no longer step one turn at a time).

## The questions

1. **Judge 1 and 2** against the author's aim (a narrative shape: calm, build, climax,
   return, heard as intentional) and the principles below. Is candidate 1's start a real
   derivation or a choice dressed as one? Is candidate 2 one rule or two, and is either
   rule from the sieve?
2. **Is there a third reading** that has the arch's clarity (runs that grow toward a peak,
   calm at both ends) while keeping Cage's reading, or a rule as plainly derived? Other
   paths through the table (back and forth across rows, diagonals, the order the sieve's
   own expression lists its residues, the table read at another scale), or an order that
   the sieve's rows and columns imply. If none exists, say why.
3. **The pitch.** Whatever you recommend, what happens to the opening unison, the falls,
   the highest note and the shadows C and D? If you recommend the arch, how is the unison
   kept by a derived rule (for instance, both voices starting on the same cell)?
4. **The canon at the peak**, once, as an event: worth proposing alongside, or not?
   Answer briefly.
5. **The author's "no changes of speed"**: is there a version of it that keeps the form
   audible? Answer briefly.

## Report (then stop)

- The recommendation first, in plain words, with the two strings (A and B) it gives.
- Predictions Opus can verify in the file, **by clip**: the runs, where the climax falls,
  the meetings, the falls and the highest note.
- What is chosen and what is derived, honestly.
- About a page.

## The author's principles (binding)

1. **Derive, don't choose.** Where a number has to be chosen, name it, keep it minimal.
2. **Durations state the sieve's periodicity:** nothing padded or cut (4:53 stays).
3. **One accent pattern for all voices,** and no statement repeats another exactly.
4. **The engine is general:** only `config.py` names this piece; another sieve must
   recompute everything, including your rule (or refuse with a reason).
5. **Few voices, each with a structural reason;** ask before adding one.
6. **Check things as heard,** through Serum.
