# Sifters: A Data Synthesizer for Musical Composition

Sifters is a data-driven system for developing musical compositions, using logical sieves
as the foundation for creative exploration. The core idea behind Sifters is to synthesize
data that generates musical forms, all derived from a single logical source. This approach
draws inspiration from Iannis Xenakis’ analysis of Psappha (1975), where logical sieves are
used to determine rhythmic and structural elements. In this system, the sieve functions
similarly to an oscillator in an analog synthesizer, guiding the generation of musical
material.

The commit history in this repository chronicles my ongoing exploration of logic-based
operations applied to musical composition within the Python programming environment. Each
standalone folder within `sifters/` corresponds to a unique track intended to be realized
through Ableton; `dois_series/` holds one piece's successive versions.

> **Current version: [`dois_71`](sifters/dois_series/dois_71/)**, with its own
> [README](sifters/dois_series/dois_71/README.md): a five-minute, four-voice starting point
> for a composition in Ableton, the sieve against itself, in a form that is the sieve
> again (after Cage's micro-macrocosmic form): every step of the sieve becomes a whole
> statement of it, slow where the sieve strikes and fast where it rests, and the two voices
> walk that table two ways round, by rows and by columns, filling the same time but
> changing in different places. Everything in it is derived from the sieve in its
> `config.py`: rhythm and its turns, the second voice's speed, the form, the tempo (from
> the fastest step), accents and velocity, meter, pitch (each voice's
> sieve as its scale, as Xenakis did, its notes arriving as the partner's form brings
> them), where the reading of the table begins (the start that opens and closes calm), the
> graded seams between slow and fast, four variations of A and B (the other readings that
> open and close calm) to bring in by ear, wavetables of FM frames climbing
> dull to bright, a Serum preset for every voice (its drum, FM-modulated by its
> complement), and a Live Set with all of it loaded, a clip for every statement of each
> voice's rhythm. Change the sieve and all of it recomputes.
>
> **Two parallel lines share the numbering.** Bare `dois_NN` are Claude's; `dois_NN(gpt)`
> are ChatGPT's, most recently `dois_30(gpt)`. The numbers do not correspond between
> them, and each line's work is committed separately.

**Quick start:**

```bash
cd sifters/dois_series/dois_71
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
python3 compose.py --install-serum   # renders and verifies it all, installs it in Serum,
                                     # and puts the Live Set in your Ableton project
```

Then open `dois_71.als` in Ableton and launch scene 1: four tracks, A, B, C and D, each with
Serum on its preset; A and B hold 40 clips in Session View, a statement each (10 beats where
the sieve strikes, 6.25 where it rests), C and D a clip per row and column of the form, each clip launching the next, at 72 BPM. It plays the
4 min 53 s once. After D come the variations, a pair of tracks each (`A from 4`, `B from 4`
… `B from 28`), a colour per pair, switched off: switch one on to bring it in. The tempo is derived in `config.py` (`FASTEST_STEP_SECONDS`); change it
there, not in Live: the drums are computed from it.

The version's README, under
[Start here](sifters/dois_series/dois_71/README.md#start-here-in-ableton), has the details
and what to develop from there.

## What a sieve is

A sieve is a set of integers described by modular congruences, combined with boolean logic:

```
5@0            every n where n mod 5 == 0
8@1|8@7        union — n mod 8 is 1 or 7
(8@0|8@1)&5@0  intersection
1 - binary     complement
```

`music21.sieve.Sieve` evaluates these into a binary array. **Where a number occurs, a
sound occurs.** The psappha sieve used throughout this project,

```
(8@0|8@1|8@7)&(5@1|5@3)|((8@0|8@1|8@2)&5@0)|((8@5|8@6)&(5@2|5@3|5@4))
|8@3|8@4|(8@1&5@2)|(8@6&5@1)
```

draws on moduli 8 and 5, so it closes after LCM(8,5) = **40 steps**. That 40-step period
is the unit the whole project is built on.

The four terms on the second line are a correction made in `dois_14`: earlier versions of
this repository used the first line alone, which is the expression printed in the
*Frontiers in Psychology* article on Psappha. That article contradicts itself — the
expression it prints gives 15 attacks in 40 steps while its own prose claims 27. The
reading here matches the open-access copy (PMC7849451), and gives 27.
[`CONTEXT.md`](CONTEXT.md) records the check.

## How a sieve becomes music

Two decisions turn a set of integers into sound, and both matter:

**The basic unit** — how much time one step occupies. Picture the sieve plotted on graph
paper: the basic unit is the spacing between the lines, and the dots are the integers the
sieve produced. Choosing a different unit for one voice against another is what creates
polyrhythm.

**The duration** — a voice's total length must equal the *periodicity of its sieve*,
normally the LCM of all its moduli. This is not a formatting detail. A clip that stops
anywhere else misstates the sieve, and one padded out to match another voice's length
states a convenience rather than a structure.

It follows that **voices are not all the same length, and should not be**. When two
voices use different basic units, their durations differ — that is the polyrhythm being
honest about itself.

## Governing principles

These are the rules every version is held to. The READMEs cite them by number, and
`CONTEXT.md` sets each one out in full, with the reasoning behind it. The numbering skips
V and VI.

- **I. [What a duration must express](CONTEXT.md#governing-principle-what-a-duration-must-express).**
  A voice lasts the period of everything that shapes it: its sieve on its own basic unit,
  times the statements that make each restatement different (IV), so parity (II) is every
  voice's length. Equal lengths are
  never imposed by padding or cutting; they are earned (restated 2026-11-10).
- **II. [Parity through accent choice](CONTEXT.md#governing-principle-ii-parity-through-accent-choice-2026-09-02-restated-2026-10-02).**
  Voices on different units end together at the *first* tick they can, and the accents
  are what earn that length: exactly the minimum, never a multiple.
- **III. [One weather](CONTEXT.md#governing-principle-iii-one-weather-2026-09-05).**
  One accent field covers every voice. It licenses the repetition parity needs, and
  nothing may repeat identically.
- **IV. [The accent span is the parity justification](CONTEXT.md#governing-principle-iv-the-accent-span-is-the-parity-justification-2026-09-05).**
  What varies the restatements is exactly as long as parity requires, so every
  restatement of a rhythm sounds different. Until `dois_58` that was an accent that moved;
  since `dois_59` it is the turn, the sieve's own indices moved one place a statement, and
  since `dois_60` each voice plays every turn once, in the order of the sieve's table.
- **VII. [The engine is general; only config is specific](CONTEXT.md#governing-principle-vii-the-engine-is-general-only-config-is-specific-2026-09-23-extended-2026-10-03).**
  Any sieve and any combination of basic units must work. Only `config.py` describes this
  composition.

## Repository structure

| Path | What it holds |
|---|---|
| [`sifters/dois_series/dois_71/`](sifters/dois_series/dois_71/) | **The current version**: 18 files a render, a four-track MIDI file of the piece and one of each variation, the wavetables, a Serum preset per voice, and a Live Set with them loaded, a clip per statement. |
| [`sifters/dois_series/archive/`](sifters/dois_series/archive/) | Every earlier version, unchanged: Claude's `dois_01` to `dois_70` and ChatGPT's `dois_NN(gpt)`, plus `eight_five`, `pitch_studies` and `dois_44_studies`, the lab where the instrument was found. `dois_46` is the last with the pitch lattice, canon, form and tuning files. |
| [`sifters/psappha/`](sifters/psappha/) | The Xenakis sieve on its own. |
| [`sifters/amen/`](sifters/amen/) | Amen break analysis: compression indices. |
| [`sifters/sixty/`](sifters/sixty/), [`third/`](sifters/third/), [`starbird/`](sifters/starbird/) | Earlier standalone pieces. |
| [`archive/`](archive/) | Superseded work. |
| [`CONTEXT.md`](CONTEXT.md) | The working reference: state, decisions, verification. |

Every version since `dois_21` has the same shape: `config.py` defines the voices,
`compose.py` runs the pipeline, `tests/` holds the test suite, and generated files land in
`mid/` (from `dois_45`, wavetables have a folder of their own, and from `dois_46` Serum
presets too). Recent versions split the rest into small modules, one per idea
(`sieve.py`, `accents.py`, `wavetable.py`, `serum.py`…). The earlier versions and the
standalone pieces use `composition.py` instead.

## Current work: `dois_71`

**Since `dois_62`**, each version built on the one before, at the author's request or on
Fable 5.2's proposal (the briefs and reports are in [`archive/fable/`](archive/fable/)):
- `dois_63`: a statement plays only the notes its voice's form has reached so far.
- `dois_66`: four orders of walking the table (`ARRANGEMENTS`); the author chose `'forward'`.
- `dois_67`: `'forward'` alone, and the **crossed arrival**: a voice's note arrives when its
  partner begins the slow statement on that cell.
- `dois_68`: the **graded seams**: a change between slow and fast passes through two
  in-between speeds, every length unchanged.
- `dois_69`: the **framed start**: both readings of the table move to begin on step 36, the
  one start whose first and last sections of A are all slow and whose close is longest.
- `dois_70`: the **variations**: the other starts that frame the piece (4, 12, 20, 28),
  each a pair of tracks to switch on and off by ear. In each, B is the piece's B entered a
  column later or earlier, and A keeps its sections, each turned in place.
- `dois_71`: the **toll**: on a fast statement, which brings no new note, C and D strike
  their last note again instead of falling silent, so the climax keeps its low voices and
  is the loudest section.

The rest of this section describes the piece as `dois_62` set it out; the version's own
README has every detail of what changed.


One 40-step sieve, two voices, and a form made of the sieve: its table. Both are **derived from a single base sieve**
rather than independently written: A is the sieve itself, Psappha's line B2 (after the
score and sketches, Frontiers in Psychology 2020), and B is A's rhythm moved to a unit the
sieve's moduli give, one of Xenakis's own transformations of a sieve. Each statement of
each voice is the sieve turned once more, by another of them, the metabola of the indices:

| Voice | Derivation | Basic unit | Its notes: the sieve as a scale, in its form's order |
|---|---|---|---|
| A | the psappha sieve itself (B2) | 16th note | its 27 notes rising in the order it visits the table, by rows |
| B | A's rhythm on a unit of its own (Xenakis's "unit" metabola) | **5/8 of a 16th, from the moduli** | A's notes, in the order it visits the table, by columns |

B's unit is the sieve's own: its smallest modulus over its largest, so 8 of B's steps sound
in the time of 5 of A's, the polyrhythm of the sieve's two moduli. In the table form both
voices play both units, and they strike together 486 times in the 4 min 53 s. Voices are
named A, B, C … in order since `dois_60` (the author's rule); B was `dois_59`'s D. `dois_54`
to `dois_57` also played Psappha's other two lines (then voices B and C: B1, the
complement, and B3, the complement one step early) and, in `dois_57`, three slower
statements of the sieve at the speeds Euclid's algorithm gives (E, F, G): seven voices,
which the author found too many to follow, so `dois_58` kept the two whose relationship is
heard at once, and `dois_59` removed the other kinds from the engine (they are in the
archive).

**Accents: the weather.** Accents are not written; they are read off the sieve. Each
modulus the sieve uses contributes one accent, on the residues where the sieve's attacks
are densest. The field is the same for every voice (Principle III), and among equally
dense candidates it is chosen so that every voice meets every combination of accents.

**Velocity.** The accents sounding at a step form a combination, and one shared table maps
each combination to a velocity, rarer combinations higher: two accents, four velocities,
1, 43, 85 and 127. One combination means one velocity in every voice. Velocity is a control signal, not just loudness: in Serum it
can pick a wavetable frame.

**The shadows** (`dois_61`, Fable 5.2's proposal): C is A's form heard as a rhythm, one long
stroke at each of A's slow statements, silent through the fast ones, a clip per row of the
table; D is B's, a clip per column. The sieve at two scales at once: the form's statements,
sections and meetings are heard (C and D strike together six times). Their drums follow the
same rule, lifted five octaves into hearing: 41.5 and 66.4 Hz.

**Parity and the turn.** One statement of the rhythm is 40 steps: 40 × 120 = 4,800 ticks
on sixteenths, 3,000 on B's steps. The raw rhythms first end together at **24,000
ticks**, A after five statements and B after eight; each statement is **turned** (the
residues of one modulus move up by one: the same figure entered at another place, under
the same accents; until `dois_58` a moving accent varied the statements instead).

**The form: the sieve's table** (`dois_60`, after Cage's *Constructions*: the whole divided
as each part is). The sieve on 8 and 5 is a table, a row per residue of 8 and a column per
residue of 5, 27 strokes and 13 rests. Each cell is one statement of the sieve, entering it
at that step: on sixteenths where the cell is a stroke, on B's 5/8 unit where it is a rest,
so each voice plays every turn of the sieve once, 40 statements, 4 min 53 s at 72 BPM (the
tempo derived from the fastest step). A walks the table by rows, turning its residues of 5
within a row, and B by columns, its residues of 8 within a column (the numbers parity
gave them), as Cage's players share one structure and displace each other within it.
Nothing is padded: a setting that cannot work is refused, with the reason.

**Pitch: Xenakis's scale, the form's order** (the scale since `dois_52`, the order since
`dois_62`). Xenakis kept two acts apart: a sieve is a scale outside time, and a separate
procedure orders it in time. The scale is built as in his late works, on the semitone and
not folded at the octave: a voice's notes are the steps of its sieve laid upward from its
drum, 40 semitones. The order comes from the form, after Cage: the stroke cells, in the
order a voice's form visits the table, are its notes from the lowest up, so each statement
plays the form in small (a melody of falling runs) and the shadows, a stroke a statement,
climb the scale once over the piece. Since `dois_63` a statement plays only the notes its
form has reached, and since `dois_67` a voice's note arrives when its partner's form brings
it (the crossed arrival). Nothing is chosen. Where the table does not apply the
voices walk by chance, as `dois_52` to `dois_61` did (Xenakis's random walk on a sieve,
*Jonchaies*, a neighbouring note at each stroke, from the middle note, its chance fixed by
a seed). Since `dois_53` the notes are heard as timbre, as Xenakis treated his late sieves: the drums keep
their pitch, and each note moves the drum's filter a semitone per semitone. Before:
`dois_15` to `dois_46` read pitch off a lattice (13*n* mod 40), which came from the
period's moduli rather than the sieve; `dois_47` to `dois_50` had no pitch, one key per
voice; `dois_51` played the sieve straight up, squeezed into one octave.

**Wavetables.** A velocity is a whole number, and a sieve is a rule about whole numbers.
So each voice gets a Serum table built from its own sieve, with a frame for each velocity
the piece plays (four), climbing dull to bright as Serum's guide advises: in equal steps
of brightness from the voice's first number alone, a sine, to its last number as deep in
FM as the table's bound allows. A table reads the sieve as the notes do, in semitones
above the drum (since `dois_53`): a harmonic is one of the voice's numbers when its pitch,
to the nearest semitone, lies on the voice's sieve within one period (A's are 1, 2, 3, 5,
6, 8 and 9; its complement's the 4 and 7 A leaves out), and every frame keeps within two periods,
harmonic 98. Each frame is an FM pair: a sine carrier at the voice's number just under its
step, modulated by the lowest coprime number of its complement, as deep as it takes to meet
the step. Velocity picks the frame, the softest accent the dullest. (Until `dois_52` the
numbers were the sieve's steps as harmonic numbers; `dois_49` had 128 frames, each as far
from the others as it could be; until `dois_48` a frame was a run of equal harmonics.)

**The instrument.** Each voice is a Serum drum whose pitch is its attack rate, four
octaves up and fixed (pitch tracking off: at 72 BPM A 51.8 Hz and B 82.9, standing as 5 : 8, as
their statements do), whose decay
is its median gap between attacks, and whose strike falls 13 semitones (8 + 5);
a second oscillator plays the voice's complement as an FM modulator, at most swinging the
pitch by the pitch itself (derived from Serum's FM, measured in `dois_50`). The drum goes
through a Moog-style ladder low-pass (MG Low 24) that the notes move and velocity opens as
far as the table climbs, so the accents keep their order wherever the note is. Every
stroke starts at the start of its cycle. Velocity picks the frame, sets the level and
opens the FM and the filter, so the accents are heard as timbre, loudness and brightness
at once, and the notes as the filter's movement.

**Output**, 18 files: a MIDI file with a track per voice and one for each of the four
variations, 8 wavetables (each voice's, and its complement's), 4 Serum presets, one per
voice, and a Live Set with each track's
preset loaded and its music in Session View, a clip for each statement of its rhythm (the
clips a track holds are the restatements parity asks of that voice; each is one pass, its
step times the sieve's 40, one bar of its own meter), chained by follow actions to play
once.

**Change the sieve, or any voice's basic unit, and all of this recomputes**: rhythms,
weather, turns, parity, meter, the tables, the drums and the Live Set (Principle VII).
`dois_36` rendered nine combinations of basic units, from every voice on one unit to 120
against 180, and the tests keep the three hardest.

**A setting that cannot work is refused before any file is replaced.** The refusal says
what is wrong and what to do about it, and a sieve that genuinely cannot work is refused
with the count that proves it. Renders are staged and only moved into place once every
file has been written and verified, so a failed run never reaches your files.

## Hearing it in Serum

The piece is written for Serum 2. `python3 compose.py --install-serum` installs the tables
and, in Serum's browser under **User → sifters → dois_71**, one preset per voice, named for
its track in the MIDI; nothing else needs setting. The notes do not set the pitch (it is
fixed at each drum); they move the filter, a semitone per semitone. To build a patch of
your own on the tables, start from one of the presets to keep the filter's routing, and
route VELO to the wavetable position at 100%: Serum shares a table's frames evenly among
velocities, so each of the piece's four velocities plays its own frame.

**To hear it rendered**, [`archive/dois_44_studies`](sifters/dois_series/archive/dois_44_studies/) has
four scripts. Their audio is not kept in git, so each one rebuilds its own:
- `studies.py` makes Python previews of the piece and of five studies, in about five
  seconds, with no synth needed.
- `serum_render.py` plays the same MIDI through Serum 2 itself, offline from Python.
- `percussion.py` builds a kit of four Serum drums derived from the voices' rhythms. With
  `--install` it puts them in Serum's browser under User → sifters → dois_44 studies kit.
  They use the tables
  from step 1.
- `fm_pairs.py` gives each of those drums a live FM modulator in Serum, the voice's own
  complement, at three ratios from the sieve's numbers, and saves them as presets under
  User → sifters → dois_44 studies FM pairs.

The last three need Serum 2 and a few extra Python packages, which the studies README
lists.

## Running it

```bash
cd sifters/dois_series/dois_71
python3 -m venv .venv && source .venv/bin/activate    # once; afterwards just activate
pip install -r requirements.txt          # the exact versions the files were made with
python3 compose.py                       # renders and then verifies every file
python3 compose.py --install-serum       # the same, then installs tables and presets in Serum
python3 -B -m unittest discover -s tests # the test suite
```

Requires `mido`, `music21` and `numpy`, with the exact versions pinned in the version
folder's `requirements.txt`, and Python 3.14. MIDI appears in `mid/`, wavetables in
`wavetables/` and Serum presets in `presets/`.
(`sifters/amen/compression_indices.py` also uses `matplotlib`.)

The first run after a reboot can take about a minute before printing anything. That is
macOS verifying numpy's compiled extensions on first load, not the script hanging.

## History and further reading

Every earlier version is in [`sifters/dois_series/archive/`](sifters/dois_series/archive/),
unchanged, and still runs from there. `dois_44`'s README ends with a "What `dois_NN`
changed" section for each version from `dois_31` on.

[`CONTEXT.md`](CONTEXT.md) is the working reference. It covers:
- what every version was for, including the detailed account of `dois_10` that used to be
  in this file;
- the reasoning behind each decision;
- the bugs found and their root causes;
- the verification methods that caught them.

Read it before changing any duration, meter or accent.
