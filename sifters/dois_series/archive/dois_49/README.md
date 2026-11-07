# dois_49

The current version, and the starting point for a composition: twenty seconds of four
percussion voices, derived entirely from one sieve (Xenakis's psappha), and the Serum
instrument each voice plays, derived from the same sieve. Change the sieve in `config.py`
and all of it recomputes.

## Start here, in Ableton

1. **Once:** from this folder, `source .venv/bin/activate`, then
   `python3 compose.py --install-serum`. It renders the files, installs the presets and
   wavetables in Serum, and puts the Live Set, `dois_49.als`, in your Ableton project
   (`LIVE_PROJECT` in `config.py`). (A fresh checkout makes the environment first, with
   Python 3.14: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.)
2. **Open `dois_49.als` in Ableton and press play.** Everything is set: 120 BPM, 40/16 (one
   bar is one statement of the sieve's 40 steps), four tracks **A, B, C, D** each with its
   clip and Serum on its preset (`dois_49 A` on track A, and so on), the 20-second loop on,
   the faders at −2 dB, where the four peak near −2 dBFS (measured in Serum).
3. **Save it under a name of your own** before you change it. Installing never writes over
   a `dois_49.als` already in the project, but the copy in `live/` is replaced by every
   render.

Without the set: drag `mid/dois_49.mid` into a set at 120 BPM (four tracks), and on each
track load Serum and the preset with the track's name, from **User → sifters → dois_49**.

## What you are hearing

| track | voice | attacks per 40 steps | grid | its drum |
|---|---|---|---|---|
| A | the psappha sieve | 27 | sixteenths | 172.8 Hz, rings 125 ms |
| B | the complement of A: every step A leaves out | 13 | sixteenths | 83.2 Hz, rings 375 ms |
| C | A, 13 steps later: a canon | 27 | sixteenths | 172.8 Hz, rings 125 ms |
| D | where A and C both strike, replayed on triplets | 20 | triplet eighths | 96 Hz, rings 333 ms |

**The rhythm.** A and B tile every sixteenth between them. D's triplet grid against the
others' sixteenths is a 4:3 polyrhythm; the loop is the first moment all four end
together (**parity**): A, B and C state their 40-step rhythm 4 times, D 3 times.

**The accents.** One accent pattern, read off the sieve, lies over every voice, and one
moving accent makes each restatement different, so the rhythm repeats while the music
never does. The accents become velocity, one of eight values (1, 19, 37 … 127), and the
same accents give the same velocity in every voice.

**The sound.** Each voice is its own drum: its pitch is its attack rate, five octaves up;
it rings over its median gap between attacks; and each stroke falls 390 cents (13/40 of an
octave) over one step. Its wavetable is 128 **FM frames**: in each, one of the voice's own
numbers (as a harmonic) is a sine carrier and one of its complement's numbers the sine
that modulates it, as deep as the table's bound allows. Each frame is the pair furthest
from all the frames before it, so no two are alike, and the eight velocities the piece
plays hold the eight furthest apart. A second oscillator plays the voice's complement's
table as a live FM modulator on top. **Velocity drives all of it at once:** it picks the
wavetable frame (timbre), sets the level, and opens the live FM (brightness).

## Developing it in Ableton

- **Velocity is the material.** Editing a note's velocity changes its timbre, loudness
  and brightness together. The eight values the piece uses pick the eight frames that
  differ most; any other velocity you write picks one of the other 120, every one an FM
  pair of its own.
- **Form is yours to build.** The code makes the loop; arrangement happens here. One
  reading the sieve itself offers: play the loop 40 times and let voice X sound in pass
  *s* when its rhythm strikes at step *s* (A in 27 passes, B in the 13 A leaves, C in 27,
  D in 20). Through these presets that gives only four different sections, so it needs
  something else to change between them; `archive/dois_46` wrote it out with the pitch
  lattice doing that.
- **The notes are on one key per track** (A 36, B 37, C 38, D 39, C1 upward), so the
  file also drops onto a Drum Rack or hardware drum voices as it is.
- **Abutting notes.** A note fills its step, so half of A's and C's notes end on the tick
  the next begins. Serum retriggers them; a device that will not needs
  `GATE_RATIO = 0.5` in `config.py`.

## Changing the piece

Everything specific is in `config.py`: the sieve, how the voices relate (complement,
shift, intersection, union, retrograde, augmentation), each voice's grid, tempo, the
velocity range, the note length, and three chosen numbers for the drums
(`KIT_OCTAVES_UP`, `KIT_LEVEL`, `FM_PEAK_DEPTH`). After changing the sieve or a grid, set
`SPAN_RESIDUES = None` so the accents are derived again. Then run
`python3 compose.py --install-serum` and reload the presets.

A setting that cannot work is refused before anything is written, with the reason: an
accent that would push past parity, accents that would leave two restatements identical,
a sieve too sparse to tell its restatements apart, a note MIDI cannot hold.

## Files

```sh
python3 compose.py                        # render and verify
python3 compose.py --install-serum        # the same, then install in Serum
python3 compose.py --suggest-span         # report on the moving accent, write nothing
python3 -B -m unittest discover -s tests  # 128 tests, about 100 seconds
```

| folder | what a render makes |
|---|---|
| `mid/` | `dois_49.mid`: a track per voice, 19,200 ticks (20 s at 120 BPM), 4 bars of 40/16 |
| `wavetables/` | 8 Serum tables: each voice's, and its complement's (`not A` …), 128 FM frames |
| `presets/` | 4 Serum presets, `dois_49 A` to `dois_49 D`, one per track |
| `live/` | `dois_49.als`: the Live Set, a track per voice with its clip and Serum on its preset |

Every file is read back and checked before it replaces anything; a failed check leaves the
last render as it was. A render of the same code and settings gives the same bytes, in any
folder.

| module | does |
|---|---|
| `config.py` | the piece: sieve, voices, grids, accents, drum constants |
| `compose.py` | runs everything below in order |
| `sieve.py` | evaluates sieves, measures their periods, derives the voices |
| `accents.py`, `span.py` | the shared accents, the moving accent, velocity |
| `midi.py` | timing, meter, writing and reading MIDI, staging |
| `wavetable.py` | the Serum wavetables (the FM frames and their order), and installing them |
| `serum.py`, `serum_init.json` | the Serum presets, written in Serum's own format |
| `live.py`, `live_template.als`, `serum_controller.json` | the Live Set, written into a set Live saved itself |
| `check.py` | verifies every file, recomputing what it checks its own way |

## The principles, and how they are held

- **I. A duration states the period.** Each voice's rhythm is its sieve's 40 steps on its
  own grid; nothing is padded or cut.
- **II. Parity at the first convergence.** 19,200 ticks is the first tick all four end
  together; the tests prove nothing shorter works, by brute force.
- **III. One weather, and nothing repeats identically.** One accent pattern over every
  voice; every restatement of every voice is checked to differ.
- **IV. The moving accent is exactly as long as parity needs**, on the smallest modulus
  that reaches it (32 for the sixteenths, 3 for the triplets).
- **VII. The engine is general.** Only `config.py` names this piece; the tests render other
  sieves (7 × 5, three moduli 8 × 5 × 3) and other grids end to end.

Derived, not chosen: every rhythm, the accents and their velocities, parity, meter, C's
13-step distance, the wavetables (every FM pair, its depth, and the order of the frames),
and each drum's pitch, decay, strike and modulator.
Chosen: the sieve, how the voices relate, the grids, tempo, velocity range, gate, and the
three drum constants.

## Known limits

- The presets are written in Serum 2.1.5's own format, which Xfer does not document. A
  later Serum is expected to open them, as it opens older presets, but a major update may
  need the format re-read. A preset plays only with its tables installed.
- The Live Set is written into `live_template.als`, a set Live 12.4.6 saved (four MIDI
  tracks, Serum 2 on each), in a format Ableton does not document either. A later Live opens
  older sets; if one ever will not, save such a set from it and make that the template.
- At the loudest accents Serum's live FM brightens every frame alike: through Serum, B's
  closest two strokes sit 0.12 octave apart, though its frames sit at least 0.77 apart.
- The moving accent's residues come from a search; for very large moduli it is a local
  search and may miss the best (it says so). Psappha's are exhaustive.
- The checks are structural; how it sounds is the composer's to judge.
- `--install-serum` makes Serum's `sifters/dois_49` folders hold exactly what the render
  makes, so versions never mix. Anything else in them, or a preset saved over in Serum, goes
  to the Trash, never away: save your own variations in a folder of your own.

## What dois_49 changed

**New FM wavetables; the same rhythm, accents and presets.** `dois_49.mid` is
`dois_48.mid` message for message (the provenance stamp aside); what changed is every
frame of every table.

- **Every frame is an FM pair.** `dois_48`'s frames were each a run of equal harmonics,
  one period of the sieve in its own register: 40 different frames, repeated round the
  128. Now each frame is a sine carrier at one of the voice's numbers, phase-modulated by
  a sine at a coprime number of its complement ("what a voice leaves out modulates what it
  keeps", the presets' rule, now inside each frame), as deep as the two-period bound
  allows (0.5 to 73 radians). Coprime, so every frame keeps the drum's pitch.
- **Each frame is a departure.** A voice has 206 to 251 such pairs; the table takes them
  in furthest-point order, each the pair furthest from every frame before it, measured as
  the distance in octaves one frame's energy must move to become the other's. All 128
  frames differ, and the eight velocities the piece plays take the first eight picks: they
  sit at least 0.77 to 0.95 octave from one another, where `dois_48`'s came within
  0.08-0.17. Through Serum, with its live FM and envelopes on top, the accent strokes sit
  on average 1.2-1.7 octaves apart, against about 0.65.
- **Louder.** FM frames are dense rather than spiky, so a stroke sounds 5 dB louder and
  the mix 12 dB louder on average. The set's faders go from +6 dB to −2 dB, which puts the
  four voices' peak back near −2 dBFS, as measured in Serum.
- **Checked another way.** The writer computes each FM wave and measures it; the check
  predicts every frame by Bessel's series (Jacobi-Anger), finds each pair's depth by a
  search of its own, reads the played velocities from the MIDI file, and confirms that
  each frame is the furthest from those before it. Seven ways of breaking a table are
  refused in the tests.

## What dois_48 changed

The same music: `dois_48.mid` is `dois_47.mid` message for message, the tables are byte for
byte the same, and Serum plays the presets sample for sample like `dois_47`'s. What changed is
what you work with:

- **Nothing of yours is deleted.** Installing used to delete everything else in the
  version's Serum folders, a preset you had saved there included. It now moves those to the
  Trash, and copies every file before touching Serum, so a failed install changes nothing.
- **Augmentation works.** A voice derived by `augmentation` crashed the render; retrograde,
  union and augmentation now each render end to end in the tests.
- **The stamp sees the init patch.** Editing `serum_init.json` changed every preset but not
  the provenance stamp; it is now part of it.
- **Plain messages.** A mistake in `config.py` is told as a message, not a Python traceback,
  and `compose.py install-serum` (no dashes) is refused instead of quietly installing
  nothing.
- **Its own environment**, `.venv` in this folder, and the tests no longer copy it into
  every throwaway project (they took four times as long).
- **A Live Set, ready to play** (`live/dois_48.als`, a 14th file): a track per voice, its
  clip at bar 1, Serum on its preset, the tempo, meter and loop set. It follows the sieve
  like everything else: a fifth voice gets a fifth track. `--install-serum` puts it in
  your Ableton project, never over a set of that name already there. The check reads it
  back and holds every note to the MIDI file and every value of every Serum patch to the
  presets; in Serum, each track's stored state plays sample for sample like its preset.
  128 tests.

## What dois_47 changed

- **One starting point.** A render makes 13 files: one MIDI file with a track per voice,
  the 8 tables, and one preset per track, the FM pair at 1:1 that the author chose from
  study 6. Through these presets, which do not play pitch, the lattice and canon sets
  sounded exactly like the static set, and the 13'20" forms had only four different
  sections among their forty. The pitch lattice, the canon set, the forms, the tuning
  files, the sweep tables and sidecars, the other presets, the per-voice and ensemble MIDI
  files, and the second piece, `eight_five`, are gone from the engine. All of it is in
  [`../archive/dois_46`](../archive/dois_46/README.md), which still renders it.
- **More general.** Without the lattice's two-moduli requirement, a sieve in three moduli
  now renders (tested).
- **Same bytes in any folder.** The provenance stamp had hashed the project's folder path,
  so identical music got a different stamp in every checkout.
- **Mistyped options are refused** (`--install` once rendered and installed nothing), a
  Python older than 3.14 is told why it cannot run, and every render ends with what to
  open in Ableton.
- **Proven:** `dois_47.mid` is `dois_46`'s static set message for message, and the tables
  and presets are `dois_46`'s byte for byte and value for value; Serum plays the presets
  sample for sample like `dois_46`'s. 107 tests.

Earlier versions are in [`../archive/`](../archive/); `dois_46`'s README documents the
lattice, canon, form and tuning, and `dois_44`'s records each change from `dois_31` on.
