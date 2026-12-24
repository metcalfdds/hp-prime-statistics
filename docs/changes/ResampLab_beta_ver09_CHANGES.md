# ResampLab_beta_ver09: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round135/build.py ResampLab` builds this version from beta ver08.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**The first page of Help** ("Help: reading the result") keeps ChatGPT's sentences as they were. Under them it now says what the short forms on this program's screens stand for:

> Words: CI = confidence interval. SE = standard error. SD = standard deviation. BCa = bias-corrected and accelerated: a bootstrap interval corrected for bias and skew.

The page now has 9 of the nine lines it can hold.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_ResampLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_ResampLab.py`: 53 checks, 0 failed.
- The Virtual Calculator: Check, and the first page of Help with its new words (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
