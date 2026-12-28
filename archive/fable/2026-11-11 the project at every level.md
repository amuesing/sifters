# Fable 5.2, 2026-11-11: the project at every level

Led to: dois_57: the canon. Kept so the project's progress can be traced; recovered on 2026-12-26 from the session records.

## What the author asked Fable (2026-11-11)

okay now that we're using fable 5.2 I want you to consider this project at every level, consider my principles, and think of improvements, ways to more closely align with my stated principles, and creative avenues to explore for music production. I want to generate interesting and expressive rhythms, wavetables, sounds, structures, and approaches to pitch

## Fable's report (2026-11-11)

I measured the piece from the sieve's interior up to the presets, then tested the most promising extensions on scratch copies. The repo is unchanged. I can't hear any of this, so the figures come from the notes and the presets' own numbers.

## The strongest idea: the piece as one statement of its own sieve

Euclid's algorithm on the moduli (8 = 5 + 3, 5 = 3 + 2, 3 = 2 + 1) gives 8, 5, 3, 2, 1. Give the sieve a voice at each speed. A and D are already the 5 and the 8.

| Voice | Statements in 25 s | Step | Strokes | Drum | Rings |
|---|---|---|---|---|---|
| G (new) | 1 | 625 ms | 27 | 17.3 Hz | 625 ms |
| F (new) | 2 | 312 ms | 54 | 34.6 Hz | 312 ms |
| E (new) | 3 | 208 ms | 81 | 51.8 Hz | 208 ms |
| A | 5 | 125 ms | 135 | 86.4 Hz | 125 ms |
| D | 8 | 78 ms | 216 | 138.2 Hz | 78 ms |

The engine accepts this as it stands. With B and C unchanged, all seven voices reach parity at the same 25 s, every pass is distinct, and the tables, presets and Live Set verify. The one failure was notational: E's statement fits no time signature.

- **Principles I and II become one fact.** The piece's length is G's single statement of the sieve, and also the first moment all voices end together. Euclid always ends at 1 for moduli with no common factor, so this holds for any such sieve.
- **Rhythm and pitch share their numbers.** Drum pitch is attack rate, so the five drums are harmonics 1, 2, 3, 5 and 8 of 17.3 Hz. They sit 0, 12, 19, 28 and 36 semitones above the lowest, all steps of A's sieve read as a scale.
- **Costs.**
  - Density rises from 19 to 26 strokes a second.
  - The two lowest drums are at 17 and 35 Hz, so the octave setting would need your ear.
  - The moving accent takes four different forms instead of two.

## What the piece says on paper but barely in sound

- **Pitch.** In A and D the walk is 6% of the filter's movement (31% in B, 43% in C). The accents move the cutoff 25 semitones a stroke, the walk 1.5.
- **The weather.** The moving accent, the one that differs by grid, decides 61–75% of each velocity. The mod-5 accent decides 16–29% and the mod-8 accent 13% or less.
- **Lengths.** A's gaps are only 1 or 2 steps (14 shorts, 13 longs), and B never strikes twice in a row. Every note lasts one step, so none of this is heard.

A fix is to give each layer its own dimension:
1. **Weather:** loudness and brightness, alone on velocity.
2. **Moving accent:** an open or a damped stroke, through note length, which the piece doesn't use yet.
3. **Walk:** the height each stroke falls from. Today every stroke falls a fixed 13 semitones to its drum.

Xenakis said of Psappha that timbre serves only to clarify the rhythmic structures.

## Structure

Psappha's own next step changes the moduli from (8,5) to (7,6). I continued the same step twice more, to (6,7) and (5,8), where the moduli have changed places.
- All four sections pass every check: 25, 31.5, 31.5 and 25 s, 113 s in all.
- All four open with the same six steps.
- With the canon, the outer sections would have five speeds and the inner ones three (7, 6, 1). I haven't rendered that combination.

Sections would be rows of scenes in Session View.

## Wavetables and sound

- **Keep the FM frames.** I tested two more direct readings of the sieve as timbre (the rhythm as a waveform, and its intervals as a spectrum). Both come out flat and buzzy with almost no fundamental.
- **Xenakis's own synthesis.** He closes his sieves chapter suggesting that "the amplitude and/or the time of the sound signal can be ruled by sieves". For the long-ringing slow voices, a waveform could have its breakpoints at the sieve's points and its amplitudes moved by the same random walk. This needs a study you can hear.
- **Skins and metals**, Psappha's two families: D's FM modulator at 8:5 instead of 1:1 would make it the metal.
- **Space:** accents rotating at 8 and at 5 across the stereo field, after Persephassa.

## Before production

The presets are computed at 120 BPM. If you change the tempo in Live, as you did at 92, the drums' pitch and ring no longer match the rhythm. Change it in `config.py` and re-render.

## Order

1. The canon, as dois_57. It is the smallest change with the largest consequence.
2. The three kinds of accent, measured through Serum.
3. The sections.

Each of these is a set of settings, so I'd also go back to one engine with pieces as config files before exploring further. Which should I build?

Sources: [Luque, Stochastic Synthesis](https://sonology.org/wp-content/uploads/2021/04/Luque-Stochastic_Synthesis-Origins_and_Extensions.pdf) · [Exarchos and Jones, Sieve analysis and construction](https://research.gold.ac.uk/15753/1/11.2-Dimitris-Exarchos-&-Daniel-Jones.pdf) · [Psappha, Wikipedia](https://en.wikipedia.org/wiki/Psappha_(Xenakis))
