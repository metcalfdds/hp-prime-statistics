# ScatterLab_beta_ver08: changes (23 December 2026)

Round 138: a short form that round 135 found too late. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round138/build.py ScatterLab` builds this version from beta ver07.

## Why

Round 135 read every screen of Volumes I to III for words that a program uses and never says in full, and put them into 27 programs. Five more places were found after its downloads were built, and this is one of them. The button of the guessing page read "Reveal LS" and "Hide LS". It now reads "Reveal least-sq" and "Hide least-sq", as the lines above it say "least-sq SSE"; its text starts 5 pixels further left to fit.

## What changed

| Line | It read | It now reads | Measured |
|---|---|---|---|
| 1302 | `pnS := "Reveal LS";` | `pnS := "Reveal least-sq";` | drawn in the small font: 70 pixels at the longest (`Reveal least-sq`), of 72 |
| 1317 | `pnS := "Hide LS";` | `pnS := "Hide least-sq";` | drawn in the small font: 62 pixels at the longest (`Hide least-sq`), of 72 |
| 1322 | `TEXTOUT_P(pnS, G1, slRvX1 + 10, slRvY1 + 5, 1, slRED, 66);` | `TEXTOUT_P(pnS, G1, slRvX1 + 5, slRvY1 + 5, 1, slRED, 72);` | not a text of its own: it goes with the line above |

No calculation, key or other page was changed.

## Checks

- `verify/round105/test/test_ScatterLab.py`: 29 checks, 0 failed.
- `verify/standard/tests/test_ScatterLab.py`: 184 checks, 0 failed. It plays the guessing page in the old program and the new one and finds every text the same but for the button, which reads "Reveal least-sq" and never "Reveal LS" or "Hide LS".
- Every saved test: 125 tests, 11,489 checks, 0 failed (`verify/round138/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round138/static_checks_output.txt`).
- The Virtual Calculator: Check, and the guessing page: the button says "Reveal least-sq" and, after a tap, "Hide least-sq" (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
