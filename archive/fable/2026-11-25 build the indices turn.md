# Fable 5.2, 2026-11-25: build the indices turn

Led to: dois_59, built by Fable. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## The brief (FOR_FABLE.md, as Fable read it)

````markdown
# Brief for Fable 5.2 — sifters dois_59: build "the indices turn"

Written by Claude Opus 5.5 on 2026-11-25. The author pays for this session from limited
usage credits ($8/$40 per MTok); this session's budget is about $8. Spend it on the
engine change and the judgment calls below, not on mechanics: read line ranges, not
whole files; never re-read; no subagents; keep command output short (`tail`, `grep`,
counts). Opus does the tests, docs, memory and commits afterwards, on the author's plan.

## The task

In a session on 2026-11-24 you proposed three variations; the author chose the first,
**the indices turn**, as you proposed it: the moving accent goes, because the turn does
its job. The author's rule for that job (2026-11-26): it must be "exactly the required
length required for all voices to achieve parity". The turn meets it: each voice's cycle
of turns closes exactly at parity. Build it in `sifters/dois_series/dois_59`, which Opus forked from
dois_58 (TITLE is set, outputs re-rendered, `.venv` made, all 194 tests pass). Edit only
the engine and `config.py` there. Do not touch dois_58, the archive, any `(gpt)` folder,
README.md, CONTEXT.md, memory or git, and don't run `--install-serum`.

Stop when the render verifies and you have reported (see "Report").

## The design (your proposal, as tested)

- **The turn.** On pass k (0-based) a voice plays its sieve with the residues of ONE
  modulus moved up by k. Because the moduli are coprime this is a rotation of the whole
  layer: for psappha, 5-residues +1 = `np.roll(layer, 16)`, 8-residues +1 =
  `np.roll(layer, 25)` (the CRT shift: ≡ 1 mod the turned modulus, ≡ 0 mod the others).
  A makes 5 passes and turns on 5; D makes 8 and turns on 8. Both are home at parity
  (25 s). Which modulus turns is forced by the pass count, not chosen.
- **Velocity = the weather alone.** The moving (span) accent and its residue search go.
  Two weather accents (8@1|8@3|8@4|8@6, 5@1|5@3, which the unfiltered derivation also
  gives) make 4 states; the shared table becomes 1, 43, 85, 127, and the wavetables 4
  frames. Every pass of both voices meets all 4. Every accent is then a sieve on the
  moduli, with no search: the author asked for velocity "logical and programmatic, in
  line with xenakis's approach to rhythm".
- **Measured in scratch (sieve arithmetic only):** all 5 of A's and 8 of D's passes
  distinct (14–16 and 14–26 of 40 steps differ); one figure (same necklace); gaps 1 and 2
  plus a 3 at three pass joins; 351 strokes, 332 onsets, 19 together (dois_58: 336, 15).
  Weather totals over all passes, states 0/1/2/3: A 27/54/18/36, D 56/56/52/52; the
  accents on the figure's 27 strokes change between passes at 9–23 (A) and 5–27 (D).

## Judgment calls for you (decide, and say what you decided)

Since the fork, Opus has simplified the engine at the author's request (2026-11-26): a
voice is now only a sieve of its own or another voice's rhythm on a unit of its own
(`'relationship': 'unit'`). The complement, shift, retrograde, augmentation,
intersection, union and Euclid's 'remainders' are gone, with their tests; the render is
note-for-note and byte-for-byte what it was, and 152 tests pass.

1. **Principle VII, other sieves and voices.** The engine must stay general: another
   sieve, other grids, a third voice (the tests render a sieve in 7 and 5, a sieve in
   three moduli, and an `E_VOICE`, A's rhythm on eighths). A voice making P passes turns
   the modulus equal to P. Decide what happens when no modulus equals P (P = 1 needs no
   turn; E on eighths beside A and D makes a pass count that is not a modulus). Options:
   refuse with a clear message, or a general rule you can justify from the sieve. Don't
   invent a hand-picked one.
2. **A 'unit' voice turns by its own pass count** (D: 8 passes, modulus 8), not its
   source's. Confirm.
3. **Pitch.** The scale is the sieve read in semitones. `pitch.degrees` (line 96) takes a
   voice's notes as `step % period`; with the turn, step i of pass k comes from sieve
   step i − shift(k), so it must undo the turn or the scale stops being the sieve's 27
   notes (same in `check.walk_notes`, 388). The walk itself is unchanged. If seed 3 now
   fails the walk criteria in config.py's comment (lines 82–95), report it; don't
   re-choose the seed.
4. **Principles I and IV.** I: a voice now lasts its passes × layer, because the turn
   needs that many passes to come home and no more. IV (the moving accent's length)
   becomes the turn's: it must close exactly at parity. Make the code's checks say what
   is true (`derive_weather`'s coverage counts a span bit: `full = 2 << len(labels)`);
   remove `span.py`, `SPAN_RESIDUES` and `--suggest-span` if nothing needs them. Opus
   rewrites the prose.

## Where the code is (dois_59; line numbers as forked)

| What | Where |
|---|---|
| the rhythm across the span (tiles one pass) | `sieve.py` 298–304 `voice_rhythm`; `tile_to` 263; `RELATIONSHIPS` 170 |
| the accents and velocity | `accents.py`: `derive_weather` 91 (its `full = 2 << len(labels)` counts the span bit), `states_reachable` 84, `span_accent`/`required_modulus`/`grid_modulus` 26–62, 159; `shared_velocity_levels` 220 |
| the span residue search | `span.py` (whole file; remove it if nothing needs it) |
| where it is all wired | `compose.py`: imports 26–31, `OPTIONS`/`--suggest-span` 8, 44, `state_ceilings` 161, `accent_field` 187, `span_residues` 203, `prepare_accents` 231, `identical_passes`/`report_span_suggestion`/`require_distinct_passes` 257–282, `main` 447 |
| config | `config.py`: WEATHER/SPAN_RESIDUES 41–58 (drop SPAN_RESIDUES), the pitch note 83–96 |
| pitch | `pitch.py`: `source_step` 55, `read_back` 135, `degrees` 150 |
| the independent checks | `check.py`: `check_derivations` 160, `check_weather_*` 229–266, `check_no_absolute_repetition` 267, the per-pass layer check ~331, `expected_velocity_table`/`expected_accent_weights`/`check_every_velocity` 369–425, `origin`/`heard_from`/`expected_degrees` 432–526. check.py recomputes everything its own way; keep it independent of compose.py. |
| wavetables and presets | frames follow the velocities played (`compose.played_velocities` 366); with 4 velocities expect 4 frames; Serum shares frames evenly (1–31, 32–63, 64–95, 96–127), so 1, 43, 85, 127 each get their own. Check as heard that the four stay distinct, dull to bright |

## Commands (from `sifters/dois_series/dois_59`)

```
.venv/bin/python -B compose.py 2>&1 | tail -30              # render and verify (writes dois_59's outputs)
.venv/bin/python -B -m unittest discover -s tests 2>&1 | grep -E "^(Ran|OK|FAILED)|^(ERROR|FAIL):"   # ~80 s
/Users/amuesing/Developer/sifters/tools/.venv/bin/python -B /Users/amuesing/Developer/sifters/tools/hear.py .   # through Serum, ~10 s
```

Before your change hear.py reads A −11.6, D −11.7, mix −9.8 dBFS at 0 dB (dois_58).

## Report (then stop)

- What you changed, file by file, in a few lines each; the four judgment calls and why.
- The render's own summary: strokes, onsets, together, distinct passes, velocity table,
  frames, length.
- hear.py's peaks, against −11.6 / −11.7 / −9.8.
- The test run: which tests fail, each marked "expected (tests the old design)" or "looks
  like a regression". Don't edit tests; Opus will.

## The author's principles (binding)

- Derive from the sieve; don't hand-pick. Relationships idiomatic to Xenakis.
- A duration states the period; parity at the first convergence; one accent weather for
  all voices; nothing repeats identically.
- Few voices, each intentional; A and D only (ask before adding voices).
- Check as heard, through Serum, not only in the MIDI.
- Keep the kit low (KIT_OCTAVES_UP = 4). Pared outputs; Session View clips, one per pass.
- Don't read CONTEXT.md, the READMEs, the archive or old transcripts.
````

## What the author asked Fable (2026-11-26)

Read FOR_FABLE.md at the top of the repo and do what it asks: build "the indices turn" in dois_59, the proposal you made and I chose, with the moving accent removed because the turn does its job. Make the four judgment calls it lists and tell me what you decided. Change only the engine and config.py in dois_59: don't touch tests, docs, memory or git, and don't install anything. I'm on limited credits and this session has about $8, so work economically, don't use subagents, and stop once you've reported.

## Fable's report (2026-11-26)

**The indices turn is built in dois_59; it renders and passes the engine's own verification, but it has not been heard through Serum.** `hear.py` returned silence because dois_59's tables aren't installed in Serum, and I was told not to install. 47 of the 152 tests now fail, all because they test the old design.

## The render

| | dois_59 | dois_58 |
|---|---|---|
| Strokes | 351 (A 135, D 216) | 351 |
| Onsets / struck together | 332 / 19 | 336 / 15 |
| Distinct passes | A 5 of 5, D 8 of 8 | same |
| Velocity table | 1, 43, 85, 127 | 8 levels |
| A's strokes per velocity | 27, 54, 18, 36 | — |
| FM frames per table | 4, 1.76–1.86 octaves apart | 8 |
| Length | 25 s, A ×5, D ×8 | same |

The Live Set still has a clip per pass (A 5, D 8). The four frames are further apart than the eight were, so each accent is a bigger jump in brightness; that is the thing to listen for.

## The four judgment calls

1. **Other pass counts.** A voice can turn only if its number of passes divides the sieve's period and shares no factor with the rest of it; then one modulus's residues (or a product of moduli) move up one per pass. One pass needs no turn. Anything else is refused before writing, with a message saying so.
   - **Cost:** some grids that rendered before are now refused. A third voice on eighths gives A 10 passes and D 16, and no turn closes on those.
2. **A unit voice turns by its own pass count.** Confirmed: D's 8 passes turn the residues of 8 (25 steps a pass), A's 5 turn those of 5 (16 steps).
3. **Pitch.** Each pass's turn is undone before a step is read as a note, so every pass walks the sieve's same 27 notes. The walk depends only on the scale and the stroke count, both unchanged, so I did not re-test seed 3.
4. **Principles.** The checks now say a voice makes exactly the statements parity requires and that no two passes are identical. The moving-accent code, the pass-capacity count, `SPAN_RESIDUES` and `--suggest-span` are gone.

## What changed

- **`sieve.py`:** `turn_shift` and `turned_rhythm` replace `voice_rhythm` and `tile_to`.
- **`accents.py`:** rewritten for the weather alone; the span functions are removed and `states_met` replaces `states_reachable`.
- **`compose.py`:** the span search and its option are removed; the turn is refused or applied before the weather is derived.
- **`pitch.py`:** `degrees` undoes the turn.
- **`check.py`:** it finds the turn by its own search, checks every pass against the turned layer, and reckons a pass as a turned restatement.
- **`config.py`:** `SPAN_RESIDUES` is dropped and the accents comment rewritten.
- **`span.py`:** moved to the Trash as `dois_59_span.py`.

## Tests

All 47 failures are expected; none looks like a regression. They fall into these groups:
- **Removed code:** imports of `span`, `required_modulus`, `states_reachable`, `pass_capacity`, `SPAN_RESIDUES`, and the old `derive_weather` arguments.
- **Eight velocities or eight frames:** tests that expect 8/8 states, 16,384-sample tables, or frame indices 5 and 6.
- **A rhythm that repeats:** the dois_25/30/35/42 rhythm snapshots, "the rhythm really does repeat underneath", and the 15-meeting sieve (now 19).
- **Refused grids:** the third voice on eighths and two of the unit combinations.
- **`--suggest-span`:** two tests call the removed option.

## Left for Opus

- Run `compose.py --install-serum`, then `tools/hear.py`, to check the four frames as heard and re-measure the fader level (it was set at 8 velocities).
- Rework the tests, the README and the principles' prose.
