# TDist3D_beta_ver08: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round135/build.py TDist3D` builds this version from beta ver07.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**One line changed** (a piece of each, as the program's text has it):

| Line | It read | It now reads |
|---|---|---|
| 1180 | `"N(0,1), the z-curve: the normal curve with mean 0 and SD 1."` | `"N(0,1), the z-curve: normal, mean 0 and standard deviation 1."` |

The longest text such a line can show was measured in the calculator's font: 285 pixels of 296.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/standard/tests/test_TDist3D.py`: 81 checks, 0 failed.
- The Virtual Calculator: Check, and the six Help pages, with the changed line on page 5 (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
