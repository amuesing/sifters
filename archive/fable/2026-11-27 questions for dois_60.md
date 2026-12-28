# Fable 5.2, 2026-11-27: questions for dois_60

Led to: any-sieve rules decided. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2 — sifters, the questions for dois_60

Written by Claude Opus 5.5 on 2026-11-27. The author pays for this session from limited
usage credits ($8/$40 per MTok); this session's budget is about **$5**. Spend it on the
judgment, not on mechanics: read line ranges, not whole files; never re-read; no
subagents; keep command output short (`tail`, `grep`, counts).

## The task: proposals only

The author wants **your view, tested in scratch, before anything is built**. Do not
edit the repo: no file in `sifters/`, no README/CONTEXT, no memory, no git, no
`--install-serum`. Work in your scratchpad (copy dois_59 there if you need to run it).
Stop once you have reported (see "Report").

There are two questions. The author has already decided the first one's musical
shape; the second is open.

## Where things stand (dois_59, committed a134016)

- Two voices: **A** is the psappha sieve on sixteenths (40 steps, moduli 8 and 5); **D** is the
  same rhythm on a unit of 5/8 of A's step. A states it 5 times and D 8 times, and they end
  together at 25 s (parity).
- **The turn** (built by you in an earlier session): on pass k the residues of the
  modulus equal to the pass count move up by k. That is a rotation, and it closes
  exactly at parity: A turns 16 steps a pass, D 25. A pass count with no closing turn is
  refused (`sieve.turn_shift` 179; the checker's own `check.expected_turn` 209).
- **Velocity is the weather alone**: 8@1|8@3|8@4|8@6 and 5@1|5@3, 4 states (1, 43, 85,
  127), 4 FM frames per table.
- **Voice kinds:** a sieve, or `'relationship': 'unit'` with a named duration,
  `step_ticks` or `'moduli'`.
- **Tests:** 142 pass in about 40 s.
- **The Live Set:** a track per voice; in Session View a clip per pass, chained by follow
  actions.

## Question 1: sections (decided in shape; how to build it?)

The author's decisions, 2026-11-26:

1. **The whole metabola chain as A B A′:**
   - A = (8,5)
   - B = (7,6) then (6,7)
   - A′ = (5,8)

   Each section is the psappha formula with the moduli substituted, residues taken mod
   the new modulus. Only (8,5) → (7,6) is Xenakis's own.
2. **One Serum patch per voice, throughout.** The patches are the author's departure
   point, and they will edit them as the track develops. So don't re-derive kit, tables
   or presets per section. Section A's stay for all four.
3. **One scene per section, one clip per pass per voice**, so the author can see which
   statement of which sieve is playing. Launching scene 1 plays the whole piece.

Opus tested the sections in scratch with the dois_59 engine unchanged, and every
check passed:

| Moduli | Strokes / layer | Length | Passes | Turn per pass | Weather |
|---|---|---|---|---|---|
| (8,5) | 27/40 | 25 s | A5 D8 | 16, 25 | 8@1\|3\|4\|6, 5@1\|3 |
| (7,6) | 27/42 | 31.5 s | A6 D7 | 7, 36 | 7@1\|3\|4, 6@0\|1\|3 |
| (6,7) | 27/42 | 31.5 s | A6 D7 | 7, 36 | 7@0\|2\|3, 6@0\|3\|4 |
| (5,8) | 29/40 | 25 s | A5 D8 | 16, 25 | 8@0\|1\|2\|3, 5@3\|4 |

The four sections total 113 s. In section B, D's step is 6/7 of A's, so one MIDI resolution must serve all
sections (3,360 PPQ; `midi.ticks_per_quarter` 142).

**What we want from you:**
- How would you build this with the engine staying general (Principle VII: only
  config.py names the piece)?
- Is "a chain rule derived from the sieve" or "a list of sections in config" the more
  honest form?
- What is per section (weather, velocities, walk) and what is shared (patches)?
- Should the weather be re-derived per section, as in the table, or held from A?
- Where does it touch `compose.main` 338, `live.scenes_for` 154 / `session_clips` 183 /
  `write_live_set` 270, `midi.py`, and `check.py`?

Give a plan and its cost to build. Don't build it.

## Question 2: any sieve (open; the author wants your view before choosing)

To try another sieve, the author edits one string in config.py. The engine works out
everything else, but some sieves are refused. Opus found three such cases in scratch:

| Sieve | Refused because | Where |
|---|---|---|
| `(9@0\|9@4)&(4@1\|4@3)\|9@7`-like, 9 × 4 | Its true period is 18, not 36 (4@1\|4@3 is really 2@1), so A has 4 passes and no turn closes | `sieve.true_period` 71, `compose.derive_note_layers` 85, `turn_shift` |
| a 6 × 4 sieve | A has 2 passes on a 12-step layer; no FM pair with coprime numbers (dois_58 failed it at the tables too) | `turn_shift`; `wavetable.py` 139 |
| `8@0\|8@3\|8@5` | One modulus, so `'moduli'` has nothing to set D's speed against | `midi.moduli_unit` 121, raise at 133 |

Three sieves rendered fine:
- `(7@0|7@2|7@3)&(3@1|3@2)|7@5`
- `(11@0|11@3|11@4)&(2@1)|11@8`
- `(13@0|13@5)&(5@0|5@2)|13@9|5@4`

Opus's options, for you to judge, improve on, or replace:

1. **When no turn closes:**
   - (a) an even turn, rotating by the period ÷ passes each pass. It always closes at
     parity and its passes are always distinct, but it isn't a metabola of one modulus's
     indices.
   - (b) keep refusing.
   - (c) something better from the sieve.
2. **When the true period is shorter than the moduli say:**
   - (a) use the sieve's real moduli (9 and 2 for the example above). D's speed and the
     weather then follow from those. Opus's leaning.
   - (b) stretch each statement to the written LCM (36), so each clip holds the 18-step
     pattern twice under different accents.
   - (c) keep refusing.
3. **The chain for other moduli** (only matters once Question 1 is general). The rule
   "larger down one, smaller up one" can land on moduli that are equal (7,5 → 6,6) or
   share a factor (11,4 → 10,5 → 9,6), where the turn and the two speeds fail.
   - (a) skip those steps. Opus's leaning: psappha's chain is untouched.
   - (b) move one modulus at a time.
   - (c) a unison section at equal moduli, as the form's hinge.
4. **No FM pair:** a plain sine for that frame, as the first frame already is. The author
   edits the patches anyway.
5. **Keep refusing** one-modulus sieves (no second modulus to give D's speed) and
   weather that can't give every voice every velocity. Agree or not.

For each, say what you'd do and why, from Xenakis's practice where you can. Test your
picks on the six sieves above in scratch.

## Commands (from a scratch copy of `sifters/dois_series/dois_59`)

```
.venv/bin/python -B compose.py 2>&1 | tail -30     # render and verify
```

## Report (then stop)

- **Question 1:** the plan, file by file, in a few lines each; your answers to the
  questions above; an estimate of the build's cost in credits.
- **Question 2:** your pick for each of the 5 points, the reason, and what your scratch
  tests showed (sieves now rendering, refusals left).
- Anything the author should decide that we haven't asked.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis.
- A duration states the period (basic unit + LCM of moduli); parity at the first
  convergence; one accent weather for all voices; nothing repeats identically.
- The engine is general; only config.py is specific (Principle VII).
- Few voices, each intentional; A and D only (ask before adding voices).
- Check as heard, through Serum, not only in the MIDI.
- Keep the kit low (KIT_OCTAVES_UP = 4). Pared outputs; Session View clips, one per pass.
- Don't read CONTEXT.md, the READMEs, the archive or old transcripts.
````

## What the author asked Fable (2026-11-27)

Read FOR_FABLE.md at the top of the repo and do what it asks: proposals only, tested in scratch, with no edits to the repo. I'm on limited credits, and this session has about $5. Stop once you've reported.

## Fable's report (2026-11-27)

Both questions have workable answers, tested in a scratch copy. The repo is untouched.

- **Any sieve:** two small rule changes let the refused two-modulus sieves through the rhythm, weather and MIDI stages without changing your piece. One of Opus's options is ruled out by your own principles.
- **Sections:** the plan is straightforward, and I'd let Opus build it.

## Question 2: any sieve

| Point | My pick | Why |
|---|---|---|
| 1. No turn closes | The even turn, as a fallback only | It is still a turn of one modulus: A holds the larger modulus's residues and moves the smaller's, and D does the reverse. |
| 2. Pattern repeats early | Use the sieve's real moduli | Stretching to the written length cannot work (see below). |
| 3. Chain steps | Skip only equal moduli | Steps that share a factor render, but as very short sections. |
| 4. No FM pair | Sine frames, with a printed notice | Not built or tested. In a sectioned piece the patches come from the first section, so it rarely arises. |
| 5. One modulus; weather that can't cover | Keep refusing | Agreed with Opus on both. |

- **Point 1:** for psappha the even turn would give the same five and eight statements in a different order. As a fallback it leaves your piece exactly as it is: A still turns 16 steps and D 25.
- **Point 2:** the real moduli are each written modulus's common factor with the true period, so 9 and 4 become 9 and 2. Stretching fails because every turn that closes in four passes of 36 steps repeats a pass exactly, rhythm and accents both. That breaks "nothing repeats identically".
- **Point 3:** with points 1 and 2 in place, psappha's formula on (10,5) lasts 1.25 s and on (9,6) 4.5 s. On (6,6) it collapses to a single modulus and is refused.

### What the scratch tests showed

| Sieve | Before | With my picks |
|---|---|---|
| psappha, and the three that already rendered | render | unchanged, all checks pass |
| 9 × 4 | refused | rhythm, weather and MIDI are made: A 2 passes, D 9, 4.5 s |
| 6 × 4 | refused | all checks pass (A turns 6, D turns 4, 3 s), then stops at the tables |
| one modulus | refused | still refused, by design |

- **9 × 4:** the independent checker still flags two problems, because it reads the written moduli its own way and I did not patch that side. It needs the same rule, written independently.
- **6 × 4:** a layer this short reaches too few harmonics for an FM pair, which is point 4.

## Question 1: the sections

**My answers to the brief's questions:**
- **Rule or list:** a rule. Config says `SECTIONS = 'exchange'` and the engine works the chain out from the sieve's two moduli. A B A′ is then the chain's own symmetry, not something written down. A sieve without exactly two real moduli plays one section.
- **Weather:** re-derived per section. It cannot be held from A: A's accents sit on 8 and 5, which don't divide a 42-step layer, so they would drift under it.
- **Per section:** the sieve, its layer, D's unit, the passes and turn, the weather, which accent state earns which velocity, the scale and the walk.
- **Shared:** the four velocity values (1, 43, 85, 127 in every sieve I ran), the tables, presets, drum pitches and root keys from section A, the tempo, the seed and one MIDI resolution.

**The plan, file by file:**
- **`config.py`:** one new setting, `SECTIONS`.
- **`sieve.py`:** two small functions, one that restates a formula on other moduli and one that derives the chain. The two rule changes from Question 2 also go here.
- **`compose.py`:** what `main` does for one sieve becomes a function run once per section. The sections are then laid end to end, and tables and presets come from the first only.
- **`midi.py`:** the resolution is found across all sections before writing, and each track changes meter at each section.
- **`pitch.py`:** the root keys are held from section A, and each section's scale is read upward from them.
- **`live.py`:** each section starts on its own named scene row, with one clip per pass below it (30 rows in all; the template has 40).
- **`check.py`:** verifies each section in its own window of the file, with its own versions of the chain and the real-moduli rule. This is the largest part.

**One build risk, in the Live Set:** A has fewer clips than D in each section, so A's last clip must jump to the next section's row. Your Live 12.4.6 sets already carry the jump field, but the code for the "Jump" action needs confirming from a set saved in Live. If that fails, the fallback is unbroken chains where rows no longer line up with sections.

**Cost:** about $8–12 on Fable in a new chat, which is most of what's left. I'd have Opus build it for no credits: the rules are settled and the rest is plumbing.

## Decisions for you

1. **Short sections:** keep chain steps that share a factor (1.25 s and 4.5 s in my test), or skip them too? Psappha's chain has none, so this only matters for other sieves.
2. **Moduli far apart make D very fast.** On 9 and 2, D's step is about 28 ms, closer to a roll than a rhythm. This is already true today for the 11 × 2 sieve. Is that acceptable, or should the engine warn?
3. **The Live layout:** aligned section rows (needs the jump check) or unbroken chains?
4. **Who builds:** Opus, as I suggest, or Fable?

The scratch copy and its runner are in `/private/tmp/claude-501/-Users-amuesing-Developer-sifters/bd97a6c7-e90d-4dce-a488-d34529a80420/scratchpad/` (`d60/` and `run.sh`); a reboot clears them. The brief told me not to write memory, so Opus should record these picks.
