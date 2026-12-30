# TwinPrimeLab_Claude: notes for programmers

`math-theory-claude/TwinPrimeLab_Claude.txt`. PPL only, Home side only. Its notes file, `TwinPrimeLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

The twin prime conjecture: there are infinitely many pairs of primes that differ by 2, such as 11 and 13. The lab lists the twin primes up to N, compares their count with the Hardy-Littlewood prediction, shows the gaps between primes as a histogram and a table, and marks primes and twins on a grid of 100 numbers.

## How it is built

- **The same sieve as PrimeRaceLab:** odd numbers, in blocks of 10,000, run again only when N changes. N stops at 100,000 because a list holds 10,000 items and there are 9,592 primes up to there.
- **The prediction is the Hardy-Littlewood integral,** 2 C2 times the integral of dt / (ln t)^2, by Simpson's rule after the change of variable t = e^u, with steps in u of 0.1 or less (`TPHLPart`). Every screen that shows a prediction uses it.
- **The gap from 2 to 3 is left out,** because it is the only odd one. Help says so, and says what the SD divides by.

## Decisions, and why

- **The grid's columns are shaded in turn from 10,001 on,** so that a row of five-digit numbers does not read like one long number.
- **The last cell shows "100k".** 100,000 was cut off.
- **Ties are named in full.** When two or more gap sizes are equally common, all of them are named.

## What we learned

- **A shortcut that fails near 1.** Number Grid expected 8.5 twin pairs from 1 to 100; the integral gives 13.5, as another screen of the same lab always said. The density at the middle of the block was used for the whole block, and near 1 the density changes too fast for that.
- **Two screens of one program disagreed.** The standard test works the grid's expected number out again by a long integral in Python.
- **"The first and the last" is not "all".** With N = 179, three gap sizes (2, 4, and 6) tie for the most common, and the sentence named two. Found on the Virtual Calculator, after the two-way tie had already been mended.
- **One is not many:** "1 twin pairs".
- **Numbers on one screen must agree.** For N = 10 the page read 2 / 4.8 = 0.414. The prediction was rounded to one decimal whatever its size.
- **A fault that only the PC runner had.** As in PrimeRaceLab, this lab calls `POS` on a list. That works on the calculator; `tools/ppl_run_v3e.py` treated the list as a string until round 138 mended it (`verify/round138/probe/`).

## Limits, and what is not done

- Tested on the Virtual Calculator on 18 December 2026 (the sieve to 100,000 took a few seconds there); every later version was Checked there. Not tried on a G1 or a G2.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 19:58 (commit `7154a7e`, "Add math-theory-claude: eleven number-theory Labs tested on the Virtual Calculator").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.05, 892 lines, 33,789 characters, 25 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 18 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_TwinPrimeLab.py`** (32 lines): 89 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.05: Check, the first page, and the page after it, 23 Dec 2026 (1.04: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
