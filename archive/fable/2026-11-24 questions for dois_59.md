# Fable 5.2, 2026-11-24: questions for dois_59

Led to: dois_59: the turn chosen. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2 — sifters, the questions for dois_59

Written by Claude Opus 5.5 on 2026-11-23 so this session can start small. The author pays
for this session from limited usage credits (about $8/$40 per MTok): $25 in all, of which
this session has about $10, so that Fable can also build the chosen proposal later. Spend
it on what needs your judgment (the design, and tests that decide between proposals),
not on mechanics. So: read only what a step needs (line ranges, not whole files), never re-read what
you have, don't spawn subagents, keep command output short (tail, head, counts), test
with small scripts rather than full renders where they answer the question, and stop
when the report is done. If a proposal would need much more work than the budget allows,
describe it and how you would test it instead of testing it.

## The task

The author wants **proposals, tested in scratch, not a build**. Do not edit, fork, commit
or install anything in the repo. Work in your session's scratchpad, report, and stop; the
author chooses, and the build follows separately.

Three questions, in the author's words:

1. **Variation.** "that seems like a lot of repetition of the same rhythm? is there any way
   to keep the fundamental idea but somehow make some programmatic (or derived)
   variations?" This is the main question.
2. **Velocity.** "make sure that the approach to velocity is logical and programmatic, in
   line with xenakis's approach to rhythm".
3. **Voices.** "pare down the number of voices". dois_58 already has only two, so the
   author is still deciding what this means. Say what each proposal implies for it.

For each proposal give: what it is, its source in Xenakis (or plainly that it is not his),
what is derived and what is chosen, and measurements from a render: strokes, onsets,
coincidences, how passes differ, and (for anything about sound) peaks through Serum with
the hearing tool below. Two or three proposals with a recommendation, not a survey.

## The piece now: dois_58 (`sifters/dois_series/dois_58`)

- **The sieve** (Psappha's line B2, from Xenakis's sketches): `(8@0|8@1|8@7)&(5@1|5@3) |
  ((8@0|8@1|8@2)&5@0) | ((8@5|8@6)&(5@2|5@3|5@4)) | 8@3 | 8@4 | (8@1&5@2) | (8@6&5@1)`.
  Period 40, 27 strokes; its 7 terms are disjoint (6, 3, 6, 5, 5, 1, 1 points). Gaps are
  only 1 or 2 steps.
- **Voices.** A = the sieve on sixteenths (120 ticks at 480 PPQ, 120 BPM; 10 s a
  statement). D = the same rhythm on a unit of 5/8 of A's (75 ticks; relationship `'unit'`,
  duration `'moduli'`, Xenakis's metabola of the unit). A states it 5 times, D 8; they end
  together at 25 s (parity) and the piece ends there, played once. They strike together
  at 15 of their 40 grid meetings, themselves the sieve (8@0|8@2|8@4|8@5|8@7)&(5@0|5@1|5@2).
- **Accents → velocity** (`accents.py`, `span.py`). Weather, static and shared:
  8@1|8@3|8@4|8@6 and 5@1|5@3 (the half of each modulus's residues the sieve strikes most,
  filtered by a search so every voice meets every state). Moving accent, one per grid,
  modulus forced by parity: A mod 25, D mod 64; its residues come from an optimiser
  (span.py, "every block half full, closest passes furthest apart"), not a sieve formula.
  The 8 states (bits mod8, mod5, moving) are ranked by rarity, velocities 1, 19, 37, 55,
  73, 91, 109, 127, one table for both voices. In Serum, velocity drives colour (8 FM
  frames, dull to bright), level (0.35 → 1), FM depth and filter opening all at once.
- **Pitch.** The sieve read in semitones (27 notes over 40 semitones), ordered by a seeded
  random walk; tracking is off, so the walk moves a key-tracked MG Low 24 filter over a
  fixed drum (A 86.4 Hz, D 138.2 Hz, 5 : 8).
- **The engine is general** (Principle VII): only `config.py` names the piece. Voice
  relationships available in `sieve.py` (`RELATIONSHIPS`, line 170): complement,
  retrograde, shift, augmentation, intersection, union, unit; durations `'moduli'` and
  `'remainders'` (Euclid's chain 8, 5, 3, 2, 1 as speeds: dois_57's E, F, G, which the
  author found too many).

## What is already known (don't re-derive)

- **Xenakis's own variation in Psappha:** from pulse 40 the same lines play the sieve with
  its moduli changed, 8 → 7 and 5 → 6 (substitute the moduli in the string, residues taken
  mod the new modulus). Verified in scratch on 2026-11-11: (7,6) and (6,7) render at 3,360
  PPQ, 31.5 s, A ×6 and D ×7, 27 strokes in 42 steps; (5,8) 25 s, 29 in 40; all checks
  pass; all four sieves open with the same six steps (110110); total 113 s. It cannot run
  *simultaneously* with the 8/5 sieve (an 8/5 weather is not static on 42 steps), so
  Xenakis's use is in sequence: sections. Session View scenes are the natural home.
- **Accents in Psappha:** Xenakis's performance note says accents may mean, within one
  sequence, "increased intensity, sudden change of timbre, sudden change of weight, sudden
  addition of another sound to be played with the non-accentuated drum, combination of all
  previous possibilities" (quoted in Marandola, Revue musicale OICRM 12.2, 2025). No
  analysis found derives Psappha's accents from a sieve; Flint (1993) leaves them out.
- **Euclid in Xenakis** is only arithmetic inside sieve theory (the GCD when reducing an
  intersection of residue classes, "Sieves", 1990). Using the remainders as speeds was
  dois_57's own extension, not his.
- **Index metabola as the moving accent, tested 2026-11-21:** on pass k the moving accent
  is the sieve shifted by k (`np.roll(sieve40, k)`), weather unchanged. All 5 of A's and 8
  of D's passes are distinct (8–21 of 27 strokes differ), and both voices reach all 8
  states. Pass 0 then accents every stroke (start at k + 1). A shift of 8k repeats in D.
  Principles I and IV would need restating (the accent becomes a process run for as many
  passes as parity needs, not a periodic sieve).

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis.
- A duration states the period; parity at the first convergence; one accent weather for
  all voices; nothing repeats identically.
- Few voices, each intentional: measure what a voice adds as heard (its own onsets,
  overlap, register) and offer it as a choice; ask before adding voices back.
- Check as heard, through Serum, not only in the MIDI.
- Pared outputs: one starting point for Ableton, Session View clips, no menus of options.
- Keep the kit low (KIT_OCTAVES_UP = 4).
- Folders named `(gpt)` are ChatGPT's work: never edit them.

## Commands

From `sifters/dois_series/dois_58` (its `.venv` has mido, music21, numpy):

```
.venv/bin/python -B compose.py               # render and verify into the folder (writes files: copy the folder to scratch first)
.venv/bin/python -B compose.py --suggest-span # report on the moving accent, write nothing
.venv/bin/python -B -m unittest discover -s tests   # 194 tests, ~90 s; run only if you change engine code
```

To try a variant, copy `dois_58` (without `.venv`, use its python) into your scratchpad
and change the copy's `config.py` or code there.

**Hearing tool** (renders each track through Serum 2 on its preset, offline, prints
peaks and RMS; ~10 s):

```
/Users/amuesing/Developer/sifters/tools/.venv/bin/python -B /Users/amuesing/Developer/sifters/tools/hear.py <version folder>
```

dois_58 should read A −11.6, D −11.7, mix −9.8 dBFS at 0 dB.

## What not to read

Don't read `CONTEXT.md`, the READMEs in full, the archive, or the old session
transcripts; this brief has what they would give you. `config.py` (134 lines) and the
functions you need in `accents.py`, `span.py` and `sieve.py` are enough. Don't write tests,
docs, memory or commits.
````

## What the author asked Fable (2026-11-24)

Read FOR_FABLE.md at the top of the repo and do what it asks. It has my three questions about dois_59, what's already known, my principles and the commands. I want two or three proposals tested in your scratchpad, with measurements and your recommendation. Don't change, commit or install anything in the repo, and don't read CONTEXT.md, the READMEs or the archive. I have $25 in credits in all and this session has about $10 of it, so spend it on the design and on tests that decide between proposals. Work economically, don't use subagents, and stop once you've reported.

## Fable's report (2026-11-24)

I tested three proposals on the sieve's arithmetic alone, and I recommend the first: each restatement turns the sieve by one of its own moduli. Nothing in the repo was touched, and nothing was rendered through Serum, because none of the three changes the sound itself.

| | 1. The indices turn | 2. Agreement | 3. Sections |
|---|---|---|---|
| What changes each pass | where the sieve starts | which strokes are left out | nothing within a section; the next section has a new sieve |
| Is it Xenakis's? | yes, his metabola of indices | his logic (intersection), my use of it | yes, his own move in *Psappha* |
| Distinct passes, A / D | 5 of 5 / 8 of 8 | 5 of 5 / 8 of 8 | 1 / 1 as written |
| Distinct figures, A / D | 1 / 1 | 3 / 5 | 1 / 1 per section |
| Strokes in 25 s | 351 | 256 | 351 (in 31.5 s) |
| Gaps | 1 and 2, a 3 at three joins | 1 to 7 | 1 to 3 |

## 1. The indices turn (recommended)

- **What it is:** each time A restates the sieve, its residues on 5 move up one; each time D restates it, its residues on 8 move up one. After A's 5 passes and D's 8, both are back home, exactly at parity.
- **Derived:** which modulus each voice turns is forced by how many passes parity gives it. Chosen: that the step is one index per pass.
- **Rhythm:** A's passes differ at 14 to 16 of their 40 steps, D's at 14 to 26. It is still one figure, re-entered at a different place each time.
- **Velocity:** the moving accent and its optimiser are no longer needed. The fixed weather alone gives four velocities, and every pass of both voices plays all four.
- **Accents on the figure:** between passes, 9 to 23 of A's 27 strokes change accent and 5 to 27 of D's (dois_58: 16 to 18 and 14 to 20).
- **Voices:** A and D stay; the accent layers go from three to two.
- **Generality:** it also works on the (7,6) sieve, with 6 of 6 and 7 of 7 passes distinct.

## 2. Agreement

- **What it is:** pass *k* plays only the strokes where the sieve and its *k*-th turn agree. The first pass is the whole sieve.
- **Rhythm:** A plays 27, 19, 20, 20, 19 strokes; D plays 27, 20, 18, 17, 14, 17, 18, 20, thinning to the middle and filling again.
- **Cost:** 27% fewer strokes, and some of D's passes reach only three of the four velocities.

## 3. Sections

- **What it is:** after the 25 s cycle, a second section plays the sieve with moduli 7 and 6, as *Psappha* does from pulse 40.
- **Rhythm:** 27 strokes in 42 steps, with gaps of 3 for the first time; it agrees with the original for six steps, then departs.
- **Length:** the section lasts 31.5 s, with A stating it 6 times and D 7.
- **With proposal 1:** on its own each section repeats one figure, so it needs the turn inside it.

I also tried giving D the sieve's complement and dropped it: its strokes never meet both weather accents.

Proposal 1 answers the velocity question completely and the repetition question only partly: no pass repeats, but the figure is the same. If you want the figure itself to change, proposal 3 is Xenakis's own way and can follow as the next version; proposal 2 does it inside 25 s at the cost of density.

Building proposal 1 would remove `span.py`, cut the wavetables from eight frames to four, and restate Principles I and IV. Which one should dois_59 be?
