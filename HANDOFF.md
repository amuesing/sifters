# Handoff: picking up sifters without the old conversation

Last updated 2027-01-01, at dois_71. For a new Claude session (or the author) on a machine
where the earlier conversation is missing. Fable has its own page: `HANDOFF_FABLE.md`.
**Update both pages whenever a version is finished or a decision is made.**

This repo is public: keep account details, spending, personal paths and transcripts out.

## Where things stand

- **Current version:** `sifters/dois_series/dois_71`, finished and committed. 230 tests, all
  checks pass. dois_01 to dois_70 are in `sifters/dois_series/archive/`.
- **The piece:** one sieve (Xenakis's *Psappha*, line B2: 40 steps, 27 strokes, 13 rests), four
  voices, 72 BPM, 4:53. The form is the sieve's own 8 by 5 table: a statement is slow where the
  sieve strikes and fast where it rests. A reads the table by rows, B by columns, both from
  step 36. C is A's shadow and D is B's.
- **What dois_71 added, "the toll" (Fable's proposal):** C and D now strike on every statement;
  on a fast one they repeat their last note. `SHADOWS = None` in `config.py` gives dois_70 back,
  note for note. Measured through Serum, the climax (B 28–36) rose from −26.6 to −23.9 dBFS and
  is now the loudest section.
- **The variations** (since dois_70): the same piece read from steps 4, 12, 20 and 28, as pairs
  of A and B tracks, switched off, for the author to bring in by ear. C and D always follow the
  main piece.

## What happens next

1. **The author listens to dois_71.** Not yet reported: does the toll build the climax, or nag?
   Compare A 25–28 (the lull) with A 31–34 (the climax), then solo C 7 against A 31–35.
   If it nags, go back with `SHADOWS = None`, or design a dois_72.
2. **The author records a pass** in Ableton, switching the variations on and off.
3. **The author decides on Fable's 1 January 2027 proposal** (last file in `archive/fable/`):
   keep the drums' tuning and keep them steady; C and D fall 13 semitones over one step of their
   *source* and then hold their pitch, instead of sliding through the whole statement. It would be
   dois_72, with a switch that gives dois_71 back. Not built, and not approved.

Open or parked. Don't start these unasked:

- Should C and D follow a variation when one is playing? (A likely next question for Fable.)
- dois_68's reading, from step 0, as one more pair of tracks: offered, never answered.
- The shadows' "hold": each low stroke falls over one step, then holds its pitch. A preset change.
- Later movements on other moduli (8x5, 7x6, 6x7, 5x8), and fallbacks so more sieves render.
- A Max for Live or JUCE device.
- `CONTEXT.md` is over 4,000 lines and could be trimmed.

## How the last versions came about

| Version | What it added | Asked or proposed by |
|---|---|---|
| dois_58 | Seven voices pared down to two | the author |
| dois_59 | The indices turn: each pass enters the sieve elsewhere | Fable |
| dois_60 | The form is the sieve's table | the author (after Cage), Fable |
| dois_61 | C and D, the shadows | Fable |
| dois_62 | Pitch in the form's order | the author |
| dois_63 | The arrival: a note sounds once the form has reached it | Fable |
| dois_64, 65 | Set aside | |
| dois_66 | Four arrangements side by side; the author chose `'forward'` | the author |
| dois_67 | The crossed arrival: each voice brings the other its notes | Fable |
| dois_68 | Graded seams between slow and fast | Fable |
| dois_69 | The framed start, from step 36 | Fable |
| dois_70 | The variations, each pair with its own colour | the author, Claude |
| dois_71 | The toll | Fable, from Claude's evaluation |

## How the author likes to work

- **Derive, don't choose.** Everything comes from the sieve. Where something must be chosen, name
  it and keep it small. "The programmatic nature of this is very important to me."
- **The aim now:** changes of speed that feel intentional, closer to a traditional narrative form.
- **Only `config.py` describes this piece.** Another sieve must recompute everything.
- **Durations state the sieve's periodicity.** Never pad or cut to make lengths match.
- **One accent pattern for every voice,** and nothing repeats identically.
- **Few voices,** each a consequence of the form. Ask before adding one.
- **The drums stay low:** `KIT_OCTAVES_UP = 4`.
- **Check things as heard,** through Serum, not only in the MIDI.
- **One starting point, not a menu:** few output files, and numbered steps for Ableton.
- **Name clips, not times,** when saying where to listen (A 31/40, C 7/8).
- **New music, sound or form goes in the next version** (dois_72). A cosmetic Live Set change may
  go in the current one, if you say so.
- **Claude's and ChatGPT's work stay separate.** Bare `dois_NN` is Claude's; `dois_NN(gpt)` is
  ChatGPT's and is never edited. Commit them separately, marked `[Claude]` or `[GPT]`.
- **Git:** commit or push only when asked. Stage named files, never `git add -A`.
- **Removed files go to the Trash,** never `rm`.

## Setting up on a new machine

1. `git clone https://github.com/amuesing/sifters.git ~/Developer/sifters`. Prefer a fresh clone
   to a restored copy, which can hold folders that were since archived.
2. Install Python 3.14 (the files were made with 3.14.4), then:

   ```bash
   cd ~/Developer/sifters/sifters/dois_series/dois_71
   python3.14 -m venv .venv && .venv/bin/pip install -r requirements.txt
   .venv/bin/python -B -m unittest discover -s tests   # 230 tests, about four minutes
   ```

3. For the listening tool, from the repo root:

   ```bash
   python3.14 -m venv tools/.venv
   tools/.venv/bin/pip install pedalboard==0.9.26 mido==1.3.3 numpy==2.4.6 music21==10.5.0
   ```

   It caches its renders in `tools/renders/`, which git ignores and which can be rebuilt.
4. Install Ableton Live 12 Suite and Serum 2. Serum's own settings file,
   `~/Library/Preferences/Serum2Prefs.json`, must name the right presets folder: the install reads it.
5. Check that the author's Live project and Serum presets are back. **Sets the author saved, and
   presets they edited, are not in this repo.** If the presets are missing, run
   `.venv/bin/python compose.py --install-serum` in dois_71. It resets Serum's `sifters/dois_71`
   folders and moves anything extra in them to the Trash, so look there first.

## What to read, in order

1. This page.
2. `sifters/dois_series/dois_71/README.md`: how to play the piece and what is heard.
3. `sifters/dois_series/dois_71/COMPOSITION.md`: how and why it is built, in depth.
4. `archive/fable/README.md`: every question put to Fable, and what came of it.
5. `CONTEXT.md`: the full log. Search it rather than reading it through.

## Words used here

- **Statement:** one playing of the 40-step sieve; one clip on A or B.
- **Slow, fast:** a statement on sixteenths (about 8.3 s), or at 5/8 of that (about 5.2 s).
- **Shadow:** C or D, one long low stroke for each statement of its source.
- **Parity:** the point where voices of different lengths end together.
- **Weather:** the accent pattern that every voice shares.
