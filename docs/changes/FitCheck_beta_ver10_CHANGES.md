# FitCheck_beta_ver10: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round135/build.py FitCheck` builds this version from beta ver09.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**The first page of Help** ("Help: reading the result") keeps ChatGPT's sentences as they were, then a blank line. Under them it now says what the short forms on this program's screens stand for:

> Words: df = degrees of freedom. CDF = cumulative distribution function: the probability of a value at or below x. ECDF = empirical CDF: the proportion of the data at or below x. MAD = mean absolute deviation.

The page now has 9 of the nine lines it can hold.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_FitCheck.py`: 30 checks, 0 failed.
- `verify/standard/tests/test_FitCheck.py`: 300 checks, 0 failed.
- The Virtual Calculator: Check, and the first page of Help with its new words (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
