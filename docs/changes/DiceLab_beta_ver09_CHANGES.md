# DiceLab_beta_ver09: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round135/build.py DiceLab` builds this version from beta ver08.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. DiceLab answered all four, but its game page gave only half of one rule: that a right call wins 50 points. That a wrong call costs 50 stood only on page 1 of Help.

## What changed

**One line changed** (a piece of each, as the program's text has it):

| Line | It read | It now reads |
|---|---|---|
| 615 | `"Ten rolls cost 1 point; a right call wins 50."` | `"10 rolls cost 1 point. A right call wins 50; a wrong call costs 50."` |

The longest text such a line can show was measured in the calculator's font: 294 pixels of 308.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_DiceLab.py`: 11 checks, 0 failed.
- `verify/standard/tests/test_DiceLab.py`: 115 checks, 0 failed.
- The Virtual Calculator: Check, and the game page with its changed line (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
