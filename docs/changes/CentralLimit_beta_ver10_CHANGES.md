# CentralLimit_beta_ver10: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round135/build.py CentralLimit` builds this version from beta ver09.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**5 lines changed** (a piece of each, as the program's text has it):

| Line | It read | It now reads |
|---|---|---|
| 2894 | `"σ/SD: how many times narrower the spread of the means is; it is"` | `"σ/SD: how many times narrower the means spread; near √n after"` |
| 2895 | `"  close to √n after many samples, so every n offered is a square."` | `"  many samples, so each n is a square. SD = standard deviation."` |
| 2912 | `"Menu (or Enter): settings, the CAS pages, Help."` | `"Menu (or Enter): settings, the CAS (computer algebra) pages, Help."` |
| 2938 | `"Menu, Why the bell?: coin flips, cosh(t/√n)^n"` | `"Menu, Why the bell?: coin flips, cosh(t/√n)^n, and its limit"` |
| 2939 | `"  and its limit e^(t²/2), the bell's MGF."` | `"  e^(t²/2), the bell's MGF (moment generating function)."` |

The longest text such a line can show was measured in the calculator's font: 299 pixels of 311; 293 pixels of 311; 300 pixels of 311; 271 pixels of 311; 251 pixels of 311.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 9 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_CentralLimit.py`: 14 checks, 0 failed.
- `verify/standard/tests/test_CentralLimit.py`: 176 checks, 0 failed.
- The Virtual Calculator: Check, and the three Help pages with their five changed lines (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
