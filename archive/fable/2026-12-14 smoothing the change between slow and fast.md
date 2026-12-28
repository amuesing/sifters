# Fable 5.2, 2026-12-14: smoothing the change between slow and fast

Led to: dois_68: the graded seams. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2: sifters, smoothing the change between slow and fast

Written by Claude Opus 5.5 on 2026-12-14, for dois_67. The author pays for this session from
limited usage credits, so keep it to about **$5**. Spend it on compositional judgment, not
on mechanics:
- read `sifters/dois_series/dois_67/COMPOSITION.md` once, Part 1 and Part 2 §4 (the form)
  and §7 (the pitch) only;
- read code only in line ranges if you must (`sieve.py`'s `table_plans`, where a statement's
  step is set), and never re-read;
- no subagents;
- don't read the transcript, CONTEXT.md, the READMEs or the archive;
- plain Python arithmetic in scratch is enough. Every number below was measured by Opus,
  so you needn't recompute it.

## The task: an evaluation and a proposal, nothing built

Answer the questions below and recommend one thing to build. Do not edit the repo: no file
in `sifters/`, no README or CONTEXT, no memory, no git, no `--install-serum`. Opus builds
what the author chooses. Stop once you have reported.

## What happened since your last report (13 December)

**dois_67: your recommendation, built.** The forward arrangement alone, and the crossed
arrival (`PITCH_ORDER = 'crossed'`): a note of A's arrives when B begins the slow
statement on its cell, and B's when A does; a stroke plays its own note once arrived,
otherwise the newest arrival. Your predictions all held in the file: A's level falls 4
times (0:57, 2:03, 2:55, 4:15), B's 6 (0:36, 1:14, 2:25, 3:17, 3:47, 4:26); B holds
through A's fast run 1:14–1:43; the top note at 3:50 (A) and 4:12 (B); the whole melody
only in the last statement. The shadows' glides are unchanged; your "hold" (fall over
0.21 s, then hold) is not yet built.

**What the author says now** (their words): "one thing that i still am having a hard
time with is the sudden change from fast to slow elements in voices a and b. it feels a
bit jarring to me still even in both versions … i do like the concept of these changes,
but what can we do to smooth out these changes to make them feel less abrupt? I also
think that maybe having more overlap could also solve this. like if both voices dont
shift from fast to slow at the same time".

So the concept stays (slow where the sieve strikes, fast where it rests, the form as the
sieve again); what is in question is the **seam** between the two speeds.

## Measurements you can use

**The two speeds,** at 72 BPM, 480 ticks a quarter. In the piece's smallest unit (15
ticks) the slow step is **8** units and the fast **5**: the sieve's moduli.

| | step | statement (40 steps) |
|---|---|---|
| slow | 120 ticks, 0.208 s (a sixteenth) | 4,800 ticks, 8.33 s, a 40/16 bar |
| fast | 75 ticks, 0.130 s | 3,000 ticks, 5.21 s, a 25/16 bar |

At a switch the pulse changes at once by 1.6× (about +60% or −37.5%), on the barline,
from one stroke to the next. Each statement is one bar and one Live clip.

**Where each voice switches** in forward (↑ into fast, ↓ into slow):

```
A  0:17↑ 0:22↓ 0:30↑ 0:35↓ 1:09↑ 1:14↓ 1:22↑ 1:43↓ 3:06↑ 3:17↓ 3:42↑ 3:47↓ 4:20↑ 4:26↓ 4:34↑ 4:39↓ 4:48↑
B  0:42↑ 0:57↓ 1:14↑ 1:19↓ 1:36↑ 1:41↓ 1:58↑ 2:03↓ 2:11↑ 2:16↓ 2:50↑ 2:55↓ 3:12↑ 3:17↓ 3:59↑ 4:14↓ 4:48↑
```

- Slow and fast as statements: A `SSfSfSSSSfSffffSSSSSSSSSSffSSSfSSSSfSfSf`, B
  `SSSSSfffSSfSSfSSfSfSSSSfSSfSSSSSfffSSSSf`.
- **Fast runs, in statements:** A 1 1 1 4 2 1 1 1 1; B 3 1 1 1 1 1 1 3 1. So **most fast
  passages are a single statement: a 5.2 s burst with a jump on each side.**
- **Overlap already exists:** 17 switches each, and only 3 of the 34 fall at the same
  moment: 1:14 (A slows as B speeds up), 3:17 (both slow), 4:47.5 (both speed up, into the
  last statement). For comparison: backward 4 together, mixed 1, sieve 8.
- **A and B begin a statement together 18 times;** in lockstep 2:16–2:50 and 3:17–3:42.

**Constraints the engine keeps:**
- A and B end together (168,600 ticks, 4:53). Their totals are equal because they play
  the same 27 slow and 13 fast cells.
- Every statement is the sieve entered at its cell's step, all 40 different; the accents
  (the weather) lie the same way under every statement.
- The crossed arrival keys on the tick a partner's slow statement begins.
- Principle VII: the engine is general; any rule must work for another sieve of two
  coprime moduli, and recompute from the sieve.

**Ideas raised so far** (by Opus, untested; evaluate, don't assume):
1. **Graded unit:** at a switch, pass through the units between the moduli, 8 → 7 → 6 → 5
   (105 and 90 ticks), e.g. 5 steps at 7 and 5 at 6 over the first quarter of the new
   statement. The jump becomes steps of 12–17%. A change into fast adds 225 ticks, into slow
   removes 225; in forward both voices start slow and end fast (9 ↑ and 8 ↓ each), so both
   grow by 225 and still end together, but that isn't true of every arrangement or sieve.
   Related: the 8→7 / 5→6 metabola noted earlier as a possible next step.
2. **Overlap at the seam:** the outgoing speed carrying on briefly under the new one. Close
   to dois_65's "continuers" (each voice carried on at its slow step through its fast
   statements, a mensuration canon), which the author built and asked to revert, reason
   not given; only a lighter form would be worth proposing.
3. **More staggering:** little left to stagger in forward (3 of 34).

## Questions

1. **What makes the seam jarring?** The ratio (1.6×), its suddenness (on one barline),
   the brevity of the single fast statements (two jumps 5 s apart), the accents at the
   seam, or something else? Which of these does the author's "jarring" most likely name?
2. **The smoothing.** Of the ideas above, or one of your own, which is best? Derived from
   the sieve, not added from outside; Xenakis's own practice (metabolae, accelerandi such
   as *Persephassa*'s) and Cage's welcome as grounds. For the one you recommend: where the
   transition lies (end of the outgoing statement, start of the incoming, straddling the
   barline), how long, and how it is derived.
3. **Single fast statements.** Most fast passages are one statement long. Does your
   smoothing leave them still heard as fast, or does it soften them away? Should a lone
   fast statement be treated differently from a run?
4. **Lengths and the rest of the piece.** Does it keep A and B ending together, in forward
   and in general (a rule for any sieve)? What does it do to the crossed arrival (when does
   a note arrive if a slow statement begins graded?), to the shadows C and D (one stroke per
   slow statement), to the Live clips (a clip per statement) and to the bar meters?
5. **Order.** Build the smoothing before or after your shadows' "hold"? One change at a
   time.

## Report (then stop)

- Answers to 1–5, short.
- One recommendation, specified so Opus can build it without further choices, with the
  numbers it predicts (new lengths, where the voices end, what changes at 1:14, 3:17 and
  4:47).
- Any decision only the author can make, as a plain question.

## The author's principles (binding)

- Derive from the sieve; choose as little as possible, and say what is chosen.
- Few voices; a voice only as a structural consequence of the form. Ask before adding.
- Check as heard (through Serum), not only in the file.
- The engine is general; only `config.py` is specific.
- Outputs pared down: one starting point in Ableton.

## The author's listening notes (optional; add any before running)

- "so far i like the forward version" (13 December).
````

## What the author asked Fable (2026-12-14)

Read /Users/amuesing/Developer/sifters/FOR_FABLE.md and do what it asks.

## Fable's report (2026-12-14)

Nothing in the repo was touched; one scratch script produced the numbers below.

**Recommendation:** grade the seam. A group of 8 steps takes 8 sixteenths when slow and 5 when fast; at a switch it should pass through 7 and 6, straddling the barline. Every total stays as it is.

## 1. What makes the seam jarring

Mostly the suddenness and the brevity together.

- **The ratio:** 1.6× isn't heard as a subdivision of the old speed, and nothing prepares it. Stroke density jumps 60% from one stroke to the next.
- **The brevity:** 14 of the 18 fast passages are a single statement, so the ear gets a cut out and a cut back within 5 seconds.
- **Not the accents:** they restart at every barline, including the 22 per voice where the speed doesn't change, and those don't jar.
- **Not simultaneity:** only 3 of 34 switches coincide, so more staggering can't help.

## 2. The smoothing

The graded unit is the right idea, but placed so each seam is zero-sum:

- **Into fast:** the slow statement's last 8 steps at 105 ticks, then the fast statement's first 8 at 90.
- **Into slow:** the mirror, with the fast statement's last 8 at 90, then the slow statement's first 8 at 105.
- **Size of each change:** 12–17% instead of 60%, spread over 13 sixteenths (2.7 s).

**Derived:**
- **The stations** are the whole units between the moduli (7 and 6), which are also the next table in your planned chain.
- **The mirror** is what makes each seam zero-sum: the slow side gives up one sixteenth and the fast side gains it.
- **The count of 8** is the smallest group that keeps every bar a whole number of sixteenths.

**Chosen:** only that the seam is graded at all.

**Why not overlap:** the old speed carrying on under the new one adds strokes exactly where density already jumps. As separate voices it is dois_65 again.

## 3. Single fast statements

They stay fast: 24 of the 40 steps run at full speed (3.1 s), with 8 graded steps at each end. A lone fast statement becomes an arch of 27 sixteenths (5.6 s) instead of a 5.2 s insert. Lone statements and runs are treated the same.

## 4. Lengths and the rest of the piece

- **Ending:** A and B still end together at 168,600 ticks (4:52.7), in any arrangement and for any sieve, because each seam is zero-sum.
- **Bars, in sixteenths:** fast 25, 26 or 27; slow 40, 39 or 38. All are displayable meters.

| | 25 | 26 | 27 | 38 | 39 | 40 |
|---|---|---|---|---|---|---|
| A | 2 | 5 | 6 | 4 | 9 | 14 |
| B | 2 | 5 | 6 | 1 | 15 | 11 |

- **Barlines:** a switch into fast falls one sixteenth earlier, and into slow one later. Barlines without a switch don't move.
- **Crossed arrival:** unchanged rule. A note arrives at the tick the partner's slow statement begins, wherever that barline now falls.
- **Shadows:** one stroke per slow statement, from its new start for its new length.
- **Clips:** still one per statement.

**At the three coincident switches:**

| Was | Now |
|---|---|
| 1:14.0, A slows as B speeds up | B's bar begins at 1:13.8 and A's at 1:14.2; the two cross speeds gradually |
| 3:16.9, both slow | Both begin at 3:17.1 and slow together into the lockstep |
| 4:47.5, both speed up | Both begin the last statement at 4:47.3, accelerating together; it is 26 sixteenths |

**The cost:** exact simultaneous starts fall from 18 to 11. Seven become one or two sixteenths apart: 0:16.5, 1:13.8, 2:16.5, 2:49.6, 3:11.5, 3:41.7 and 4:39.2. At 2:16.5 and 4:39.2 that turns a joint strike of C and D into a flam of 0.21 s. The lockstep passages recover on their next barline.

## 5. Order

Build the smoothing first, since it is what you're hearing now, then the shadows' hold. The grading adds a reason for the hold: slow statements now last 38 to 40 sixteenths, so a glide timed in the preset no longer spans every one.

## For Opus

- **Switch:** one setting in `config.py`, with dois_67 reproduced note for note when it is off.
- **Where:** `table_plans` in `sieve.py`, at each barline of a voice where the speed changes, as specified in section 2.
- **General rule, for moduli m1 > m2:**
  - the unit is the slow step divided by m1;
  - the stations are the whole units between the moduli, mirrored about the barline, each held for m1 steps;
  - with a middle station, it goes on both sides;
  - no grading when the moduli differ by 1;
  - refuse if the stations don't fit in half a statement.
- **Unchanged:** the sieve entry, the 40 steps, the accents by position, the notes, the presets.
- **Tests:** the totals, the bar counts above, the 11 exact meetings, and these seam times:
  - A: 0:16.5↑ 0:22.1↓ 0:30.0↑ 0:35.6↓ 1:08.5↑ 1:14.2↓ 1:22.1↑ 1:43.3↓ 3:06.2↑ 3:17.1↓ 3:41.7↑ 3:47.3↓ 4:20.2↑ 4:25.8↓ 4:33.8↑ 4:39.4↓ 4:47.3↑
  - B: 0:41.5↑ 0:57.5↓ 1:13.8↑ 1:19.4↓ 1:35.6↑ 1:41.2↓ 1:57.5↑ 2:03.1↓ 2:11.0↑ 2:16.7↓ 2:49.6↑ 2:55.2↓ 3:11.5↑ 3:17.1↓ 3:58.3↑ 4:14.4↓ 4:47.3↑
- **As heard:** render through Serum and listen to 0:08–0:36 and 4:20–4:53, where A alternates and the speed should now undulate.

## For you to decide

Seven starts that were exactly together become a sixteenth or two apart, including the two flams between C and D. Is that welcome, as the voices no longer shifting at the same instant, or do you want those meetings kept exact? I would accept it.
