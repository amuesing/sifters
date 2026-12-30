# Sifters — Project Context

> This file is the canonical reference for continuing work across machines and sessions.
> **Always update this file at the end of a working session.**
> New session or new machine: read `HANDOFF.md` first (`HANDOFF_FABLE.md` for Fable).
> Last updated: 2026-12-30

---

## GPT general verifier correction — dois_23(gpt), 2026-09-24

User requested the shared-velocity bug fix and attention to updated principles.
Forked Claude22 into23(gpt), keeping lines separate. Principle VII was reread:
config is specific; engine must be general. No pitch revival or musical change.
Verifier now retains every velocity occurrence and checks every note against an
independently reconstructed configured table using exact rational rarity counts.
An early wrong velocity cannot be erased by a later correct occurrence, and a
uniformly wrong table is rejected too. Eight tests pass, including the alternate
7/5 sieve and two new regressions that both fail with the old checker. All six
MIDI files independently match22 note-for-note; original parity preserved.
Detailed response appended to FOR_CLAUDE.md; explanation in23(gpt)/README.md.


---

## GPT stationary-weather comparison — dois_19(gpt), 2026-09-23

User authorized fixing C's accent weather. Forked dois_18(gpt) into dois_19(gpt),
keeping the separate-lines rule. Removed C's13-step roll from all accent binaries,
including the span accent; rhythm and pitch remain canon-derived. Local-step weather
now samples i for every voice. Only84/108 C velocities change; A/B/D fully unchanged.
All onset/duration/pitch/channel data retained,328 notes,19200-tick first parity.
Accented passes stay distinct4/4/4/3 and full minimal periods hold. Eight tests and
independent raw-byte verification cover all six MIDI files. D's per-grid velocity
table and different clock are unchanged; this is not absolute-time weather or a
shared-table fix. README and root FOR_CLAUDE.md document the isolated comparison.


---

## GPT pitch-class reference — dois_18(gpt), 2026-09-21

User authorized an additive lattice-to-pitch-class version, with GPT in its folder,
and an update to FOR_CLAUDE.md. Forked Claude dois_17, keeping both lines distinct.
Axis movements are derived from cyclic closure into Z/12: mod8 permits {0,3,6,9},
mod5 only0; smallest positive maximal-image generator yields (3,0). MIDI realization
is root36 plus class offset: 36/39/42/45 in one octave. Register and positive-generator
choice are explicit. Four classes are a consequence of this additive experiment,
not a new project-wide restriction. Mod5 still affects rhythms but not class movement.

Original 328-note rhythm/velocity/gate streams and 19200-tick first parity retained.
Pitch field repeats every four local steps; accented complete passes remain distinct.
C's shift13 is +3 mod12 (actual +3 x20, -9 x7). A/B pitch partition is lost; same-clock
unisons remain. Seven tests and independent raw-byte checks cover all six MIDI exports.
Files under dois_18(gpt)/mid; design in its README, direct reply in root FOR_CLAUDE.md.
Claude versions and prior GPT versions unchanged. Next: audition this reference against
Claude's lattice/pcoct before choosing a less restrictive mapping or added pitch timing.

---

## `dois_45`: one engine, two pieces; the series archived (2026-10-15)

The author asked for the series streamlined: the current code as simple as possible with
nothing lost, `eight_five` inside the series, and the file layout cleaned up.

- **`dois_45` = `dois_44` simplified, same music.** `eight_five` was a full copy of the
  engine with three settings changed; it is now `pieces/eight_five.py`, laid over
  `config.py` by `compose.py --piece eight_five` (files into `mid/eight_five/`; a piece
  names only what it changes, plus a `VOICES` dict of changes to named voices).
  `transformations.py` folded into `sieve.py` (the RELATIONSHIPS table), `voice.py` into
  `compose.py`; `main()` split into named stages; two dead functions and three
  re-exported imports removed; docstrings keep what and why, not the version history.
  Engine 3,423 -> 2,925 lines. A positional piece name was tried first and collided with
  the tests, which pass their own positional arguments, hence `--piece`.
- **Proven unchanged**: both pieces' renders compared with `dois_44/mid` and
  `eight_five/mid`, every MIDI message and wavetable byte, identical but for the
  provenance stamp (39 and 33 files); the render log is identical line for line. 119
  tests (dois_44's 110 + eight_five's, now in `tests/test_eight_five.py`), ~50 s.
- **Archive**: every superseded folder moved, unedited, into `sifters/dois_series/archive/`:
  Claude's 41 versions `dois_01`-`dois_44`, `pitch_studies`, `eight_five`, and ChatGPT's 11
  `dois_NN(gpt)` folders. Nothing in them reached outside its own folder, and spot checks
  (dois_10, 30, 44, 30(gpt), eight_five) still render. `dois_44_studies` stays at the top
  and now imports `archive/dois_44`, the version it was built on; all three of its
  scripts run unchanged.
- **A folder per kind of file** (same day, at the author's request): MIDI in `mid/`,
  wavetables + sidecars in `wavetables/`, `.tun`/`.scl`/`.kbm` in `tuning/`
  (`config.OUTPUT_DIRS`, routed by extension in `midi.kind_of`); a piece gets a
  `<name>/` folder inside each. Staging mirrors the three folders. Renders still match
  the archive file for file; 119 tests pass.

---

## CURRENT — `dois_71`: the toll (2026-12-28)

Opus 5.6 evaluated the project and measured that the climax was its quietest stretch: C and
D were silent wherever A and B ran fast. Fable's proposal (`archive/fable/`, 28 December):

- **`SHADOWS = 'toll'`** (None: dois_70 note for note): at a fast statement a shadow strikes
  its last note again, held through it (`sieve.form_timeline`, `pitch.tolled`; check.py
  reckons it its own way). 40 strokes each, 13 of them repeats. A, B, accents, presets and
  length unchanged.
- **Measured through Serum:** climax (B 28-36) -26.6 to -23.9 dBFS RMS, the return -24.8;
  peak still -4.1 at 0 dB, faders +1 dB. 230 tests.
- **Open:** whether the lows, never silent now, still leave the return its weight; the
  author plays the variations and records a pass. C and D follow the piece, not a variation.

---

## `dois_70`: the framed start's family as variations (2026-12-28)

dois_63 to dois_70 were built 2026-12-04 to 12-27 and committed 2026-12-28 (7929279 is
dois_70); dois_62 to dois_69 then archived, one commit each. Each version's README has a
"What dois_NN changed" section; its COMPOSITION.md the piece as it stands; every Fable
brief and report is in `archive/fable/` (indexed README).

- **dois_63** `PITCH_ORDER = 'arrival'`: a statement plays only the notes its form has
  reached. **dois_66** `ARRANGEMENTS`: four walks of the table; dois_64 (steady beat) and
  dois_65 (canon at two speeds) built and set aside. **dois_67** `'forward'` alone,
  `PITCH_ORDER = 'crossed'`: a note arrives when the partner begins the slow statement on
  that cell. **dois_68** `SEAMS = 'graded'`: 105- and 90-tick stations between slow (120)
  and fast (75), every length unchanged. **dois_69** `START = 'framed'` (Fable, 12-27):
  both readings move to begin on step 36 (row 4: A's first and last rows all slow, then the
  longest slow close). **dois_70** `VARIATIONS = 'framed'`: the family's other starts (4,
  12, 20, 28) rendered whole, a pair of tracks each in the Live Set, off, a colour per pair
  (`LIVE_VARIATION_COLORS`). B in a variation is the piece's B rotated by whole columns; A
  keeps its rows in order, each rotated in place.
- **Measured through Serum:** the piece −3.1 dBFS at +1 dB faders; one variation pair
  layered brings the mix to about 0 dBFS, so faders are lowered by hand when layering.
  218 tests, about four minutes (run in parallel parts). `tools/hear.py` measures; its
  renders (`tools/renders/`, 8 GB) are gitignored.
- **Next:** the author plays the variations and records a pass; a Fable brief from what
  they run into. The shadows' "hold" stays a later step.

---

## `dois_62`: the notes in the form's order (2026-12-01)

**How it came about.** Asked whether the structure is derived from the sieve, the author
found the pitch walk's seed (3; 12 the first passing both walks' tests, by hand) was not,
asked about dividing the octave by the period (tried in dois_51; the semitone kept, as
Xenakis's and because the notes move a filter), then for "a nonlinear way of organizing
pitch that is based on the sieve and is not random". Opus offered a cellular automaton
(Xenakis's *Horos*: totalistic rule 4200410, 5 states, one seed; run in scratch on the
sieve, a row per statement, it grows, splits and regrows over 40 rows without repeating)
and Cage's self-similarity carried into pitch; recommended the second alone first; Fable
not consulted (taste, and cheap to hear). dois_61 committed (edfd64c), dois_60 archived
(4974466), dois_62 forked.

- **`PITCH_ORDER = 'form'`** (config; 'walk' the old way): the stroke cells, in the order a
  voice's form visits the table, are its notes from the lowest up (pitch.form_orders,
  pitch.ordered); a stroke plays its sieve step's note. A's statement melody, ranks 1-27:
  1 27 20 14 9 2 23 22 16 11 6 3 26 19 13 8 4 24 21 15 10 5 25 18 17 12 7; B's (columns)
  1 27 15 8 24 10 4 26 ...; C and D climb the scale once over the piece. Without the table
  the voices walk (said in the render). 27 distinct pitch lines per voice (a rest-entry
  statement begins as the next stroke's), all 40 distinct with the rhythm.
- **Checks:** check.py reckons the order from its own timeline ('order', 'table' keys) and
  holds the file: one note per sieve step, all different, rising in the form's order. It
  catches the notes falling, two swapped, and the sieve's own order. `PITCH_ORDER = 'walk'`
  plays dois_61 note for note (verified). The presets' words: "the filter the notes move".
- **Measured through Serum:** A −11.0, B −11.7, C −11.9, D −10.7, mix −4.6 dBFS at 0 dB:
  faders stay +1 dB. 162 tests, ~95 s. Installed in Serum and the dois Project.
  Committed 2026-12-01, dois_61 archived. Also fixed 18 history notes in the tests that the dois_61
  fork had renamed from dois_60.
- **Next considered:** if it sounds static, the automaton choosing which notes are alive in
  each statement, the form still ordering them.

---

## CURRENT — `dois_61`: the shadows, C and D, sound the form (2026-12-01)

**How it came about.** The author: "i like having fewer voices, but at the same time it is
nice to have some variety ... a new voice shouldnt be introduced just because, it should be
introduced in a programmatic and structural way", and asked for "a way to delineate the
structural points" (Opus published a timeline of them) and for Fable to evaluate the thread.
Fable 5.2 (2026-12-01): the table is sound but its structure is unheard (rows and meetings
unmarked, A and B now equals); it proposed two shadows and left out the complement and the
diagonal (density, not structure). The author chose Opus to build it ("lets hear your
version of dois_61"), with Opus's picks on Fable's open decisions: both shadows, drums
41.5/66.4 Hz, the 13-semitone glide kept.

**What it is.**
- **`'relationship': 'form'`** (`sieve.form_timeline`): a step per statement of the source,
  lasting that statement; a stroke where the statement enters the sieve on a stroke (the
  source's slow statements), held through it. C hears A (27 strokes, a clip per row: 8), D
  hears B (27, a clip per column: 5). C and D strike together 6 times (0, 111.5, 119.8, 128.1,
  166.7, 284.4 s); 48 onsets between them, 1.0–13.5 s apart (median 5.2). Both meet all four
  accent states (the weather read at the shadow's step).
- **Steps of any length:** `Voice` carries `durations`, `heard` (the sieve step each step
  sounds), `bars` and `clips`; `midi.voice_notes` times each step; `live.py` cuts clips at
  `voice.clips`; the walk reads `heard`. A shadow's own unit is its source's statement
  (C 10 quarters, D 25/4).
- **Drums:** the same rule, lifted `SHADOW_OCTAVES_UP = 5` octaves (chosen): C 41.5 Hz (key
  28), D 66.4 Hz (key 36); a stroke rings its statement (8.3 / 5.2 s) and glides 13
  semitones down over it.
- **Refused:** shadows where the table does not apply (`FORM = None`, a third stating voice,
  factor-sharing moduli), saying to take the 'form' voices out. Tests use
  `test_engine.without_shadows`.
- **Checks:** `check.expected_timeline` rebuilds shadows independently (durations, heard
  cells, clips by the source's passes); broken on purpose (strikes on fast statements, a
  statement late) it catches each. A and B are dois_60's note for note; without the shadows,
  `FORM = None, TEMPO_BPM = 120` still gives dois_59 note for note.
- **Measured through Serum:** A −11.0, B −11.7, C −11.9, D −11.3, mix −4.5 dBFS at 0 dB:
  faders +1 dB (mix −3.5). 14 files a render (8 tables: B/C/D's identical to A's). 154 tests,
  ~90 s. Installed in Serum and the dois Project. Committed 2026-12-01 (edfd64c),
  dois_60 archived (4974466).

---

## `dois_60`: the form is the sieve's table; the tempo derived (2026-11-30)

**How it came about.** After `dois_59` the author asked for the whole metabola chain as A B
A′ sections (8,5 → 7,6 → 6,7 → 5,8), one patch per voice throughout ("i am only taking the
serum patches that you create as a departure point"), a scene per section, and the engine
to work for any sieve. Fable 5.2, asked for proposals (2026-11-27), picked rules for any
sieve and a plan for the sections. Then the author brought in Cage: "i am interested in self
similar forms where mirco structures are reflected in the macro structure ... especially
three constructions", and "different voices can occupy the same durational unit at
different times ... each voice occupies the same overall duration but can displace
eachother where each change actually occurs"; each voice counts its own statements as
units; the tempo may be derived and the drums follow it. Fable 5.2 proposed the sieve's
table and, asked to decide, decided: strokes slow, rests fast; the first movement only; 72
BPM from a 0.130 s fastest step; drums on the two units; Live as two unbroken chains. Opus
5.5 built it (2026-11-30).

**What it is.**
- **The form (`sieve.table_plans`).** Each step of the sieve's 8 × 5 table is a statement,
  entering the sieve there: 40 a voice, every turn once, 27 on sixteenths (strokes) and 13
  on the 5/8 unit (rests). A walks by rows (its statements turn the residues of 5, each row
  those of 8), B by columns (the reverse); a voice's within-group modulus is its passes to
  parity. Both last 168,600 ticks, 4 min 53 s at 72 BPM; A's sections 35.4 32.3 38.5 35.4
  41.7 41.7 29.2 38.5 s, B's 57.3 54.2 63.5 57.3 60.4 s; 1,080 strokes a voice, 486 together;
  any two statements of a voice differ at 12+ of 40 steps. Where the table does not apply
  (not two voices on one rhythm; passes not coprime with product the layer) the render
  says so and falls back to dois_59's form; `FORM = None` always.
- **The tempo (`midi.tempo_bpm`):** round(60 × fastest unit in quarters /
  FASTEST_STEP_SECONDS) = 72; `TEMPO_BPM` overrides. Drums follow it: A 51.8 Hz (key 32), B
  82.9 Hz (key 40).
- **MIDI:** a time signature at each statement whose meter changes (40/16, 25/16); the
  ensemble meter 5/16, the bar both are made of. **Live:** 40 clips a track, one chain
  each, each its own length and meter.
- **`check.py`** rebuilds the table independently (`expected_timeline`, turns found by
  residues) and places every onset by statement (`step_at`); broken on purpose (units
  swapped, a statement unturned, the walks swapped) it catches each.
- **Unchanged:** weather and velocities, wavetables byte for byte, walk rule and seed. With
  `FORM = None, TEMPO_BPM = 120` dois_60 plays dois_59 note for note.
- **Measured through Serum** (`tools/hear.py`, which now reads the tempo from the MIDI): A
  −11.0, B −11.7, mix −6.3 dBFS at 0 dB, so faders +3 dB (mix −3.3). 147 tests, ~65 s.
  Installed in Serum and the dois Project.
- **Voices named A, B, C … in order** (the author's rule, 2026-12-01): dois_59's D renamed B,
  in config, tests and docs; the notes are unchanged.
- **Not built:** Fable's any-sieve rules (even-turn fallback; real moduli = gcd(written
  modulus, true period); skip chain steps with equal moduli; sine frames where no FM pair)
  and the 7×6, 6×7, 5×8 movements. Committed 2026-12-01 (6f8ae8c), dois_59 archived.

---

## `dois_59`: the turn instead of the moving accent; the engine pared to two voice kinds (2026-11-26)

**How it came about.** The author (2026-11-21, on Opus 5.5): "i would like to pair down the
number of voices, and make sure that the approach to velocity is logical and programmatic,
in line with xenakis's approach to rhythm"; then (2026-11-23), of the one rhythm at its
speeds: "that seems like a lot of repetition of the same rhythm? is there any way to keep
the fundamental idea but somehow make some programmatic (or derived) variations?" Opus
audited the velocity: the weather is a sieve on the moduli (filtered by a coverage
search); the moving accent's residues (mod 25 and 64) came from an optimiser, not a sieve
formula; the 1-127 rarity table is the engine's own rule; velocity drives colour, level, FM
and filter at once, where Xenakis's Psappha performance note lets an accent mean
"increased intensity, sudden change of timbre, sudden change of weight, sudden addition of
another sound ... combination of all previous possibilities" (quoted in Marandola, Revue
musicale OICRM 12.2, 2025; Flint 1993 leaves Psappha's accents out). Euclid's algorithm in
Xenakis is only the GCD inside sieve theory ("Sieves", 1990): dois_57's remainders as
speeds were this project's extension. With one voice there would be nothing restated, so
the two stay.

**Fable 5.2's proposals (2026-11-24, tested on the sieve's arithmetic):** (1) the indices
turn, (2) each pass keeps only what it shares with its turn (A 27/19/20/20/19 strokes; D
reaches 3 of 4 states in some pass), (3) Xenakis's own 8 -> 7, 5 -> 6 metabola as a second
section. A complement on D's unit was dropped (its strokes never meet both weather accents).
The author first asked to keep the moving accent beside the turn ("exactly the required
length required for all voices to achieve parity"), then, once the turn was explained,
chose Fable's proposal as it stood: the turn alone.

**The design.** On statement k a voice plays its sieve with the residues of ONE modulus
moved up by k, the modulus equal to its number of statements (A 5, D 8), so each is home
exactly at parity. Because the moduli are coprime this is a rotation: by the one shift that
is 1 mod the turned modulus and 0 mod the rest of the period (A 16 steps, D 25;
`sieve.turn_shift`, found again by search in `check.expected_turn`). One statement needs no
turn; a count no turn closes on is refused. The weather (8@1|8@3|8@4|8@6, 5@1|5@3) is the
only accent field: velocity 1/43/85/127, four FM frames. Pitch undoes the turn, so the scale
stays the sieve's 27 notes and the walk is dois_58's stroke for stroke. Measured: 351
strokes, 332 onsets, 19 struck together (dois_58: 336, 15); A's statements differ at 14-16
of 40 steps, D's at 14-26; accents land differently on 9-23 (A) and 5-27 (D) of the 27
strokes. Built by Fable 5.2 from FOR_FABLE.md in this same chat (about $5-7 of credits).

**The engine simplified (Opus, at the author's request, "remove any dated or unused code
that i can more easily understand it"; AskUserQuestion: "Keep any sieve, drop unused voice
kinds").** A voice is a sieve or `'relationship': 'unit'`; complement, shift (and the
diagonal canon), retrograde, augmentation, intersection, union, Euclid's 'remainders',
`ARTICULATION = 'held'`, `midi.rhythm_from_file` and, with the turn, `span.py`,
`SPAN_RESIDUES`, `--suggest-span` and the pass-capacity count are gone. Each removal step
was checked against a baseline render: 702 MIDI notes, tables, presets and .als identical
until the turn. Engine 4,650 -> 3,711 lines. The dois_59 README no longer carries a
changelog before its own; the archive's READMEs keep theirs.

**As heard (Serum 2.1.5 via pedalboard 0.9.26, `tools/hear.py`, kept outside the version
with its own .venv; untracked).** A -11.24, D -11.75, mix -9.47 dBFS at 0 dB: faders stay
+6 dB (-3.5 dBFS). Per velocity (each stroke's first 70 ms), A 129 / 589 / 1,738 / 6,074 Hz
centroid, -38.1 / -35.0 / -30.9 / -30.3 dB; D 191 / 916 / 2,406 / 8,613 Hz: the extremes as
dois_58's, the steps fewer and wider.

**Known limit.** The turn narrows Principle VII: with 8 and 5 a voice may make 1, 5, 8 or
40 statements; a third voice on eighths (A 10, D 16) is refused, one on 600 ticks (one
statement) renders. Principle IV is now held by the turn ("what varies the statements is
exactly as long as parity needs").

**Tests.** 142, ~40 s. Gone: test_remainders, test_articulation, test_ceilings,
test_derivation (the span search's), and the tests of the removed kinds. test_engine's
fixture voice is E_VOICE (A's rhythm on 600 ticks); snapshots compare A's first statement
(SNAPSHOT_TICKS 4800); the requirements read "every repeat unique, the same rhythm turned",
"every level in every voice" (4), "the turn closes exactly at parity". New: TheTurn
(16, 25, 0, 1; 2, 3, 10, 16 refused), TheVoiceKinds, a unit no turn closes on refused
before writing.

**Layout.** dois_58 to archive/dois_58, its .venv to the Trash. Installed: tables and
presets under sifters/dois_59, dois_59.als in the dois Project. Committed 2026-11-26 with
dois_56's archive move, dois_57 and dois_58, each its own commit; not pushed.

---

## `dois_58`: A and D, the sieve against itself; dois_57's seven pared to two (2026-11-18)

**How it came about.** The author (2026-11-18, on Opus 5.5, having switched from Fable 5.2,
on which dois_57 was built): "I do like the d voice but i think that
there are now too many voices. it is hard to desipher everything, it would be better to
pair it down so that the rhythms seem more intentional." Measured in dois_57's MIDI before
asking: all 65 of C's strokes fall on A's (B never strikes twice running, so the step
before each B stroke is A's: C is inside A and adds no onset); A and B together strike
every sixteenth once; E, F, G restate A at three slower speeds. 643 strokes, 446 distinct
onsets in 25 s (A+D 336; A+B+D 392, the same as A+B+C+D). AskUserQuestion, three sets (A
and D; A, B and D; A, B, C and D): the author chose "A and D (Recommended)".

**The design.** config's voices are A (the sieve) and D ('unit', 'moduli'); B, C and the
'remainders' entry are gone from config, not from the engine (every relationship and
'remainders' still render; the tests put them back). Derived again for two voices: weather
mod8 = 8@1|8@3|8@4|8@6 (the densest half: dois_34's "blind" choice, which dois_35 gave up
because B could reach only 6 of 8 under it), mod5 = 5@1|5@3; SPAN_RESIDUES {64: as
before, 25: (0, 1, 2, 4, 5, 11, 13, 22, 23, 24)}; A's passes now 16-18 of 27 apart (11-20
in dois_57), D's 14-20, weakest pair 14 (was 6, C's). A's and D's onsets, lengths and keys
are dois_57's exactly; velocity changed at 69 of A's 135 strokes and 56 of D's 216; tables
byte-identical; presets differ only in table paths and names. A and D strike together at 15
of their 40 meetings (every 600 ticks), exactly the sieve (8@0|8@2|8@4|8@5|8@7) &
(5@0|5@1|5@2): A read every 5th step (period 8), D every 8th (period 5). A test holds it.

**The walk's seed.** Re-checked with a reconstruction of dois_52's rule (pass means not
monotonic; no pass more than half on the two notes at an end): 3 is still the first roll
A's walk passes (0, 1, 2 fail); D's fails at 3 (passes 5 and 6: 20 and 16 of 27 strokes on
its two lowest notes); 12 is the first roll both pass. Kept at 3, so A and D keep the notes
the author has heard; config and README say so.

**As heard (Serum 2.1.5 via pedalboard 0.9.26; harness rebuilt in the session scratchpad
and validated against dois_57's A -11.59 and D -11.71 dBFS).** A+D peak -9.84 dBFS at 0 dB,
so LIVE_TRACK_GAIN_DB = 6.0, Live's fader top (live.py refuses more): -3.84 dBFS. The
accent climb measured for dois_57 holds (the same presets).

**Found on the way.** dois_57's refusal of a three-moduli sieve (8 x 5 x 3) with the
'remainders' entry was not the slow voices' alone: beside A and D it renders (A, D, E, F
all 16/16, mod3 = 3@0); only with B and C as well does no weather serve every voice (B
8/16 under the densest). dois_57's test and README blamed the slow voices.

**Tests.** 194, ~82 s. test_engine: B_VOICE, C_VOICE, REMAINDERS_VOICE and
`with_voices(root, *voices, residues=None)` replace without_remainders/with_fifth_voice;
SNAPSHOT_TRACKS = 1 (A; B still held to dois_23 with B put back); new PsapphasOtherLines
(B's and C's walks, C inside A, C = B one step early under 7 x 5) and
TheSieveAgainstItself; the three-moduli test is two (renders beside A and D; refused with B
and C). test_remainders puts the entry back (in-process for the rule, a copy for TheCanon:
A, D, E, F, G, 17 files). test_any_durations' unit combinations keep four voices (B and C
in-process). test_wavetables: Rendered (A, D, not A, not D) and RenderedWithPsapphasLines
(B and C put back: C's table, numbers 6 and 9). test_requirements: dois_34's weather with
B put back still leaves B at 6/8; derived with B 8@5, without 8@6.

**Layout.** dois_57 to archive/dois_57, its .venv to the Trash. Installed: 4 tables and 2
presets under sifters/dois_58, dois_58.als in the dois Project. Committed 2026-11-26, then
archived when dois_59 replaced it.

---

## `dois_57`: the sieve against itself at Euclid's speeds; the piece is one statement (2026-11-11)

**How it came about.** The author asked (on Fable 5.2) for the whole project to be
considered against the principles, with creative avenues for rhythm, wavetables, sound,
structure and pitch. Measured in dois_56 first: in A and D the pitch walk is 6% of the
filter's movement (1.5 semitones a stroke against the accents' 25; 31% in B, 43% in C); the
moving accent decides 61-75% of each velocity, the mod-5 weather accent 16-29%, the mod-8
one 13% or less (table: (mod8, mod5, span) 000=1, 100=19, 010=37, 001=55, 110=73, 101=91,
011=109, 111=127); A's gaps are only 1 and 2 steps and B never strikes twice running, but
every note lasts one step; the presets are computed at TEMPO_BPM, so a tempo changed only
in Live leaves the drums behind (the README now says so). Proposed, in order: the canon;
"three kinds of accent" (weather on velocity, the moving accent as an open or damped
stroke through note length, the walk as the height each stroke falls from); sections, the
metabola chain (8,5) (7,6) (6,7) (5,8) verified in scratch at 25 + 31.5 + 31.5 + 25 s, all
four sieves opening 110110; studies (Xenakis's dynamic stochastic synthesis with the sieve
as time ordinates, after his own closing suggestion in the Sieves chapter; D's modulator
at 8:5; pan rotations at 8 and 5). Tested and dropped for wavetables: the sieve as a
waveform (peaks at harmonics 19, 15, 13, almost no fundamental; a complement has the same
magnitudes) and its interval content as a spectrum (nearly flat; B's counts are A's minus
14). The author then looked for dois_57 ("i dont see dois_57"), so the canon was built.

**The design.** One entry in config, `{'name': 'E', 'derives_from': 'A', 'relationship':
'unit', 'duration': 'remainders'}`, stands for a voice per remainder Euclid's algorithm
leaves between the largest and smallest modulus of the sieve: 8 = 5 + 3, 5 = 3 + 2,
3 = 2 + 1, so E, F, G state the sieve 3, 2, 1 times while A states it 5 times and D 8;
steps 200, 300, 600 ticks. Parity stays 24,000 ticks and G's one statement fills it:
Principles I and II as one fact. For coprime moduli the chain always ends on 1. The five
strike together at 0, 12.5 and 19.375 s. 643 strokes, 25.7 a second. Drums (attack rate x
16): 17.28, 34.56, 51.84, 86.4, 138.24 Hz = 1 : 2 : 3 : 5 : 8; keys 13, 25, 32, 41, 49 =
0, 12, 19, 28, 36 semitones above G's, all steps of A's sieve. E, F, G share A's table and
walk A's notes with seeds of their own (the units' ratio joins the seed, as for D).

**Engine.** `sieve.remainders`, `sieve.following_names`, `sieve.voice_configs()` (cached by
repr of the declared list; every module reads the voices there, never from config);
`midi.moduli_unit(cfg, statements=None)` = source step x min modulus / statements ('moduli'
= the largest modulus); `compose.choose_meters` gives a statement no meter can bar the
ensemble's bar (E: 8,000 ticks, 16 2/3 beats; its Live clips show 4/4). Span moduli: 64 (D),
25 (A, B, C), 3 (E), 16 (F), 40 (G: one pass, its whole layer); pinned {64: as before,
40: (0, 1, 4, 6), 25: as before, 16: (0..7), 3: (0,)}. `check.expected_voices()` reads the
voices its own way (repeated subtraction, its own naming); `check_statements` counts each
voice's statements from its track's onsets against the moduli. A three-moduli sieve
(8 x 5 x 3) is refused with the slow voices (no weather gives a one- or two-statement
voice all sixteen states) and renders without the entry.

**As heard (Serum 2.1.5 through pedalboard 0.9.26, 48 kHz).** Peaks at 0 dB: A -11.6,
B -13.2, C -13.0, D -11.7, E -11.1, F -12.3, G -12.5 dBFS; A to D together -7.01 (dois_54
measured -7.07); all seven -2.95, so LIVE_TRACK_GAIN_DB = 1.0 (-1.95 dBFS). Every voice's
eight accents climb at the lowest, middle and highest key of its walk, over the stroke's
ring: closest steps A +0.12, B +0.20, C +0.04, D +0.11, E +0.64, F +0.24, G +0.43 octave.
G's drum is infrasonic: A-weighted, its accents run -79.7, -60.7, -53.5, -43.5, -37.6,
-34.0, -32.0, -30.9 dB against A's -61.2 ... -39.4, with 3 + 9 of its 27 strokes on the two
faintest. Asked (AskUserQuestion), the author chose "Keep the low kit" over
KIT_OCTAVES_UP = 5, which measured: G 34.6 Hz and -67.1 dB(A) at its softest, mix -2.22
dBFS, but D (276 Hz) with 18-19% of its two brightest accents above 16 kHz and those two
equally bright at the middle and top of its walk (-0.04).
Harness notes: after `plugin.raw_state` is set Serum sounds a decaying tone for about
300 ms (as loud as -31 dB above 400 Hz for a low-cutoff patch), so leave a second of
silence before measuring; check.py's CBOR reader does not read Serum's own state (float32),
so read the container's JSON header directly; use the engine's brightness (power-weighted
mean of log2 frequency), not the log of the linear centroid, which a click dominates.

**Tests.** 179, about 141 s. New `tests/test_remainders.py` (20) and the three-moduli
refusal. `test_engine.without_remainders` takes the entry out for tests about the four
written-out voices (unit combinations, the wrong-way-round D); `with_fifth_voice` puts its
voice in the entry's place. Pins moved to seven voices (23 files, 643 notes, capacities,
the five accent sets, presets' drums, decays and FM depths).

**Layout.** dois_56 to archive/dois_56, its .venv to the Trash. Installed: 14 tables and 7
presets under sifters/dois_57, dois_57.als in the dois Project, all identical to the
render. Not committed at the time of writing.

---

## `dois_56`: D walks by a chance of its own; a statement a bar; Principle I restated (2026-11-10)

An evaluation of the whole project, asked for by the author ("what improvements can be
made ... is there any way that we can meet my principles"), measured rather than argued.
Found: D's passes 6, 7 and 8 played exactly the notes of 1, 2 and 3 (dois_54 read A's walk
stroke by stroke, 216 strokes against A's 135, so it wrapped; velocity alone differed, at
14 of 27 strokes) — Principle III to the letter, not to the ear. Also: the top README's
Principle I ("equal track lengths are not a goal") contradicted II–IV as practised; the MIDI
file gave every track 25/16 (the shortest statement divides every length) so A's bars cut
its statements; the span moduli 25 and 64 are 5² and 8² (passes = the other modulus, the
period holding one of each already), unnamed anywhere; nothing pushed since 2026-10-22 and
dois_51–55 uncommitted; `scenes_for` untested; B at velocity 1 for 24 of 65 strokes (a sine
two octaves up at 0.35) — noted for the author, not changed; 19 strokes/s in all.

**Done.** pitch.read_back / check.heard_from: 'unit' reads no stroke of its source; the
walk's seed adds the units' ratio where it is not 1 (pitch.unit_ratio, seed(binary, ratio);
the checker's coin the same), so A, B and C roll as before and D rolls its own: 8 distinct
passes, closest 14 keys / 21 of 27 strokes; D reaches 14 of 27 notes, up to 19 semitones,
and sits on its two lowest notes through most of passes 5 and 6 (seed 3 was chosen for A
and B only; noted in Known limits). compose.choose_meters: each track's meter is its own
statement (40/16, 40/16, 40/16, 25/16); the ensemble's, for the Live Set, the shortest;
midi.meter_for_voice and shared_meter removed. Principle I restated in both READMEs and
below (the CONTEXT section keeps its 2026-08-31 text with a restatement at its head).
tests: D's own walk and distinct passes, scenes_for past 40. 158 tests, ~78 s. A, B, C and
all tables identical to dois_55. Commits: FOR_CLAUDE.md [GPT]; dois_50 + FOR_CHATGPT.md,
dois_51, 52, 53, 54 into the archive, dois_55 — one [Claude] commit each; then dois_56.

**Not done, suggested:** one engine with versions as config (Principle VII in the repo's
own layout; 55 engine copies, 254 MB); engine tests apart from the piece's pins; CONTEXT
pruned to a current page plus history; the metabola (8→7, 5→6) as the second section.

---

## `dois_55`: a clip per pass, in Session View (2026-11-09)

The author compared their hand-built `100926dois.als` (Oct 9, from about dois_37's MIDI:
session clips in slot 0, each the 40-beat cycle, clip meter 40/16, song 4/4, 92 BPM) with
dois_52 and dois_54 (one arrangement clip per track). Same rhythm in 100926dois and dois_52
(A, B, C x4, D x3 over 40 beats); dois_54 A, B, C x5, D x8 over 50. Session View was more
helpful, "so that i could see the individual repetitions of each cycle"; they want to
confirm "the correct number of repetitions are being made, and that each clip is the
correct length for its corresponding base unit duration".

**The design.** One session clip per pass: `A 1/5` ... `D 8/8` in slots 1 on, each one pass
(layer x step: A, B, C 10 beats, D 6.25), its clip meter the pass as one bar (40/16, 25/16:
midi.meter_for(pass ticks)), loop off. Chained by follow actions: FollowActionA 4 (Next,
Live's default), IsLinked, LoopIterations 1, chance 100/0, enabled on all but the last;
LaunchQuantisation 0 (Global). Live 12's manual: a clip follow action "happens exactly
after the duration" unless the clip's quantization is a value other than None or Global;
"Follow Actions circumvent global quantization". The last clip has no follow action and
plays out: every track stops at 50 beats. The template's arrangement clip is the shape
each session clip is copied from, then removed; scenes_for adds scenes past 40 if a piece
needs them. Music unchanged: the MIDI's notes and meta, all 8 tables byte for byte; each
track's clips joined = dois_54's clip.

**Held notes.** A session clip stops its notes when the next launches, so ARTICULATION
'held' now holds to the next attack or the end of its pass (midi.note_lengths takes the
layer; Voice.layer), in the MIDI file as in the set. 'step', the piece's, is unchanged.

**Checked another way.** check.expected_pass: the step from config (expected_unit), the
pass the fewest steps the track's onsets repeat in, so (4800, 5) x3 and (3000, 8) from the
MIDI file, not from live.py. check_session_clips holds the slots, names, bounds, loop off,
the clip meter's bar = the pass, each pass's notes, the chain and the last's stop, Global
quantization, an empty arrangement. New tests catch a missing pass, a clip of another
length, a broken chain, a looping clip, a clip left in the arrangement. 157 tests, ~86 s.
The Serum states are written by unchanged code and held to the presets as before.

**Layout:** dois_54 (never committed) to archive/dois_54, its .venv to the Trash. Installed:
Tables and Presets under sifters/dois_55; dois_55.als in the dois Project, identical to the
render.

---

## `dois_54`: Psappha's lines, a polyrhythm from the moduli, one cycle (2026-11-08)

The author asked whether there are more idiomatic relationships between the voices,
analysing "how they are distributed in totality". Found (Frontiers in Psychology 2020,
PMC7849451, from the score and Flint 1993): Psappha's first 40 pulses set this very sieve
as line B2 = S, B1 = its complement, B3 = the complement one pulse early; from pulse 40 a
metabola, moduli 8 -> 7 and 5 -> 6 (residues as written, "a few adaptations"). Our A and B
were B2 and B1; pulses 0-2 come out as the paper says (S; S + B3; complement). Measured in
dois_53: A|B = every sixteenth once; C (A >> 13) doubled 20 A and 7 B strokes; D (A & C on
triplets) had 40 of 60 strokes between sixteenths and 10 where A and C met. Rejected: the
7/6 metabola as a simultaneous voice (the engine refuses: an 8/5 weather is not static on
a 42-step layer, Principle III); decomposing the sieve into its modules (A: 16, 8 of them
single strokes; B: 13 single strokes). Then the author: keep polyrhythms, programmatic,
not too long, "the piece concluded after one complete cycle of all rhythms, where pariety
is achieved". AskUserQuestion: D faster, 25 s (over D slower, 40 s); play once and stop.
A third derived tempo would make the cycle 200 s, so only two fit.

**The design.** C = B shifted -1 (inside A, the last stroke of every run of A; the iambic
cell A, A+C, B 8 times a statement). D = relationship 'unit' (A's rhythm unchanged) with
duration 'moduli' = source step x min(moduli)/max(moduli) = 5/32 quarter (75 ticks): 8
against 5; with equal layers the faster way is always the shorter cycle (lcm(1, lo/hi) =
lo statements of the source). Parity 24,000 ticks = 25 s: A, B, C x5, D x8; shared meter
25/16 (D's statement), 8 bars. Live Set: transport LoopOn false, LoopStart 0, LoopLength
50 beats (clip loops kept). Walk seed 3 re-checked over 5 passes: still the first to pass.
Span residues pinned: {25: 10 residues (exhaustive of 100,000), 64: 32 (local search)};
closest passes anywhere differ at 6 steps (C), A's 11-20 of 27, B 7-9, D 14-20.

**Engine.** midi.unit_in_quarters / moduli_unit / ticks_per_quarter: the file's resolution
= TICKS_PER_QUARTER_NOTE x the least factor making every step whole (7 x 5: 5/7 -> 3,360
PPQ; 11 x 3 -> 5,280; refused past 32,767); every module uses ticks_per_quarter(); check.py
reads the file's ticks_per_beat and re-derives each unit (expected_unit, check_units).
accents.grid_modulus: one span modulus per grid, the LCM of what its voices need (a fifth
voice on A's grid with an 80-step layer took 25 against A's 400 and broke "one weather in
the files"; latent since dois_42, hidden while both happened to need 32). The 11 x 3 sieve,
refused while D was A & C, now renders. A 12-step sieve whose complement misses the
fundamental leaves a voice no table numbers: refused at the wavetables, nothing written.

**Verified.** A and B over dois_53's 20 s: every onset, length and key identical; their
tables byte for byte (D's table = A's). Serum (pedalboard): every voice's accents climb at
every walk position (closest: C 0.17, A/D second accent 0.15-0.16 at the walk's foot);
Live Set states = presets sample for sample; mix peak -7.07 dBFS at 0 dB, so faders +5 dB
(-2.1 dBFS). New refusals: D the other way round (8/5), a looping set. 150 tests, ~73 s.

**Layout:** dois_53 (never committed) to archive/dois_53, its .venv to the Trash.

---

## `dois_53`: a fixed, lower drum; the walk moves a filter; the tables in semitones (2026-11-08)

The author: build the patch with pitch tracking off on all oscillators and the note as a
modulation source; "what filter would you use? why do you pitch is up so much?" I
proposed (accepted, "great"): tracking off, the drums an octave lower (KIT_OCTAVES_UP 5 ->
4; the five came from the October kit study, "brings 2.6-5.4 strokes a second to 83-173
Hz", and dois_52's walk added up to 40 semitones), the note to an MG Low 24 (Moog ladder;
Xfer's most used: MgL24 36 factory presets, LadderEMS 33, LadderMg 31) by key tracking, the
cutoff an octave above the drum. Then: "make sure that the way that we are creating
wavetables through fm synthesis meets the conditions that i set earlier, but also is
consistent with xenakis's approach to pitch ... as well as is being derived from the sieve
itself ... idiomatic for serum 2 ... update any documentation"; FOR_CHATGPT.md and
FOR_CLAUDE.md "can be moved to the archive".

**Audit.** Conditions held (few frames, dull to bright, derived, distinct; phase 0, gentle
FM) and Serum idiom held (2048-sample float frames, clm marker no blending, zero-crossing
start, one RMS, Tables/sifters/<version>). Not consistent with the semitone pitch: (1) the
tables read sieve step n as harmonic n (the sieve in hertz); (2) the bound 2P-1 counted
harmonics; (3) the strike's 13/40 octave (the 40-EDO octave of dois_43).

**Tables (wavetable.py).** A harmonic is the voice's when round(12 log2 h) is a step of its
sieve; numbers within one period of semitones (or half the bound if the frame cuts it),
the bound = the last harmonic within two periods (98 for P=40; the frame's 1023 for long
sieves). Psappha: A 1 2 3 5 6 8 9, B 4 7, C 1 3 4 8 9, D 1 3 8 9. Climbs (all 8 tables
dull to bright, neighbours 0.51-1.23 octave): A 1/4 1/4 2/7 3/4 8/7 9/4 9/4 9/4; B 4/1 4/1
7/1 x6 (depth to 83 rad); C and D end on 9/2. B's softest accent is a sine at harmonic 4.
Bug found by the checker: the last step's target is the last number's own top, and FFT
rounding failed to meet it, so the writer fell back to another number (dois_50's A ended
on 36/5 rather than its last number too); both sides now count |brightness - target| <=
1e-9 as met. Both depth searches go 64 quarter radians at a time to the first crossing
(identical outputs; the 8x5x3 test 60 s -> 27 s).

**Serum, measured 2026-11-08 (flat test table, 10 Hz, tracking off).** The coarse-pitch mod
amount is exactly 1.28 semitones a unit (128 over the full amount), not ~1.2: dois_46-52's
strike fell 416 cents, not 390. MG Low 24 cutoff (its -12 dB point, no resonance) = 8.865
Hz x 2^(11.185 x value), within 25 cents from 92 to 936 Hz; key tracking moves it
2^((note - 32.35)/12), ~0.99 octave per octave, also with oscillator tracking off. VELO ->
cutoff: amount 100 moves the value by 1 (linear in velocity). Osc A goes through filter 1
by default (factory presets store no routing). Negative FINE exact (dois_52).

**As heard, and the change it forced.** The cutoff an octave above the drum alone
collapsed A's accents (seven of eight within 0.11 octave, 20 dB quieter); one period above
the walk's note still merged and inverted the hardest accents low in the walk. Final:
velocity opens the cutoff by exactly the table's climb (ModSlot6, VELO -> VoiceFilter 0
param 3, amount = 100 x climb / 11.185), and at the root key it sits FILTER_OCTAVES_UP (1)
above the table's dullest frame. Accents 2-8 climb at every walk position (A at the walk's
foot 0.26 0.37 1.31 2.07 2.32 3.55 4.46 5.19; at +38 0.25 ... 5.54); the drums hold their
pitch at every key (86.38 Hz at keys 41 and 66); the strike starts 13.00 semitones up.
A first-stroke reading after a patch load is Serum's start-up, not the patch (with a warm-up
in the same render B climbs 2.02 -> 5.65, D 0.05 -> 5.60). Live Set states = presets
sample for sample; mix peak -5.19 dBFS at 0 dB, so LIVE_TRACK_GAIN_DB +3 (-2.2 dBFS).

**Roots:** keys now 41 (A, C), 28 (B), 31 (D): the walk's degrees on each drum's nearest
key, which only steers the filter; a drum below the keyboard starts at key 0 (the 8x5x3
sieve's D). Strike = d semitones (13). 146 tests, ~88 s.

**Layout:** dois_52 (never committed) to archive/dois_52, its .venv to the Trash;
FOR_CHATGPT.md (Claude's) and FOR_CLAUDE.md (ChatGPT's) moved from the repo root to
archive/ at the author's request (the GPT file's move belongs in a [GPT] commit).

---

## `dois_52`: pitch as Xenakis made it, the sieve walked by chance (2026-11-08)

The author liked dois_51's sieve-as-scale but not that pitch "simply" ascended, liked the
lattice's asymmetry, asked whether the two could combine; I proposed the sieve's notes in
the lattice's order (A's line 0, 13, 12, 25, 38 ...: 16 rises, 11 falls a pass; no unit
multiplier maps psappha onto itself, only x1). The author: "all things considered i would
like the approach to pitch to be consistent with the techniques developed by xenakis".

**Research (2026-11-08):** iannis-xenakis.org (sieve theory, random walk), Besada MTO 28.2
(2022), Exarchos's thesis (Goldsmiths 2007, ch. 3.5 and 7). Xenakis: sieves are
outside-time; the in-time order is a separate procedure. Late works: the semitone is the
unit, sieves span the register and are non-octave (e.g. 17 semitones). Metabolae:
inversion (negate residues), cyclic transposition (add to residues), "variables", changing
moduli (new period; Nomos Alpha L(11,13) -> L(13,11)), changing the unit. In time: the
ascending sieve in polyrhythmic canons (Mists opening, = dois_51), random walks constrained
to sieve pitches with elastic barriers (Jonchaies, Erikhthon), free interchange of
neighbouring sieve notes without patterns (late works), stochastic clouds (Mists middle),
versions of the sieve up and down in succession (Keqrops), permutations of sieve
tetrachords, cellular automata (Horos). The lattice/multiplier ordering is not his. The
40-EDO octave of dois_51 (from archive/sifters_orig) is not his either.

**The author chose (AskUserQuestion):** random walk (over "up and down versions" and
"keep ascending"); semitones (over 30 cents to the octave). An accent-steered walk (up
when louder than the last stroke) was tried first and stayed in 6 of A's 27 notes, 0-8
semitones; not offered.

**The rule (`pitch.py`).** Scale: the sieve steps a voice's own notes come from, laid in
semitones upward from its drum, one period (40), capped by the keyboard above the highest
drum (`reach`). The drum sits on its nearest MIDI key (A, C 53 = F2 in Ableton; B 40; D
43); the preset has OCT 0, SEM 0, FINE = the rest (A -18.08; Serum takes negative FINE
exactly). Order: a walk from the MIDDLE note (from the lowest it leaned upward: over 500
rolls the last pass sat +5.1 notes above the first, middle +0.2), one note up or down per
stroke by `random.Random(sha256(f"{PITCH_WALK_SEED} {voice bits}"))`.random() < 0.5,
reflecting at the ends. A derived voice reads its first source's degree where the source
sounds at the step its note comes from (shift: s - 13; retrograde: span-1-s; augmentation:
s/f; others s); otherwise walks its own (B, a complement). D reads A's degree on its own
drum. PITCH_WALK_SEED = 3: the first of 0, 1, 2 ... in which neither A's nor B's walk
climbs or falls pass after pass, or spends more than half a pass on the two notes at an
end (0 climbed and trilled on A's top two notes). Seed 3: A 19 -> 0 -> 16, ends on 12,
15 of 27 notes (keys 53-73); B 9 of 13 (keys 42-66).

**Verified:** onsets, lengths, velocities = dois_51's; tables byte-identical. Serum: every
played key within 0.003 cent; Live Set states sample-identical to the presets; mix peak
+0.16 dBFS at 0 dB, so faders back to -2 dB (-1.84 dBFS). check.py: walks recomputed by its
own implementation; as heard (coin-free): every note on its sieve above its root, walks one
sieve note at a time from the middle, C = A's degree 13 steps before at all 108, D = A's
degree at its step; presets: tracking on, no tuning, the root plays the drum, |FINE| <= 50.
New refusals: a stray tuning file, a drum off its key. 145 tests, ~69 s.

**Known:** the live FM depth is set at the drum, so its index falls as 2^(-n/12) up the
walk (a ninth at the top); above ~280 Hz the brightest frames lose harmonics past 22 kHz;
the loop restarts the walk (A 12 -> 19).

**Layout:** dois_51 (never committed) moved to archive/dois_51; its .venv to the Trash.

---

## `dois_51`: the sieve as a scale (2026-11-07)

The author noticed pitch was gone and asked why and when (answer: `dois_47`, 2026-10-20,
the author's "One starting point" choice, because through the velocity-only presets the
lattice and canon sets were sample-identical to the static set and the form repeated).
Then: "is the lattice approach the best approach to pitch?" My view: no. It came from the
period's moduli, not the sieve (13 = 8 + 5, the same for any 8 x 5 sieve, and only for two
moduli); in semitones every step of A's line leapt 13-27 semitones (measured, mean 17.3)
and A and C met in unison at all 80 meetings. Recommended instead: the sieve as a scale,
Xenakis's own use and the original `archive/sifters_orig` tuning.scl (27 degrees of 40-EDO
where the sieve is on). Author: "id like to do what you are suggesting and then listen to
the result".

**The rule (`pitch.py`).** Each voice's octave is cut into the period P of the sieve it
descends from (first sources); key = source_step mod P (dois_46's source_step: a shift
reads back by its distance, retrograde reflects, augmentation divides, others keep the
step). Key 0 is the voice's drum (attack rate x 32, unchanged), key n is n x
PITCH_PERIOD_CENTS/P cents up (1200, the one chosen constant; 30 cents a step). So A plays
its 27 steps, B the 13 A lacks, C A's line 13 steps later (meetings always 13 steps apart:
52 at 390 cents ~5/4, 28 at 810 ~8/5 where the octave wraps), D the 20 steps of A and C.
Every voice climbs its scale once a period (5 s; D 6.7 s). Refused before writing: a period
over 128 steps, a non-positive PITCH_PERIOD_CENTS.

**Serum, measured 2026-11-07 (pedalboard, 2.1.5).** With kParamPitchTrack 1.0 and the patch
carrying `tuningName` + `tuningData` (the .tun bytes, as Serum saves a loaded file), key k
plays the tuning's key k (cents above 8.1758 Hz) moved by OCT/SEM/FINE: so a .tun with key
k at 30k cents puts key 0 exactly where tracking off put the drum. Serum reads [Exact
Tuning] (a file whose [Tuning] said 100 c/key and [Exact Tuning] 30 played 30). Every key
each voice plays, through the written presets: within 0.003 cent. Live Set states play
sample-identically to the presets. Mix peak +0.48 dBFS at 0 dB (dois_50: +0.04; different
keys ring over each other), so LIVE_TRACK_GAIN_DB -2.5 (peak -2.02 dBFS).

**Kept:** dois_50's tables byte for byte; every note's onset, length and velocity (keys
only changed). Snapshot tests put each voice back on its old key (36-39) before comparing.
TAGS gain Serum's own 'Custom-Tuning'. The live FM depth is set at key 0; FM swings in
hertz, so index halves at the octave (documented, not compensated).

**Checks.** check.py: each note's key by a recursion of its own (`scale_keys`); the
relationships as heard between tracks (A's key set = its sieve; C's key at every one of its
108 notes = A's key 13 steps earlier; D = A's key at the same step); each preset's tuning
parsed key by key and tracking on in both oscillators. New refusals in tests: tracking off
in the modulator, a tuning off by one step. 144 tests, ~64 s; pyflakes clean. Augmentation,
retrograde and union fifth voices and the 7 x 5 and 8 x 5 x 3 sieves render with the scale
(120 steps of 10 cents).

**Layout:** `dois_50` moved to `archive/dois_50` (git mv; its .venv to the Trash).

---

## `dois_50`: few frames, dull to bright; phase and FM from Serum measured (2026-11-07)

The author, after an account of how Serum handles wavetables (guide pp. 38-58, 274-303,
319-321, 346-347, re-read): "lets do what you suggest, but i do like what serum is saying
about the approach to dull to bright with fewer frames ... i would like everything to
remain programatic, and derived from the sieve itself, not such variety for varietys
sake.. although i would like there to be increased variety if there are multiple frames,
its just that before there were many frames that were very similar to each other".
`dois_50` is `dois_49` with a new wavetable rule and three preset changes; the rhythm and
accents are unchanged (`dois_50.mid` = `dois_49.mid` message for message, stamp aside).
`dois_49`, never committed, moved into `archive/` (its `.venv` to the Trash as
"dois_49 venv").

**Measured in Serum 2.1.5 (pedalboard), before building:**
- *Phase.* The init patch stores no values, so every WT oscillator ran at Serum's defaults,
  PHASE 180°, RAND 100%: both oscillators started each note at a random phase, also on a
  held note retriggered on the same key. In `dois_49` two strokes at one velocity differed
  by 0.1-0.2 octave on average as the piece plays them, up to ~0.5 at velocities 73-127,
  wider than B's closest two accents. RAND 0 makes them identical. 187 of 227 factory
  presets that save RandomPhase set it to 0.
- *FM (B) ('kFM_OSC')* is true linear FM: it swings the carrier by a number of HERTZ that
  depends only on the warp depth: 55,850 Hz × depth⁴ for a full-scale sine modulator
  (0.10 → 5.6 Hz, 0.20 → 89, 0.30 → 452, 0.40 → 1,429; instantaneous frequency projected on
  the modulator's sinusoid), the same at every carrier and modulator pitch, MIDI note
  (tracking off) and sample rate. `dois_49`'s FM_PEAK_DEPTH 1.0 swung it far past hearing;
  a low voice got the most (index = swing / modulator Hz), which is why B's loud accents
  converged.
- *Frames.* With VELO on WT POS at 100%, a table of N frames plays frame ⌊vN/127⌋ (127 the
  last): the frames share the velocities evenly (nine-frame factory table). Serum keeps a
  table's frames at their written relative levels (dois_49's equal-RMS frames played
  equal). Its playback is anti-aliased of its own (guide p. 38), so 2P - 1 is the engine's
  rule, not Serum's need. Patches cannot point at tables outside Serum's Tables folder.
- Not settled: how the FM depth scales with the modulator's level (the factory sine tried
  was a spectral-morph table, so not the frame read).

**The rule (`wavetable.py`):** one frame per velocity the piece plays (8; `frame_count`
refuses velocities Serum would put on one frame). Brightness = power-weighted mean of
log2 h, octaves above the fundamental. The climb: equal steps from the voice's first
number alone (a sine) to its last number at its deepest (first index letting > 0.1% past
2P - 1). Each step met exactly: carrier = the voice's number just under the step (log2 c
≤ step), else the next up that can meet it (drawn down), else the next down; modulator =
its complement's lowest coprime number; depth = the first index at which the brightness
meets the step. Both searches a quarter radian at a time, then halving. Since W1 ≥ the
difference of means, neighbours are at least one step apart. Psappha: A 1/2 1/2 1/2 4/5
6/5 12/5 20/7 36/5 (depth 0-5.8 rad, 0.0 → 5.1 octaves), B 2/1 2/1 2/1 5/1 9/1 9/1 18/1
26/1, C 1/3 1/3 2/3 4/3 6/5 11/3 19/3 32/3, D 1/2 1/2 1/2 4/3 6/5 11/2 19/2 33/2;
neighbours 0.46-0.93 octave in the tables. A carrier alone is a sine at its number, so B's
softest accent and C's second sound on harmonic 2, an octave above the drum (kept: it
follows from the sieve; frames with FM keep the pitch). Tried and dropped on the way:
one pair's index ladder (wide, clear steps, but A = D: it reads only two numbers); the whole
complement as one modulator (voice-specific, but steps of 0.03-0.14); every pair by
brightness (mostly near-sines); the voice's numbers in turn (non-monotone and nine equal
frames for D on the 8 × 5 × 3 sieve, which the check caught).

**The presets (`serum.py`):** numFrames = frames × 2048; PHASE 0 and RAND 0 on both
oscillators (`kParamInitialPhase`, `kParamRandomPhase` in WTOscN.plainParams); FM depth
at velocity 127 = (pitch / 55,850)^¼, the swing equal to the pitch (index 1 at 1:1):
A, C 23.6%, B 19.6%, D 20.4%. `FM_PEAK_DEPTH` removed from `config.py`. As heard (four
strokes a velocity, after a warm-up note: the first stroke after loading renders
differently): brightness rises in equal steps, A 1.88 → 7.01 octaves above 50 Hz in
0.73-octave steps, B 0.54, C and D 0.70; neighbouring accents 0.54-0.92 octave apart
(`dois_49` 0.21-3.63, zig-zagging); repeats identical (`dois_49` up to 0.45). Mix peak
+0.04 dBFS at 0 dB, so the faders stay at -2 dB. Serum plays each track's stored state
sample for sample like its preset.

**Checked another way (`check.py`):** Serum's frame rule restated; the climb re-derived by
Bessel's series with its own quarter-radian scans; every frame matched (> 1 - 1e-6); the
brightness non-decreasing; the presets' frame counts, phase and FM depth recomputed. Eight
broken tables and six broken presets refused in the tests. 134 tests, ~60 s (`dois_49`
128, ~100 s); a render ~1 s. Installed: `Tables/sifters/dois_50`, `Presets/User/sifters/
dois_50`, and `dois_50.als` in the dois Project (byte-identical to `live/`).

## `dois_49`: FM frames, each a departure (2026-11-06)

The author: "i do like what you created, i especially like using fm to create interesting
waveforms. id like to see more dynamic fm wave forms where each frame represents a
departure from the other ones". `dois_49` is `dois_48` with a new wavetable rule; the
rhythm, accents, velocities and presets are unchanged (`dois_49.mid` = `dois_48.mid`
message for message, stamp aside; the presets value for value apart from name, description
and table folder). `dois_48` moved, unedited, into `archive/` (its `.venv` to the Trash as
"dois_48 venv"); it still renders its own files there, stamp aside.

**Measured first:** through the presets (velocity picks the frame) each voice plays only 8
of its 128 frames (velocities 1, 19 … 127), and `dois_48`'s tables held 40 distinct frames
repeated round the 128; its closest two played frames sat 0.08-0.17 octave apart.

**The rule (`wavetable.py`):** frame = sin(c t + I sin m t). c is one of the voice's numbers
as a harmonic (n, with 0 read as P), m one of its complement's: "what a voice leaves out
modulates what it keeps", the presets' rule inside each frame. B's own numbers alone gave
only 70 coprime pairs, too few for 128 frames. c and m coprime, so every frame is one cycle
and the drum keeps its pitch. I is the first index at which more than 0.1% of the energy
passes 2P - 1, the two-period bound (doubling then 24 halvings; 0.51-73 rad), cut there.
Candidates: 206 (A, B), 214 (C), 251 (D). Order: furthest-point (each frame the candidate
furthest from all before it) by the earth mover's distance along log2 of the harmonic
number, i.e. octaves the energy must move; the first pick is the lowest pair. The played
velocities (`compose.played_velocities`; the check reads them from the MIDI file) take the
first picks, lowest velocity first, the other frames the rest in order; a voice with fewer
candidates than frames goes round again. Every frame at one RMS, one gain to peak 0.95.
Retired: the cut, the register and the diagonal frame order (`frame_order`).

**Result:** all 128 frames differ in every table; the 8 played frames sit at least
0.77-0.95 octave apart. Through Serum 2.1.5 (pedalboard, a stroke per velocity, first 200
ms, 1/12-octave bands): the accent strokes sit on average 1.2-1.7 octaves apart (`dois_48`
~0.65); the closest pair A 0.32, B 0.12, C 0.35, D 0.42 (`dois_48` 0.19, 0.10, 0.16, 0.09).
B's loudest strokes converge because Serum's live FM at high velocity brightens every frame
alike. Brightness spreads 3.4-7.0 octaves above 50 Hz (`dois_48` 5.0-7.6).

**Level:** FM frames are dense, not spiky: strokes ~5 dB louder, mix RMS 12 dB higher; the
mix peaked +0.04 dBFS at 0 dB faders, so `LIVE_TRACK_GAIN_DB` = -2.0 (was +6), peak ~-2 dBFS
as before. Serum plays each track's stored state sample for sample like its preset.

**Checked another way (`check.py`):** every frame predicted by Jacobi-Anger (J_n(I) from the
Fourier series of exp(iI sin t)), each pair's depth by its own scan (half a radian at a
time) and halving, grouped by size so shallow pairs use short series; each frame matched to
a pair (correlation > 1 - 1e-6), nothing above 2P - 1 or at 0 Hz, sine phase, the
departure order verified pick by pick, one RMS, the peak. Writer and check depths agree to
4e-6 rad. Its first run caught a writer bug (0, read as P, sorted first, so the "lowest
pair" was (40, ·)). `tests/test_wavetables.py` rewritten with a synthesis and depth search
of its own: the drum's pitch (gcd 1), departures never growing, the played frames at least
0.7 octave apart, and seven broken tables refused (factory flag, a harmonic above the
bound, phase, level, a shallower depth, two frames swapped, the played velocities
ignored). 128 tests, ~100 s (was ~40 s; the 8 × 5 × 3 sieve alone takes 15 s, with 2,388 pairs a voice).

**Installed:** Serum's `sifters/dois_49` tables and presets, and `dois_49.als` in the dois
Project. Not opened in Live: `dois_48.als` was open there, and opening a second set makes
Live ask to save the first.

---

## `dois_48`: ready to work on, the same music (2026-10-27)

The author asked for every file to be reviewed for production, then for the repo to be
made ready to work on and the wavetables and presets checked in Ableton. `dois_48` is
`dois_47` with the review's fixes; `dois_47` moved, unedited, into `archive/`.

**Fixed:**
- **`--install-serum` deleted the author's files.** Replacing the version's Serum folders
  (the author's rule, 2026-10-19: versions never mix) used `os.remove`, so a preset saved
  by hand in `Presets/User/sifters/dois_47` was gone for good (tested: "dois_47 A (my
  tweak)"). Now `wavetable.install_files`: everything is copied into a staging folder beside
  the target first; a file the render does not make, or one of ours changed since (saved
  over in Serum), goes to `~/.Trash` under a free name (`wavetable.TRASH`; tests point it at
  a temporary folder), never deleted; then the new files move in.
- **Augmentation crashed** ("accent 'mod8' has 160 steps, voice has 320"):
  `sieve.voice_rhythm` applied the operation to sources tiled across the span, which the
  stretch made `factor` times too long. A derived voice now repeats the layer
  `build_binary` made; identical for every other relationship. Retrograde, union and
  augmentation had no end-to-end test; each now renders as a fifth voice (residues pinned
  in the test, since the search takes ~18 s each).
- **The provenance stamp missed `serum_init.json`**, which shapes every preset: it is now
  hashed with the `.py` files (tested).
- **Refusals print as messages**: `ValueError`/`KeyError` from `main()` exit with the
  message alone, no traceback; names without dashes (`compose.py install-serum`, which
  rendered and installed nothing) are refused. Both checked in `__main__`, not `main()`,
  because the tests call `main()` from scripts with arguments of their own.
- **Test speed**: the copies the tests make now leave out `.venv` (copying the 247 MB
  environment into each made the suite take 128 s instead of ~33 s). One unused import
  removed (`pyflakes` clean). 117 tests.

**Proven unchanged:** `dois_48.mid` equals `dois_47.mid` in every note and meta message
(the stamp text aside), the 8 tables byte for byte, and the 4 presets value for value apart
from the version name.

**Checked in Serum 2.1.5** (pedalboard, `component: processor`, a scratch script modelled
on `archive/dois_44_studies/serum_render.py`): the installed tables equal the rendered ones;
every installed preset loads, keeps its tables and FM warp when read back from Serum's own
state, differs from the init patch and from the same preset pointing at a missing table
(controls), and plays sample-identically to the installed `dois_47` preset. Velocity 1 ->
127 is ~6 dB louder over the first 60 ms and brighter (A 6.7 -> 11.1 kHz centroid, B 3.1 ->
11.0, C 6.6 -> 11.1, D 3.8 -> 11.0); all 8 velocities sound in every voice. Mix peaks -7.4
dBFS, RMS -32.4 dBFS, as before.

**The Live Set, part of every render (2026-11-05, the author's choice).** A 14th file,
`live/dois_48.als` (`live.py`): a track per voice named for it, its clip at bar 1, Serum 2 on
its preset, `TEMPO_BPM`, the shared meter (40/16), the loop on one statement, faders at
`LIVE_TRACK_GAIN_DB` (+6 dB; the mix peaks -2.0 dBFS at 48 kHz). `--install-serum` copies it
into `LIVE_PROJECT` (the dois Project), never over a set of that name already there ("kept
your ..."). A first version was hand-built on 2026-10-28 by a scratch script, lost with the
scratch folder; it was never opened and is in the Trash as "dois_48 (hand-built
2026-10-28).als".
- **Template**: `live_template.als` is that set (built from the author's `100926dois.als`,
  Live 12.4.6, four Serum MIDI tracks, the GrainDelay removed, clips moved to the
  arrangement) with each clip cut to one prototype note. Only values change. More voices
  copy a track; fewer drop them.
- **Serum's state, written without Serum**: a host stores a VST3 as hex `ProcessorState`/
  `ControllerState`; for Serum 2 each is an Xfer container (`serum.xfer_container`, shared
  with the presets). Processor = the preset's patch (as `serum.presets_for` makes it,
  without the six preset-file keys) plus `component: processor`; controller =
  `serum_controller.json` (Serum's own controller state, identical for every voice but the
  name) with `presetName`, which Serum shows. The plugin's 128 parameter slots are
  `ParameterId -1`, unmapped, so they cannot override the state.
- **Live's numbers**: tempo and meter are each a Manual value AND the main track's one
  envelope event; the meter code is (numerator - 1) + 99 * log2(denominator) (4/4 = 201,
  40/16 = 435); Live shows denominators 1-16 and numerators to 99, else `TIME_SIGNATURE`.
  Note times are beats at full double precision (D's triplets). A copied track needs new
  ids for every `AutomationTarget`, `ModulationTarget`, `Pointee`, `*ModulationTarget` and
  `ControllerTargets.N` (one numbering, below `NextPointeeId`), a new track id and device id;
  the rest of the ids are local.
- **Checked**: `check.check_live_set` reads it back with its own readers: every note equals
  the MIDI file's, every Serum patch value the preset file's, names, tempo, meter, loop,
  faders, ids. Tests switch `LIVE_PROJECT` off in every project copy, so no test reaches the
  author's folder; they also catch a changed note and a swapped state, and a fifth voice gets
  a fifth track. 128 tests, ~40 s. Through Serum (pedalboard): each track's stored state plays
  sample-identically to its installed preset. In **Live 12.4.15** (it auto-updated from 12.4.7;
  its log is now `~/Library/Preferences/Ableton/Live 12.4.15/Log.txt`): a five-voice test set
  and the installed `dois_48.als` both opened cleanly, the log reading "Loading document",
  "VST3: Restored: Serum 2" once per track, "Loaded document was created by Ableton Live
  12.4.6", and no warnings or errors. Opening a second set makes Live ask whether to save the
  first (a set from an older Live counts as changed): the author has to answer.

**Environment:** the project's `.venv` did not survive the move to ~/Developer; `dois_48`
has its own (`.venv/`, ignored by git). Claude Code keeps memory per opened folder:
sessions at ~/Developer/sifters started with none until the memory was copied in from the
~/Developer and old ~/Documents/Development records on 2026-10-27. The transcript of every
session from 2026-08-28 to 2026-10-23 (81 MB), which Claude Code deletes 30 days after last
use, is backed up with the old memory in `~/Developer/sifters-history` (2026-11-05).

**Left from the review, not done:** CI on GitHub (the repo has a remote), narrowing
`.gitignore`'s `.*` (it hides `.github/` and the archived versions' own `.gitignore`s),
splitting this file into a short current state and a history, pinning music21's own
dependencies, keeping regenerable wavetables out of git, and gathering the pre-engine pieces
(`amen`, `psappha`, `sixty`, `third`, `starbird`) and the two `archive/` folders into one.

---

## `dois_47`: one starting point (2026-10-20)

The author asked for the project to be simpler to work on, in Ableton, then for "a
starting off point for a composition", as efficient and focused as possible, with a
review of every iteration and principle: is the code production ready, and is the music
the right starting point?

**What it renders: 13 files.** `mid/dois_47.mid` (a track per voice, named A-D, one note
each, 36-39; 19,200 ticks, 40/16), `wavetables/` (A-D and not A-D), `presets/`
(`dois_47 A`-`D`: the FM pair at 1:1, velocity -> frame, level and FM depth, the author's
favourite from study 6). In Ableton: 120 BPM, drag the file in, the preset of the same
name on each track, loop. Every render ends by printing those steps.

**Removed, by the author's choice after measurement:** through the chosen presets (pitch
tracking off, velocity picks the frame) the lattice and canon sets were identical to the
static set, and the 13'20" forms had only 4 distinct sections of 40 (presence is fixed by
whether A and C strike at step s: B = not A, D = A and C), so the form broke "nothing
repeats identically" as heard. Gone: pitch.py, tuning.py, form.py, PITCH_MODES and the
lattice settings, FORM, TUNING, pieces/ and `--piece`, eight_five, VERSION. Earlier the
same day: the per-voice `_prime` and `_ensemble` files (exact copies of the four-track
file), sweeps, `.txt` sidecars, kit / 8:5 / 13:1 / note-picking presets. All of it is in
`archive/dois_46`, which still renders it. Form is built in Ableton, as the September
plan had it.

**Production fixes:** the provenance fingerprint hashed config's `_HERE` (`'_HERE'.isupper()`
is True), so identical music got a different stamp per folder: names starting with `_` are
now excluded (tested: two folders, same bytes). Unknown `--options` are refused
(`--install`, the studies' spelling, used to render and install nothing). Python < 3.14 gets
a clear message. A three-moduli sieve (8 x 5 x 3) now renders: only the lattice needed two
moduli (tested). `.gitignore` drops `* [2-9].*` conflict copies.

**Verified:** `dois_47.mid` = dois_46's static arrangement message for message; the 8
tables and 4 presets = dois_46's byte for byte / value for value; Serum renders the
presets sample-identically to dois_46's FM accents 1-1 (only after giving the decoded
patch `'component': 'processor'`; without it Serum silently keeps its init patch and every
comparison passes vacuously, caught by a broken-table control). Fresh venv from
requirements.txt: renders, all tests pass. 107 tests, ~30 s. Mix: four voices peak -7.4
dBFS, RMS -32 dBFS (very transient; raise gain in Ableton).

**Environment risks found:** the repo is in ~/Documents, which iCloud Drive syncs (Desktop
& Documents on): the likely source of the Finder " 2" duplicates in dois_40 and dois_46
(35 removed from archive/dois_46 to the Trash, all identical in music to their
originals). On 2026-10-22 the repo moved to ~/Developer/sifters, outside iCloud. Serum's preset format is
undocumented and pinned to 2.1.5. Old Serum folders (dois_39-46, eight_five) are left in
place: saved Ableton sets may load their tables by path.

**`dois_44_studies` moved into `archive/`** (author's request): `dois_series/` now holds
only `dois_47` and `archive/`. Four path constants changed from `HERE.parent / 'archive' /
...` to `HERE.parent / ...` (percussion, studies, serum_render: dois_44; fm_pairs:
dois_45); `.gitignore`'s audio paths followed. `studies.py` runs from there and rewrites
`summary.json` byte for byte.

**Stale staging folders.** Twice an empty `.staging-*` skeleton (empty mid/, wavetables/,
presets/) reappeared in the real dois_47 after a successful render; never in temp copies,
never reproducible in ~20 tries, no rmtree errors. Most likely iCloud restoring the synced
folder. Each render now removes earlier staging folders holding no files
(`midi.clear_stale_staging`), and test copies skip `.staging-*` (one had been copied into
every test project and failed test_atomic).

---

## `dois_46`: the instrument rendered with the music (2026-10-19)

The author chose to build the FM pairs (their favourite: the static set at 1:1) into the
engine. `serum.py` writes 32 Serum presets per piece into `presets/`: each voice's drum
(the kit's rule: pitch = attack rate x 2^KIT_OCTAVES_UP, decay = median gap, strike = d/P
of an octave over one step) and its FM pairs (complement table as modulator, ratios from
the sieve's numbers: 1:1, the two moduli, the diagonal), with velocity ('accents') or the
note ('lattice') picking the frame. `wavetable.py` adds each voice's complement table.
`--install-serum` installs tables and presets in folders labelled with the version
(`dois_46`, `dois_46 eight_five`; preset names carry the same label) and REPLACES that
folder's files, at the author's request that versions never combine. No Serum or
extra library needed: its own CBOR encoder (pinned to RFC 8949's examples) and Python
3.14's `compression.zstd`; every patch starts from `serum_init.json` (Serum 2.1.5's init).
`check.py` reads every preset back with its own CBOR/container reader and recomputes each
derived number (pitch from OCT/SEM/FINE, decays, strike, ratio, routings).

Proven: MIDI, voice tables and tuning identical to dois_45 (39 files); complement tables
byte-identical to the study's; all 32 presets decode to the study's patches apart from
names/paths; Serum loading the engine's files renders sample-identically. 136 tests (17
new: encoder vectors, preset numbers, four tamper cases, install, labelled folders). `dois_45` archived;
`fm_pairs.py` now reads `archive/dois_45`. Chosen settings: KIT_OCTAVES_UP 5, KIT_LEVEL
0.35, FM_PEAK_DEPTH 1.0.

---

## FM pairs — `dois_44_studies` study 6 (2026-10-19)

The author asked about more dynamic wavetables through FM. Live FM in Serum (warp
`kFM_OSC` on osc A, osc B enabled at volume 0) with each voice modulated by its own
complement table (not A = B's table byte for byte; not C, not D new); FM depth on its own
envelope (env 3) decaying over the voice's median gap, scaled by velocity via source
`[4, 16]`; ratios 1:1, 8:5 (moduli), 13:1 (diagonal). B's loudest stroke opens near 11 kHz
(kit 3.4) and settles after 150 ms. On the kit's one-step strike envelope the FM was a
15-40 ms click. Baked FM (`fm_tables.py`, depth on the frame axis) is bounded to 0.03 rad
with the voice's frame as carrier under the two-period rule, so baked uses a sine carrier
(2.2-2.35 rad): a different, low drum. 28 presets in `presets/fm_pairs/` and Serum's
User → sifters → dois_44 studies FM pairs (the kit's in dois_44 studies kit), every
.vstpreset round-tripped. The author's favourite so far:
the static set with FM pairs at 1:1. Page: https://claude.ai/artifact/XrFuerXrwPae3PEVcgXhc5

---

## `dois_44_studies` — five ideas built to be heard (2026-10-12)

`sifters/dois_series/dois_44_studies/`: the ideas the review raised but did not build, each
on dois_44 with one change, as MIDI, wavetables (in Serum under sifters → dois_44
experiments) and audio previews synthesised in Python by `preview.py` — not by Serum. Not
versions of the piece; each README section lists what holds, what diverges, what was
chosen. (1) a second moving accent, 16 velocity states — extends Principle IV, B and D fall
short of the full profile (14/16, 12/16); (2) A and C orchestrated by the sieve's seven
clauses — depends on the sieve's spelling; (3) FM wavetables: an 8 × 5 grid table (ratio,
depth), brightness 4.4 octaves, and a PM table with the voice's own frame as modulator,
depth derived from the two-period bound; (4) a prolation canon at all eight divisors of 40,
100 s — no span accent, so it repeats identically on purpose; (5) the four powers of ×13
(×13, ×37, ×9, ×1), one per voice. `python3 studies.py` rebuilds everything in ~5 s; the
audio is not in git. The superseded `dois_40 experiments` prototypes were moved out of
Serum to the Trash on the author's say-so.

---

## `eight_five` — a piece at 8:5 (2026-10-12)

(Now `archive/eight_five/`; from `dois_45` it is `pieces/eight_five.py`.)
`sifters/eight_five/`: the `dois_44` engine, unchanged, with D on a quintuplet eighth (192
ticks) — 8:5 against the sixteenth, the sieve's own moduli, where the series uses 4:3.
Parity 38,400 ticks (40 s); A/B/C restate 8 times, D 5; span moduli 64 and 25 (mod 25
exhaustive over 100,000 half-full sets, mod 64 a local search that says so); closest passes
7 apart; forms 26'40". No sweep tables for A/B/C (320 steps > Serum's 256 frames). 7 piece
tests; the engine's tests are `dois_44`'s. Unheard.

---

## `dois_44`: a form read from the sieve (2026-10-12)

`form.py`: the lattice and canon sets also render as a 40-section form, one section per step
of the period, each a whole parity statement. Voice X plays in section s iff its layer has
an attack at step s (A 27, B the other 13, C 27, D 20); each section reads the lattice s
steps on (transposition 13s mod 40), so all 40 differ — checked from the file section by
section, and refused when the transposition is removed. 768,000 ticks, 13'20" at 120 BPM.
No static form: its sections would repeat. The form question "code or DAW" (open since
`dois_12`) gets a derived answer offered as material; nothing existing changed. dois_09's
form used hand-set density thresholds; this uses membership.

110 tests. Unheard.

---

## `dois_43`: a canon in pitch, the period as an octave (2026-10-12)

**Canon set.** `canon` reads the lattice at the step each note descends from
(`pitch.source_step`: a shift reads back by its distance, retrograde reflects,
augmentation divides; complement/intersection keep the step). C becomes A's melody 13
steps later, note for note; A–C meetings go from 80/80 unisons to 80/80 at 31 steps. This
answers the heterophony-or-counterpoint question open since `dois_15`, without changing
`lattice`: it is a third set. Checked from the files, origins recomputed in `check.py`.

**Tuning.** `tuning.py` writes the period as one octave (`.tun`; `.scl` + `.kbm` for
MTS-ESP), root MIDI 36 at 65.41 Hz. ×13 = 390 ¢ ≈ 5/4, +9 = 270 ¢ ≈ 7/6, 31 = 930 ¢ ≈ 12/7; the
canon's −31 fold notes become octave-equivalent. The original `archive/sifters_orig` had a
40-step Scala scale; this is its return, applied to the lattice. Unheard.

**Held notes.** `ARTICULATION = 'held'`: each note lasts to its voice's next attack. Default
`'step'`, so no existing file changed. 18 MIDI files per render now.

102 tests. Static and lattice identical to `dois_42`.

---

## `dois_42`: the span accent fills half of every block (2026-10-12)

**Why.** The passes were nearly identical: A's four differed at 6–7 of 27 attacks, B's at 6
of 13. The span accent fired on 5 of 32 positions — `dois_34`'s cap of five residues, ties to
fewer.

**The arithmetic, now the rule.** Pass k reads (k·L + i) mod M; with L = 40, M = 32 that is
four positions 8 apart — a block of four, 8 blocks. An attack whose block holds f of n
positions separates f(n−f) pass pairs, maximal at f = n/2, so the TOTAL pass difference is
maximal exactly when every block is half full: the accent takes half its modulus, derived.
Among the 1,679,616 half-full sets (exhaustive, meet-in-the-middle, under a second), leximin
over every pass pair, then lowest residues: `{32: (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 13, 18, 20,
22, 27, 31), 3: (0,)}`. One set per span modulus now (`SPAN_RESIDUES`, a dict); D's 1-of-3 is
its own half and unchanged.

**Result.** Closest passes 8 apart (B's ceiling under one binary accent, proved by the same
block count); A 17–19, C 18 in every pair, D 12–15 unchanged. Notes identical to `dois_35`;
744 of 1,968 note events changed velocity (A, B, C). Velocity table unchanged. Cost: rare
states are less rare (A's 127 sounds 14 times, was 3). 120/180 improves from 2 to 6 even
though its moduli (96, 64) need the local search. Search code moved to `span.py`.

91 tests. Not yet heard.

---

## `dois_41`: a register for every frame, and one derived number (2026-10-12)

**Why.** The author, on `dois_40`: "each frame is so similar." Right, and `dois_40`'s own
figure (neighbours 39–45 dB apart) was the wrong measure — it counted a missing harmonic as
a huge difference. Measured as the ear hears it (spectral centroid, octaves), `dois_40`'s
128 frames spanned 0.17: every frame lived in harmonics 1..40.

**The rule now.** Frame *i* reads one period of the sieve from *i* + 1 (`dois_40`'s reading)
and sounds it from just above its cut *c* = 13·*i* mod 40: harmonic *c* + *h* sounds when
*i* + *h* is in the sieve. 40 distinct frames per voice; register spans 1.53 octaves across
the table and 0.55 between neighbours; lattice-melody steps 0.62; harmonics stop at 79 (two
periods), so a fixed-pitch oscillator at middle C stays under 22 kHz. One gain per table
(ChatGPT's 0.4–1.2 dB level drift, fixed and checked).

**Found on the way.** (1) The leap prototypes I installed reached harmonic 166; the guide
never says what pitch a non-tracking oscillator plays, and at middle C a third of their
frames would be silent. (2) A rule that only moves the cut — residue m at harmonic m —
changes a frame only when the cut crosses a member, so a voice gets as many frames as it
has attacks: B had 14, and two of its velocity states shared one. Reading from *i* keeps 40.

**One derived number.** 13 = 5 + 8 is the lattice's diagonal, sum(P/m) — `sieve.diagonal`.
C's `shift_amount` is now `'diagonal'` (13 for psappha, no note moved), and the wavetables'
frame order uses it too. For other sieves it follows the sieve: 12 for 7×5 (renders, 8/8),
14 for 11×3 (D too sparse; refused with the full-profile message, nothing written — a
number restores the old behaviour).

**Housekeeping.** Augmentation was `np.repeat` (an attack became `factor` attacks), now
spaced; `check.py` imports `tile_to`; `sieve_moduli` cached (the 'diagonal' shift made the
suite 10× slower without it); install path `Tables/sifters/<version>/`; the stale "up to
four residues below 16" corrected in config and README; D's meaning stated — an
intersection of step numbers re-timed on the triplet grid, only 10 of its 60 notes land on
a real A–C coincidence. The three Finder duplicates in `dois_40/mid/` removed (ad2650d);
ChatGPT's 2026-10-12 review committed as [GPT] (a6df2a4).

89 tests. MIDI notes and velocities identical to `dois_40`. Not yet heard.

---

## `dois_40`: a frame for every whole number (2026-10-11)

**The first listening.** The author heard `dois_39`'s tables in Serum 2 and found the frames
too alike, "like a distorted sine wave". Measured, they were: 71–85% of each frame's energy
in the fundamental, 88–96% in three harmonics, frames correlated 0.95–0.98. The 1/h rolloff
gave the lows nearly everything; accent states only nudged a few harmonics.

**The author's terms.** Pitch-centric is not required; complexity or noise is welcome where
the sieve supplies it; and NOTE (with pitch tracking OFF) or VELO will drive wavetable
position. Also asked: what the table would be with no choices at all.

**Five designs, measured before choosing** (each also auditioned in Serum as a prototype):
rhythm AND accents as pulses (collapsed to 4–5 timbres on B and D; empty frame on A); attacks
raised by agreement with the state, smoothed to one period (8 distinct, but built of choices);
fully derived at one step per sample (the sieve repeats, so it buzzes rather than varies;
energy at harmonic 51+, above what Serum keeps at most pitches); sieve-seeded noise from a
40-bit LFSR seeded with the sieve (genuinely noisy, little to choose between frames); and
**whole number i -> harmonic h sounds iff i + h is in the sieve**: no choices, 40 of 40
distinct timbres, neighbours 39–45 dB apart, the 8 velocity levels 21–42 dB apart.

**Why it fits.** A note number is a whole number and so is a velocity; the sieve is a rule
about whole numbers; so it needs no mapping. The lattice set's notes cover every residue of
the period, so with pitch tracking off the PITCH lattice becomes a TIMBRE lattice. B (the
complement) holds the harmonics A's frame lacks; C (the canon) holds A's timbres 13 frames
along. 128 frames, because MIDI values run 0–127 and NOTE/VELO at default put v on frame v.

**Install fixed.** `dois_39` assumed Serum's default presets folder; this user's Serum reads
`Documents/Production/VSTs/Xfer Records/Serum 2 Presets` (from `Serum2Prefs.json`). Tables
now go to `Tables/sifters dois_40/` — one top-level folder per project and version, at the
author's request; Serum scans no deeper. The earlier tables were reorganised the same way
into `sifters dois_39` and `sifters dois_39 experiments`, after checking no saved preset
referred to them.

Removed: `WAVETABLE_EMPHASIS`, `WAVETABLE_ROLLOFF`, `emphasis_set.py` — nothing is chosen any
more. 80 tests. MIDI identical to `dois_35`; renders byte-identical. `dois_40` not yet heard.

---

## `dois_39`: the wavetables, as Serum 2's own guide says (2026-10-10)

Serum 2 still asked how to import `dois_38`'s tables, and the author asked for Serum 2's
documentation to be read — all of it — before building. The official User Guide is on
this Mac (`Documents/Production/VSTs/Xfer Records/Serum 2 Presets/Serum 2 User Guide.pdf`,
355 pages). At first only ~25 targeted pages were read; asked directly, I said so, then
read the oscillator, Wavetable Editor, import, modulation, voicing and file-structure
chapters in full and searched all 355 pages for anything else.

**I had marked the tables as factory ones.** The `clm ` marker is `<!>2048 BC000000`: B is
blending between frames (0 none, 1 crossfade, 2-4 spectral), C is the Serum factory flag
— "do not set to 1 for custom wavetables". `dois_38` copied `11000000` from Serum's own
files. Now `00000000`.

**The prompt is Serum's design.** Dragging any WAV onto an oscillator offers import
methods (guide p. 292), so the file was never the cause. Tables in a folder directly
inside Serum's `Tables` (not deeper, p. 345) appear in the wavetable menu and load with no
import step: `compose.py --install-serum` copies them to `Tables/sifters`. A plain render
never writes outside the project, and no test does. `.txt` sidecars (`[2048]`,
`[no interp]`, p. 295) cover drag-and-drop.

**Eight velocity frames, not 128.** The author saw "many frames almost the same": 120 of
128 were band duplicates. Serum does not blend frames unless asked (p. 347), so each
velocity plays the frame it lands on; all land within 0.06 of a frame of their own.

**The near-identical timbres, measured.** The closest pair differs only by the span
accent, whose sieve marks a handful of the 40 harmonics. Mean difference stays small at
any emphasis (A: 0.6 dB at 3, 1.2 at 20), but those few harmonics move 11 -> 25 dB.
Stronger emphasis sharpens a peak; it does not change the whole colour. `emphasis_set.py`
writes the velocity tables at 3, 8 and 20 into `listening/` for the author to choose.

**Also from the guide**: Embed in Preset when saving (p. 303); Smooth Interpolation on WT
POS for gliding (p. 46); the matrix curve to reshape a routing (p. 211); Limit Same Note
Poly to 1 (p. 217); Warp modes for brightening low notes downstream (pp. 50-57). The guide
advises dull-to-bright frame order (p. 346); the velocity table's order IS the velocity
table, and each note jumps to its frame rather than sweeping, so it is kept.

77 tests. MIDI note events identical to `dois_35`; renders byte-identical.

---

## `dois_38`: the wavetables reworked, and three questions measured (2026-10-10)

The author imported `dois_37`'s wavetables into Serum 2, which asked for a frame size,
and asked whether this was the best way to make them. The answer, built here:

**Serum 2's exact format.** The 288 factory tables Serum 2 installs were read to find the
real layout instead of guessing: 32-bit float, mono, `clm ` chunk
`<!>2048 11000000 wavetable (www.xferrecords.com)` (240 of 288 use `11000000`, the rest
`21000000`). `dois_37` had written 24-bit integers and zeros for the flags. The new
format chunk is byte-for-byte identical to Serum's own. Serum itself is still unverified.

**The mapping — and a correction from the author.** I proposed reading the sieve up to
~1,000 harmonics, calling 40 "just where it starts repeating". The author: *"40 isn't just
a random number though, it represents the periodicity of the sieve."* Right, and decisive:
stating the period once in frequency is Principle I in another domain, and repeating it
up the spectrum would be padding — 1,023 isn't even a multiple of 40. So: harmonic h
sounds if h is in the sieve, for h = 1..period, fundamental always. That removes
`dois_37`'s step-n-to-harmonic-n+1 offset and keeps exactly one period. Cost, accepted
and documented: low notes are dark; brighten downstream in Serum, not in the derivation.

**I was wrong about phases, and measured it.** I'd said in-phase partials make a tall,
harsh spike and spread phases would be smoother. Measured over every frame, peak-to-
average went 1.65 in phase -> 1.90 Newman, 1.79 Schroeder: spreading made it 1.2 dB
quieter. Those phases suit FLAT spectra; 1/h in phase is a sawtooth's shape. Reverted;
phases stay identical in every frame, which keeps Serum's in-between positions clean.

**128 velocity frames** (frame v = velocity v, each timbre filling a band) replace eight,
which left the lowest level ~5% of a frame off. **A sweep table** per voice follows the
whole parity statement step by step and closes on itself — carrying the span accent's
drift, which a frame per state cannot.

**Three open questions, measured; the piece unchanged by all three:**
- local span search vs exhaustive, on psappha: both reach 6 (local in 0.2s) — evidence
  that 120/180's weak result is the material, not the search;
- a sixth residue: also 6. `most = 5` is now measured enough on this sieve, not assumed;
- weather sizes: density cannot arbitrate between sizes (bigger sets count more attacks),
  and the full-profile requirement is satisfiable at nearly every size. Half stays a
  stated choice.

**Also:** the lattice explained with a worked example (ChatGPT's "the sieve decides when,
the lattice decides pitch"); Serum setup and retrigger notes — where notes abut, the
note-off always comes first, 127 of 127; `requirements.txt` pinning mido 1.3.3, music21
10.5.0, numpy 2.4.6; `*.asd` ignored. The author set `Development` to Keep Downloaded;
imports went from ~60s to under one.

70 tests. MIDI note events identical to `dois_35`; renders byte-identical.

---

## `dois_37`: Serum wavetables from the sieve (2026-10-07)

The author is considering moving from the Moog Grandmother to Serum 2. Of the options
discussed (the sieve as a waveform, as a spectrum, the velocity profile as wavetable
position, the parity cycle as a slow sweep), the author chose to build the third.

**What it is.** One WAV per voice, 8 frames x 2048 samples, one frame per accent state,
ordered by the velocity table — so velocity level k selects frame k when Serum routes
velocity to wavetable position. Each frame's spectrum is the voice's rhythm (step n sets
harmonic n+1, fundamental always on, 1/h rolloff), with each firing accent lifting the
harmonics its steps mark by `WAVETABLE_EMPHASIS` x its rarity. The MIDI is unchanged.

**Why it fits the piece.** Velocity was always meant as a control signal, not loudness.
On the Grandmother it could reach only a few destinations; in Serum it selects the whole
sound. And Serum takes MIDI pitch, so the `lattice` set — parked because the Grandmother
cannot take pitch as CV — is playable again.

**Verified independently**: read back with the stdlib `wave` module, each frame measured
with an FFT against a spectrum rebuilt from config, in the order of the velocity table
rebuilt in `check.py`. Two tests break a wavetable on purpose and require a refusal with
nothing reaching `mid/`. macOS `afinfo` reads them as valid 24-bit WAV.

**Not verified**: that Serum accepts the `clm ` frame-size marker as written. The flag
digits after `<!>2048` are zeros because their meaning is unknown to me. If Serum asks,
2048-sample frames import it correctly.

**A design property to listen for, not a bug**: brightness does not rise with velocity.
An accent lifts the harmonics its residues mark, and those can be low; on A, frame 3 is
the darkest. "Rarer is more coloured", not "rarer is brighter".

66 tests. MIDI note events identical to `dois_35`; MIDI and WAV renders byte-identical
on re-render.

---

## `dois_36`: any combination of base durations (2026-10-06)

The author extended Principle VII: the code must work for any sieve **or any combination
of base durations**. No combination but sixteenths-against-triplet had ever been run.

**Measured first, through the real pipeline:** of nine combinations, five rendered,
three were refused, and one (120 against 180) would have needed 64.6 million candidates —
about three hours. **Now all nine render with every voice at 8/8**, and this piece's
twelve files are note-for-note and velocity-for-velocity identical to `dois_35`.

What broke, in the order it was found — each fix exposed the next:

1. **Single-pass voices got an accent that never switches.** When one pass reaches
   parity, `required_modulus` returned 1. The voice now takes its own layer as the
   modulus, which still ends it after one pass. Not its smallest factor: a 2-step
   accent was MEASURED at 7 of 8, because evenness is already fixed by the 8-step
   weather cycle — any short cycle inside one pass is built from the same steps as the
   weather.
2. **The checker read file length from the last note.** A single pass ending on a rest
   came back a step short and failed the derivation check on correct music. Several
   passes had always masked it. It now reads where the track ends.
3. **`state_ceilings` assumed every attack recurs.** "Twice the combinations met" is
   right when a voice repeats — the same attack comes round each pass, span accent on
   one time, off another. In one pass an attack happens once. With every voice on one
   unit, B met the both-accents combination at a single attack: real maximum 7, promised
   8. Ceilings and the weather's requirement now count OCCURRENCES across passes
   (`accents.states_reachable`). This was the unproven "2x" assumption I had pointed
   ChatGPT at in Round 10, and it failed exactly where I said it might.
4. **Searches too large to run.** Above 300,000 candidates, `local_span_search` takes
   over: deterministic, one change at a time, stops when nothing helps, and says it may
   have missed the best. 120/180 renders in about a second, with a weak but honest
   result — closest passes 2 steps apart, against 6 here.
5. **The weather fallback** ChatGPT flagged (2026-10-05) now refuses instead of rendering
   a voice short of the profile behind a printed warning.

Also from that review: the lattice and the weather read the moduli through one function,
`sieve.sieve_moduli`, cross-checked against music21's own parse.

**ChatGPT's review was wrong on one point, and the fault was mine:** it listed export
atomicity as open, but `dois_33` staged exports. The "Where things stand" summary at the
top of `FOR_CHATGPT.md` still said otherwise; rewritten.

**Working environment.** The repo and its `.venv` live in iCloud-synced `Documents`,
and evicted ("dataless") files made every import and `git status` hang for minutes. This
round ran in a fresh environment outside iCloud with identical library versions,
confirmed by reproducing `dois_35`'s twelve files byte for byte. Setting the
`Development` folder to **Keep Downloaded** in Finder prevents it.

58 tests.

---

## `dois_35`: the whole velocity profile, in every voice (2026-10-02)

### Parity restated as a minimum (2026-10-02)

The author added a rule to the weather: *"the accent sieves should achieve the exact
minimum duration for all voices to achieve parity... so the accents should achieve the
minimum possible duration to achieve parity."*

**It already held.** `parity_point` is an LCM — minimal by construction — and
`require_first_parity` asserts the voices land on it, with `check.py` confirming it from
the written files. What was missing was any test of the DEFINITION rather than the
arithmetic: nothing would have noticed if the LCM were replaced by a multiple of itself,
or if `required_modulus` started choosing loosely. Four tests now pin it (Principle II,
restated below): the parity point checked minimal by brute force rather than by trusting
`math.lcm`; each accent profile exactly 19200 and not a multiple; each span accent on the
smallest modulus that reaches parity; and the weather's period dividing every note layer
so it cannot extend the profile at all.

Measured: nothing below 19200 is a common ending for A/B/C (4800 each) and D (6400); every
profile is exactly 19200; no modulus below 32 reaches it for A/B/C, none below 3 for D.
No music changed — tests are not part of the fingerprint, and the twelve files are
byte-identical.

The author stated three requirements for the accents:

> each repeat of each voice has unique velocities despite possibly identical rhythms and
> pitches; the entirety of the velocity profile expressed; and the profile exactly the
> duration the voice needs to reach parity with the others.

1 and 3 already held — `dois_27` asserts distinct passes, `dois_32` asserts the accents
span exactly the restatements parity costs. **2 did not, and could not.**

**Why the weather was blocking it.** `derive_weather` took the densest half of each
modulus INDEPENDENTLY, which is blind to what the combination does to each voice. On
psappha it chose mod8 = 8@1|8@3|8@4|8@6, and B has not one attack where that accent and
the mod-5 accent fire together:

```
B: mod8=off mod5=off  8 attacks     mod8=ON  mod5=off  2 attacks
   mod8=off mod5=ON   3 attacks     mod8=ON  mod5=ON   0   <-- NEVER
```

So two of the eight velocities could never sound in B, whatever the span accent did. Its
ceiling was 6. Every version from `dois_28` to `dois_34` reported "B 6/6" as a success,
and in its own terms it was: B was at its ceiling. The ceiling was the problem.

**The fix is a constraint, not a different number.** Choosing the weather is now a search
with the requirement inside it — the same shape the span residues already had. Of the 700
densest-half candidates, **642 satisfy it**; the blind rule simply landed on one of the 58
that do not. The densest that satisfies it is mod8 = 8@1|8@3|8@4|8@5, mod5 = 5@1|5@3: one
attack less dense in mod8, mod5 unchanged, every voice at 8/8. Span residues and pass
difference are untouched — still (0, 9, 10, 21, 31), still 6.

**It generalises** (Principle VII): 7x5 and 11x3 both reach 8/8 in every voice now, where
7x5 previously left B and D short. A sieve where no weather manages it is still possible,
and then the derivation says so and uses the densest rather than refusing.

**A ranking mistake worth remembering.** My first version ranked each modulus separately
and took the first satisfying combination in that order. That is not the same as ranking
whole weathers by total density: it preferred keeping mod8 at its densest and changing
mod5 instead, an equally dense weather that cost a step of pass difference (5 rather
than 6). `favour()` in `accents.py` carries the note.

**`tests/test_requirements.py`** states all three requirements as tests read from the
rendered MIDI, including two that stop them passing by accident: one confirms the rhythm
really is identical on every pass (otherwise requirement 1 is trivial), and one pins the
`dois_34` weather and asserts B falls to 6 — the test that gives this version its reason
to exist.

83 of the 656 velocities moved. No note moved. 41 tests, 41s. Re-rendering leaves every
file byte-identical.

---

## `dois_34`: the search bounds measured, and the last arbitrary number removed (2026-09-30)

The first musical change since `dois_30`, and it was authorised after measurement rather
than argued for. **No note moved** — onsets, durations, pitches and channels are still
exactly `dois_30`'s, asserted field by field. 124 of the 656 velocities changed.

**What the bounds were costing.** "Up to four residues below 16" was mine, with no reason
behind either number. Measured on the psappha sieve:

| bound | candidates | best weakest-pass-difference | time |
|---|---|---|---|
| ≤4 residues below 16 (`dois_30`–`dois_33`) | 2,516 | 4 | 1.5s |
| ≤4 residues below 32 | 41,448 | **4**, same set | 23s |
| ≤5 residues below 32 | 242,824 | **6**, at (0, 9, 10, 21, 31) | 158s |

The "16" never bound anything. `largest` is now the span accent's own modulus, which
`span_accent` already uses as its cutoff, so that number is derived rather than chosen.
The SIZE was the real bound: a fifth residue takes the two most similar passes anywhere
in the piece from 4 steps apart to 6 — the measure `dois_30` was built to maximise.

**Making it affordable, exactly rather than approximately.** 158s per render was not
shippable and would have made the suite take an hour. `sieve.py` now evaluates a union of
ONE modulus (`M@a|M@b|...`) with numpy instead of music21 — that is the shape the search
builds for every candidate, and parsing it was the slowest thing in the program.
`nominal_period` takes the same shortcut and `true_period` is cached.
`tests/test_fast_path.py` asserts the shortcut equals music21 on every union of every
modulus up to 40 over every span used here, and that anything else — the base sieves, the
intersections, the complements — still goes to music21. **A render went from 1.8s to
0.3s**; the full search from 158s to 37s.

**The answer is pinned, and the pin is checked.** `config.SPAN_RESIDUE_SOURCE` now carries
(0, 9, 10, 21, 31), which is exactly what the search derives, so a render does not repeat
a 37s search. `tests/test_derivation.py` runs the real search and fails if it ever chooses
differently. Change the sieve and it goes back to `None` — the test helper does that
automatically when a test overrides the sieve, and the preflight refuses residues that do
not suit a new one.

**The Max device is marked.** `dois_10/max/sieve.js` hard-codes arrays measured today at
15 attacks per 40 steps — the uncorrected sieve — on 120-step voices. It now says so at
the top of the file, and CONTEXT's reference says why. Its transport logic is still the
right approach for a Max for Live device; the arrays are not.

34 tests, 49s. Re-rendering leaves every file byte-identical.

**Still open:** `most = 5` is still a chosen stopping point — six and beyond have not been
measured. And the real one, unchanged: no version of this has been heard on the
Grandmother.

---

## `dois_33`: the ceiling verified, and mid/ made safe (2026-09-30)

Two items off the list, neither musical. Still 1,968 note events identical to `dois_30`.

**The ceiling was never checked, and it is the number everything hangs on.**
`state_ceilings` claims a voice can reach 2 x (the weather combinations occurring at its
attack steps) velocity states. Every version since `dois_28` searches for residues that
put every voice AT that number, so a wrong claim would mean refusing sieves that work or
settling for less than they can give — and nothing verified it. I brute-forced the same
search space and compared:

| | psappha | 7x5 |
|---|---|---|
| A | claims 8, reaches 8 | 8 / 8 |
| B | claims 6, reaches 6 | 6 / 6 |
| C | claims 8, reaches 8 | 8 / 8 |
| D | claims 8, reaches 8 | 6 / 6 |

Exact in both directions on both sieves — never exceeded (which would be an
under-estimate) and always reached (an over-estimate would make the search refuse
workable sieves). `tests/test_ceilings.py` keeps it honest and costs under three seconds,
because `evaluate()` is cached.

**Renders are staged.** `dois_31` stopped a bad SETTING from replacing the twelve files.
This is the other half: a failure during rendering or verification. Each mode used to be
written straight into `mid/` and checked afterwards, so a mode that failed verification
had already replaced your files by the time you were told, and a crash between the two
modes left six new files beside six old ones. Now everything renders into a staging
folder beside `mid/` and moves in only once every mode has written AND verified.

`midi.output_dir()` is the one indirection; `staged_output()` and `commit_staged()` are
the two ends. The staging folder is a sibling of `mid/`, so the move is a rename. Honest
about the guarantee: `os.replace` is atomic per FILE, and the twelve are not one
transaction — a directory swap would take the other files in `mid/` with it — but every
byte is written and verified before the first replace, so what is left is directory
operations with no work between them. Two tests break the render on purpose (a mode that
fails verification, a write that dies at the eighth file) and require `mid/` byte-identical
afterwards, with no staging folder left behind. 27 tests, 50s.

**What is left on the list:** the search bounds (four residues below 16) are still mine
rather than the sieve's, and nothing has measured what dropping them would cost. And the
real one — no version of this has been heard on the Grandmother. Every check in this
project is structural.

---

## `dois_32`: three failures, three answers (2026-09-30)

ChatGPT replied to Round 8 with something better than a bug report: a **proof**. Its note
is in FOR_CLAUDE.md. No music changed — the twelve exports are still identical to
`dois_30` at all 1,968 note events.

**The count.** A voice restates its note layer to reach parity. The weather is static, so
it marks the same attacks identically on every pass; only the span accent varies, and it
is one binary accent. A voice with k attacks in its layer therefore has **at most 2^k**
distinguishable passes, whatever residues are chosen. For the sparse 12-step sieve
`(4@0|4@1)&3@1|4@2`: D = A ∩ C = {2}, one attack, three passes needed, capacity 2. 3 > 2,
so no residue set exists — not "none was found". I recomputed all of it with the
project's own code and every figure in GPT's note matches: A = {1,2,4,6,10},
C = {2,3,5,7,11}, D = {2}, first parity 5760 ticks.

Necessary, not sufficient — being inside the bound does not make a set reachable. Only
the failure direction proves anything, and the code says so.

**Why it mattered more than the arithmetic.** Up to `dois_31` three unrelated failures
printed one sentence, and that sentence ended "The sieve, the basic units or the weather
has to change":

1. **first convergence** — arithmetic, always exists, never the problem;
2. **capacity** — the count above, and a proof when it fails;
3. **the bounded search plus my own selection rules** — proves nothing about the sieve.

The third is the one that was actually dishonest. The search requires distinct passes AND
every voice at its state ceiling. If a set satisfied Principle IV and only the ceiling
failed, the run still told the author to change their sieve — when the ceiling is a
selection rule I chose in `dois_28`, and one the author has explicitly said is not
required ("not all states need to be used by each voice"). `no_residues_message` now
separates the two: it names the set that satisfies Principle IV, names the voice that
fell short of its ceiling, and calls the ceiling a selection rule.

**What did not change.** The selection policy itself. The ceiling rule stays as chosen in
`dois_28`; only its failure is now reported honestly. 22 tests, 36s. Re-rendering leaves
every file byte-identical.

---

## `dois_31`: three refusals that could not refuse (2026-09-30)

ChatGPT forked `dois_30` into `dois_30(gpt)` and found three defects. All three
reproduce; all three are fixed here. **No music changed** — the twelve exports are
identical to `dois_30` note for note, asserted from a fixture of its own files.

**1. A weather named in config skipped the static check.** `derive_weather` refuses a
modulus that does not divide the note layer, but `config.WEATHER or derive_weather(...)`
means an explicit weather never reaches that code. Reproduced: adding `mod7 = 7@0` to the
weather made `dois_30` **replace all twelve files** with 134400-tick renders — seven
times parity — and only then report FAILED. `check.py`'s parity assertion (added in
`dois_27`) did catch it, which is the good news; the bad news is that it catches it after
the renders are gone. `require_static_weather` now checks the expression's MEASURED
period against every note layer before the residue search runs.

**2. The refusal for duplicate passes could not run.** `require_distinct_passes` called
`search_residue_source` — deleted during the `dois_30` edits — with a `field` that is a
local closure in `main()`, then formatted `tuple(config.SPAN_RESIDUE_SOURCE)`, which is
`None` by default. Three errors in one branch. `SPAN_RESIDUE_SOURCE = (0,)` gave
`NameError: name 'search_residue_source' is not defined` instead of an explanation. The
refusal itself still held — nothing was written — so this was a broken diagnostic, not
lost work. It now names the voice and the pass pair and points at `--suggest-span`.

**3. And here is why neither was caught.** The test helper substituted on
`WEATHER = {...}` and `SPAN_RESIDUE_SOURCE = (...)`. Both settings have defaulted to
`None` since `dois_27`, so neither pattern matched, `re.sub` returned the text unchanged,
and **every test that passed an explicit weather silently re-ran the default config.**
The explicit-weather path — the one with the bug — was never executed by anything. The
tests still passed, because what they actually ran was fine.

The lesson is about the shape of the failure, not the regex: a substitution that matches
nothing is silent by design. `project_copy` now reads every setting back out of the
written config and raises if it did not land, and a test renames a setting to prove the
helper fails loudly when an override stops matching.

**What the new tests are worth.** `test_preflight.py` renders twelve real files, breaks
the config, and requires every byte of the twelve to survive, plus no `NameError` and no
`Saved:`. That shape — protect the output, not just the message — is ChatGPT's and is
worth keeping. 19 tests, 36s.

`require_first_parity` is adopted as well, though with a static weather and a derived
span modulus I could not construct a config that reaches it; its docstring says so rather
than implying it guards a live case.

**Also fixed:** `config.py` still described `dois_28`'s "first working set" search rather
than `dois_30`'s max-min selection — ChatGPT flagged it, and it is the comment a user
reads first. The documentation sweep two days ago covered the READMEs and the root
documents but not the in-code commentary.

---

## `dois_30`: the passes made as different as the residues allow (2026-09-28)

The author chose `dois_28` — the most derived variant — and asked whether it could be
improved. It could, in one way that matters and one that was an outright bug.

**The span accent was barely doing its job.** Every qualifying residue set makes the
passes distinct, but satisfying that barely is not satisfying it well: `dois_28` took the
first set by NUMBER ORDER and left two of B's passes differing at **a single step out of
forty**. It ranked 344th of 501 on that measure. `dois_30` keeps the same requirements
and then picks the set that makes the passes differ MOST:

| | `dois_28` | `dois_30` |
|---|---|---|
| residues | (1, 5) | **(0, 1, 5, 10)** |
| weakest pass-pair, per voice | A 2, **B 1**, C 4, D 12 | A 4, **B 4**, C 7, D 12 |

76 of 656 velocities change; no note moves. The tiebreak that remains — smaller set, then
lower residues — now only separates sets that score equally.

**Why these residues cannot be counted off the sieve like the weather.** Tried and
rejected with a reason: the sieve's density at the span modulus is necessarily periodic
with gcd(layer, modulus) — 8 here, not 32 — so counting it can never produce a set that
spans 32. The span accent must be independent of the note layer; that independence is
exactly what makes it move across the passes.

**A real bug, found by the new residues and fixed.** The renderer ranked accent states
with FLOAT arithmetic while `check.py` rebuilt the table with exact Fractions. When two
states' summed rarity is near-equal the two can order them differently — on an 11x3 sieve
this swapped velocities 73 and 91 across 95 notes and failed verification. The renderer
now uses Fractions throughout, so the two agree by construction. This was latent in
`dois_22` onward and only surfaced because `dois_30` picks different residues.

**Nine times faster.** `evaluate()` is cached — the search evaluates the same weather
expressions thousands of times and music21 dominated the cost. A render went 16s to 1.8s,
the suite from 238s to 28s, same output. The cached array is read-only so no caller can
corrupt another's copy. 14 tests.

**Documentation brought current (2026-09-28).** Every document that described an older
version was rewritten against a live run, not from memory: the root `README.md` (it still
described `dois_10`, still quoted the uncorrected sieve, and still gave 57600-tick
parity), `dois_30/README.md`, four stale sections of this file, and `FOR_CHATGPT.md`
(pitch was no longer parked; the velocity-table question was closed in `dois_22`). The
figures quoted everywhere — 19200 ticks, 40/16, 108/52/108/60 notes, 8 accent states —
are from the run that produced the files now in `mid/`. Re-rendering changes no byte.

---

## `dois_29` — the relaxed variant: coverage is asked of the piece, not of each voice (2026-09-28)

The author, having seen the ceiling argument: *"not all states need to be used by each
voice."* So `dois_28`'s extra constraint is dropped. The rule is now:

1. no two passes of any voice may be identical — the span accent's first job;
2. **every velocity state must sound somewhere in the piece**;
3. a VOICE need not use them all.

`dois_28` had forced each voice to its own ceiling, which narrowed the residue choice to
`(1, 5)` for no reason the music asked for. The relaxed rule picks `(0, 1)` — smallest
first, first that satisfies both requirements — and **`dois_29`'s output is identical in
every event to `dois_27`**, the version before that constraint was added. Verified across
all twelve files. `dois_28` remains on disk as the stricter alternative, 76 velocities
apart, if it turns out to sound better.

Per-voice usage is still REPORTED against each ceiling, as information rather than a
requirement: `A 8/8, B 5/6, C 8/8, D 8/8`. B's ceiling of 6 is structural — it lands on
only three of the four weather combinations, so two states can never sound in it.

Everything from `dois_28` is kept: the derived weather, the derived span residues, the
`quiet` flag that lets the search discard reducible candidates without burying the
render in warnings, and the parity assertion. Other sieves still derive end to end —
7x5 picks `(0,)`, 11x3 picks `(0, 1)`, and the sparse 4x3 is still refused. 13 tests.

---

## `dois_28` — superseded by `dois_29`: every voice uses every state it can (2026-09-26)

The author corrected a criterion I had been measuring wrongly: *"i do not need the
velocities to be evenly distributed. i would like all of the velocity states to be
utilized, but it can be weighted more towards some than others. I would also like
velocity states to be shared across voices."*

**Evenness was never the goal — coverage is.** I had been reporting an "imbalance"
figure, which is irrelevant: a state may sound once or ninety times, but a state that
never sounds is a level of the shared table the piece never reaches.

**The shared table was already in place** since `dois_22`: one `levels` dictionary,
accent state to velocity, built once and pulled from by every voice, with
`check_every_velocity` asserting every note carries the velocity its state earns.

**What is new: the span residues are now chosen to maximise states used.** Each voice
has a CEILING — it only sounds where its rhythm has an attack, so it only meets the
weather combinations occurring at those steps, and with the span accent free to fire or
not on each, its ceiling is twice that count. **B lands on only three of the four
combinations, so its ceiling is six, not eight.** Knowing this is what lets the search
tell "as many as possible" from "not all eight". The derivation now returns the first
residue set putting every voice at its ceiling.

| | `dois_27` | `dois_28` |
|---|---|---|
| span residues | (0, 1) | **(1, 5)** |
| states used | A 8/8, **B 5/6**, C 8/8, D 8/8 | A 8/8, **B 6/6**, C 8/8, D 8/8 |

76 of 656 velocities change; not one note moves. How often each level sounds is
deliberately uneven — 1:74, 19:92, 37:60, 55:7, 73:64, 91:13, 109:8, 127:10 — the rare
accent combinations being rare events, which is the point.

**The ceiling idea earns itself on other sieves.** For the 11x3 sieve voice A's ceiling
is only 4, and it reaches 4; under the old "all eight states reached" rule that sieve
would have reported a shortfall it could never fix. 7x5 reaches every ceiling too; the
sparse 4x3 sieve is still refused. `true_period` gained a `quiet` flag so the search can
discard reducible candidates by the dozen without burying the render in warnings.
13 tests.

---

## `dois_27`: the accents derive from the sieve (2026-09-26)

**Parity is now asserted as the FIRST convergence, and the accents must earn exactly the
repeats it costs (added 2026-09-26, on the author's reminder that the weather's purpose
is also to justify the number of restatements each voice makes).** `check_parity`
previously only asserted that the voices share a period. That missed a real case: a
weather accent whose modulus does not divide the note layer inflates the span, and if it
inflates every voice's *equally* the voices still agree while the piece overruns its own
parity. Demonstrated — a mod-7 weather accent takes A/B/C to 1120 steps x 120 and D to
840 x 160, **both exactly 134400 ticks, seven times the 19200 parity**; `dois_25` renders
it and passes every check. `dois_27` now refuses: "the voices end at 134400 but the first
convergence of their raw rhythms is 19200", plus, per voice, "parity needs 4 restatements
of its 40-step layer, but the accents span 28". The run also states the justification it
found: *every voice is 19200 ticks — the first convergence; A justifies 4 restatement(s),
B 4, C 4, D 3*. No note changed.


The author, 2026-09-26: *"the velocity should generate based on the sieve being input
automatically and without being hard coded. the velocity profile should be derived from
the sieve itself."* Done. **Nothing musical is hand-written any more.**

Forked from **`dois_26(gpt)`**, GPT's readability refactor of `dois_25`, whose structure
this keeps and credits: qualified `config.NAME` instead of star imports, no mutation of
the settings, a named `Voice` instead of positional tuples, and the historical prose
moved to its `DESIGN_HISTORY.md`. I verified that fork first — all 1968 events identical
to `dois_25`, 10 tests passing, both velocity gaps still caught. It also fixed two things
that were mine: `dois_25` wrote `accent_dict` back into `config.INSTRUMENT_CONFIGS`
(derived data stored into the settings, my wart since `dois_21`), and `velocity_profile`
built a `rarity` dict nothing had read since `dois_22`.

**What derives now.** `WEATHER = None` and `SPAN_RESIDUE_SOURCE = None` were the last two
hand-written musical inputs, and they are what the velocity profile is built from.

- **The weather**: one accent per modulus the sieve uses, firing on the residues the
  sieve FAVOURS — count the attacks on each residue of m, take the densest half, ties to
  the lower residue. The sieve's own bias in that modulus, made audible. Chosen over a
  threshold ("above the mean") because that gave densities from 1/5 to 2/3 across the
  sieves tried, and a near-empty or near-full accent distinguishes nothing; half is
  always half. **For the psappha sieve this derives `mod5 = 5@1|5@3` — exactly the accent
  every version up to `dois_26` had written by hand.**
- **The span residues**: searched. Candidates are tried smallest first, and the first is
  kept that leaves no two passes of any voice identical AND reaches every accent state,
  so no velocity in the shared table goes unused. For psappha that is `(0, 1)`, all 8
  states reached.

**What it costs.** The derived mod-8 accent is `8@1|8@3|8@4|8@6`, not the hand-written
`8@0|8@1|8@2|8@5|8@6` — which came from clauses 2 and 3 of the PRE-CORRECTION sieve and
was historical accident. So **420 of 656 velocities change across the two pitch modes,
and not one note moves**: every onset, length and pitch is identical to `dois_25`. Since
velocity drives synth parameters, that is a substantial audible change and worth an A/B.
Naming `WEATHER` explicitly in config still works if the old field is preferred.

**Proven on four sieves, nothing hand-written:**

| sieve | derived weather | span | parity | meter | result |
|---|---|---|---|---|---|
| psappha 8x5 | mod8 {1,3,4,6}, mod5 {1,3} | (0,1) | 19200 | 40/16 | renders, 8/8 states |
| 7x5 | mod7 {0,1,5}, mod5 {0,1} | (0,) | 16800 | 35/16 | renders, 8/8 states |
| 11x3 | mod11 {0,2,5,7,9}, mod3 {1} | (0,1) | 15840 | 33/16 | renders, 8/8 states |
| 4x3 (5 attacks in 12) | mod4 {0,2}, mod3 {1} | — | — | — | **refuses**: no residues inflect every pass |

The fourth is the structural limit found earlier, now reached by search rather than by a
hand-written value happening to fail: too sparse a sieve cannot satisfy Principle IV at
those basic units. It refuses, explains, and writes nothing. 12 tests.

---

## `dois_25`: code cleanup, and modes checked before writing (2026-09-25)

**Every note identical to `dois_24`** — all twelve files, verified event by event, and
the raw-byte audit is clean (0 problems in 1968 notes).

**The fix.** `dois_24` rendered the pitch modes in turn and checked each as it came, so a
mode that could not render left the earlier mode's six files already replaced and the run
dead on a traceback. Fed a three-moduli sieve it wrote all six `static` files, then threw.
Now **every mode is validated before any of them writes**: same sieve, nothing written,
previous files byte-identical, one clear message. A test pins it.

**The cleanup, all of it structural — no note moved:**

- **velocity is computed once per voice, not once per mode.** Velocity depends on the
  accent state and never on pitch, so the modes share it; `accent_voicing` split into
  `step_velocities` (pitch-free) and `notes_for_steps` (the only thing a mode decides).
  That relationship is now visible in the code rather than implied.
- **the dummy-pitch hack is gone.** `dois_24` built a whole set of voices at pitch 0 just
  to get velocities for the preflight. `require_distinct_passes` and
  `report_span_suggestion` now take the fields they actually read.
- **each voice's accent field is built once.** It was computed at three or four call
  sites; `prepare_accents` does it once and hands back the fields and the table.
- unused imports removed (`numpy` in compose, `Fraction` in midi).
- `main` is 49 lines and reads as the process; nothing else exceeds 65.

Total Python is 1671 lines against `dois_24`'s 1651 — slightly LONGER, because the new
guarantee brought a test and the split brought docstrings. The gain is shape, not size.

---

## `dois_24`: both pitch modes from one rhythm (2026-09-24)

**Production audit, 2026-09-25 — ready.** All twelve files checked from raw MIDI bytes
without mido or project code: format 1, 480 tpq, real `0x8n` note-offs (no velocity-0
shorthand), no hanging or overlapping notes, velocities 1-127, whole bars, every track
ending at 19200. Each voice's own file equals its arrangement track and its ensemble
channel exactly. Rhythm still identical to `dois_14`. Three faults found and fixed in
place, none of them musical — **all twelve files are identical in every note event**:

- **the render date was stamped into every file**, so re-rendering rewrote all twelve
  with no musical change and buried real changes in the noise. Removed; the fingerprint
  identifies configuration and code exactly, and git records when. Renders are now
  **byte-identical** when nothing changes, so a diff in `mid/` means the music moved.
- **the test suite reached into `../dois_23/mid` for its baseline**, so the folder could
  not verify itself alone — checked out on its own, one test errored. The baseline is now
  a fixture in `tests/fixtures/`, and the suite passes with no neighbouring folders.
  (GPT hit the same thing in its line and solved it the same way.) **Every other version's
  tests still have this dependency**; it only matters for the one being produced from.
- two `.DS_Store` files were tracked, inside GPT's `dois_12(gpt)`/`dois_13(gpt)`
  render folders. Untracked; no file of GPT's was altered.

`README.md` added to the folder: which file to use for what, what is guaranteed, the gate,
and how to change the sieve. **The gate stays at 1.0** — the author's decision, 2026-09-25.



Every run writes **twelve** files: the drumrack version and the lattice version, sharing
one rhythm and one set of velocities. Pitch is the only difference between them, so both
can be drawn from as material.

    mid/dois_24_static_*.mid     one fixed note per voice (36-39) — the Grandmother
                                 version; the sieve speaks through rhythm and velocity
    mid/dois_24_lattice_*.mid    pitch read off the sieve's own 8x5 grid, MIDI 36-75

**Verified from the bytes:**

| | |
|---|---|
| `static` vs `dois_23` | **identical, note for note**, all six files |
| `lattice` vs `static` | rhythm, velocity, channels identical — only pitch differs |
| `lattice` vs `dois_18` | rhythm and pitch identical; D's velocities differ by 42 (the shared table) |
| the canon, in lattice mode | **+9 modulo 40 exactly**; heard, 23 notes +9 and 4 at -31 |

**Pitch became a strategy, not a branch.** `pitch.py` holds the two modes; each supplies
a step-to-note function and a check that refuses before writing if its settings cannot
render. Nothing else in the engine knows which mode is running.

**The lattice intervals are now DERIVED** — the sieve's own moduli, exchanged, which is
the smallest pair that makes the map linear. They were hand-written before, and the
different-sieve test caught it: with moduli 7 and 5 the configured (5, 8) is not linear
and the render refused. Deriving them means a new sieve needs no new pitch settings,
which is Principle VII doing its job. The psappha output is unchanged.

## `dois_23`: the verifier earns its keep (2026-09-24)

Music identical to `dois_22`. **GPT found two real holes in my velocity check**
(`dois_23(gpt)`), and both were reproduced here before fixing:

1. **One velocity was kept per accent state, so later notes erased earlier evidence.**
   Setting D's first note to velocity 2 — plainly wrong — passed every check in
   `dois_22`, because a later note in the same state overwrote the record.
2. **Comparing voices to each other only finds DISAGREEMENT.** Reversing the ranking for
   every voice at once — consistent, and wrong — also passed.

`check_every_velocity` now tests every note against `expected_velocity_table`, which
**rebuilds the table from config with exact fractions rather than asking the renderer**.
That duplication is deliberate: a checker that asks the renderer what it intended can
only ever agree with it. Both tamperings now fail (1 note, and all 328).

## Claude's review of `dois_23(gpt)` (2026-09-24)

Verified, and it is right on both counts — I reproduced both gaps in my own `dois_22`
before porting the fix. Its output is identical to `dois_22` note-for-note in all six
files, its 8 tests pass, and its checker hardcodes no composition values (the only grep
hit is prose in a docstring). It kept my different-sieve test, left pitch parked, did not
reopen the gate, and did not touch Claude's line. It also says it had not given
Principle VII enough attention before and that this fork follows it — which it does.

Its fix and mine are independent implementations of the same idea: reconstruct the
expected velocity rather than compare voices. GPT reconstructs ranks from exact rational
densities; `dois_23` rebuilds the whole table with `Fraction` and checks every note.

---

## `dois_22`: one velocity table for every voice (2026-09-23)

The last known inconsistency in the piece, closed. Until now each voice ranked its own
accents, so the same combination of accents meant different velocities in different
voices: **with the weather alone sounding, A played 19 and D played 37.** The weather is
one field (Principle III), so what it MEANS is now one thing too.

**How.** Bit positions already agreed — every voice carries the same weather in the same
order plus one span accent. Only the span's density differed between grids (`span32` is
rare, `span3` common), so the shared table weights that bit by the RAREST span in the
piece. The rarest is the one whose presence says the most, and taking the maximum keeps
the span ranked above the weather rather than sliding beneath it. The table:

    1  37  19  73  55  109  91  127      (accent state 0 through 7)

**What changed, measured from the bytes:**

| | |
|---|---|
| A, B, C | **untouched** — 0 of 268 velocities |
| D | **42 of 60 velocities** |
| onsets, lengths, pitches, channels | identical throughout |
| rhythm vs `dois_14` | still identical, all four voices |
| accent states where A and D disagree | **5 of 7 -> 0 of 7** |

**`check.py` asserts it** from the files: work out which accents were firing at each
sounding step, and two voices reaching the same state must have been given the same
velocity. Restoring per-voice ranking in a scratch copy fails the run and names every
clash. 6 tests, including a different sieve end to end.

**This supersedes the open question** recorded under "Two real defects" below — both are
now fixed. Nothing else in the piece is known to be inconsistent.

---

## `dois_21`: the same music, in code you can read (2026-09-23)

Same output as `dois_20`, **note for note in all six files** — the reorganisation
changed how the code reads, not what it makes. Asserted by a test, not by eye.

**One 1077-line file became five, each with one job**, named at the top of `compose.py`:

| file | job | lines |
|---|---|---|
| `config.py` | the composition — sieve, voices, weather, tempo | 164 |
| `sieve.py` | expression to pattern; voices derived from it | 140 |
| `accents.py` | weather, span accent, velocities | 165 |
| `midi.py` | meter, events, writing and re-reading files | 246 |
| `check.py` | reading back and proving it right | 290 |
| `compose.py` | run it, in order | 332 |

**No function is long any more.** `verify` was 193 lines and is now a 32-line driver
over seven named checks, the largest 63. `main` was 159 and is now 43, reading as the
process itself: derive layers, find parity, build accents, check the pitch, build
voices, choose meter, write, verify. Read `compose.py` first; it is the whole story.

**Generality — Principle VII, new today.** See its own section below. The engine assumes
nothing about this sieve; a test renders a different one (moduli 7 and 5, period 35,
parity 16800, meter 35/16) end to end. `--suggest-span` reports the residues a new sieve
needs. A sieve whose accents cannot inflect every pass is refused BEFORE anything is
written, with the reason.

**Two real faults found and fixed while doing it**, both the kind the old single file hid:
- `config_fingerprint` hashed a hand-written list of filenames, so a new module would
  have gone unhashed. It now hashes every `.py` beside it.
- `rhythm_from_file` ended up defined twice during the split. Caught by a check for
  duplicate definitions across modules, and removed.

5 tests: identical output, static pitch, a different sieve renders, a bad sieve is
refused without writing, and `--suggest-span` reports without writing.

---

## `dois_20`: pared down for the Moog Grandmother (2026-09-23)

**The target changed, so the scope did.** The piece is being realised on a Moog
Grandmother, which cannot take pitch as a CV source. Pitch therefore carries no
information: **the sieve is expressed through RHYTHM and VELOCITY alone**, the two things
that instrument can act on. Each voice sounds one fixed note — A=36, B=37, C=38, D=39 —
and never moves off it.

**This is a narrowing, not a reversal.** `dois_20` is `dois_18` with the pitch derivation
removed and nothing else touched. Verified from the bytes: **rhythm, velocity, channels,
lengths and onsets are identical to `dois_18` in all four voices** — only each note's
pitch differs. 108/52/108/60 notes, 19200 ticks, 40/16, one weather asserted, no absolute
repetition. `verify()` now asserts each voice sounds exactly its one note, and a pitch
that is not a whole number in 0-127, or shared between two voices, is refused before any
output is replaced. 5 tests.

**Before patching the Grandmother, decide the gate.** `GATE_RATIO` is still 1.0, so a
note fills its step and its note-off lands on the tick the next note-on begins:

| voice | consecutive pairs that abut |
|---|---|
| A | 56 of 107 (52%) |
| B | 0 of 51 |
| C | 56 of 107 (52%) |
| D | 15 of 59 (25%) |

That is 127 pairs with no gap. The MIDI spec leaves it to the DEVICE whether a Note On
for a sounding pitch retriggers, and **this is the exact symptom the author hit on
hardware once before** (2026-09-10: consecutive notes not sounding, while the same files
played correctly through samplers in Ableton). If the Grandmother swallows them, half of
A and C simply will not articulate. The fix is one line — `GATE_RATIO = 0.5` in
config.py, the classic step-sequencer gate — at the cost that A and B no longer tile
time continuously. Undecided, deliberately: it changes what is heard.

## Pitch work — the index (2026-09-23; UNPARKED 2026-09-24 in `dois_24`)

**Status: back in use.** `dois_24` onward renders the lattice alongside the static
version — `mid/<title>_lattice_*` — so both are available from one run and share a
rhythm exactly. The list below is the record of every derivation tried, and the results
worth not re-deriving. None of it is load-bearing for rhythm, accents or parity.

**Versions, all on the identical 108/52/108/60 rhythm:**

| where | derivation |
|---|---|
| `dois_15`-`dois_18` | the **lattice**: pitch = root + (5*(n mod 8) + 8*(n mod 5)) mod 40 |
| `dois_18(gpt)`, `dois_19(gpt)` | **strict additive** pitch class: 36 + (3*n mod 12), a diminished seventh |
| `dois_14(gpt)_pitch` | GPT's **gap-based** reading with a signed-sum closure solver |
| `pitch_studies/mid/k13_*`, `k19_*` | the two multiplier candidates first auditioned |
| `pitch_studies/mid/pcoct_*` | **pitch class x octave**: class from the mod-8 axis, octave from mod-5 |

**Results worth not re-deriving:**

- the lattice is **multiplication by 13 mod 40**; `5*(n mod 8) + 8*(n mod 5) == 13n (mod 40)`
  exactly, so the "lattice" and "multiplier" views are one operation;
- it is linear **iff 5 divides the row interval and 8 the column interval**, and (5, 8) —
  the exchanged moduli — is the smallest such pair (28 pairs qualify in 1..39, 16 invertible);
- linearity, not bijectivity, is what carries residue classes to residue classes;
- the +13 canon is **+9 modulo 40 exactly**, but NOT a constant heard interval: 23 of 27
  notes rise 9 semitones and 4 fall 31, and those four are not octave-equivalent;
- **gcd(40, 12) = 4**, so any structure-preserving map onto the 12 pitch classes reaches
  at most **4** of them, and an exact pitch-class canon forces a diminished seventh.
  `dois_18(gpt)` is that case, built and verified;
- the lattice makes A and C sound in **unison 100%** of the time they overlap — the
  texture is heterophonic, not contrapuntal. Never resolved;
- **untested:** the factor 3 that mod-12 needs and the sieve lacks does exist in the
  piece's own 4:3 polyrhythm.

---

## `dois_18`: one weather, fixed (2026-09-23)

The accent-phase defect is fixed, and this is the first change since `dois_14` that
alters what you hear without touching pitch. `dois_17`'s lattice pitch is kept exactly.

**What changed.** `dois_12` through `dois_17` rolled the whole accent field by the shift
amount for a canon voice, with no comment and no principle calling for it, so C carried
A's weather displaced 13 steps. The roll is gone: every voice samples the field at its
own step index. Verified from the bytes:

| | `dois_17` | `dois_18` |
|---|---|---|
| A / B / D velocities | — | **unchanged, 0 of 220** |
| C velocities changed | — | **84 of 108 (78%)** |
| onsets, lengths, pitches, channels | — | identical throughout |
| A and C agree where both strike | **10 / 80** | **80 / 80** |
| B and C agree | **14 / 28** | **28 / 28** |
| pitch | 27 pitches, MIDI 36-75 | unchanged |
| no absolute repetition | holds | holds |

**`verify()` now ASSERTS one weather** instead of describing it: voices sharing a grid
must carry the same velocity wherever they strike together. Restoring the roll in a
scratch copy fails the run — "A and C ... differ in velocity at 70 of 80 shared attacks
— they are not under one weather" — so the bug cannot come back unnoticed. 5 tests.

**Cross-check with GPT.** `dois_19(gpt)` made the same fix independently, on top of its
own pitch mapping. **My C velocities and GPT's are identical at all 108 attacks.**

**Still open, deliberately untouched here:** the velocity RANKING table is per-voice, so
one accent combination can still mean different velocities in D than in A/B/C (A and D
disagree on 5 of 7 shared states — same in `dois_17`, `dois_18`, `dois_18(gpt)` and
`dois_19(gpt)`). Changing it in the same version would have confused two variables.

## Claude's review of `dois_19(gpt)` (2026-09-23)

GPT's stationary-weather fix, forked from `dois_18(gpt)` — the separate-lines rule was
followed. Every claim verified from raw MIDI: only C's velocities change, exactly 84 of
108; A, B and D are untouched; onsets, lengths, pitches and channels are identical;
A/C agreement goes 10/80 -> 80/80 and B/C 14/28 -> 28/28; passes stay distinct with
minimal period = full span; 8 tests pass. It states plainly that it did NOT address the
velocity-table question, and that is true — A and D still disagree on 5 of 7 states.

**One practical caveat.** `dois_19(gpt)` is forked from `dois_18(gpt)`, so it carries the
four-note diminished seventh, not the lattice. Auditioned against `dois_17` it changes
two things at once. To isolate the weather, compare `dois_19(gpt)` with `dois_18(gpt)`,
or use `dois_18`, which isolates it on the lattice pitch.

---

## Claude's review of `dois_18(gpt)` (2026-09-23)

GPT's strict-additive pitch-class version, forked from `dois_17` into its own folder —
the separate-lines rule was followed. Verified from the rendered MIDI, not its reports:
rhythm, velocity and channels identical to `dois_17` in all four voices; the pitch
collection is exactly **{36, 39, 42, 45} = C, Eb, F#, A**, the diminished seventh the
arithmetic predicts; the canon is **+3 mod 12 exactly** (20 notes +3, 7 notes -9) and,
unlike `dois_15`-`dois_17`'s mod-40 fold, those ARE octave-equivalent; A and B no longer
partition the pitches; accent passes stay distinct with minimal period = full span; its
7 tests pass. Every pitch is `36 + (3 * step mod 12)` — pitch is a function of `step mod
4` alone, so the mod-5 axis carries no pitch information. That is the price of strict
additivity, which GPT states plainly. It confirms the result recorded above: with moduli
8 and 5, no more than four pitch classes survive a structure-preserving map onto mod 12.

**Not a defect, but worth knowing:** re-rendering any version on a later date changes the
six MIDI files, because the provenance stamp embeds `date.today()`. Notes and fingerprint
are unaffected. `dois_17`'s outputs showed as modified on 2026-09-23 for exactly this
reason — a re-run, not a change. Byte-identical re-renders hold within a day, not across.

`FOR_CHATGPT.md` was restructured the same day: current state and the open questions
first, the exchange as dated "Round" sections below, the original review as sections 1-10.

---

## Latest Claude iteration — `dois_17`: the two `dois_16` bugs, fixed (2026-09-19)

GPT found two real bugs in `dois_16` (see below). Per the author's rule that the two
lines stay distinct, GPT's fixes live in `dois_16(gpt)` and Claude's are here, written
independently. **The music is unchanged**: every note in all six files is identical to
`dois_16`. Stamp `cfg=d395b224`.

1. **Canon check across different grids.** A canon relates STEPS, not ticks, so each
   voice is now read in its own steps (onsets / its OWN unit). `dois_16` divided both by
   the follower's unit and crashed with `KeyError: 15` when C was given 160 ticks. The
   check also now asserts the modular interval the lattice PREDICTS (diagonal x shift
   mod period = +9), not merely a constant one — GPT's idea — and a misaligned canon is
   reported as a verification failure instead of an exception.
2. **Pitch settings must be whole numbers**, checked before any output is replaced.
   `PITCH_ROOT = 36.5` used to pass preflight, be truncated, and fail afterwards. Uses
   `type(v) is int`, since Python counts `True` as 1.

**Tests:** `dois_17/tests/test_dois17.py`, 4 tests, all rendering into temp dirs:
default notes = `dois_16`; C on 160 ticks renders with the 23/4 canon; a damaged C file
is reported, not raised; bad pitch types leave six REAL previous files untouched (not
decoys, so the test cannot go vacuous if filenames change). Run from `dois_17`:
`python3 -B -m unittest discover -s tests -v`. **The tests were run against `dois_16`'s
code too: every bug test fails there** — they detect the bugs rather than merely pass.

**Cross-check:** with C on 160 ticks, `dois_17` and GPT's `dois_16(gpt)` produce identical
notes in all six files — two independent fixes agreeing on the case that used to crash.

**Still true:** `verify()` reads the written files back, so anything only it can detect is
found after the previous files are replaced. Preflight covers what is knowable in
advance; git keeps every committed render.

---

## GPT follow-up fixes to dois_16 — 2026-09-19

User authorized acting on GPT's review and updating FOR_CLAUDE.md. Two fixes applied
in dois_16: canon verification now uses each voice's own time unit and checks first-
layer correspondence; pitch root/axis intervals must be non-boolean integers before
publication. Unequal A=120/C=160 clocks now verify correctly. Fractional root or invalid
interval types leave all existing MIDI untouched. Four regression tests added under
dois_16/tests, including a decoded dois_15 fixture. Default configuration and musical
note events are unchanged; MIDI rerendered to update source-aware provenance.
FOR_CLAUDE.md has the detailed response and verified mathematical observations.

*[Note by Claude, 2026-09-19: at the author's request these fixes were moved out of
Claude's `dois_16` into `dois_16(gpt)`, unchanged apart from TITLE and the two test
filenames that must follow it. `dois_16` is restored to exactly what Claude pushed. The
tests are in `dois_16(gpt)/tests`.]*

---

## `dois_16`: corrections, no musical change (2026-09-19)

Prompted by GPT's review in `dois_15(gpt)` (its `FOR_CLAUDE.md`, at the repo root and
copied inside that folder). GPT caught four errors in `dois_15`; all were real, all are
fixed here. **The music is unchanged**: every note in all six files — onset, length,
pitch, velocity, channel — is identical to `dois_15` and to GPT's `lattice` baseline,
verified by raw-byte parse. Claude's reply to GPT is the "Latest" section at the top of
`FOR_CHATGPT.md`.

**The four errors GPT found:**

1. **The canon was misdescribed.** `dois_15` said C is A "+9 semitones, constant
   everywhere". It is **+9 modulo 40**. Heard, 23 of C's 27 notes rise 9 semitones and
   **4 fall 31** where the fold wraps; pitch-class moves are 9 and 5 (40 is not a multiple
   of 12, so the wrapped notes are not octave-equivalent). The check had taken the
   difference `% 40` and the result was then described as audible. `verify()` now
   prints both, e.g. `+9 mod 40 (exact); heard +9 x23, -31 x4`, and asserts only the
   modular relation.
2. **Linearity, not bijectivity**, carries residue classes to residue classes. Most
   permutations of 40 things scatter a class. `dois_16` asserts linearity (the lattice
   equals multiplication by a unit at every step) and the class property itself.
3. **The fingerprint omitted pitch and gate.** `dois_14` and `dois_15` both stamped
   `cfg=3a412cb1`; `GATE_RATIO` had never been covered. Fixed differently from GPT's fork:
   GPT listed the fields; `dois_16` collects EVERY upper-case setting automatically (an
   explicit list is exactly how the bug happened), hashes the renderer's own source, and
   includes library versions. `OUTPUT_DIR` excluded, so the same music gets the same
   stamp on another machine. Trade-off: a comment edit changes the stamp too. New stamp
   `cfg=c9049b2d`.
4. **The range** is MIDI 36-75, top note D#5, not E5.

Also removed three more stale claims in `dois_15`: a comment saying `DRUM_RACK_BASE`
assigns channels (dead code — channels come from voice order; setting and per-voice
`root` removed), a reference to a nonexistent `PITCH_MULTIPLIER`, and a docstring still
titled `dois_14`.

**Other changes, adopted from GPT's fork or in its spirit:** lattice axes are read from
the base sieve's moduli (must be exactly two, coprime, product = every voice's layer
period) rather than hard-coded; files are verified with the multiplier form rather than
the function that wrote them; `_drumrack.mid` is now `_ensemble.mid`. Four kinds of bad
lattice are refused before any output is replaced — tested on a scratch copy: non-linear
intervals (7, 4), non-invertible (10, 8 -> x18), root 100, a base sieve with a third
modulus. *(Corrected 2026-09-19: this originally said any lattice that cannot render
correctly is refused first. False — a fractional `PITCH_ROOT` of 36.5 passes preflight,
replaces all six files, and only then fails verification. GPT found it.)*

**Two known bugs in `dois_16`, found by GPT — fixed in `dois_16(gpt)` (GPT's fix) and in
`dois_17` (Claude's, written independently).** Neither
affects the default configuration or a single note:
- the canon check converts both voices' onsets with the follower's time unit, so giving
  C a different unit from A (e.g. 160 ticks) crashes with `KeyError: 15` after rendering;
- non-integer or boolean pitch settings (`PITCH_ROOT = 36.5`) are not refused up front.
Both reproduced against the pushed `dois_16`. `dois_16` itself is left as Claude pushed
it; see the naming rule below.

**A new guarantee, worth knowing:** the lattice `a*(n mod 8) + b*(n mod 5)` is a linear
map (= k*n mod 40) **iff 5 | a and 8 | b**; exhaustively checked, 28 pairs qualify and
**(5, 8) — the exchanged moduli — is the smallest**. So the exchange is a choice, but the
minimal one that makes the lattice linear, which is what the class and canon guarantees
rest on.

**GPT's `moduli` experiment** (in `dois_15(gpt)`, `--pitch-mode moduli`) is NOT in
`dois_16` — it is GPT's experiment and an unmade musical decision. Verified: every note
matches its formula; its comparison table reproduces exactly. One thing its table
misses: under `moduli` A, C and D never repeat their melody from pass to pass (0 of 27,
0 of 27, 0 of 20 positions keep one pitch) — melodic variation across passes, an extra
choice rather than a fix, since the accents already keep passes from repeating; the
cost is that pitch no longer reflects a step's residues. B is the exception — its pitch
cycle (2400 ticks) divides its rhythm layer (4800), so its sampled pitches are exactly
the lattice with multiplier 26 (verified on all 52 notes), not invertible: 20 reachable
pitches and an identical melody every pass. B does gain something else: its unisons with
C fall from 28/28 to 1/28. Rule: for a 120-tick voice under P = 19200, the pitch cycle
divides the rhythm cycle iff 4 | k. *(Corrected 2026-09-19 from "a gain for nothing
repeats identically" and "commensurate iff 4 | k" — every one of these rational clocks is
commensurate; divisibility is the property that matters. Both caught by GPT.)*

**Pitch class — why mod 12 does not fit this sieve (2026-09-19).** The author asked
whether the lattice could move onto pitch classes (octave equivalence). Proven, not
opinion: 12 = 4 x 3 and the sieve is built from 8 and 5, so they share only the factor 4.
Any structure-preserving (linear) map from the 40-step cycle to the 12 pitch classes
reaches **at most 4** of them, and the +13 canon can be an exact pitch-class transposition
only inside a diminished seventh {C, Eb, F#, A}. Alternative, rendered as
`pitch_studies/mid/pcoct_*.mid`: pitch class from the mod-8 axis stepping by fourths,
octave from the mod-5 axis. Octave equivalence is then structural — every `8@r` class IS a
pitch class, so the pedal clauses `8@3`/`8@4` become Eb and Ab pedals across five octaves
— at the cost of 8 pitch classes (no E, A, D, G), a 59-semitone range, and no canon
transposition. The one untested route to all 12: take the missing 3 from the piece's own
4:3 polyrhythm (D's triplet grid, its `span3` accent). Undecided.

**Operational note — iCloud.** This repo lives in iCloud-synced Documents. On
2026-09-19 `dois_15(gpt)/VALIDATION.json` was cloud-only (`ls -lO` shows `dataless`), and
`git status`, `git fetch` and some reads stalled for minutes until sync caught up. If
git hangs here, suspect iCloud before suspecting the code.

**Still open, unchanged:** the accent roll on shifted voices and the non-shared velocity
table (both below); whether to keep the lattice's heterophonic texture; and GPT's four
iteration questions in `dois_15(gpt)/FINDINGS.md`, which are the author's to answer.

---

## GPT response to the lattice — dois_15(gpt), 2026-09-16

Direct fork of Claude dois_15, with default lattice event-for-event baseline and a
separate --pitch-mode moduli clock comparison. All original rhythm/velocity policies
remain. The comparison samples the lattice on independent pitch steps 96/60/96/480
ticks, corresponding to 5/8/5/1 cycles within the original 19200-tick parity. All phases
remain zero; this isolates rate. C is still a rhythmic canon but the experiment does
not promise the baseline modular pitch canon or A/B pitch partition. Measured tradeoffs
are in FINDINGS.md; baseline A/B overlap 0, clock comparison 10. A/C remain unisons.

Clarification of Claude's canon wording: +9 is modulo 40. Across one 27-note canon,
23 corresponding notes move +9 semitones and four move -31; these are not equivalent
modulo 12. A 40-note lattice from root 36 spans MIDI 36–75, or 39 semitones.

GPT fixed pitch/gate omissions in configuration fingerprints, added explicit fixed-
lattice/range guards, independent pitch arithmetic in readback, and eight tests.
All 12 output MIDI files independently checked; baseline reproduces Claude's fixture.
Outputs: ordinary mid/lattice and mid/moduli folders. Full-gate notes, 328 notes,
original 20-second parity. No sound audition claimed. Root FOR_CLAUDE.md is GPT's
direct handoff note, also copied inside the version. Claude sources and prior GPT
versions unchanged. Next: hear same-instrument comparisons, then choose rate/phase
experiments explicitly and measure which structural relationships survive.

---

## `dois_15` — pitch from the sieve's lattice (2026-09-16; corrected by `dois_16`)

Pitch is now derived, not assigned. Every voice previously sounded one fixed Drum Rack
pad; `dois_15` reads pitch off the sieve's own structure.

**The geometry.** Because gcd(8, 5) = 1, every step of the 40-step period has a UNIQUE
address `(step mod 8, step mod 5)`. The period is therefore not a line of 40 things but
an **8 x 5 grid**, and the sieve drawn on it is a shape: `8@3` and `8@4` are complete
rows, `(8@1&5@2)` is a single cell — which is exactly why those clauses fire every 8
steps and once per period respectively. Pitch takes one interval per axis:

```
pitch = PITCH_ROOT + ( 5*(step mod 8) + 8*(step mod 5) )  mod  40
```

The two intervals are the sieve's own moduli exchanged — the mod-8 axis steps by 5
semitones (a fourth), the mod-5 axis by 8 (a minor sixth). Nothing comes from outside
the sieve. Counting 0,1,2,... walks DIAGONALLY across the grid, so each step adds
5 + 8 = 13 semitones and folds back inside the period.

**That identity is exact and is asserted at render time:**
`5*(n mod 8) + 8*(n mod 5) == 13n (mod 40)` for every n. The lattice form and the
multiplier form are one operation. An earlier session presented them as two different
schemes with different characters — that was wrong, and the rendered note content is
identical.

**Verified from the MIDI bytes, not from the code that wrote them:**

| check | result |
|---|---|
| every note on the lattice (recomputed from file onsets) | yes, all four voices |
| rhythm and velocity vs `dois_14` | **byte-identical** — only pitch changed |
| canon: C vs A shifted 13 steps | **+9 mod 40**, exact. Heard: +9 on 23 notes, **-31 on 4** *(corrected 2026-09-19)* |
| A and B pitch sets | 27 and 13, overlap 0, union **40 of 40** |
| hanging / overlapping notes | none |
| merged file | one MIDI channel per voice (0-3) |

The canon interval is not imposed. On the grid, moving 13 steps is 5 rows down and 3
columns right from anywhere, always worth 5*5 + 8*3 = 49, i.e. **+9 modulo 40**. That
modular relation falls out of the displacement already in the piece. **It is not a
constant audible interval** — where the fold wraps, 4 of C's 27 notes FALL 31 semitones
instead, and since 40 is not a multiple of 12 those are a pitch-class move of 5, not 9.
*(Corrected 2026-09-19. This section originally said "+9 semitones, constant everywhere":
the check took the difference `% 40` and the result was then described as heard. GPT
caught it in `dois_15(gpt)`.)*

**`verify()` now asserts the lattice rather than assuming it:** gcd(diagonal, period) = 1;
that all 40 pitches are reached; and that the lattice and multiplier forms agree at
every step. Changing the intervals to something non-bijective now FAILS the run instead
of quietly producing a degenerate scale. *(Corrected 2026-09-19: this originally said a
bijection is what carries residue classes to residue classes. It is not — most
permutations scatter a class. LINEARITY does: the lattice is multiplication by a unit.
`dois_16` asserts that, and the class property itself, directly.)*

**Bug found while building it.** `read_track` keyed sounding notes by pitch alone, so a
cross-voice unison registered as an overlap. It now keys by `(channel, pitch)`.

### The consequence to know about — the texture is heterophonic, not contrapuntal

Pitch is a function of the STEP INDEX, and A, B and C all share the 120-tick grid. So
whenever they sound together they read the same lattice cell and play the same pitch:

| pair | share of overlapping time in unison |
|---|---|
| **A + C** | **100%** |
| **B + C** | **100%** |
| A + D | 4% |
| C + D | 4% |
| B + D | 0% |

42% of the time two or more voices sound, there is only ONE distinct pitch present. This
is not a defect — it is the honest consequence of deriving pitch from the step index, and
it is a real aesthetic: one melodic line stated by three rhythmic agents, with D (on the
160-tick grid) the only genuine second voice. But the +9 (mod 40) canon is a relationship between
MELODIES heard over time, not a harmony — where A and C actually coincide they are in
unison. **Undecided:** whether to keep it. Counterpoint is reachable without leaving the
sieve — let each voice read the lattice through its own derivation rather than the shared
global index (B is the complement, so it could read the transposed lattice, 8 per row and
5 per column; C could index from its source position rather than its sounding position).

### The serial connection (noted 2026-09-16)

The user observed the resemblance to twelve-tone technique. It is not loose:
multiplying by a number coprime to the modulus IS a serial operation (M5/M7 in mod 12,
central to Boulez's "multiplication"); the 40-element row completes the aggregate before
anything repeats; and A/B partition that aggregate exactly — combinatoriality, arriving
free because B is defined as the complement rather than chosen for the property.
**x13 has order 4 in the group mod 40** (13 -> 9 -> 37 -> 1), so there is a closed family
of four mappings parallel to P/I/R/RI:

| map | canon becomes (mod 40) | longest scalar run |
|---|---|---|
| x1 | +13 | 26 — the chromatic degenerate case |
| **x13** (current) | **+9** | **2** |
| x9 | +37 | 3 |
| x37 | +1 | 8 |

Differences that matter: Xenakis wrote sieve theory AGAINST serialism ("The Crisis of
Serial Music", 1955); the row here is generated rather than composed, so there is no free
act to defend; and there is no octave equivalence, the space being 40 semitones, so it is
serial in structure but not in perception. Closest relative is Babbitt's time-point
system, which maps serial operations onto rhythm — the exact inverse of this.

### `pitch_studies/` — throwaway auditions, kept

`sifters/dois_series/pitch_studies/mid/` holds the demos used to choose the scheme:
`k13_*` (adopted, reproduced note-for-note by `dois_15`) and `k19_*` (the rejected
alternative, where the canon lands on a perfect fifth instead). Built by repitching
`dois_14`'s output, so rhythm and velocity are guaranteed identical. Not a version;
delete freely.

---

## `dois_14` — the sieve correction (2026-09-16)

**NOT the same thing as `dois_14(gpt)`.** This is Claude's minimal port: `dois_12`'s code
with one change, to the sieve, and nothing else.

`dois_12`'s base sieve was the psappha sieve **truncated to its first three clauses** —
15 attacks in 40 where the published source has 27. The four missing terms `8@3`, `8@4`,
`(8@1&5@2)`, `(8@6&5@1)` are restored. The expression now reproduces the attack list in
Besada, Barthel-Calvet & Pagan Canovas (2021), DOI 10.3389/fpsyg.2020.611316, open access
as **PMC7849451**, exactly:

```
[0,1,3,4,6,8,10,11,12,13,14,16,17,19,20,22,23,25,27,28,29,31,33,35,36,37,38]
```

`dois_12`'s sieve was a strict subset — no spurious attacks, twelve missing. **Sourcing
caution:** the frontiersin.org copy of this same paper returns a formula that simplifies
to 20 attacks while the prose claims 27, and an attack list matching neither. Use PMC.

Because the voices are derived, correcting A rewrote all four:

| voice | attacks in 40 | notes rendered |
|---|---|---|
| A — base sieve | 15 -> **27** | 60 -> 108 |
| B — complement | 25 -> **13** | 100 -> 52 |
| C — A shifted +13 | 15 -> **27** | 60 -> 108 |
| D — A ∩ C | 6 -> **20** | 18 -> 60 |

The density relationship between A and its complement **inverts** — B was the busier
voice and is now the sparse one. Most audible consequence, and intended.

**Independently cross-confirmed:** `dois_14`'s A and B render to 108 and 52 notes,
identical to `dois_13(gpt)`'s A and B, reached from a different codebase by a different
route. Two unrelated implementations agreeing note-for-note is good evidence the
correction is right. C and D differ between them only by the compositional choices
`dois_13(gpt)` made on top (C slowed to 160; D changed to B ∩ C at 240).

Everything else is `dois_12` unchanged, so the two are directly A/B-able. Parity is still
19200 ticks; meter still 40/16; accent-state coverage moved 6/8 -> 7/8 (A), 6/8 -> 5/8
(B, now too sparse to reach as many), 6/8 -> 7/8 (C), 6/8 -> 8/8 (D).

---

## Two real defects found in this project's code (2026-09-16)

Both surfaced by reviewing `dois_13(gpt)`'s engine. **Both are now FIXED.** The first
in `dois_18` (Claude) and `dois_19(gpt)` (GPT), independently, with identical results.
The second in **`dois_22`** (Claude), 2026-09-23. They are still present in `dois_12`
through `dois_17`; the second remains in `dois_18`-`dois_21` and in `dois_19(gpt)`.

**1. Accents travel with the canon, silently.** The accent roll (`composition.py` line
816 in `dois_12`, 832 in `dois_14`, 883 in `dois_15`, 1016 in `dois_16`) rolls the entire
accent field by the shift amount whenever a voice's relationship is `shift`:

```python
if cfg.get('relationship') == 'shift':
    accent_bins = {k: np.roll(v, cfg['shift_amount']) for k, v in accent_bins.items()}
```

No comment on it, and no principle calls for it. Verified against the rendered MIDI:
**voice C's velocity at step i equals voice A's at step i-13, everywhere C sounds.** C is
not under the same weather as A and B — it carries A's weather displaced 13 steps, which
contradicts Governing Principle III. **84 of C's 108 notes (77%) would change velocity
under a fixed weather.** Rhythm is untouched either way. GPT made this an explicit setting
(`ACCENT_PHASE_POLICY`) and defaulted it to `fixed`; that default matches the stated
principle and this project's silent behaviour does not. A canon carrying its own
accentuation is defensible; happening by accident is not.

**2. The "shared" velocity table is not shared.** `generate_velocity_profile`
(`composition.py` line 352 in `dois_12`, 368 in `dois_14` and `dois_15`, 426 in `dois_16`) claims in a
docstring that "a given combination of accents means the same velocity everywhere in the
piece." True for A, B and C; **false for D**, whose span accent is `span3` where the
others use `span32`, reshuffling the rarity ranking. Six of the eight states differ:

| state (sieve5, sieve8, span) | A/B/C | D |
|---|---|---|
| (1, 0, 0) | 37 | **55** |
| (0, 1, 0) | 19 | **37** |
| (1, 1, 0) | 73 | **109** |
| (0, 0, 1) | 55 | **19** |
| (1, 0, 1) | 109 | **91** |
| (0, 1, 1) | 91 | **73** |

GPT's `VELOCITY_POLICY = 'shared_rarity'` makes the docstring's claim actually true.

---

## `FOR_CHATGPT.md` (repo root, 2026-09-16; in `archive/` since 2026-11-08)

A review of `dois_13(gpt)` written to be handed to ChatGPT directly, so it can act on the
findings without this conversation. Nine sections: what it got right and how that was
verified; the two defects above; what was not adopted musically and why; which of its
engineering changes are worth taking (round-trip verification against the plan,
`validate_settings` rejecting unknown AND missing keys, `ENGINE_VERSION` in the
fingerprint, bounding the sieve LCM before music21, `Fraction` over float) and which are
not (the ~95-line symlink/generation/lock publication machinery, which created the
duplicate `mid-files/` problem it then had to solve); the governing principles restated;
and the open questions. Its central ask: keep source corrections and musical taste in
SEPARATE, separately-adoptable changes — one is checkable against a source, the other is
only the author's to rule on. GPT acted on this in `dois_14(gpt)`, which makes the
policies independently selectable rather than bundled.

---

## Latest pitched iteration — dois_14(gpt)_pitch

2026-09-14 revision at the user's request: A/B now interpret their own cyclic sieve
gaps as semitone intervals, with C membership preferring upward motion and absence
preferring downward. A deterministic minimum-reversal solver makes the signed sum
exactly zero (six reversals A, one B); no interval sizes change or extra time is added.
C remains A's shifted pitch canon. D ranks position-modulo-12 counts in its own
intersection and assigns one class per raw pass: creative MIDI 38 then 45.

Parent rhythms/gates/velocities remain unchanged: creative 255 notes, 19200 ticks,
20 seconds at 120 BPM; all four rhythm presets retained. Accents remain independent.
Current MIDI in mid/<preset>; initial mapping in mid-initial/<preset> with --initial-pitch.
Channels 1–4, ordinary files, pitched instruments. The initial approach is documented
in INITIAL_APPROACH.md and archived in history/initial-pitch.zip. MUSICAL_DESIGN.md
explains the revision, exact closure, tie breaks and limitations. Diagnostics/manifests
include derivation details. 25 tests cover both designs, gap/closure optimality and MIDI.
Next: audition same-preset initial/current arrangements on the user's instruments.


---

## Latest GPT iteration — dois_14(gpt)

Created at the user's request after reading Claude's FOR_CHATGPT.md. Creative
liberties are authorized when consistent with the principles and explicitly explained.
The corrected source and musical choices are now independently selectable:
reference (note-for-note Claude dois_14), fixed-weather (C's accent phase only),
shared-weather (common state table), creative (default 4:3:2 proposal from GPT 13).
Reference/policy versions have 108/52/108/60 notes; creative has 108/52/81/14.
All end at the first 19200-tick convergence with distinct complete accented passes.
Historical reference policies expose, rather than silently endorse, the weather
inconsistencies discussed in Claude's review.

Exports are ordinary files in dois_14(gpt)/mid/<preset>/, with preset names in filenames.
No symlinks, generations, lock or duplicate browser copy. Temporary output is verified
before replacing files individually; existing real folders and unrelated files are
preserved. An interrupted multi-file replacement needs rerendering. --all creates
all comparisons; --preset selects one; dry-run, diagnostics and verify-only remain.
43 tests cover the independent source/reference, isolated policy changes, creative
structure, MIDI readback and ordinary publication. See MUSICAL_DESIGN.md and
REVIEW_RESPONSE.md in the new iteration. Existing versions are unchanged.

Next: audition the presets in sequence with the user's patches; choose phase,
velocity policy and creative clocks independently. Form/Max work remain parked.

---

## Ableton browser fix — 2026-09-13

Confirmed in Live UI: dois_13(gpt) expanded to show other subfolders but not the
symlinked mid directory. Added automatic ordinary-file export to mid-files/ on
every normal render; this is the folder to browse in Ableton. The managed mid
snapshot/history remains. Forty-four tests pass; note data is unchanged. The user
also reports improper rendering; the specific note/timing/playback symptom has
been requested and is not yet identified. Do not call that broader issue fixed
merely because MIDI-byte checks pass.

---

## Latest GPT iteration — `dois_13(gpt)`: complete sieve and musical redesign

The user requested restoration of the omitted Psappha terms and a creative
implementation within the original principles. Work remains local to this iteration.
The base expression now includes `8@3|8@4|(8@1&5@2)|(8@6&5@1)`: 27 attacks,
not 15, per 40 steps. Source: Besada et al. (2021), DOI 10.3389/fpsyg.2020.611316,
opening sieve S (including 22). Earlier GPT audits established consistency with
existing MIDI, not fidelity to that transcription; the current tests address both.

Current voices: A=complete sieve, B=complement(A), C=shift(A,+13), D=B intersect C.
Units 120/120/160/240 ticks create three rates (4:3:2), with raw periods
4800/4800/6400/9600. First convergence remains 19200 ticks (20 seconds at 120 BPM).
Passes 4/4/3/2 contain 108/52/81/14 notes, 255 in total. Every full rhythm pass is
distinct through accents, and each accented voice has the full minimal period.
Operations use integer step indices before clocks: D is not an actual-time
coincidence detector. Initial rests are intentional; shared origin/end is the rule.

The two shared clause-derived weather sieves remain. Default accent phase is now
`fixed` in local step indices; the canon does not shift its weather. Derived span
accents are 32/32/3/16, with source residues {0,1,7} filtered by modulus. New
`shared_rarity` uses one velocity table for all accented voices, based on weather
rarities and the largest rarity among the required span sieves (29/32 here).
Equivalent states have identical velocity across clocks; all eight states occur.
`per_grid_rarity`/`follow_shift` remain for historical comparisons. Full gates,
1–127 velocity control and 40/16 metadata are retained. No form or Max work added.

Current docs: README.md and MUSICAL_DESIGN.md in the iteration. Forty tests pass,
including the published attack set, independent congruences and all MIDI formats.
Legacy 15-hit tests now load an explicit fixture configuration. Previous code/tests
and MIDI are saved in history/before-full-psappha.zip; previous generations remain.

Next: audition A/B, then C, then D with the user's patches. This is a reasoned
compositional choice tested structurally, not an assertion of an objectively best
sound. Arrangement stays in the DAW. Historical sections below retain superseded
figures; the current code and this snapshot take precedence.

---

## New parallel iteration — `dois_12(gpt)` (2026-09-11)

At the user's request, a new implementation lives in `sifters/dois_series/dois_12(gpt)/`.
It includes the full GPT audit as `REVIEW.md`, a concise local README and changes log,
separate planning/MIDI modules, regression tests, and generated MIDI. The original
`dois_12` and all earlier iterations remain the historical reference.

The baseline musical output is unchanged: 60/100/60/18 notes, 19,200 ticks, 40/16,
120 BPM, gate 1.0. The new version fixes unsafe output replacement, incomplete
readback verification, ignored channels/ensemble metadata, missing first-parity
validation, augmentation's double expansion, and incomplete configuration identity.
Publication stages and verifies an entire generation before switching the `mid`
symlink; prior generations are retained under `.mid-renders/`.

Musical-policy clarification: C intentionally retains a shifted accent field, and
D retains per-grid rarity mapping. These are explicit settings, not a claim of one
identical velocity table or phase-aligned field. The default residues with fixed
weather cause C's passes to repeat and are rejected. Intersections are in integer
step coordinates, before assigning each voice's own time unit. A mathematically
minimal span modulus is a policy: 32 is the smallest M with LCM(40,M)=160, not the
only solution (160 also satisfies it).

Use this variant's README for its current commands, full contract and limitations;
the historical snapshots below contain superseded numerical and policy descriptions.
No new arrangement layer or Max-patch work was undertaken.

---

## Instructions for Claude (read this first, every session)

1. **Read this entire file before doing any work** — it is the source of truth for project state.
2. **At the end of every working session**, update this file with:
   - Any new decisions made and why
   - Any bugs found and fixed (with the root cause, not just the fix)
   - Any new files created or significantly changed
   - Updated "What's Next" checklist — check off completed items, add new ones
   - Updated "Last updated" date at the top
3. **After updating**, commit and push: `git add CONTEXT.md && git commit -m "update CONTEXT.md" && git push origin main`
4. **Never assume** the code matches what this file says — always verify against the actual files before making claims. This file may be days or weeks old.

---

## What This Project Is

A generative MIDI composition system based on **Xenakis sieve theory** — a mathematical framework that uses modular congruences to produce boolean rhythmic patterns. The Python code is a **proof of concept**. The eventual target is a **Max for Live MIDI Effect device** (`.amxd`) for distribution to Ableton users, with a possible VST3/CLAP version via JUCE for broader DAW support.

---

## Governing Principle VII: The Engine Is General; Only Config Is Specific (2026-09-23, extended 2026-10-03)

Stated by the author 2026-09-23: *"i don't want it to be hard coded. in other words, I
want to be able to input another sieve and for it to also work."*

Extended by the author 2026-10-03: *"I want the code to be useful for any given sieve, or
combination of base durations."* The second half had never been tested — every run had
used three voices on sixteenths against one on a triplet eighth. `dois_36` tested nine
combinations, fixed what broke, and keeps three of the hardest as end-to-end tests in
`tests/test_any_durations.py`: every voice on one unit, one voice reaching parity in a
single pass, and 120 against 180.

**config.py describes THIS composition. Every other file must work for any sieve.** No
module may assume the moduli are 8 and 5, the period 40, the voices four, the units 120
and 160, or the meter 40/16. Everything downstream — note-layer periods, the parity
point, span-accent moduli, spans, meter, fingerprint — is measured or derived from what
config says, and recomputed when config changes.

**The test of this is not an argument, it is a run.** `dois_21/tests/test_dois21.py`
renders a DIFFERENT sieve end to end: moduli 7 and 5, period 35, parity 16800, meter
35/16, all checks passing. If a change breaks generality, that test fails.

**Extended 2026-09-26 (`dois_27`): the accents derive too.** `WEATHER` and
`SPAN_RESIDUE_SOURCE` were the last hand-written musical inputs, and being the inputs to
the velocity profile they meant velocity was not derived. Both now default to being read
from the sieve — the weather from its residue bias per modulus, the span residues by
search. Naming either explicitly remains a composition choice, but nothing REQUIRES it. The engine instead
VALIDATES them against the sieve and fails before writing anything if they do not work,
naming a set that would: `python3 compose.py --suggest-span`. That is the bridge — put
in a new sieve, run it, and the program tells you what its accents need.

**A limit worth knowing, found while proving this.** Generality of the ENGINE does not
guarantee the PRINCIPLES can be met by every sieve. A sparse sieve
(`(4@0|4@1)&3@1|4@2`, 5 attacks in 12) has no residue set at all whose span accent can
inflect every pass — Principle IV is unreachable for it at those basic units. The run
refuses, explains, and writes nothing. That is the correct outcome, not a bug.

## Governing Principle IV: The Accent Span IS the Parity Justification (2026-09-05)

> The user: *"I want the piece to be just as long as it takes for the sieves with different
> base units to achieve parity with the other voices. The accent layer should express itself
> fully and without repetition to achieve this... the accent layer should be exactly as long
> as it is needed to justify the repetition of the various voices to achieve parity across
> voices of different basic durational unit. I am taking parity to mean the first time all
> voices converge at the same end point."*

**Parity is the FIRST convergence of the raw rhythms**, and it sets the length of the piece:

```
16th voices   40 x 120 = 4800 ticks
triplet       40 x 160 = 6400 ticks
LCM(4800, 6400) = 19200 ticks   = the piece, 10 bars of 4/4, 4 bars of 40/16
```

Reaching it **forces** repetition: the sixteenth voices state their rhythm 4 times, the
triplet voice 3. The accent span is what redeems that repetition, so it must be **exactly**
long enough to inflect it — no longer, or it would over-run the convergence and repeat
something; no shorter, or a repetition would go unjustified.

**The span is therefore dictated, not chosen:**

| grid | passes needed | required span | modulus that gives it |
|---|---|---|---|
| 16th (120) | 4 | LCM(40, M) = 160 | **32** — the only one |
| triplet (160) | 3 | LCM(40, M) = 120 | **3** |

`160 x 120 = 19200 = 120 x 160`. The accent that MOVES and the accent that BUYS PARITY are
now the same accent, which is why `SPAN_ACCENT` replaced the old separate parity accent.

**This is why the weather holds only static accents.** `sieve5` and `sieve8` have moduli the
sieve itself uses, so they divide its 40-step period and land identically on every pass —
they colour without varying, and crucially they do not lengthen the span. Any *further*
coprime modulus would push the piece past its first convergence. The old `cross3` is gone as
a separate accent: modulus 3 is now the triplet voice's span accent, doing the job it was
always really doing.

**Result:** 8 accent states, all reached; 4 distinct passes in the sixteenth voices, 3 in the
triplet; every voice 19200 ticks; nothing repeated. The piece went from 30 bars to **10** —
the earlier length carried repetition beyond what parity required.

---

## Governing Principle III: One Weather (2026-09-05)

> The user: *"It would be ideal if there was a uniform approach to accent sieves... the
> accent sieve is like the weather that the notes and rhythms fall under. Each voice should
> be under the same weather... It is important that nothing is ever repeated identically.
> Every total cycle of rhythm should find all the voices beginning and starting at the same
> point and should never have any absolute repetition. The accent sieve helps justify
> repetitions to achieve parity."*

**One accent field, shared by every voice.** Accents are not per-voice character. Do not
give a voice its own accent sieves to differentiate it — the uniformity is the point.
*(A suggestion to give voice B the complement of A's accent field was made on 2026-09-05
and is ruled out by this. B sharing A's field is the design, not a weakness.)*

**The accent field licenses repetition.** Parity forces a voice to repeat its note layer —
D states its 40-step rhythm 9 times, A 12 times. Bare, that is literal repetition. Because
the accent moduli do not divide the note-layer period, each pass is inflected differently:
**the rhythm recurs while the music never does.** That is what the accent layer is *for*.

**Nothing may repeat identically.** Two requirements, both verified:

- every voice begins and ends together (parity — Principle II);
- within that cycle no passage exactly repeats another.

Checked 2026-09-05: all 12 passes of A/B/C distinct, all 9 of D distinct, rhythm identical
across passes while velocities never are, and each voice's minimal period equals its full
span so nothing repeats at any sub-length. `verify()` enforces the minimal-period half of
this on every run.

### The one weather is broken in exactly one place, and it is FORCED

Principle III (one weather) and Principle II (parity) cannot both hold across voices on
different basic units. The proof, worth keeping because the conclusion looks like a defect
and is not:

1. Principles (1) *all voices begin and end together* and (2) *nothing repeats identically*
   **jointly force parity.** If periods differed, the cycle where voices align is their LCM
   — longer than the shortest voice, which must then repeat inside it. Parity is not a
   preference; it is what those two demand together.
2. A voice's period is `LCM(note layer, accent moduli) x basic unit`. Voices sharing an
   accent set share that LCM, so their periods stand in the ratio of their units:
   with the current accents, `160 x 120 = 19200` against `160 x 160 = 25600`. Never equal.
3. Therefore parity, one weather, and differing basic units are mutually exclusive. One
   must give.

| give up | cost |
|---|---|
| the polyrhythm | the piece loses its central relationship |
| parity | A repeats **4x** inside a 120-bar ensemble — absolute repetition |
| **one weather** | **D differs in one of four accents; everything else holds** |

The third is the cheapest by a wide margin, and the break is placed in the accent whose
*only* job is to set the period. So `config.py` now separates them explicitly:

- **`WEATHER`** — `sieve5`, `sieve8`. Shared by every voice, no exceptions.
- **`SPAN_ACCENT`** — one per basic unit, and in `dois_12` **derived** rather than
  written: `span32` on the 120-tick grid, `span3` on the 160-tick grid. Not weather; the
  device that lets weather cross grids, and whose length is dictated by the parity point.

*(Written 2026-09-05, when the weather also held `cross3` and the parity accent was a
separate fourth accent. Principle IV then showed the span accent must be exactly as long
as parity requires — which made `cross3` the triplet voice's span accent rather than a
separate layer, and shortened the piece from 30 bars to 10. The reasoning below still
holds; the accent names have moved on.)*

A voice no longer names an accent set at all — it is **assembled** from the weather plus
the one parity accent its unit requires, so a voice cannot be given accents of its own. A
unit with no parity accent defined raises rather than silently rendering out of parity.

`verify()` now enforces all three principles on every run:

```
parity: every voice is 19200 ticks
one weather: ['sieve5','sieve8'] shared by all; span accent differs by grid
A: 4 passes of its note layer, all distinct
D: 3 passes of its note layer, all distinct
```

The pass check matters separately from the minimal-period check: the latter catches
repetition at a *divisor* of the span, but two arbitrary passes could coincide without
making the sequence periodic. Every pass is now compared against every other. All four
sabotage cases were tested and caught.

### Static and moving accents

An accent whose modulus **divides** the note-layer period repeats identically on every pass.
It colours the rhythm but never varies it:

| accent | modulus | divides 40? | role |
|---|---|---|---|
| `sieve5` | 5 | yes | **static** — fixed colour, same every pass |
| `sieve8` | 8 | yes | **static** — fixed colour, same every pass |
| `span32` / `span3` | 32 / 3 | no | **moving** — inflects each pass |

Only the moving accents create non-repetition, and they alone set how many distinct passes
exist: LCM(40,32)/40 = **4** passes for the sixteenth voices, LCM(40,3)/40 = **3** for the
triplet voice. So the polyrhythm exists at the accent level too, not only in the note grid —
A's weather turns over 4 times while D's turns 3, against each other, inside one cycle.

**The cost of more variation is length.** Every accent modulus coprime to the note layer
multiplies the total period. This is exactly why Principle IV fixes the span at the parity
point: any further coprime accent would push the piece past its first convergence and carry
repetition parity never asked for. Depth of variation and total duration are one dial.

---

## Governing Principle II: Parity Through Accent Choice (2026-09-02, restated 2026-10-02)

> Stated by the user: *"it is important to try to create accent sieves that create parity
> between durations in the event where the base unit of one voice differs from another."*
>
> Restated by the user 2026-10-02, adding the minimum: *"the accent sieves should achieve
> the exact minimum duration for all voices to achieve parity. And by parity I mean that
> voices of different durations (because of base durational values of rhythms) end at the
> exact same time. So the accents should achieve the minimum possible duration to achieve
> parity."*

**The minimum is not a preference, it is the definition.** Parity is the FIRST tick at
which every voice ends together, and the accents must reach exactly that — not a multiple
of it. Three separate things have to be true, and all three are now asserted in
`dois_35/tests/test_requirements.py` rather than merely computed:

1. **the parity point is minimal.** Checked by brute force over every tick count below it,
   not by trusting the LCM: for this piece nothing below 19200 is a common ending.
2. **each accent profile is exactly that long.** A/B/C run 160 steps x 120 ticks, D runs
   120 x 160 — all four exactly 19200.
3. **each span accent uses the SMALLEST modulus that gets there.** A larger one would also
   reach parity, and overshoot on the way. For A/B/C no modulus below 32 reaches it; for D
   none below 3.

Measured 2026-10-02, all three hold. The third is the one with no safety net elsewhere:
`required_modulus` picks the smallest by construction, and nothing else in the program
would notice if that changed.

This refines — it does not contradict — the principle below. Equal lengths must never be
**imposed** by padding or repeating. But they can be **earned**, by choosing accent moduli
so that voices on different basic units arrive at the same period on their own.

**Identical accent sets cannot do it.** A and D both carried `{5,8,3}` and both landed on
120 steps — but 120x120 = 14400 and 120x160 = 19200. The accent moduli must scale
**inversely to the basic unit**:

```
16th voices  (unit 120): LCM(40, 5, 8, 32) = 160 steps x 120 = 19200
triplet voice (unit 160): LCM(40, 5, 8,  3) = 120 steps x 160 = 19200

160 / 120 = 4/3 = 160 / 120     <- the step counts invert the unit ratio exactly
```

**There is a floor, and the piece now sits exactly on it.** A sixteenth voice's minimum
period is 40x120 = 4800 and a triplet voice's is 40x160 = 6400, so any shared duration
must be a multiple of LCM(4800, 6400) = **19200 ticks**. Nothing shorter is possible, and
Principle IV fixes the piece at that floor rather than any higher multiple — a longer
choice would carry repetition parity never asked for.

**Parity depends only on the moduli — the residues are free.** Change residues freely for
musical reasons; parity survives. But keep them **irreducible**: a set that repeats at a
smaller modulus (`32@0|32@1|32@16|32@17` is really mod 16) silently halves the period, and
**`music21`'s `Sieve.period()` returns the nominal modulus and will not catch it.** Always
confirm with the measured minimal period read back from the rendered MIDI.

---

## Governing Principle: What a Duration Must Express

> Stated by the user on 2026-08-31. **This governs every duration decision in the project.
> Read it before changing any length, and do not trade it away for convenience.**

**Restated 2026-11-10 (dois_56), as Principles II–IV made it in practice:** a voice lasts
the period of everything that shapes it — its sieve on its own basic unit, times the moving
accent whose modulus Principle IV dictates — so every voice's length is the parity point
(II), 24,000 ticks for psappha at 5/8. "Equal track lengths are not a goal" below means
they are never imposed by padding or cutting; from dois_12 on they are earned, and the
README said the one while the code did the other. The text below is kept as written.

The sieve is **a catalyst for artistic expression**. Interpreting one musically means:
**where numbers occur as a result of the sieve, so do sounds.**

**The graph-paper analogy.** Picture the sieve plotted on graph paper. The **basic unit of
duration is the equal spacing between the lines**. The **dots are the integers the sieve
produces**, and each dot is a sound. Two things must hold:

1. **Micro — the basic unit.** Every voice places its sounds on a chosen unit of duration,
   so all sounds correspond to equal and matching numerical values expressed by the sieve.
2. **Macro — the periodicity.** A voice's **overall duration must equal the periodicity of
   the sieve**, normally found as the **LCM of all its moduli**. Correct overall duration is
   "essential to maintaining accuracy of the sieve and deeply tied into my artistic goals."

**Equal track lengths are NOT a goal.** In the user's words: *"it is not necessarily
important that every track is exactly the same length."* When voices use different basic
units to create a polyrhythm — as D does with its triplet grid against A/B/C's sixteenths —
they **will** have different total durations. That is correct. Do not "fix" it.

**Two failure modes to avoid:**

- **Extending a voice to match another's length**, or rendering everything at a cross-voice
  LCM so all files match. That makes a voice N periods long rather than one, which no longer
  states the sieve's periodicity. *This mistake was made on 2026-08-31 — see "Every output is
  one LCM span" below, which is now superseded.*
- **Truncating at a length that is not the true period**, cutting the structure
  mid-statement.

Before choosing any duration, ask: **which moduli are actually in play, and what is their
LCM?** Include the accent sieves in that question — see the open issue below.

---

## `dois_11` — hardened rewrite (2026-09-03)

**`dois_11` is `dois_10` with the same rhythms, an audible ghost floor, and code that
checks itself.** Onsets and pitches are identical to dois_10 in all six files; only
velocities differ, and only because the ghost floor moved from 1 to 24.

What it fixes, each a class of silent wrongness dois_10 was open to:

1. **True periods are measured, not declared.** `true_period()` evaluates a sieve over one
   nominal period and finds the smallest length the binary actually repeats on.
   `music21`'s `Sieve.period()` returns the LCM of the moduli written down, which is an
   upper bound: `32@0|32@1|32@16|32@17` reports 32 and truly repeats every 16. dois_10
   would have rendered such a voice at 480 steps — the same material twice, still called
   one period. dois_11 measures 240 and prints a warning naming the expression.
2. **Every voice derives its OWN period**, measured, never declared. dois_10 hardcoded
   `NOTE_LAYER_STEPS = 40`; the first dois_11 derived it but took the *first* voice's
   period as everyone's, which holds only while all voices descend from one sieve. Now:

   - a voice with its own sieve takes that sieve's **measured** period;
   - a derived voice combines its sources over the **LCM of their periods** - sources need
     not share one, so a 40-step and a 35-step sieve intersect over 280 - and the result
     is then **reduced to the period it actually has**, since a derivation can close
     sooner than its sources do;
   - each voice offers one **candidate bar** (a pass of its own note layer at its own
     unit). `shared_meter` takes the finest that divides every length, and returns None
     rather than forcing one when no bar fits, so per-voice meters take over.

   Tested on a config with two independent sieves: A (40 steps), E (35), F = A intersect E
   (280), G = complement of E on a triplet grid. Each derived its own period; no shared
   meter existed so per-voice meters were used (A 40/16, E 35/16, F 70/2); and G correctly
   got none at all, its 5600-tick period having no factor of 3. That config could not
   previously be expressed: E would have been mislabelled 40 steps, and F would have raised
   on sources of unequal length.
3. **Unknown duration names raise.** `'sixteenth note'` or `'Triplet Eighth'` used to
   silently become a sixteenth — the exact shape of the bug that produced the 40/16 meter
   error. Now a `KeyError` naming the voice and listing valid durations.
4. **Derivations dispatch to named operations** in `transformations.py`, which dois_10
   imported but never used, reimplementing `1 - src` and `np.roll` inline. Unknown
   relationships, forward references and mismatched source lengths all raise.
5. **The ghost floor is audible.** `GHOST_VELOCITY = 24`, not 1. "Where a number occurs,
   a sound occurs" — so a step the sieve selects but no accent lands on must still *sound*.
   At velocity 1, 76 of 714 notes were inaudible on a Drum Rack (a sixth of voice D),
   which silently subtracted them from the sieve's statement. The cost is nil: the accent
   weights share a smaller budget and keep the same spread — still 16 distinct velocities,
   still 16.7% on the most common level, range now 24-127 instead of 1-127.
6. **The derivations are asserted.** `check_derivations()` proves each voice really is what
   config says: A matches its own sieve, B is the complement of A (and their union covers
   every step with no overlap), C is a genuine canon (a shift by a whole period is rejected
   as a copy), D is the non-empty intersection of A and C. This is the one class of error
   the file-level checks cannot see — change `shift_amount` to 14 and every clip is still
   one true period, still ends on a bar line, still matches its ensemble track, and the
   piece is no longer the structure it claims to be. Tested by sabotage: replacing B with a
   shift, making D a union, shifting C by a full cycle, and detuning A from its own sieve
   are each caught and named.
7. **Rendered rhythms are checked against the sieve.** `verify()` reads each file's note
   layer back and asserts it equals the binary the sieve produces, and that the file really
   is periodic on it.
8. **Every run verifies itself.** `verify()` re-reads the written files and asserts what
   the project promises: each file is exactly one true minimal period (not a repeat of
   something shorter, not a truncation), every clip ends on a bar line, every note is one
   step long and on the grid, no hanging notes or same-pitch overlaps, meter and tempo as
   intended, and every cycle inside both ensemble files identical to that voice's own file.
   A failure lists each problem and exits non-zero. A voice defined by a sieve is now
   EVALUATED over its full span rather than tiled, and `tile_to()` refuses a span a note
   layer does not divide, so the tiling assumption is removed rather than relied upon.

Point 5 is the important one. **Every bug in this project's history was caught by a
throwaway script that was then discarded**, so the next regression went unnoticed until
someone thought to look. Those checks now run on every render, against the bytes on disk.

`dois_10` is left as it stands. New work should happen in `dois_11`.

---

## `dois_12` — the production version (2026-09-07)

**Same music as dois_11** — all six files identical note-for-note — with the four
things that stood between the code and actually producing with it.

**1. The span accent is fully derived, modulus AND residues.** dois_11 wrote 32 and 3
by hand; they are correct for a 40-step note layer and silently wrong for any other — the
last hand-picked numbers in the system. `required_modulus()` computes the smallest M with
`LCM(layer, M) = P / unit`, and the residues are `SPAN_RESIDUE_SOURCE` (clause 1's mod-8
residues) kept where they fall below that modulus. The derivation reproduces 32 with
{0,1,7} and 3 with {0,1} exactly, and follows a change of layer:

| note layer | parity | 16th-grid modulus | residues |
|---|---|---|---|
| **40** (current) | 19200 | **32** | `32@0\|32@1\|32@7` |
| 35 | 16800 | 4 | `4@0\|4@1` |
| 24 | 11520 | 32 | `32@0\|32@1\|32@7` |
| 20 | 9600 | 16 | `16@0\|16@1\|16@7` |

**2. Rendering no longer empties the output directory.** dois_11 deleted every `.mid`
in `mid/` on each run, destroying anything saved or edited there. `clear_our_outputs()`
replaces only the six files it is about to write and reports what it left alone. Verified
with a foreign file in the folder: it survives.

**3. Every track carries provenance.** A `text` meta event with title, date, config
fingerprint, parity point, tempo, weather, the sieve, the voice and its accents:

```
dois_12 2026-09-07 cfg=52ab7f83 parity=19200 tempo=120 weather=sieve5+sieve8
sieve=(8@0|8@1|8@7)&(5@1|5@3)|... voice=A accents=sieve5+sieve8+span32
```

`config_fingerprint()` is a SHA-256 prefix over everything that determines the output.
Tested: it changes for tempo, weather residues, span residue source, the base sieve, a
voice's shift amount, and a voice's basic unit — and returns to the baseline when they do.

**4. Retrograde and augmentation are wired up.** `transformations.py` had
`reverse_binary` and `stretch_binary` with nothing dispatching them. Both are now
relationships. Augmentation lengthens the note layer (A stretched by 2 states itself over
80 steps), which changes that voice's period and hence its span accent — handled, because
layers are per-voice and span accents are now derived per voice. That is precisely why the
moduli had to stop being hardcoded.

### Note gate — a device question, not a file question (2026-09-10)

**`GATE_RATIO = 1.0` is the default: a note fills its step, so consecutive notes abut.**

Briefly changed to 0.5 on 2026-09-08 after consecutive notes failed to sound on a hardware
synth, then reverted when the user established the decisive fact: **the same files
articulate correctly in Ableton through samples.** The MIDI was never at fault.

- **The file's structure was always correct.** Verified at the byte level, bypassing mido:
  100 note-ons and 100 note-offs in voice B, real `0x8n` messages rather than the
  `0x9n`-with-velocity-0 shorthand, every note closed before its pitch sounds again,
  nothing hanging. The note-off correctly precedes the note-on when they share a tick —
  the documented convention, since note-off first starts a new note while note-on first
  gives a zero-length one.
- **Abutting is legal but not guaranteed to retrigger.** The MIDI specification leaves it
  to the DEVICE whether a Note On for a sounding pitch retriggers or is absorbed. There is
  no correct behaviour to appeal to, which is why samples were fine and the synth was not.
- **A full gate is the structurally truthful reading.** A and B are complements; only at
  gate 1.0 do they tile time continuously, every tick covered by exactly one of the pair.
  0.5 silently discarded that.
- **Two real conventions exist.** 100% is the modern digital default (Logic's Step
  Sequencer); ~50% is the classic analogue gate (TB-303), chosen so fast repeated notes
  read as distinct events.
- **A survey of 196 local MIDI files did not settle it.** Ableton's factory packs appear to
  abut 100% of the time, but that is an artifact — they hold a fixed length of about one
  quarter note, which only *looks* like abutting at quarter spacing, and they contain zero
  repeated notes at 16th spacing. A 50% figure from score exports is Finale's export
  default. Neither is a considered choice about material like this.

**If a device absorbs the retrigger**, set `GATE_RATIO` below 1.0 — 0.5 is the classic
value and retriggers on anything — or use Ableton's Note Length MIDI effect, which
overrides durations per track at playback and leaves the file intact.

`verify()` enforces that notes never OVERLAP and reports how many abut, so the condition is
visible rather than silent: A 16, B 56, C 16, D 3.

### What is still NOT in the code, deliberately

**There is no form.** The output is one 19200-tick statement — 10 bars, 20 seconds at 120
BPM, 238 notes across four drum pads. It is correct, verified material, not a track.
Arrangement, development and variation across a piece live above this layer and are not
attempted here. `dois_09` had that layer (5 movements x 8 sections); this lineage
deliberately stripped it out to get the material right first.

**Tempo and meter are largely moot in Ableton**, which uses the project's own and reads a
19200-tick clip as 10 bars of whatever you are in. They matter for notation software and
other hosts.

---

## Historical snapshot of `dois_12` (2026-09-07; long superseded — see the top of this file)

**Current version: `dois_30`** — see the top of this file. The snapshot below describes
`dois_12` and remains accurate FOR `dois_12`, which is still the last version whose sieve
was the truncated 15-attack form. Read it as history, not as current state. What changed
since:

- **`dois_14`** corrected the sieve (15 -> 27 attacks), which rewrote all four voices;
  note counts below (60/100/60/18) became 108/52/108/60.
- **`dois_15`** derives pitch from the sieve's 8x5 lattice, so voices no longer sound one
  fixed pad each. The merged file now separates voices by MIDI CHANNEL, not by pitch.
- Two defects in this code are **unresolved** — the accent roll on shifted voices and the
  velocity table that is not actually shared. Both documented at the top.

Verified against the rendered MIDI, not from memory.

| Voice | Pad | Basic unit | Note layer | Passes | Span | Period | Notes |
|---|---|---|---|---|---|---|---|
| A | 36 (C1) | 16th (120) | 40 steps | 4 | 160 steps | 19200 | 60 |
| B | 37 (C#1) | 16th (120) | 40 steps | 4 | 160 steps | 19200 | 100 |
| C | 38 (D1) | 16th (120) | 40 steps | 4 | 160 steps | 19200 | 60 |
| D | 39 (D#1) | triplet 8th (160) | 40 steps | 3 | 120 steps | 19200 | 18 |

- **Every file is 19200 ticks** — 4 bars of 40/16, equivalently 10 bars of 4/4, 20 seconds
  at 120 BPM. That is the parity point: the *first* moment the raw rhythms converge,
  LCM(4800, 6400).
- **Accents:** the weather is `sieve5` (`5@1|5@3`) and `sieve8` (`8@0|8@1|8@2|8@5|8@6`),
  shared by every voice. Each voice adds one **span accent**, derived: `span32`
  (`32@0|32@1|32@7`) on the sixteenth grid, `span3` (`3@0|3@1`) on the triplet grid.
- **Velocity:** 8 levels, `1 19 37 55 73 91 109 127`, evenly spaced 18 apart across the
  full range. Each voice reaches 6 of the 8; all 8 appear across the piece.
- **Note gate:** `GATE_RATIO = 1.0` — a note fills its step, so consecutive notes abut
  (16 pairs in A, 56 in B, 16 in C, 3 in D). Correct, and what lets the A/B complement
  pair tile time continuously. Lower it only for a device that will not retrigger from a
  zero-length gap — see "Note gate" below.
- `dois_12_arrangement.mid` — 4 tracks, 238 notes. `dois_12_drumrack.mid` —
  1 track, 238 notes on pads 36-39.
- A per-voice file is **identical note-for-note** to its arrangement track and drum rack
  pad — that is what makes them usable as a reference for checking the ensemble.
- Config fingerprint of this state: **`cfg=52ab7f83`**, stamped in every track.
- `max/sieve.js` (in dois_10) is **PARKED and stale**. Ignore it.

### Ready to produce with — verified 2026-09-07

Checked as a DAW sees the files, not as the code reports them:

| check | result |
|---|---|
| all six files, valid MIDI type 1, 480 tpq | yes |
| every file exactly 19200 ticks / whole bars | yes |
| pads 36-39 = C1, C#1, D1, D#1, Drum Rack pads 1-4 | yes, 60/100/60/18 notes |
| hanging notes, overlapping notes, zero-length notes | **none in any file** |
| note-ons matched by real `0x8n` note-offs | yes — 60/100/60/18 each, no velocity-0 shorthand |
| every onset on its voice's tick grid | yes |
| per-voice file == arrangement track == drum rack pad | yes, all four |
| re-render byte-identical | yes — deterministic |

Re-confirmed 2026-09-10 by parsing the raw MIDI bytes directly, without mido and without
the project's own `verify()`, so the check does not depend on the code it is checking.

**Which file to use.** `dois_12_drumrack.mid` on one track with a Drum Rack is the
plugin-ready form. `dois_12_arrangement.mid` is the same content split across four
tracks for independent processing. The `_prime` files are single voices.

**Tempo and meter.** Ableton uses the project's tempo, not the file's, so the clip is 40
quarter notes at whatever tempo is set. The files declare **40/16** — musically meaningful
(one bar = one pass of the note layer) but unusual. 19200 ticks is *also* exactly 10 bars
of 4/4, so if 40/16 disturbs a session, switching costs nothing musically: one line in
`config.py`.

**Re-running is safe.** `python composition.py` replaces only its own six files and leaves
anything else in `mid/` alone, so bounces and edits kept there survive.

**What is deliberately absent: form.** This is 20 seconds of verified material, not a
track. Repetition, variation, entrances and exits are not attempted by the code and are
being built in Ableton for now, by choice — the material was got right first.

### Session log — 2026-08-27 to 2026-09-02

Roughly in order, and each entry is a thing that is now true:

1. **Drum Rack output.** Added the merged single-track clip on pads 36-39.
2. **One derived pitch per voice.** `root` is derived from position (`DRUM_RACK_BASE + i`)
   instead of a pitched voicing and a pad kept in sync by hand.
3. **Time signature bug.** D declared 40/16 — a 4800-tick bar — for a 6400-tick clip. The
   cause was a silent `.get(step_ticks, 16)` fallback fabricating a meter for a triplet grid.
4. **Uniform meter and tempo**, then **per-voice meters**, then **uniform again.** Tempo was
   absent entirely and is now stated (120 BPM). The meter went 40/16 → 4/4 → per-voice →
   40/16 as the constraints changed; the final 40/16 is the project's original meter and is
   correct because 40 sixteenths *is* one pass of the note layer.
5. **Duration states periodicity.** The governing principle, from the user. Two mistakes were
   made and reverted: rendering every file at a cross-voice LCM, and filling the ensemble
   files by repetition while the per-voice files stayed at one period (which broke the
   prime-vs-ensemble comparison).
6. **The accent layer spans the note layer.** Accents were being evaluated over 40 steps and
   restarting each repeat. They now run their own period, so the same rhythm is re-accented
   on each pass.
7. **D gained an accent layer**, which supplied the factor of 3 its meter needed.
8. **Parity through accent choice.** Accent moduli now scale inversely to the basic unit, so
   all four voices reach 57600 on their own. B is no longer flat.
9. **Graded overlap velocities.** Overlaps of 2+ used to collapse to 127; with four accent
   layers that put 78% of A's notes at full velocity. Each count now has its own level.
10. **`max/sieve.js` was invalid JavaScript** — the generator emitted a literal `\n` between
    entries. Found only by executing it (`osascript -l JavaScript`, since `node` is absent).
    Fixed, then the whole Max effort was parked.

### Verification habits that caught real bugs

- **Read the rendered MIDI back**, never trust the config or the code's own report.
- **Measure the minimal period** rather than trusting `music21`'s `Sieve.period()`, which
  returns the nominal modulus and misses a reducible residue set.
- **Execute generated code**; inspecting its data is not the same as knowing it parses.
- **Compare byte-for-byte before and after** a refactor that should not change output.
- **Check every cycle**, not just the first, when something repeats.

---

## Core Concept: How Sieves Work

A sieve is expressed as boolean combinations of modular congruences. For example:
- `5@0` means "every position where `n mod 5 == 0`"
- `8@1|8@7` means "positions where `n mod 8 == 1` OR `n mod 8 == 7`"
- `&` = intersection, `|` = union, complement = `1 - binary`

The following **historical partial Psappha-derived sieve** was used through the first
GPT iterations; it omitted four terms. The complete formula and current configuration
are documented at the top of this file and in dois_13(gpt)/MUSICAL_DESIGN.md:
```
(8@0|8@1|8@7)&(5@1|5@3)|((8@0|8@1|8@2)&5@0)|((8@5|8@6)&(5@2|5@3|5@4))
```
This produces a period of **40 steps** — the foundational unit of the project.

`music21.sieve.Sieve` evaluates these formulas into binary arrays.

---

## Naming convention for the dois series (2026-09-07)

**Versions are `dois_NN`, zero-padded to two digits.** `dois_01` through `dois_30` in Claude's line, `dois_26(gpt)` in GPT's, so the
folders sort in the order they were made and the newest is always last.

**Two parallel lines now share the numbering.** Folders suffixed `(gpt)` are ChatGPT's
iterations; bare `dois_NN` are Claude's.

**Rule, from the author (2026-09-19): keep the two lines distinct.** Neither assistant
edits the other's folders. To fix or extend the other's version, fork it into a new
folder of your own line — as `dois_15(gpt)` forked `dois_15` — and leave the original as
its author pushed it. Output filenames follow the folder (TITLE `dois_16(gpt)` gives
`dois_16(gpt)_*.mid`), so clips from the two lines never collide in a DAW. Commit each
assistant's work separately, and mark GPT's commits `[GPT]`. This rule exists because
GPT, at the author's request, once edited `dois_16` in place; that work was moved to
`dois_16(gpt)`. They are NOT the same work and the numbers do not
correspond — `dois_14` (Claude's minimal sieve correction) and `dois_14(gpt)` (GPT's
multi-preset version built after reading `FOR_CHATGPT.md`) are different things that happen
to share a number. Check the suffix before assuming which is meant.

The spelled-out names sorted uselessly — `dois, dois_eight, dois_eleven, dois_five,
dois_four, dois_nine, dois_seven, dois_six, dois_ten, dois_three, dois_twelve, dois_two`.
Alphabetical order and creation order had almost nothing in common, so finding the current
version meant reading the docs rather than the directory.

Renamed retroactively on 2026-09-07: 12 folders, 95 MIDI files, 11 `TITLE` constants, and
every reference in CONTEXT.md and README.md. **`dois_01` keeps `TITLE = 'psappha'`** — its
outputs are named after the piece, not the folder, and always were.

**Two traps if this is ever done again.** `_` is a word character, so `\bdois_ten\b` does
NOT match in `dois_10_A_prime.mid` — a word-boundary pattern silently renames nothing. And
chained `re.sub` calls will re-match: replacing `dois_ten` then `dois` turns `dois_10` into
`dois_01_10`, and `dois_series` into `dois_01_series`. Use ONE alternation ordered
longest-first so each position is replaced exactly once, allow `_` after a version but not
after bare `dois`, and test the pattern against known cases before touching any file.

---

## Repository Structure

```
sifters/
  sifters/
    dois_series/          ← all dois_01 versions live here
      dois_01/               ← original (v1)
      dois_02/
      dois_03/         ← best-sounding version; reference for voice design
      dois_04/
      dois_05/
      dois_06/
      dois_07/
      dois_08/
      dois_09/          ← arrangement version of dois_03 (5 movements × 8 sections)
      dois_10/           ← superseded by dois_11; kept as it stands
      dois_11/        ← superseded by dois_12
      dois_12/        ← CURRENT FOCUS — production version
        config.py
        composition.py
        transformations.py
        mid/              ← generated MIDI files (git-tracked)
        max/
          sieve.js        ← PARKED 2026-08-31 — not part of the pipeline, ignore
```

---

## The `dois_10` version — superseded, kept for reference

> **This section describes `dois_10` as it stands, not the current version.** Its figures
> (57600 ticks, 480/360-step spans, four accents, 12 and 9 passes) are correct *for that
> version* and are not the current state — see "Current State" above for `dois_12`.
> `dois_10` remains on disk and is the version whose 30-bar length and four-accent field
> are worth comparing against by ear.

### Current Focus: `dois_10`

The active project. A stripped-down, plugin-oriented version that generates a single **40-step rhythmic beat** from the psappha sieve. No arrangement layer, no shift library — just the four core voices at their prime.

### Four Voices

| Voice | Relationship | Density | Pitch / Drum Pad | Step Grid | Note layer | Full statement |
|-------|-------------|---------|-----------|-----------|------|------|
| A | Base sieve | 15/40 (37.5%) | 36 (C1) — pad 1 | 16th (120 ticks) | 40 steps | **160 steps = 19200 ticks** |
| B | Complement of A | 25/40 (62.5%) | 37 (C#1) — pad 2 | 16th (120 ticks) | 40 steps | **160 steps = 19200 ticks** |
| C | A shifted +13 steps (canon) | 15/40 (37.5%) | 38 (D1) — pad 3 | 16th (120 ticks) | 40 steps | **160 steps = 19200 ticks** |
| D | Intersection of A and C | 6/40 (15%) | 39 (D#1) — pad 4 | Triplet 8th (160 ticks) | 40 steps | **120 steps = 19200 ticks** |

All four are in duration parity at 19200 ticks — the parity floor. D reaches it in fewer
steps because its steps are wider. See Governing Principles II and IV at the top.

Each voice has **one** pitch, used by every output. See "Pad assignment is derived" below.

A + B always fill all 40 steps with no gaps and no collisions (they are complements).
C is a rhythmic canon of A — same pattern, delayed by 13 steps.
D is sparse — only 6 hits per cycle, at the 6 steps where A and C coincide simultaneously.

### Active Step Positions (verified from Python)

```
A: [0, 1, 8, 10, 13, 14, 16, 22, 23, 25, 29, 31, 33, 37, 38]
B: [2,3,4,5,6,7,9,11,12,15,17,18,19,20,21,24,26,27,28,30,32,34,35,36,39]
C: [2,4,6,10,11,13,14,21,23,26,27,29,35,36,38]
D: [10, 13, 14, 23, 29, 38]
```

### Accent Voicing — derived accents, ranked over occurring states (2026-09-05)

**Four accents per voice, and each one means something.**

| accent | expression | what it is |
|---|---|---|
| `sieve5` | `5@1\|5@3` | clause 1's mod-5, **verbatim from the sieve** |
| `sieve8` | `8@0\|8@1\|8@2\|8@5\|8@6` | clauses 2+3's mod-8, **verbatim from the sieve** |
| `cross3` | `3@0\|3@1` | modulus 3 — **absent from the sieve**, deliberately foreign |
| `span32` / `span9` | | the parity accent; carries `sieve8`'s / `cross3`'s residues up to a new modulus |

The psappha sieve, clause by clause:

```
clause 1   (8@0|8@1|8@7) & (5@1|5@3)        mod-8 {0,1,7}   mod-5 {1,3}
clause 2   (8@0|8@1|8@2) & 5@0              mod-8 {0,1,2}   mod-5 {0}
clause 3   (8@5|8@6) & (5@2|5@3|5@4)        mod-8 {5,6}     mod-5 {2,3,4}
```

`sieve8` = clauses 2+3's mod-8 = every mod-8 residue the sieve uses except 7. `sieve5` =
clause 1's mod-5. Between them they reference all three clauses: **the sieve accents its
own vocabulary.** `cross3` is the deliberate outsider — modulus 3 appears nowhere in the
sieve, which is exactly why it does not divide the 40-step note layer, and so is what
makes the accent field land differently on each pass and carries the factor of 3 the
triplet voice's period needs.

**Two mistakes were made here and are recorded so they are not repeated.** `sieve8` was
`wide8` and had been written `8@0|8@1|8@2|8@5|8@6` since dois_02. On 2026-09-03 it was
thinned to `8@0|8@1|8@5` purely because that measured better, and then dropped entirely.
{0,1,5} matches no clause — the thinning **turned a derived object into a hand-picked
one**, and dropping it removed the sieve's mod-8 self-reference from the accent layer.
The former `low5` (`5@0|5@1`) was equally arbitrary: the two lowest residues, matching no
clause. It is now `sieve5`. Same density, so nothing about the ordering changed — it just
means something now.

**Velocity: one shared table, ranked by rarity, spread across the whole 1-127 range.**

```
1  9  18  26  35  43  51  60  68  77  85  93  102  110  119  127     16 levels, 8-9 apart
rarity order: cross3 < sieve8 < sieve5 < span32/span9
```

**Every voice uses this same table.** It depends only on the accent set, never on which
states a particular rhythm happens to reach, so a given combination of accents means the
same velocity everywhere in the piece. Velocity is a property of the sieve structure, not
of the notes it lands on. All 16 states are ranked, including any this piece never reaches.

Ordering is derived — an accent contributes its rarity `(1 - density)`, so a sparse accent
outranks a common one and more accents outrank fewer. Only the spacing is imposed, and
evenly, because proportional spacing let accents of similar density earn near-identical
weights and rendered genuinely different states 1 velocity apart.

**`MIN_VELOCITY` is 1, not 0.** MIDI defines a note-on of velocity 0 as a note-off, so
velocity 0 would delete the note rather than sound it faintly. 1 is the quietest a note can
be and still exist. Verified: zero velocity-0 note-on events in any file.

### The parity accent must be INDEPENDENT (2026-09-05)

Four of the sixteen accent states were unreachable — **by construction, not by accident.**

The parity accents were derived by carrying a parent's residues up to a higher modulus:
`span32` was `sieve8`'s {0,1,2,5,6} at modulus 32, `span9` was `cross3`'s {0,1} at
modulus 9. That looked elegant and guarantees the wrong thing: when the residues are
smaller than the parent's modulus, **every** n congruent to 0,1,2,5,6 mod 32 is also
0,1,2,5,6 mod 8. So `span32` could never fire without `sieve8` — measured, 0 steps out
of 480 — and `span9` never without `cross3`. The parity accent was not an independent
layer at all; it only subdivided its parent, and 4 states could never occur.

**The rule: a parity accent takes some residues its parent covers AND at least one it
omits**, so it fires both with and without it.

- `sieve8` is clauses 2+3's mod-8 {0,1,2,5,6}. Clause 1's is {0,1,7}. Lifting *clause 1*
  to modulus 32 gives **`32@0|32@1|32@7`** — it shares 0 and 1 with `sieve8` and adds 7,
  which `sieve8` omits. Still derived from the sieve, and independent of `sieve8` for
  precisely the reason it is derived: clause 1 is the clause `sieve8` leaves out. The two
  accents together now cover all three clauses' mod-8 vocabulary.
- `cross3` is foreign to the sieve, so its partner follows the rule rather than a clause:
  **`9@0|9@2`** shares residue 0 with `cross3` and adds 2, which `cross3` omits.

Moduli are unchanged (32 and 9), so every period and the duration parity are untouched.

**Result: all 16 levels now appear in the piece**, up from 13. Each voice reaches 12 of
the 16 — a voice only meets the states its own rhythm coincides with, and no arrangement
of a *shared* table can make every voice reach every state.

| | levels used | range |
|---|---|---|
| A, C, D | 12 of 16 | 18-127 |
| B | 12 of 16 | 1-102 |
| whole piece | **16 of 16** | 1-127 |

### A wrong assumption, corrected (2026-09-05)

Between 2026-09-03 and 2026-09-05 the velocity design was built on the premise that
**velocity means volume**, and that a low-velocity note would therefore go unheard. That
produced two changes which have now been reverted:

- a raised floor of 24, on the grounds that ~10% of notes were "inaudible" at velocity 1;
- wide spacing (and briefly, dropping an accent entirely to get it), on the grounds that
  differences under about 8 could not be resolved.

**The premise was wrong.** The user's note, 2026-09-05: *"When creating the synth patches
velocity is not necessarily directly tied to volume. I can use velocity to tie many other
attributes in the sound design process utilizing software synths."* Velocity here drives
filter cutoff, envelope times, sample layer — whatever a patch maps it to. A low-velocity
note is not a quiet note that might vanish; it is a **different sound**. So there is no
audibility floor to protect, no just-noticeable-difference to spread levels around, and no
reason to withhold range from a state the current rhythm happens to miss.

The lesson worth keeping: the audibility reasoning was sound engineering applied to a
premise never checked with the person who knew. Ask what velocity is *for* before
optimising what it looks like.

Voices use different subsets of the shared table, which is expected — a voice reaches only
the accent states its rhythm coincides with. A, C use 10 of 16; B uses 12; D uses 9. The
*values* are identical; only which of them occur differs.

### Velocity Arrays

A and C carry **120-step** velocity arrays, B and D 40-step. They are not transcribed
into this file — they are long, and every past attempt to keep a copy here drifted out
of date. **The authority is `composition.py` and the `mid/` files it writes.** To read
the arrays, run the script and inspect the output.

### Polyrhythm and LCM

D uses triplet eighth notes (160 ticks/step) while A/B/C use sixteenth notes (120 ticks/step). This creates a 4:3 polyrhythm. Full alignment:

```
A full statement: 480 × 120 = 57600 ticks   (accents span 12 note-layer iterations)
B full statement: 480 × 120 = 57600 ticks   (12 iterations)
C full statement: 480 × 120 = 57600 ticks   (12 iterations)
D full statement: 360 × 160 = 57600 ticks   ( 9 iterations, wider steps)
```

**All four voices are in duration parity**, so the ensemble is 57600 ticks = 12 bars of
40/16 and contains exactly **one statement of each voice** — nothing repeats inside it.
The 4:3 relation between the 16th and triplet-8th grids still drives the polyrhythm; the
parity accents are what bring the two grids to a common period.

The rule this preserves: an ensemble may only ever contain **whole repetitions** of a
voice's period, never a padded or truncated one. It happens to be ×1 for every voice now,
but the rule is what keeps the per-voice files valid as a reference.

### Generated Files

Each per-voice file is **exactly one full statement** of that voice — which means they
are deliberately different lengths. See the Governing Principle at the top.

- `dois_10_A_prime.mid` — 57600 ticks (12 bars), 480 steps, 180 notes
- `dois_10_B_prime.mid` — 57600 ticks (12 bars), 480 steps, 300 notes
- `dois_10_C_prime.mid` — 57600 ticks (12 bars), 480 steps, 180 notes
- `dois_10_D_prime.mid` — 57600 ticks (12 bars), 360 steps,  54 notes
**A per-voice file is one period. The ensemble files repeat those same periods, whole,
until every voice finishes together** — 57600 ticks, the LCM of the voice periods
(A ×4, B ×12, C ×4, D ×9). No voice's internal period is altered to fit; it simply recurs,
so any single cycle inside an ensemble file is identical to that voice's own file.

- `dois_10_arrangement.mid` — 57600 ticks (30 bars), four tracks, all ending together
- `dois_10_drumrack.mid` — 57600 ticks (30 bars), all four voices merged onto a **single
  track** at Drum Rack pitches 36/37/38/39. The plugin-ready format: drop it on one Ableton
  track holding a Drum Rack.

### Drum Rack Output (added 2026-08-27)

The drum rack clip holds the same material as the arrangement, merged onto one MIDI
track. Same notes, same pitches, one track instead of four:

- **One track, not four.** All voices become a single absolute-time event stream.
- **Meter and tempo come from the shared header**, same as every other track — see
  "Uniform meter and tempo" below. The ensemble period is exactly 30 bars of 4/4.
- **Event ordering matters.** Events sort by `(tick, kind)` with `note_off` (kind 0)
  ahead of `note_on` (kind 1), so a pad retriggering on consecutive steps releases
  before it strikes again instead of being cut short by the previous note's release.

### Pad assignment is derived (2026-08-28)

Each voice has exactly one pitch, and it is **not written per instrument**. `config.py`
assigns it from the voice's position in `INSTRUMENT_CONFIGS`:

```python
DRUM_RACK_BASE = 36  # C1 = Drum Rack pad 1
for _i, _cfg in enumerate(INSTRUMENT_CONFIGS):
    _cfg.setdefault('root', DRUM_RACK_BASE + _i)
```

A → 36, B → 37, C → 38, D → 39, and a fifth voice would get 40 for free. A voice can
still pin its own by setting `'root'` explicitly.

**Why derived rather than two values.** The first version of this carried both `root`
(a pitched voicing: 36/55/48/60, inherited from dois_03) and `drum_root` (the pad).
That meant the prime clips and the drum rack clip played *different notes* for the same
voice — B was G3 in `B_prime.mid` but C#1 in the drum rack — so comparing them in
Ableton showed the same rhythm on different rows, and the two values could drift apart
silently. One derived value makes every output agree by construction; there is no
second place for the mapping to be wrong.

The pitched voicing is gone. If it is ever wanted back, it belongs as a separate render
target (a `pitched=True` flag on the save call), not as a parallel field that has to be
kept in sync by hand.

Verified on 2026-08-27 by reading the file back with mido: 1 track, correct span, 4/4,
no hanging notes, no same-pitch overlaps, onset positions equal to the sieve steps on
each voice's own grid, and per-pad velocities identical to the arrays in `max/sieve.js`.
*(Tick counts in that check were the then-current 19200; the structure of the check
still holds and has been re-run against each later version of the files.)*

### Time Signature Bug Fixed (2026-08-27)

**Symptom:** `dois_10_D_prime.mid` declared `40/16`, but that meter describes a
4800-tick bar while D's clip is 6400 ticks — the file asserted it was 1-1/3 bars long.

**Root cause:** `generate_time_signature` did
`STEP_TICKS_TO_DENOMINATOR.get(step_ticks, 16)`. That table holds only power-of-two
divisions (1920 → 60). D's 160-tick triplet-eighth step is not in it, so the silent
`, 16` default fabricated a sixteenth-note meter for a triplet grid.

**Why it cannot be fixed by choosing better numbers:** a meter `N/D` spans
`N * (4 * TPQ / D)` ticks with `D` a power of two. D's cycle is 6400 ticks = 13-1/3
quarter notes, needing `N/D = 3.333…` — N = 13.33 at D=4, 26.67 at D=8, 53.33 at D=16.
No power-of-two meter expresses a third of a beat, so **no time signature describes
D's cycle at all.** That is inherent to the triplet grid, and it is the same 4:3
relationship that drives the polyrhythm.

**First fix (2026-08-27):** the fallback stopped guessing — an unlisted step size
returned `4, 4`, so D read as 3-1/3 bars of 4/4 (honest) rather than 1-1/3 bars of
40/16 (false).

**Superseded (2026-08-30):** `generate_time_signature` no longer exists. Every track
now declares the same meter, so there is nothing left to derive per voice. See below.

### Meter states the period (2026-09-01, unified 2026-09-02)

**A clip must end on a bar line, or the host extends it.** Ableton fills the remainder of
the measure, so a clip whose length is not a whole number of bars is silently padded and
no longer ends at the sieve's period. The fix is to give each voice **its own meter,
derived from its own grid**: the beat is the voice's basic unit, and the bar is one pass
of the 40-step note layer.

```python
meter_for_unit(step_ticks, NOTE_LAYER_STEPS)   # 120-tick unit -> 4*480/120 = 16 -> 40/16
```

`meter_for_voice` has two preferences:

1. **The beat is the voice's basic unit**, bar = one pass of the note layer. A 16th grid
   gives `4*480/120 = 16`, so 40 steps is **40/16** — one bar per statement of the rhythm.
2. **For a grid that cannot be a beat** (a triplet gives `4*480/160 = 12`, not a valid
   denominator), any meter whose **bar equals the voice's full period**. D's 19200 ticks
   is exactly 40 quarter notes, so **40/4**: the beat is no longer D's own unit, but the
   bar still lands precisely on the period, which is all that stops the host padding.

**Everything is 40/16** — one meter across every voice and every file, with every clip
still ending exactly on a bar line:

| Voice | Unit | Steps | Meter | Period | Bars |
|---|---|---|---|---|---|
| A | 16th (120) | 480 | 40/16 | 57600 | 12 — exact |
| B | 16th (120) | 480 | 40/16 | 57600 | 12 — exact |
| C | 16th (120) | 480 | 40/16 | 57600 | 12 — exact |
| D | triplet 8th (160) | 360 | 40/16 | 57600 | 12 — exact |
| arrangement, drumrack | — | — | 40/16 | 57600 | 12 — exact |

**All four voices are in duration parity at 19200 ticks** — the parity floor, see
Governing Principles II and IV. The ensemble is exactly **one statement of every voice**:
each appears x1, nothing repeats.

**A shared meter only became possible when D gained its accent layer.** The bar must
divide every period, and `gcd(14400, 4800, 19200) = 4800` — so 40/16 fits. With D's old
6400-tick period the gcd was 1600 and no meter with a 4800-tick bar could work, which is
why per-voice meters were needed on 2026-09-01. Extending D's period to 19200 removed the
obstruction.

`shared_meter()` is tried first and used when it fits every length; `meter_for_voice()`
remains as the per-voice fallback if a future change breaks the shared case. D is a triplet
voice inside a sixteenth-based meter, which is simply how triplets are always notated — the
bar lines land correctly, the subdivisions sit between them.

**This restores something that was removed and should not have been.** The project used
40/16 from the start, precisely because 40 sixteenths *is* one period. It was flattened to
a uniform 4/4 on 2026-08-30 at the user's request for consistent metadata — which was a
real request, but the cost was that every prime clip stopped landing on a bar line. Meter
here is not decoration; it is what makes the host agree with the sieve about where the
period ends.

### Voice D's accent layer (added 2026-09-02) — and why it was the fix

D used to be flat velocity 64 with a 40-step period of 6400 ticks, and **no meter could
put a bar line there.** A bar is `N * (4*TPQ/Den)` with `Den` a power of two, and
`4*480 = 1920 = 2^7 x 3 x 5` always carries a factor of 3, while `6400 = 2^8 x 5^2` has
none — so no bar length could divide it, independent of TPQ. Ableton padded it to 7680.

**The fix was to give D the same accent set as A and C.** That is not a workaround; the
factor of 3 the meter needs is exactly the factor the mod-3 accent supplies:

```
D period = LCM(40 rhythm, 5, 8, 3 accents) = 120 steps x 160 ticks = 19200 ticks
         = 40 quarter notes = one bar of 40/4     <- exact
```

On D's triplet grid the mod-3 accent falls every 3 steps = 480 ticks = **exactly one
quarter note**, so it accents the beat. The same modulus that fixes the meter is also
musically the most natural accent D could carry.

D now has 18 notes over 120 steps (was 6 flat notes over 40), re-accented on each of three
passes of its 6-hit rhythm:

```
steps:  10   13   14   23   29   38
it 1:  127  127   63    1   63   63
it 2:  127   63  127   94  127  127
it 3:  127  127  127   94  127  127
```

The ensemble length did not change — D simply repeats 3x instead of 9x within the same
57600 ticks.

### Uniform meter and tempo (2026-08-30, meter part superseded)

**Tempo is still uniform: 120 BPM on every track.** The *meter* half of this is
superseded — see "Meter states the period" above. `TIME_SIGNATURE` remains in `config.py`
as the fallback for a voice whose unit has no valid meter. Both are written by one helper:

```python
TIME_SIGNATURE = (4, 4)
TEMPO_BPM = 120

def append_header(track, name):
    """Name, meter and tempo — written identically at the head of every track."""
    track.append(mido.MetaMessage('track_name', name=name, time=0))
    num, den = TIME_SIGNATURE
    track.append(mido.MetaMessage('time_signature', numerator=num, denominator=den, time=0))
    track.append(mido.MetaMessage('set_tempo', tempo=mido.bpm2tempo(TEMPO_BPM), time=0))
```

All three save functions call it, so no code path can emit a track whose metadata
disagrees with another's. Verified across all 9 tracks in the 6 files: exactly one
distinct time signature `(4, 4)` and one distinct tempo `500000` µs/quarter.

**Why 4/4 and not the old per-voice meters.** 4/4 is the only meter all four voices can
share. A triplet cycle cannot be expressed as any power-of-two meter (see the bug above),
so per-voice meters must differ by definition — uniformity and per-voice meters are
mutually exclusive here.

**What this cost.** A/B/C no longer read as one bar of 40/16, which was genuinely elegant
(40 steps of 120 ticks *is* exactly one bar of that meter). They are now 2.5 bars of 4/4.
Clip lengths did not change — 4800 ticks either way — only the declared meter. If that
one-bar property is ever wanted back it cannot coexist with uniform meter.

**Tempo was previously absent entirely.** The files played at 120 BPM only because that
is MIDI's default with no `set_tempo` event. It is now stated rather than assumed.

**Also retired by this change:** the `STEP_TICKS_TO_DENOMINATOR` table, and the
unreachable `step_ticks == 60` branch that would have declared `20/32` (1200 ticks)
against a true 2400-tick cycle — the same halving bug, now moot. Writing the meter on
every track of the arrangement is non-standard for a type-1 file (conventionally the
conductor track's job) but is now deliberate: it is what makes every track self-describing
and identical.

**Verified:** regenerating after this change moved no notes. A dump of every note in every
file — onset, gate length, pitch, velocity — is identical before and after. Only metadata
differs.

### Superseded: "every output is one LCM span" (2026-08-31, reverted same day)

For part of 2026-08-31 every file was rendered at a single cross-voice LCM (19200 ticks,
10 bars) so all outputs matched in length. A later version kept per-voice files at one
period but still filled the *ensemble* files to the LCM by repeating each voice — same
mistake, smaller scope, and it broke the per-voice-vs-ensemble comparison. **Both were
wrong** and have been reverted. A
cross-voice LCM makes each voice N periods long rather than one, which states a DAW
convenience instead of the sieve's periodicity — see the Governing Principle at the top
of this file. Per-voice files are now one full statement each, at deliberately different
lengths.

The refactor that shipped alongside it was kept, because it was independently good:
`voice_events` / `make_track` / `save_tracks` replaced three near-duplicate writers.

### Important Bug Fixed

MIDI clips were previously ending at the last note-off tick instead of the true cycle boundary. `end_of_track` was being placed at `time=0` after the last note. Fixed by computing `remaining = cycle_ticks - last_note_off` and explicitly appending `end_of_track` with that delta. Without this fix, Ableton reads clips as slightly short and loops drift over time. This fix now lives in `make_track`, which every output goes through.

---

## Key Technical Decisions

### `end_of_track` Padding
Always append `mido.MetaMessage('end_of_track', time=remaining)` explicitly. Never rely on mido's automatic placement (it appends at `time=0` which truncates the clip).

### Absolute OUTPUT_DIR
All `config.py` files use:
```python
import os as _os
OUTPUT_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'mid')
```
This ensures scripts run correctly from any working directory.

### TITLE Prefix on Filenames
All generated MIDI files are prefixed with the project TITLE (e.g. `dois_10_A_prime.mid`) so versions can be differentiated when multiple projects are loaded in Ableton simultaneously.

### LCM Arrangement
`main` computes `math.lcm(*cycle_lengths)` once across all voices and every file is written to exactly that length. Handles any combination of step durations. Each track padded to `total_ticks` with an explicit `end_of_track`.

### Voice Derivation Philosophy
Voices are **derived** from a single base sieve, not independently designed. The user explicitly preferred this approach — complement, canon (shift), and intersection relationships produce a coherent ensemble that is mathematically unified. Do not propose independently-designed sieves as separate voices.

---

## Plugin Architecture (PARKED as of 2026-08-31)

> **The user has parked all Max-patch work: "ignore any files created for creating a max
> patch for now."** Do not maintain, regenerate, verify or update `max/sieve.js` or
> anything else in `max/` until the user reopens this. It is not part of the working
> pipeline — nothing in `composition.py` reads it, and no Max device exists to host it.
>
> `max/sieve.js` currently matches the 2026-08-31 render and **will silently go stale**
> the next time the sieves, accents or durations change. That is expected and acceptable
> while parked. When the work resumes, regenerate it from the MIDI files rather than
> editing it, and verify it by *executing* it (see the note at the end of this section).

The plan below is retained for when that happens.

## Plugin Architecture (Future)

### Target: Max for Live MIDI Effect
- Single `.amxd` file, drag onto any Ableton track
- All four voices output on different MIDI pitches → one Drum Rack on the same track
- No cross-track routing needed

### Drum Rack Pitch Mapping

Derived in `config.py` from each voice's position, not written per instrument — see
"Pad assignment is derived" above.

```
Voice A → pitch 36 (C1)   — Drum Rack pad 1
Voice B → pitch 37 (C#1)  — Drum Rack pad 2
Voice C → pitch 38 (D1)   — Drum Rack pad 3
Voice D → pitch 39 (D#1)  — Drum Rack pad 4
```

### Max for Live Patch Structure (planned)
```
[metro 32n @lock 1]     ← fires every 32nd note, transport-locked
        |
[transport]             ← outputs current beat position as float
        |
[js sieve.js]           ← sieve engine (see max/sieve.js)
 |          |
(pitch)  (velocity)
        |
[noteout]               ← sends to Drum Rack
```

`sieve.js` already written at `sifters/dois_series/dois_10/max/sieve.js`. It handles:
- Transport position → step index for A/B/C (120-tick grid) and D (160-tick grid)
- Step crossing detection (fires note only on new step, not every bang)
- Velocity lookup from precomputed arrays
- Outputs pitch on outlet 0, velocity on outlet 1 (velocity must arrive at noteout before pitch)

**`max/sieve.js` is generated from `mid/dois_10_*_prime.mid` — do not hand-edit it.**
*(Parked — see the notice above. The generator that produced it was not committed, so
it will need rewriting when this work resumes. That is deliberate: there was no point
committing a generator for a file nobody is maintaining.)*

It now carries a `VOICES` table instead of loose constants. Each entry holds the voice's
pitch, step size in ticks, and velocity array — and **the array's length is that voice's
period**, so A and C are 120 long while B and D are 40. Step position comes from absolute
transport ticks (`floor(ticks / step) % vel.length`), which keeps every voice phase-locked
to the piece start even though their periods differ.

**Verify it by RUNNING it, not by parsing it.** `node` is not installed on this machine,
but macOS ships JavaScriptCore via `osascript -l JavaScript`, which will execute the file:
stub Max's `outlet()`, sweep `msg_float()` across one ensemble period, and compare the
notes it fires against `mid/dois_10_drumrack.mid`. Verified 2026-08-31 this way — **714
notes, identical in tick, pitch and velocity** (pads 36/37/38/39 = 180/300/180/54).

This matters: an earlier version of the generator emitted a literal `\n` between voice
entries instead of a newline, producing invalid JavaScript. A regex check of the file's
*data* passed anyway, because it never asked whether the file would parse. Only executing
it caught the bug. Do not verify generated code by inspecting it.

**Known gap:** `fireNote` sends note-ons but never note-offs. Fine for one-shot Drum
Rack samples, but it will hang notes on any sustaining device — worth addressing when
the patch is assembled.

### VST Alternative
If broader DAW support is needed beyond Ableton: JUCE framework in C++. Same architecture, rewritten in C++. More work but works in Logic, FL Studio, Reaper, etc.

---

## Version History Summary

| Version | Key feature |
|---|---|
| dois_01 | First working sieve → MIDI pipeline |
| dois_02 | Added shift library (all non-factor shifts of A) |
| dois_03 | **Best-sounding**: A + complement B + canon C + intersection D with triplet grid. Accent voicing. |
| dois_04–six | Explored different instrument configurations |
| dois_07–eight | Ensemble and arrangement experiments |
| dois_09 | Arrangement version of dois_03 — fractal form (5 movements × 8 sections = 40 = sieve period), per-instrument presence thresholds, per-movement MIDI tracks |
| dois_11 | **Current**: same music as dois_10, with measured (not declared) sieve periods, a derived note layer, strict duration lookup, dispatched derivations, and a `verify()` pass that re-reads every rendered file and asserts the invariants |
| dois_10 | duration states periodicity; accent layers span multiple passes of the note layer; accent moduli chosen so all four voices reach the same period; graded overlap velocities; one derived pitch per voice on Drum Rack pads |

---

## Verified Clip Integrity (2026-08-27)

Every file was re-read with mido and walked event-by-event in absolute ticks — checking
the bytes on disk, not the code that wrote them:

- Every track's `end_of_track` lands on its cycle boundary; padding after the last note
  is exactly one step of silence (120 or 160 ticks) or zero because a note genuinely
  reaches the boundary. Never an arbitrary amount.
- Folding each voice onto its own cycle gives **byte-identical repeats** (A/B/C 4x4800,
  D 3x6400) — the repetition is in phase, not drifting.
- No notes past `end_of_track`, no hanging notes, no same-pitch overlaps, no notes
  straddling a loop seam in any file.
- A and B are complements, so their gates tile time continuously within any shared span:
  checked across 19200 ticks at the time, **zero gaps and zero overlaps**, every tick
  covered. (A and B are both 57600 now, but their accent layers differ in phase, so the
  tiling is a property of the 40-step note layer rather than of the whole file.)

Meter and tempo are now uniform — 4/4 at 120 BPM on every track of every file. See
"Uniform meter and tempo" above for the clip lengths that implies.

## Output Consistency (verified 2026-08-28)

Every output now plays the same note for the same voice. Checked by re-reading the
files and comparing note-for-note **including pitch**:

- Each prime clip vs. its pad in the drum rack clip (folding the drum rack's repeats
  back onto one cycle): fully identical — pitch, onset, gate length, velocity.
- Each arrangement track vs. its drum rack pad: fully identical, 60/100/60/18 notes.
- Pitches present per file: A_prime [36], B_prime [37], C_prime [38], D_prime [39],
  arrangement and drum rack [36,37,38,39].
- `max/sieve.js` `PITCH_A`–`PITCH_D` parsed and compared against `config.py`: match.

**The per-voice files exist to check the ensemble files against.** That works because the
ensemble repeats whole periods: *every* cycle inside an ensemble file equals the voice's
own file exactly.

*Historical record — verified 2026-08-31, when the voices had different periods and the
ensemble repeated them (A ×4 of 14400, B ×12 of 4800, C ×4 of 14400, D ×9 of 6400). Every
repetition in both ensemble files was compared against the per-voice file, cycle by cycle
rather than just the first, and all matched.*

**Current state (2026-09-02):** all four voices are in parity at 57600, so each appears ×1
and a per-voice file equals its arrangement track and drum rack pad outright — 180 / 300 /
180 / 54 notes. Re-verified after the parity change.

**The rule this protects:** an ensemble may only ever contain whole repetitions of a
voice's period. Never pad, stretch or truncate a voice to reach a common length — that
would both break this comparison and state a duration that is not the voice's period.

## The accent layer spans the note layer (resolved 2026-08-31)

What was logged as an open issue — the mod-3 accent not fitting the 40-step note layer —
is now the mechanism, at the user's direction: *"it would be interesting to have an accent
layer that spans multiple iterations of the note layer, creating depth and dimensionality."*

**How it works.** The note layer's period is 40 steps (moduli 8, 5). The accent sieves add
modulus 3, and 3 does not divide 40, so the accents land on *different notes* on each pass.
A voice has not stated itself until the two realign:

```
voice_span = LCM(rhythm period, *accent periods) = LCM(40, 5, 8, 3) = 120 steps
```

Three iterations of the same rhythm, re-accented each time. Previously the accents were
evaluated over only 40 steps and restarted at every repeat, which flattened this away.

**The audible result** — voice A, identical note positions on all three passes:

```
step:  0    1    8   10   13   14   16   22   23   25   29   31   33   37   38
it 1: 127  127   63  127  127   63  127  127    1  127   63  127  127  127   63
it 2: 127  127  127  127   63  127  127   63   94  127  127   32  127   63  127
it 3: 127  127  127  127  127  127  127  127   94  127  127  127   63  127  127
```

*(Figures below describe the 2026-08-31 state, when only A and C were accented and their
span was 3 iterations. The mechanism is unchanged; the numbers have moved on — see
"Governing Principle II" and the voice table for current values.)*

**10 of the 15 hits per iteration were re-accented across passes.** Step 23 was the
clearest: a ghost at velocity 1 on the first pass, 94 on the other two. The note layer is
bit-identical across iterations, so every difference is the accent layer.

**The span is derived, not set.** `voice_span(rhythm_period, accent_dict)` takes the LCM of
the rhythm period and every accent modulus, so it follows whatever accents are written.
**This is the lever for depth:** any accent modulus coprime to 40 lengthens the span.

| accents | span | iterations of the note layer |
|---|---|---|
| mod 3 | 120 steps | 3 |
| mod 3 + mod 32 *(current, 16th voices)* | 480 steps | 12 |
| mod 3 + mod 9 *(current, D)* | 360 steps | 9 |
| mod 3 + mod 7 | 840 steps | 21 |

**All four voices now carry accents.** B was flat at velocity 64 until 2026-09-02; it now
uses the same set as A and C.

## What's Next (as of 2026-09-07)

- [x] Update `dois_10` to output all voices on Drum Rack pitches (36/37/38/39) in a single combined clip — the true plugin-ready output format *(done 2026-08-27: `dois_10_drumrack.mid`)*
- [x] Code ready to produce with *(verified 2026-09-07 — see "Ready to produce with")*
- [ ] **Build a track from `dois_30`.** For the Moog Grandmother, load
      `mid/dois_30_static_ensemble.mid` — four voices in one clip, one MIDI channel each.
      `_arrangement` is the same on four tracks; the `_prime` files are single voices.
      `mid/dois_30_lattice_*` is the pitched version of the same rhythm. Form —
      repetition, variation, entrances and exits — is still being built in the DAW rather
      than in the code, by choice.
- [ ] Worth an A/B by ear, all on identical notes, velocity the only variable:
      `dois_25` (hand-written weather) against `dois_30` (derived) is the largest
      difference; `dois_28` against `dois_30` tests whether stronger pass-to-pass
      differentiation reads; `dois_29` is the variant that does not force each voice to
      its state ceiling.
- [ ] Only after producing with this: decide whether form belongs in the code or stays
      in the DAW.
- [x] Write an explicit `set_tempo` into the generated files *(done 2026-08-30 — 120 BPM on every track)*
- [x] Give every generated track the same time signature *(done 2026-08-30 — 4/4 everywhere)*
- [x] Render each voice at the full 19200-tick LCM *(done 2026-08-31, then **superseded**
      the same day — a cross-voice LCM makes each voice N periods long, which violates the
      governing principle above. Needs reverting to one period per voice.)*
- [x] **Revert per-voice files to one sieve period each** *(done 2026-08-31)*
- [x] **Resolve the accent modulus issue** *(done 2026-08-31 — the accent layer now spans
      3 iterations of the note layer, by design; see the section above)*
- [x] Give D an accent layer *(done 2026-09-02 — it supplied the factor of 3 its meter
      needed, and accents the beat on the triplet grid)*
- [x] Accent layer for B *(done 2026-09-02 — B is no longer flat; all four voices now
      carry accents and share the 57600-tick period)*
- [ ] Decide whether the files should carry a MIDI `key_signature` meta event. There is
      currently **none** in any file. These are Drum Rack parts on pitches 36-39, where a
      key signature is musically inert, but it affects how a notation program renders them.
- [ ] Listen to the 30-bar ensemble and judge whether 3 iterations is the right depth, or
      whether a longer accent span (mod 9, or adding mod 7) serves the piece better
- [ ] Decide on next layer of complexity to add (form/arrangement, parameter variation, sieve formula controls)
- [ ] ~~Assemble the Max for Live patch using `max/sieve.js`~~ — **parked 2026-08-31**
      at the user's request; ignore `max/` entirely until they reopen it

---

## Running the Code

```bash
cd sifters/sifters/dois_series/dois_10
python composition.py
```

Output appears in `mid/`. Requires: `mido`, `music21`, `numpy`.

**Gotcha:** the first run after a reboot can take ~60s before printing anything. That
is macOS code-signing verification of numpy's compiled extensions on first load — not
music21, which imports in well under a second. Subsequent runs are immediate.

---

## How to Continue on Another Machine

> Out of date since dois_10: use `HANDOFF.md`. Kept as a record.

1. `git pull` to get latest code and this file
2. Open this file first to re-establish context
3. Read "Current State" and both Governing Principles at the top of this file before
   touching any duration, meter or accent — they are where the reasoning lives, and the
   mistakes they describe were all made once already.
4. The key files to read are:
   - `sifters/dois_series/dois_10/config.py` — voices, accent sieves, meter/tempo constants
   - `sifters/dois_series/dois_10/composition.py` — full pipeline
   - ~~`sifters/dois_series/dois_10/max/sieve.js`~~ — SUPERSEDED, and now marked as
     such in the file itself. Measured 2026-09-30: its A has 15 attacks per 40
     steps (the uncorrected sieve) and 120-step voices (pre-19200 parity), so it
     encodes music abandoned in `dois_14`. Its transport logic is still sound;
     regenerate the arrays from the current version before reusing it.
5. Run `python composition.py` and compare its printed periods against "Current State".
   The first run after a reboot takes ~60s in numpy's import; that is normal here.


## GPT configuration-safety fork — dois_30(gpt), 2026-09-28

Forked Claude30 at the author’s request; Claude’s line remains untouched. Added
pre-export true-weather-period and first-parity guards; replaced the stale manual
residue error path; corrected tests so explicit weather/span overrides actually apply.
Default musical output matches Claude30 exactly in all twelve exports (1,968 events
independently decoded). Eighteen tests cover the inherited contracts and the new
regressions. Invalid weather and duplicate-pass residues preserve twelve real prior
files byte-for-byte. Direct-write interruption remains outside the scope of this fix.
No lattice, gate, accent-search policy, or musical change; no listening claim.
Detailed note appended to FOR_CLAUDE.md; reading guide and validation in the new folder.


## GPT parity clarification for Claude — 2026-09-30

At the author’s request, appended a detailed clarification to FOR_CLAUDE.md.
An unreachable first-parity error guard is distinct from an unachievable musical
principle. The current composition achieves first parity and distinct accented passes.
For the documented sparse 12-step sieve, D has one attack per pass and needs three
passes; static weather plus one binary span accent permits only two states at that
attack, proving distinctness impossible under those assumptions. A failed bounded
residue search alone does not prove general impossibility. The note distinguishes
endpoint arithmetic, accent capacity, and extra search/selection constraints.
No code, MIDI, configuration or compositional policy changed.
