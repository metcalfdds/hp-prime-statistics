# DataLoad_beta_ver06: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round135/build.py DataLoad` builds this version from beta ver05.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**One line changed** (a piece of each, as the program's text has it):

| Line | It read | It now reads |
|---|---|---|
| 1296 | `"(odd n: median left out). The SD s divides by (n - 1)."` | `"(odd n: median left out). Standard deviation s divides by (n - 1)."` |

The longest text such a line can show was measured in the calculator's font: 293 pixels of 311.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_DataLoad.py`: 19 checks, 0 failed.
- `verify/standard/tests/test_DataLoad.py`: 115 checks, 0 failed.
- The Virtual Calculator: Check, and Help page 1/4 with its changed line (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
