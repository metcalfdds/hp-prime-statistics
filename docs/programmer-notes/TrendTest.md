# TrendTest: notes for programmers

`programs/TrendTest_beta_ver07.txt`. PPL, with one page that asks the CAS. One exported routine, `TrendTest()`, and 59 private ones, all named `tr...`.

## What it does

TrendTest runs the chi-square test for a linear trend in proportions (a 2 by k table whose columns have an order, such as doses). It shows:

- the trend chi-square beside Pearson's, with the departure from a line (Pearson = trend + departure);
- a plot of the proportions with the fitted line, and a plot of the odds ratios;
- page 4, "Least squares as calculus": the same line found by setting two derivatives to zero, in exact fractions.

## How it is built

- **One routine does the arithmetic** (`trCompute`) and sets file-level results. The pages and plots only read them.
- **The fitted line is weighted least squares** of the proportions on the scores, with the group sizes as weights. The trend test asks whether its slope is 0. Both facts were checked with statsmodels before the page was written.
- **Page 4 uses the CAS for exact fractions** (`trCas`, `trCxSol`). The program builds the two normal equations as text, asks the CAS to solve them, and reads the answer back as text. If the CAS does not answer in the form expected, the page shows the equations in decimals and says "decimal".
- **The plots and the touch code share one box** (`trPxOf`, `trPyOf`), so a tap lands on what was drawn.

## Decisions, and why

- **Mantel's (N - 1) form, not Armitage's N form.** R and SAS print the N form. Help page 3 says so and gives both numbers for the snoring data.
- **0.5 is added to every count when one count is 0,** so that an odds ratio exists. The page says so.
- **The CAS answer is never trusted blind.** `trCxSol` refuses an answer that still holds the program's own variable names, because that means the CAS handed the question back.
- **HP's examples asked a different question.** HP's programs tested whether the proportions differ (Pearson). The trend test stands beside that here, and each example's page says whether its levels have an order at all.

## What we learned

- **`CAS(s)` with a string variable does nothing.** It hands the text back unevaluated. The first page 4 always showed decimals for that reason. A small probe program (CASProbe) tried call forms on the Virtual Calculator until one worked: the call is built as text and run through `EXPR`.
- **The Prime's CAS and desktop Giac print differently.** The Prime prints a solved system as `{[23/10,4/5]}`; desktop Giac prints `list[[...]]`. A parser written against the desktop would fail on the calculator.
- **`INSTRING("", "a")` is an error on the Prime,** not 0. A replace routine that searched what was left of the text stopped the program with "Invalid input". The PC runner was then taught to raise the same error.
- **A variance as a difference of two large sums came out as 0.** Scores of 999.999 and 1,000 were accepted, the 12 digits ran out, and the program divided by 0. Such scores work now.
- **Checking the forms only at the end throws work away.** One wrong number sent the student back to the menu, and up to 18 typed numbers were gone. A wrong number now brings its own form back with everything that was typed, and names the level.
- **One letter, two meanings.** The proportion and the p-value are both written p in textbooks, and both stood on one page. p is now the p-value and nothing else; the column says "prop.".
- **The wrong key number, again.** The 0 key did nothing and the 1 key restored. The same fault as in StudRange, from the same wrong number in the PC runner.

## Limits, and what is not done

- The PC runner has no CAS. The lines that the CAS writes on page 4 are not run there; the runner shows the page of decimals. They were seen on the Virtual Calculator.
- No version has run on a G1 or a G2.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 9 October 2026, 23:40 (commit `e328b91`, "Add five new teaching programs and PyProbe (not yet hardware-tested)").
- **Now:** beta ver07, 2,667 lines, 127,636 characters, 60 PPL routines.
- **Changed on 19 days** (9 October, 11 October, 17 October, 19 October, 21 October, 22 October, 28 October, 2 November, 3 November, 5 November, 9 November, 17 November, 22 November, 23 November, 28 November, 30 November, 7 December, 22 December, 23 December), in 27 commits that touch a file of its name.
- **23 notes of changes**, one for each version: `docs/changes/TrendTest_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_TrendTest.py`** (141 lines): 105 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 6 (`verify_TrendTest_beta3g.py`, `verify_TrendTest_beta3h.py`, `verify_TrendTest_beta3i.py`, the newest three).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 4.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver07: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver06: Check, and all 3 of HP's published examples as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
