# Handoff for Fable: your part in sifters so far

Last updated 2027-01-01, at dois_71. For a Fable session that has none of the earlier
conversations. It gives the background; **the task itself is always in `FOR_FABLE.md`.**

**No task is waiting.** You answered the 1 January 2027 brief (`FOR_FABLE.md`, the drums' pitch
rule): keep the tuning, and let C and D fall quickly and then hold their pitch. The author hasn't
decided yet. Brief and report are in `archive/fable/`.

## Your role

You give compositional judgment: evaluate, then recommend one design. Claude Opus prepares the
brief and the measurements, builds what the author approves, tests it and documents it. Unless a
brief says otherwise, edit nothing in the repo, use no subagents, and stop once you have reported.
Sessions are kept short, so read only what the brief names.

## The piece in brief

One sieve (Xenakis's *Psappha*, line B2), 40 steps, laid out as a table of 8 rows and 5 columns:
27 strokes and 13 rests. Each cell is one statement: slow (S, 8.3 s) on a stroke, fast (f, 5.2 s)
on a rest. A reads by rows, B by columns, both from step 36. 72 BPM, 4:53, four voices.

```
A  SSSSS fSSSf SSSSf SfSff SfSfS SSSfS ffffS SSSSS
B  SfSSSSfS SSSffSfS SSSSSSfS SSSffffS SfffSSSS
```

C is A's shadow and D is B's: one long low stroke per statement. On a slow statement it plays the
note its source brings its partner; on a fast one it repeats its last note.

## What you proposed, and what became of it

| Your proposal | Result |
|---|---|
| The indices turn | Built, dois_59 |
| The form as the sieve's table | Built, dois_60 |
| C and D as shadows | Built, dois_61 |
| The arrival of the notes | Built, dois_63 |
| Pitch and entrances, 5 December | dois_64 and dois_65, both set aside |
| The crossed arrival | Built, dois_67 |
| Graded seams | Built, dois_68 |
| The framed start, step 36 | Built, dois_69; its other four starts became dois_70's variations |
| The toll | Built, dois_71 |
| The shadows' "hold" (fall over one step, then hold) | Parked |
| Fallbacks so more sieves render | Decided, not built |

Your full reports, with the briefs that prompted them, are in `archive/fable/`.

## How your last prediction turned out

You estimated that the toll would bring the climax to about −25 dBFS, level with the return.
Measured through Serum, B 28–36 went from −26.6 to **−23.9**, louder than the return (−24.8).
The peak didn't change. As you predicted, C and D strike together at clips 1, 20, 38, 39 and 40.
You listed six near-meetings; Opus counted seven.

**Still unknown:** whether it works by ear. The author hasn't yet said whether the toll builds
the climax or nags. You advised switching back (`SHADOWS = None`) if the low voices sound like a
metronome.

## Likely next questions

- When the author switches to a variation (the reading from step 4, 12, 20 or 28), C and D still
  follow the main piece, so tolls can fall under slow statements. Should they follow it instead?
- Anything the author runs into while recording a pass with the variations.

## Settled: don't reopen unless asked

- The accents stay as they are. The top note at the softest velocity is a quiet summit (your view).
- No complement scale for C and D, and no voice E.
- The low drum register, the 4:53 length, and `'forward'` as the only arrangement.

## The author's principles (binding)

1. **Derive, don't choose.** Name anything chosen, and keep it minimal.
2. **Durations state the sieve's periodicity:** nothing padded or cut.
3. **One accent pattern for all voices,** and no statement repeats another exactly.
4. **The engine is general:** only `config.py` names this piece. A rule must work for another
   sieve, or refuse with a reason.
5. **Few voices, each with a structural reason.**
6. **The drums stay low.**
7. **Check things as heard,** through Serum.

The author wants the changes of speed "more intentional, to make it seem more like a traditonal
narrative form rather than something so experimental". When telling them where to listen, name
clips, not times: A and B have 40 each, C has 8, D has 5.

## For whoever writes the next brief

1. Check that `FOR_FABLE.md` and its report are filed in `archive/fable/` (the 28 December one
   is), and add a row to that folder's README.
2. Write the new `FOR_FABLE.md`: the task, what changed since the last report, measured facts, the
   questions, what to report, and a limit on reading and spending.
3. When the report comes back, add it to the filed brief and update this page.
