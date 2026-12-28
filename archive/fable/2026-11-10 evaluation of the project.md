# Fable 5.2, 2026-11-10: evaluation of the project

Led to: dois_56: the fixes. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## What the author asked Fable (2026-11-10)

okay using fable i want you to evaluate this project and everything that we've done so far. what improvements can be made? what suggestions do you have? is there any way that we can meet my principles as described in the read me and context files ?

## Fable's report (2026-11-10)

I have what I need. Here is the evaluation.

## Verdict

The project does what it set out to do: one sieve produces rhythm, polyrhythm, accents, velocity, length, pitch, timbre and an instrument, and every claim about the output is verified by code that recomputes it another way. The weak points are not in the derivation chain. They are one musical defect I introduced in dois_54, one principle whose wording no longer matches the practice, a repository that doesn't live by Principle VII, and five versions of work that exist only on this machine.

## The principles, as they stand

- **I. A duration states the period.** Held in the extended sense of II and IV: each voice's full period, rhythm plus moving accent, is exactly 24,000 ticks. But the README still says "equal track lengths are not a goal" (2026-08-31), while II–IV make equal length the definition of the piece. The reconciliation exists in CONTEXT; the README's wording should carry it. As written, a reader meets a contradiction.
- **II. Parity at the first convergence.** Held. 24,000 ticks, brute-forced.
- **III. One weather; nothing repeats identically.** The weather is one field, with the forced break (one span modulus per grid) that CONTEXT proves is unavoidable. As heard, A, B and C are strong: their closest two passes differ at 24 of 27 strokes (A) and 12 of 13 (B, C), counting velocity and key together. **D fails this as heard.** Its passes 6, 7 and 8 play exactly the notes of passes 1, 2 and 3; only the velocities differ (14 of 27). The cause is mine: in dois_54 D reads A's walk by stroke number, and A has 135 strokes to D's 216, so the reading wraps. Velocity keeps the letter of the principle; the ear hears the melodic line return. The fix is small: D walks its own walk on A's scale (its own 216 notes, its own seed), or reads A's degree at the same moment in time instead of the same stroke number. I'd choose the first; it keeps D's pitch as independent of A's as its rhythm is bound to it. This is a dois_56 change, and it changes D's notes only.
- **IV. The span is exactly as long as parity needs.** Held, and there is a fact worth knowing: the span moduli 25 and 64 are 5² and 8². Because D's unit is 5/8, A must pass 5 times and D 8, and the period 40 already holds one 5 and one 8, so the smallest modulus that reaches parity is each modulus squared. With the 4:3 of dois_53 they were 32 and 3, numbers the sieve never contained. The span accent now comes from the sieve too, which the README doesn't yet say.
- **VII. The engine is general.** Held by the code (other sieves render end to end) and contradicted by the repository: 55 copies of the engine, one per version, 254 MB in `archive/`, and a test suite with 123 piece-specific lines, so each musical change edits a dozen tests. CONTEXT already names the better pattern (dois_45: "a second piece is a settings overlay, not an engine copy"). I'd apply it to versions too: one engine, versions as `config.py` plus outputs, history in git. Your per-version convention made sense while the engine itself changed every week; it changes rarely now.

## What I'd do first, in order

1. **Push.** Five commits (dois_47 to dois_50) have not reached GitHub since 2026-10-22, and dois_51 to dois_55 are not committed at all. Everything since the filter, the random walk and Psappha's lines is on one disk.
2. **Fix D's pitch** as above.
3. **Confirm the Live Set plays in Live.** The follow-action timing rests on Live's manual, not on a run. Launch scene 1 and listen for D's 8 clips to run through and stop at 50 beats.
4. **Restate Principle I** in the top README so it says what II–IV made true.

## As heard: two things to listen for

- **B is the bass voice and the quietest.** 24 of its 65 strokes (37%) fall at velocity 1, the softest frame, which for B is a sine two octaves above its drum, at 0.35 of full level. The rule "rarer combinations louder" gives the complement the common, unaccented state. It is derived and consistent, but it means the lowest voice is mostly faint and mostly not low. A is at velocity 1 for 9% of its strokes, C 5%, D 7%.
- **Density.** 19 strokes a second across the four voices (A 5.4, B 2.6, C 2.6, D 8.6), with A and B filling every sixteenth between them and D on its own grid in the gaps. The polyrhythm is present structurally; whether it reads as 8:5 or as a continuous texture is for your ear. If it blurs, the tempo and the drums' decays are the chosen numbers that would open it.

## Suggestions beyond fixes

- **The second section is one config change.** Xenakis's metabola at pulse 40 (moduli 8→7, 5→6) is the sequential continuation the engine already supports: a 42-step period, D's unit 6/7, a new parity, everything recomputed. It would answer "what happens after 25 seconds" with the sieve's own move rather than with arrangement.
- **Per-voice meters in the MIDI file.** The file gives every track 25/16, D's statement, so A's bars cross its own passes; the Live clips now carry 40/16 and 25/16 correctly. The file should agree with the set.
- **Separate the engine's tests from the piece's pins.** One snapshot file of the piece's numbers; engine tests that render generic sieves. Then a musical change touches one file.
- **Prune CONTEXT.md.** 3,719 lines, with instructions at line 2,309 that describe a Max for Live target and a "commit and push after updating" rule nobody follows. A current-state section of a page, and the history in an archive file, would make it readable again.
- **One untested path:** `scenes_for` adds scenes when a voice has more than 40 passes. Nothing exercises it.
- `check.py` is 1,246 lines with six functions over 60 lines; it is thorough, and it is where new contributors (or a future me) will slow down.

## Can the principles be met?

Yes, with the fix to D, and with one thing you should decide knowingly: the "one weather" break is real and permanent. Different units need different span moduli, and the proof in CONTEXT holds. What changed in dois_54 is that the break is now more elegant than before: the two span moduli are the sieve's own moduli squared, so the exception is itself derived from the sieve. If you accept that, every principle is met in the music; if "one weather" must mean one modulus, then two basic units can't coexist with parity, and the polyrhythm is what would have to go.

Tell me if you want dois_56 to fix D, and whether to commit and push what's here first.
