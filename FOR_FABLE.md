# Brief for Fable 5.2: sifters, what the low voices do at the climax

Written by Claude Opus 5.6 on 2026-12-28, for dois_70. The author pays for this session from
limited usage credits, so keep it to about **$5**. Spend it on compositional judgment, not
on mechanics:
- read `sifters/dois_series/dois_70/COMPOSITION.md` once, only "What dois_69 changed" and
  "What dois_67 changed" in Part 1;
- read code only in line ranges if you must (`pitch.py` `form_orders`, `crossed`;
  `sieve.py` `form_timeline`), and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs, the archive or earlier briefs;
- the numbers below were measured by Opus, so you needn't recompute them.

## The task: an evaluation and a proposal, nothing built

Answer the questions and recommend **one** design for the author to approve. Do not edit
the repo: no file in `sifters/`, no README or CONTEXT, no memory, no git, no
`--install-serum`. Opus builds it as dois_71. Stop once you have reported.

## Since your last report (27 December)

- **dois_69: your framed start, built.** START = None is dois_68 note for note.
- **dois_70: the family's other starts** (4, 12, 20, 28) as pairs of A and B tracks, off,
  for the author to bring in by ear. The piece itself is dois_69 note for note. The
  variations are not part of this question.

## What the author wants

- Their aim, from December: changes of speed "more intentional, to make it seem more like a
  traditonal narrative form rather than something so experimental", while "the programmatic
  nature of this is very important to me".
- On 28 December they read Opus's evaluation (the diagnosis below) and asked whether you
  could help develop the form in the way it described.
- **The author's ear on A 25–40, above all A 31–34 (a climax, a hole, or a held breath?):**

  > (not answered yet)

  If that line is still unanswered, nobody has confirmed by ear that this is a problem.
  Say how each possible answer would change your recommendation.

## The piece in brief

The sieve is a table of 8 rows and 5 columns, 27 strokes and 13 rests. Each cell is one
statement (one clip) of A and of B: slow (S, about 8.3 s) on a stroke, fast (f, about
5.2 s) on a rest. A reads by rows, B by columns, both from step 36.

```
A  SSSSS fSSSf SSSSf SfSff SfSfS SSSfS ffffS SSSSS
B  SfSSSSfS SSSffSfS SSSSSSfS SSSffffS SfffSSSS
```

C is A's shadow and D is B's: one long low stroke per **slow** statement, on the note that
statement brings its partner (the crossed arrival), and silence through the fast ones.

## The diagnosis, measured through Serum

**1. The climax (B 28–31, A 31–34, B 34–36) loses its low voices.** The rule that makes A
and B fast is the rule that silences C and D. RMS in dBFS, faders at 0 dB:

| Section | A + B | C | D | Mix |
|---|---|---|---|---|
| Opening minute | −29.0 | −29.0 | −33.7 | −25.3 |
| Middle, to B 28 | −28.5 | −30.7 | −31.7 | −25.3 |
| Climax, B 28–36 | −27.7 | −37.3 | −36.3 | **−26.7** |
| Return, B 37 on | −28.8 | −29.0 | −31.1 | **−24.7** |

A and B do build (A goes from about 3.3 to 4.9 strokes a second), but by only about 1 dB.
C goes 29 s from one stroke to the next, and so does D, overlapping. The return is the loudest section and
is brighter than the climax. RMS is not intensity: thinning can be a climax too.

**2. The accents don't know the form.** Mean velocity per clip stays between 43 and 69
throughout, with little trend toward the climax. The highest note, saved for clip 40, sounds
once in each of the four voices, together, always at velocity 1, the softest of the four
(1, 43, 85, 127).

## Candidates for C and D

Strokes of C and D together, in twelve equal windows of 24.4 s (the climax is mostly
windows 9 to 11):

| | Strokes per window | |
|---|---|---|
| **0. As now**, on slow statements | 6 5 5 5 4 4 4 6 3 3 5 4 | 54 strokes; thinnest at the climax |
| **1. The complement**, on fast statements | 1 2 1 2 2 3 3 0 4 6 2 0 | 26 strokes; gathers to the climax |
| **2. Both**, a stroke on every statement | 7 7 6 7 6 7 7 6 7 9 7 4 | 80 strokes; nearly flat, never silent |

**Candidate 1** has the shape wanted, with a real silence before the climax (about 175 to
206 s, A 25–28). Its costs:
- C is silent until A 6 and D until B 2, so the four-voice unison opening is lost.
- The last stroke is at B 36. The return has no low voices for its last 33 s, so the close
  in lockstep and the shared top note in clip 40 are lost to A and B alone.
- C and D never strike together (now they do 4 times: clip 1 and the last three).
- With the present accents read at the same places, the climax strikes would be C 43, 85,
  1, 127 (A 31–34) and D 43, 127, 1, 43 (B 28–31), then 127, 1, 43 (B 34–36).

**The notes, if they strike on fast statements.** A fast statement brings no note today.
One derivation Opus sees, not tested: the 13 fast cells are the sieve's rests (steps 2, 5,
7, 9, 15, 18, 21, 24, 26, 30, 32, 34, 39), which are the **complement's** strokes. Each is
visited once by each voice, so the complement is a 13-note scale, laid out as A's is, and
ordered by the form in the same way. The complement is already in the instrument: it is
the FM modulator of every drum. Under candidate 2, slow strokes would keep today's notes
and fast ones take the complement's.

## The questions

1. **Is it a problem?** Judge the thinning against the author's aim. Could the present
   design already be the better climax?
2. **What should C and D do?** Judge 0, 1 and 2, or give a better one as plainly derived.
   Can the climax gain weight while the opening unison and the four-voice ending stay?
   Say what is lost.
3. **Which notes?** Is the complement's scale right, and in which order: each shadow's own
   form, or crossed through the partner as now? How should it sit against A's notes?
4. **The accents.** Should they follow the form at all, given principle 3? Is the top note
   at the softest velocity a flaw or a fitting end? If it should change, is there a derived
   way that keeps one pattern for all voices? "Leave them" is a good answer.

## Report (then stop)

- The recommendation first, in plain words: one design, in one sentence if possible.
- The rule, exact enough to build: when C and D strike, for how long, on which note, at
  which accent, and what it does for another sieve.
- Predictions Opus can verify, **by clip**: where the strokes fall, the silences, where C
  and D strike together, and what happens at the opening, the climax and the ending.
- What is chosen and what is derived, honestly.
- What the author should listen for, by clip, to decide whether it worked.
- About a page. Name clips, not times, in anything the author will read (A and B have 40
  clips each, C 8, D 5).

## The author's principles (binding)

1. **Derive, don't choose.** Where something has to be chosen, name it, keep it minimal.
2. **Durations state the sieve's periodicity:** nothing padded or cut (4:53 stays).
3. **One accent pattern for all voices,** and no statement repeats another exactly.
4. **The engine is general:** only `config.py` names this piece; another sieve must
   recompute everything, including your rule (or refuse with a reason).
5. **Few voices, each with a structural reason:** four stays four; no voice E.
6. **The drums stay low,** as the author chose.
7. **Check things as heard,** through Serum.
