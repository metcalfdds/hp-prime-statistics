# StatDist_beta_ver08: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round135/build.py StatDist` builds this version from beta ver07.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**The first page of Help** ("Help: reading the result") keeps ChatGPT's sentences as they were. Under them it now says what the short forms on this program's screens stand for:

> Words: PDF = probability density function: the height of a curve. PMF = probability mass function: the probability of one count. CDF = cumulative distribution function: the probability up to x. df = degrees of freedom. CAS = computer algebra system.

The page now has 9 of the nine lines it can hold.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 12 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_StatDist.py`: 44 checks, 0 failed.
- `verify/standard/tests/test_StatDist.py`: 314 checks, 0 failed.
- The Virtual Calculator: Check, and the first page of Help with its new words (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
