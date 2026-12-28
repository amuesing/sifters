# Fable 5.2, 2026-11-30: a self-similar form from the sieve

Led to: dois_60: the form is the table. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2 — sifters dois_60: a self-similar form from the sieve

Written by Claude Opus 5.5 on 2026-11-30. The author pays for this session from limited
usage credits ($8/$40 per MTok); about $11 is left, and this session's budget is about
**$5**. Spend it on the design judgment, not on mechanics:
- read line ranges, not whole files, and never re-read;
- no subagents;
- keep command output short (`tail`, `grep`, counts);
- plain Python arithmetic in scratch is enough, so don't render through Serum.

## The task: proposals only

Design the large form of dois_60 and test it in scratch. Do not edit the repo: no file
in `sifters/`, no README/CONTEXT, no memory, no git, no `--install-serum`. Opus builds
whatever the author chooses. Stop once you have reported.

## Where things stand

**dois_59**, at `sifters/dois_series/dois_59`, committed a134016:
- **The voices:** A is the psappha sieve on sixteenths (40 steps, moduli 8 and 5). D is the
  same rhythm on a unit of 5/8 of A's step.
- **Parity:** in 25 s at 120 BPM, A states the sieve 5 times and D 8, ending together.
- **The turn** (your design): A's sieve turns 16 steps a pass, D's 25. No statement
  repeats.
- **Velocity:** the weather alone, 4 levels.
- **The Live Set:** a Session View clip per statement.

**Already decided for dois_60** (from your last report and the author's choices):
- **Sections:** the metabola chain (8,5) → (7,6) → (6,7) → (5,8), heard as A B A′, derived
  from the sieve's two moduli.
- **Accents:** the weather is re-derived per section.
- **One Serum patch per voice throughout.** The author edits the patches as a departure
  point.
- **In Live:** one scene row per section, one clip per statement.
- **Any-sieve rules:** your picks (even turn as a fallback; real moduli = gcd(written
  modulus, true period); skip chain steps with equal or factor-sharing moduli; sine
  frames when there is no FM pair; keep the one-modulus and weather refusals).
- **Tempo is derived:** one chosen number, the fastest step in the piece, sets it. The author
  has been playing at 72 BPM, where D's step is about 130 ms, so 130 ms is the working
  value. **The tempo may change through the piece.**
- **The drums are organized around the tempo:** a drum sits KIT_OCTAVES_UP = 4 octaves
  above its voice's attack rate. At 72 BPM that gives A 51.8 Hz and D 82.9 Hz (now 86.4 and
  138.2 at 120 BPM).

## What the author wants: Cage's micro-macrocosmic form

The author is influenced by John Cage, especially *Third Construction*. They want a
self-similar form, where the micro structure is reflected in the macro structure, built
from the sieve. It matters most for **time and tempo**: Cage fixed the structure in
durations first and then added content.

**Cage's practice:**
- **First Construction:** 16 units of 16 bars, phrased 4 3 2 3 4 at both scales.
- **Third Construction:** 24 × 24, with each player's proportion series a rotation of the
  others' (8 2 4 5 3 2 → 2 8 2 4 5 3 → …).

**The author's principle, in their words:** "different voices can occupy the same
durational unit at different times, for example, voice I can go 5,4,3,2,2,3,4,5 whereas
voice 2 can go 2,3,4,5,5,4,3,2. What matters is that each voice occupies the same overall
duration but can displace each other where each change actually occurs."

**Opus's starting point, for you to judge, improve on, or replace:**
- **The series:** split the sieve's 40 steps after each rest and you get 13 phrases that
  add up to 40:
  `3 3 2 2 6 3 3 3 2 4 2 2 5`.
- **The form:** 40 units, phrased by that series into 13 sections. The 27 units under a
  stroke sound and the 13 under a rest are silent, so the sieve is heard at the scale of the
  piece.
- **Displacement from the turn:** the sieve turned by A's turn (16) and by D's (25),
  re-split after rests, gives each voice its own ordering, still adding up to 40:
  - A: `1 | 2 4 2 2 5 3 3 2 2 6 3 3 | 2`
  - D: `1 | 3 3 3 2 4 2 2 5 3 3 2 2 | 5`

  The end pieces are one phrase split across the start, as in a turned clip.
- **Tempo, durations first:** each unit keeps its clock length, and a section whose sieve is 42
  steps (7,6) plays 42/40 faster to fit.

## The questions

1. **Each voice counts its own statements as units (the author's decision).** A's
   statement is 40 sixteenths and D's is 5/8 of that. In the time of A's 40 units D makes
   64, the small-scale 5:8 at the scale of the piece. So D's series must add up to 64,
   and Opus has no derived way to get it from the sieve.
   - What should D's large form be, derived from the sieve? For example, the sieve on its
     8 × 8, a series of A's scaled, or something from the moduli.
   - Alternatively, should each voice's form be N units of its own, with the two meeting
     at some larger parity? (A 40 units = 5 min 33 s at 72 BPM; D 40 units would end at
     about 3.5 min.)
   - Keep the author's rule: the same overall duration, different places of change.
2. **Displacement:** is the turned series above the right way to get each voice's ordering
   (Cage's rotation), or is there a better derivation? Retrograde, for example, or the
   rotation by the voice's own turn at the macro scale.
3. **What a silent unit is.** A rest at the macro scale could be:
   - a silent statement;
   - a statement played on another layer (the complement, or the weather alone);
   - left to the content.

   And what changes at a section boundary: the moduli (the metabola chain), the tempo, or
   both? How does the A B A′ chain lay into the 13 (or so) sections?
4. **Tempo through the piece.** Durations first: what sets each section's tempo, derived
   from the sieve? Cage held tempo inside a structure; the author allows it to change.
   Keep the 130 ms fastest step as a bound, or as the base?
5. **The drums against a changing tempo.** There is one patch per voice for the whole piece,
   so the drum can be organized around only one tempo. Opus suggests the base tempo, the
   one the 130 ms rule gives. Agree or propose otherwise, within one patch.
6. **Length.** Cage's Third Construction is about 15 minutes. Give the length of what you
   propose, and keep it workable. Every section is a scene row, with a clip per statement,
   and the template has 40 scene rows (live.py would have to add rows past that).

## Report (then stop)

- **The form you propose:** A's and D's series, where each voice's changes fall, what plays
  in each unit, the tempo per section, the drums' pitches, and the total length. A small
  table or text picture of the whole piece.
- **For each question:** your answer and the reason, from Cage's or Xenakis's practice
  where you can.
- **What the build touches,** in a few lines per file (the dois_59 engine: `compose.py`,
  `sieve.py`, `midi.py`, `live.py`, `check.py`, `config.py`).
- **Anything the author should decide** that we haven't asked.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis (and now
  Cage).
- A duration states the period; parity at the first convergence; one accent weather for
  all voices; nothing repeats identically.
- The engine is general; only config.py is specific (Principle VII).
- Few voices, each intentional; A and D only (ask before adding voices).
- Check as heard, through Serum, when something is built.
- Keep the kit low (KIT_OCTAVES_UP = 4). Pared outputs; Session View clips, one per
  statement.
- Don't read CONTEXT.md, the READMEs, the archive or old transcripts.
````

## What the author asked Fable (2026-11-30)

Read FOR_FABLE.md at the top of the repo and do what it asks: proposals only, tested in scratch, with no edits to the repo. I'm on limited credits, and this session has about $5. Stop once you've reported.

## Fable's report (2026-11-30)

**I propose a different answer to the 40-against-64 problem: both voices make 40 statements, and each voice changes speed through the piece.** This is arithmetic only; nothing was rendered or heard, and the repo is untouched.

## The form: the sieve's table

The psappha sieve is defined on its two moduli, so it can be laid out as a table of 8 rows by 5 columns, one cell per step: 27 strokes and 13 rests.

```
● ● ○ ● ○
● ● ● ● ○
● ○ ○ ○ ○
● ● ● ● ●
● ● ● ● ●
○ ○ ● ● ●
○ ● ● ● ●
○ ● ○ ● ○
```

- **Each cell is one statement of the sieve.** The statement enters the sieve at that cell's step, so each voice plays all 40 turns of the sieve, each once.
- **A stroke cell is played on sixteenths; a rest cell on the fast unit** (5/8 of a sixteenth, D's unit today).
- **A walks the table row by row and D column by column.** This is your displacement principle: the same 40 cells, so the same total duration, with the changes falling in different places.

| | A | D |
|---|---|---|
| Sections | 8 of 5 statements | 5 of 8 statements |
| Section lengths, in sixteenths | 170 155 185 170 200 200 140 185 | 275 260 305 275 290 |
| Total | 1,405 | 1,405 |

At 72 BPM the piece lasts **4 min 53 s**.

## Answers to the brief

1. **D's 64:** I found no derived series for it. Only 40 turns of the sieve exist, so 64 statements would have to repeat some. With each voice fixed on its own unit and 40 statements each, they end together only after 28 minutes and 520 clips.
2. **Displacement:** rows against columns is the turn itself at two levels. A turns the residues of 5 each statement and of 8 each section; D does the reverse.
3. **Silent units:** there are none. A rest at the large scale becomes a change of speed, not silence.
4. **Tempo:** one tempo for the piece, 72 BPM from your 130 ms rule. The tempo change is each voice moving between two speeds in the ratio 8:5.
5. **Drums:** I agree with Opus. A's drum sits on the sixteenth's rate (51.8 Hz), D's on the fast unit's (82.9 Hz).
6. **Workable:** 40 clips per track, exactly the template's 40 rows. Each track is one unbroken chain, so no "Jump" is needed, but rows on the two tracks don't line up in time.

**The A B A′ chain** would become four movements, each sieve with its own table: 4:53, 5:49, 5:49 and 4:59, about 21½ minutes. I'd build the first movement alone as dois_60.

## What it costs

- **D is no longer always the fast voice.** Both voices spend the same time on each speed, so the drums and the order of changes are what tell them apart.
- **The 5-against-8 is heard only part of the time:** the voices are at different speeds for 36% of the piece.
- **Unchecked:** whether every one of the 40 turns still reaches all four velocities.
- **Other sieves:** the table needs two moduli with no common factor. Any other sieve would play one cycle, as dois_59 does.

## What the build touches

- **`config.py`:** the fastest step, and a switch for the form.
- **`sieve.py`:** the table and each voice's order through it.
- **`compose.py`:** statements built from that order in place of passes to parity; the parity check becomes "equal totals".
- **`midi.py` and `live.py`:** statements of two lengths within one track.
- **`pitch.py`:** undo each statement's own turn.
- **`check.py`:** the table recomputed independently, and each statement verified.

## Decisions for you

1. **Is it right that D stops being the always-fast voice?** This is the main departure from the brief.
2. **Which way round?** Strokes on sixteenths (what I'd start with: easier to follow, 4:53), or strokes on the fast unit (4:09, and the voices differ in speed 51% of the time).
3. **The chain as later movements,** or all four now?

## Follow-up (2026-12-01)

The author: I would like to hear your changes and leave the decisions to you.

I've made the decisions and checked the open risk, but I haven't built anything, so there is nothing to hear yet. I'm Fable, and the build would likely cost more than the credits you have left. Opus can do it for free in this same chat.

## The decisions

1. **The form is the sieve's table.** Both voices play 40 statements, A walking the table by rows and D by columns. D is no longer always the fast voice.
2. **Strokes are played on sixteenths and rests on the fast unit.** I chose this way round because it is easier to follow, which is why you slowed the tempo in the first place. The piece lasts 4 min 53 s.
3. **dois_60 is the first movement only,** the sieve on 8 and 5. The other three sieves of the chain can follow later as movements, once you've heard this one.
4. **The tempo is 72 BPM,** derived from your 130 ms fastest step.
5. **The drums are tuned to the two units:** A at 51.8 Hz and D at 82.9 Hz.
6. **The Live Set is two unbroken chains of 40 clips,** one clip per statement. Rows on the two tracks won't line up in time.

## The risk I had left unchecked

All 40 turns of the sieve reach all four velocities, with at least two strokes on each. The accents stay as they are in dois_59.

## To hear it

1. Type `/model opus` here, in this chat. Opus will see all of this.
2. Tell it: "build dois_60 as Fable decided."

Opus then builds it, tests it, installs it in Serum and your dois Project, and measures it as heard.
