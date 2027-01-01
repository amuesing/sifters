# Fable 5.2, 2027-01-01: is the drums' pitch rule the right one?

Led to: nothing yet. Fable recommends keeping the tuning, and giving C and D a quick fall and then a held pitch; the author hasn't decided.

## The brief (FOR_FABLE.md)

````markdown
# Brief for Fable 5.2: sifters, is the drums' pitch rule the right one?

Written by Claude Opus 5.6 on 2027-01-01, for dois_71. Keep the session short and spend it on
compositional judgment, not on mechanics:
- everything you need is meant to be on this page; if you want more, read only section 9
  ("The sound") of `sifters/dois_series/dois_71/COMPOSITION.md`, and lines 102-147 of
  `serum.py` beside it;
- no subagents, no transcripts, no CONTEXT.md, READMEs, archive or earlier briefs
  (`HANDOFF_FABLE.md` has your background if this session has none);
- the numbers below are measured or computed, so you needn't redo them.

## The task: an evaluation and a proposal, nothing built

The author asked how the drums' tuning was chosen, and then whether you think it is the best
method. Answer that, and recommend **one** course: keep it, or one change. "Keep it" is a good
answer if it is the true one. Edit nothing in the repo, and stop once you have reported.

## Since your last report (28 December)

**dois_71: your toll, built.** C and D strike on every statement, repeating their last note on
a fast one. B 28-36 rose from -26.6 to -23.9 dBFS and is now the loudest section.

## What the author has heard

> **On the toll (does it build the climax, or nag?):** (not answered yet)
>
> **On the drums (do A and B, or C and D, sound like related pitches? Is it the pitch you
> notice, or the fall?):** (not answered yet)

Where a line is unanswered, nothing has been confirmed by ear. Say how each possible answer
would change your recommendation.

## The rule today

From October (Opus 5.5, for dois_44), before the piece had its present form. **A drum's pitch
is its voice's rate of strokes, raised by whole octaves**, and it is fixed: the notes move the
filter, not the pitch.

    pitch = 27 strokes / (40 steps x the voice's own step) x 2^octaves

| Voice | Its own step | Strokes a second, by the rule | Octaves | Pitch |
|---|---|---|---|---|
| A | 0.2083 s (8 units) | 3.24 | 4 | 51.84 Hz |
| B | 0.1302 s (5 units) | 5.18 | 4 | 82.94 Hz |
| C | a slow statement of A, 8.33 s | 0.081 | 9 | 41.47 Hz |
| D | a fast statement, 5.21 s | 0.130 | 9 | 66.36 Hz |

- **Intervals:** A to B is 5:8, the moduli; C to D the same; C is an octave below B; C to A
  and D to B are 4:5.
- **Other parts of the drum:** it rings over the voice's median gap (one of its own steps),
  and each stroke's pitch falls 13 semitones (8 + 5) over that same step.
- **Chosen, not derived:** the octaves (the author kept 4 to keep the drums low; C and D got 5
  more so they can be heard) and the tempo, 72 BPM, found by ear.

## What Opus found while preparing this

**1. The rule no longer describes what the voices play.** When it was made, each voice kept
one speed. Since dois_60 both voices play both speeds: slow statements on A's step, fast ones
on B's.

- A's drum matches its rhythm in its 27 slow statements. **B's matches only in its 13 fast
  ones:** for most of the piece B plays at the rate A's drum stands for.
- Over the whole piece A and B have the same rate: 1,080 strokes each in 292.7 s, 3.69 a
  second. So 5:8 is the ratio of the two *speeds*, and no longer of the two *voices*.
- C and D likewise: since the toll, each strikes 40 times in 292.7 s. By their real rate they
  would share one pitch.

**2. The pitch is hardly heard, because the stroke dies while it is still falling.** Measured
through Serum on the softest stroke of each drum (nearly a sine, so its pitch can be followed):

| Point in the step | Above the drum's pitch | Level, from the peak |
|---|---|---|
| 0.1 | +8.5 to +10 semitones | -3 to -6 dB |
| 0.3 | +4 to +5 | -9 to -13 dB |
| 0.5 | about +2 | -16 to -19 dB |
| 0.7 | under +1 | -24 to -27 dB |

- Averaged by energy, **each drum sounds about 8 semitones above its stated pitch** (8.1 to
  8.4 in all four). About 1% of its energy lies within a semitone of that pitch.
- With the fall turned off in the same preset, the average is the stated pitch to within 0.1
  semitone, so the fall is the cause.
- All four fall alike, so the intervals between them survive. What is lost is a settled pitch.
- Not measured: the three louder accents, whose FM makes a single pitch harder to follow.

## Courses to weigh

- **0. Keep it.** Read each drum as a fixed identity: A's is the slow speed heard as pitch and
  B's the fast, two instruments that share the work.
- **1. The drum follows the speed:** the slow pitch in slow statements, the fast pitch in fast
  ones. The change of speed becomes a change of pitch too. But A and B would then share a pitch
  whenever they share a speed, and C and D need the same answer. The author has so far
  wanted one patch for each voice throughout.
- **2. Keep the pitches, change the fall:** let it finish early and hold, so the pitch is
  heard. This is your parked "hold" (fall over one step of the source, then hold), which works
  for C and D. A and B ring for only one step, so they would need a shorter fall, derived from
  something.
- **3. Another derivation,** if you see one that fits the present form better with fewer chosen
  numbers.

## The questions

1. **Is the rule still justified,** now that both voices play both speeds? If it is, what is the
   honest one-sentence reason for it?
2. **Should the drums take part in the changes of speed,** given the author's wish for those
   changes to feel intentional and narrative? Or is a steady drum what makes them legible?
3. **Is the fall a flaw or the character of the drum?** If it should change, for which voices,
   and by what rule?
4. **C and D:** does nine octaves still mean "rhythm heard as pitch"? Is there a truer source
   for their pitch, or is a fixed relation to A and B reason enough?

## Report (then stop)

- The recommendation first, in plain words: one course, in one sentence if possible.
- The rule, exact enough to build, and what it does for another sieve.
- Predictions Opus can verify: each drum's pitch, the intervals, and what changes at the
  opening, the climax and the ending.
- What is chosen and what is derived, honestly.
- What the author should listen for, by clip, to decide whether it worked (A and B have 40
  clips each, C 8, D 5).
- About a page, written for the author: plain words, clips and not times.

## The author's principles (binding)

1. **Derive, don't choose.** Where something has to be chosen, name it, keep it minimal.
2. **Durations state the sieve's periodicity:** nothing padded or cut (4:53 stays).
3. **One accent pattern for all voices,** and no statement repeats another exactly.
4. **The engine is general:** only `config.py` names this piece; another sieve must recompute
   everything, including your rule (or refuse with a reason).
5. **Few voices, each with a structural reason:** four stays four.
6. **The drums stay low,** as the author chose.
7. **Check things as heard,** through Serum.
````

## Fable's report

Written for: the author (Opus builds from it). Nothing was built or edited.

## Recommendation

**Keep the tuning and keep the drums steady; change one thing: C and D are struck the way A and B are, a quick fall, and then hold their pitch through the statement.**

## Answers to the four questions

1. **Is the rule still justified?** Yes, with a new sentence: *the two drums are the piece's two speeds heard as pitch, so the 5:8 between them is the same 5:8 that separates a slow statement from a fast one.* A is the voice of 8 and B the voice of 5, and each carries its drum through both speeds. The rule's numbers stand; only its description ("the voice's rate") is out of date.
2. **Should the drums follow the speed?** No. A and B would become one drum whenever they share a speed, and would swap pitches in the climax relay. A change of speed reads as a change of speed only against an instrument that stays put.
3. **Is the fall a flaw?** In A and B it is the character: a stroke a fifth of a second long that falls all the way is a drum. In C and D it is a flaw. The same rule stretched over 5 to 8 seconds is a slow downward slide of 13 semitones on all 80 strokes. It is the only sustained pitch in the piece, it says nothing about the form, and it hides the derived pitch. At the toll it repeats a sinking gesture, where a toll wants a fixed pitch.
4. **C and D's pitch?** Keep it, stated without stroke counts: a shadow is its source one period (40 steps) slower, brought back up five octaves, so 32/40 = 4:5 below its source. That holds with or without the toll.

One thing to know about the tuning: with 8 and 5, the rule can only make octaves and pure major thirds. The four drums are a chain of thirds (D, then B with C an octave below, then A), which together is an augmented chord. It has no key, which suits a piece that never settles.

## The rule

- **A and B:** unchanged.
- **C and D:** each stroke falls 13 semitones over one step of its *source* (A's step for C, B's for D), then stays on its pitch. That is one fortieth of the stroke in both.
- **Unchanged:** ring, level, notes, accents, and the pitches themselves.
- **Another sieve:** the same computation; a sieve with no fall has nothing to hold.
- **Switch:** one config value, whose old setting gives dois_71's presets exactly.

## Predictions

- **Pitches and intervals:** A 51.84, B 82.94, C 41.47, D 66.36 Hz, as now.
- **As heard:** A and B still average about 8 semitones above their pitch. C and D should average under 1 semitone above, with most of their energy within a semitone (now 1%). I estimate about 0.7 semitones and 85–90% from Opus's table; this is not measured.
- **Opening:** after the strike of clip 1, C and D stay on a low minor sixth, the 5:8 heard as two held pitches for the first time.
- **Climax:** each toll is one pitch struck again, not one slide repeated: D five times (B 27–31), C five times (A 30–34), D four times (B 33–36).
- **Ending:** clips 38, 39 and 40 strike the same held sixth three times.
- **Level:** C's energy moves from around 66 Hz down to 41 Hz, so C will sound quieter on small speakers though its level should barely change. Measure and report; raise nothing without asking.

## Chosen and derived

- **Derived:** the fall time (the source's step) and the depth. There is no new number.
- **Chosen:** that a shadow borrows its source's strike rather than stretching it.
- **Lost:** today a shadow is its source slowed 40 times in every respect, and that symmetry goes. The slides go too, and the low register becomes a near-constant two-note ground.

## If the author answers the open lines

- **Drums, "I notice the fall" or "C and D don't sound related":** build this.
- **Drums, "the slide is what I like in C and D":** keep everything and change only the sentence in answer 1.
- **Drums, "A and B should sound pitched too":** try this first. Settling A and B would turn the drums into a bass line.
- **Toll, "it nags":** build this, since the repeated slide is the likeliest cause. If it still nags, the fault is the repeat itself.
- **Toll, "it builds":** still worth hearing, but check that the climax keeps its weight.

## What to listen for

1. **D 4 soloed, strokes 3–7, then C 7 with A 31–35:** is it one note struck again, and does it insist where before it sank?
2. **Clip 1, all four:** after the strike, do you hear two held low pitches, and do they sound related?
3. **C 1 on your usual speakers:** is C still there?
4. **C 1 and D 1 against dois_71:** do you miss the slides? If so, switch back, and "keep it" is the answer.
