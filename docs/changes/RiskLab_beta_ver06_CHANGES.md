# RiskLab_beta_ver06: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round135/build.py RiskLab` builds this version from beta ver05.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**The first page of Help** ("Help: reading the result") keeps ChatGPT's sentences as they were. Under them it now says what the short forms on this program's screens stand for:

> Words: ROC = receiver operating characteristic. CI = confidence interval. SE = standard error. df = degrees of freedom. PPV, NPV = positive and negative predictive value. LR test = likelihood-ratio test. IRLS = iteratively reweighted least squares.

The page now has 9 of the nine lines it can hold.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/standard/tests/test_RiskLab.py`: 82 checks, 0 failed.
- The Virtual Calculator: Check, and the first page of Help with its new words (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
