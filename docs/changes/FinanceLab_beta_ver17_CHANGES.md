# FinanceLab_beta_ver17: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver16 still holds, except where a line here says otherwise. `python3 verify/round135/build.py FinanceLab` builds this version from beta ver16.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. This program answered all four. What it lacked is below: words that its screens used and never said in full.

## What changed

**2 new lines** on the Help page that this line is on, `year its NPV is 4,774.63, so it earns more than 10.5%.`, in gray under what was there:

> NPV = net present value.  NFV = net future value.  NUS = net  
> uniform series.  IRR% (next page) = internal rate of return.  

They are 273 and 264 pixels wide, of 296.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 12 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_FinanceLab.py`: 32 checks, 0 failed.
- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed.
- The Virtual Calculator: Check, and the three Help pages of Cash flows, with the two new lines on page 2 (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
