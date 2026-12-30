# RegressLab: notes for programmers

`programs/RegressLab_beta_ver06.txt`. PPL only. One exported routine, `RegressLab()`, and 73 private ones, all named `rg...`.

## What it does

RegressLab fits a curve of degree 1 to 5 through points, or a model with up to five predictors. It gives what the Prime's own tools do not give for anything but a straight line:

- each coefficient with its standard error, its interval, and its t-test, with both tails of every test;
- the Model page: for a curve, the F-test for adding each degree; for several predictors, each one in or out at a tap;
- the band for the mean and the wider band for one new y;
- residuals, leverage, and Cook's distance for every point.

It leaves two lists in Home: `RG_B` (the coefficients) and `RG_RES` (the residuals).

## How it is built

- **The fit is by Householder reflections** (`rgFit`), not by the normal equations. Each reflection clears one column below its diagonal, and y is reflected with it. The coefficients come by back-substitution. The matrix (X'X) is never formed and never inverted.
- **Every column is centred and scaled first.** Each x has its mean taken off and is divided by its standard deviation, and a curve's powers are taken of that. So all columns are of a size.
- **The answer is carried back to the data's units** by a triangular matrix T (binomial coefficients for a curve). The standard errors go through the same T.
- **Leverage, Cook's distance, and both bands come from the same triangle R** that the fit left behind. Nothing is fitted twice.
- **Every tail is a lower tail of one of the Prime's commands:** P(T > t) is `STUDENT_CDF(df, -t)`; P(F > f) is `FISHER_CDF(d2, d1, 1/f)`.

## Decisions, and why

- **Why Householder.** The Prime keeps 12 digits, and a quintic whose x is near 1,000 uses them up fast. Because (X'X) is never formed, Galileo's quintic comes out right to 1E-9 in the 12-digit model below.
- **A 12-digit model of the arithmetic.** The PC runner works in 16 digits. So the same steps were written in Python's decimal module at 12 digits (`verify/round26/decimal12_model.py`), and 267 problems were run in it. A model is not the calculator, and the notes say so.
- **A fit through every point is settled by logic, not by arithmetic.** When the error sum of squares is below 1E-20 of the total, s and the residuals are set to 0 and R squared to 1, and the pages say that nothing is left to test.
- **What lies below 1E-10 of y's own scatter counts as 0.** Twelve digits cannot tell it from rounding. Help page 6 says so.
- **Rules of thumb are called rules of thumb.** Cook's D above 1 is "large", above 4/n "worth a look"; leverage above 2p/n is "high". Help says where these come from.
- **It repeats no page of ScatterLab,** which is the place for a straight line through points placed by a finger.

## What we learned

- **One spelling for two things got past every tool.** The first draft had a variable `rgP` beside a routine `rgP(v)`. The PC runner keeps routines and variables apart, so it ran. The gate and both name checks passed it. It was renamed before the calculator saw it, and `case_scan` was given a new version (v2) that finds this.
- **Carrying the mean of y through the fit used up the digits.** With y near 1,000,000 a perfect straight line was tested as if it had scatter. y is now centred at its mean before the fit, as every x already was, and the mean goes back into the constant.
- **A slope of exactly 0 printed as 2.530E-12, with a test beside it.** Rounding in the last of 12 digits was shown as if it were a result.
- **Rounding each number alone can break a sum on the screen.** y 90.00 and a fitted 90.00 stood beside a residual of 0.0002. Both now keep enough decimals to show it: 90.00000 and 89.99979.
- **A band could print two equal ends,** "100.0 to 100.0". It now prints 100.024 to 100.046; where so many decimals do not fit, it gives the half-width.
- **Two sentences in Help were false.** "Adding a term always raises R squared" (it never lowers it; a coefficient of 0 leaves it the same). And "a power that adds nothing means the degree before it is enough" (false for an S-shaped curve).
- **One refusal had two causes.** "x has too few different values" also came up for x = 1, 2, 3, 4, 5, 1000, which has six. The message now says "too few different x values, or too close together".

## Limits, and what is not done

- Not run on a G1 or a G2. The limit of 500 points is a guess at what a G1 does in reasonable time.
- Numbers of 10,000,000 or more were tried only as refusals.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 29 November 2026, 01:09 (commit `3312514`, "Round 26: RegressLab beta ver01, the third candidate; case_scan_v2; Lessons Learned v7zze").
- **The commit before it** (merges not counted) was 1 h 55 min earlier ("Round 25: the second candidate, BayesLab beta ver01, and Lessons Learned v7zzd"). If work on this program began after that commit, its first version and its tests took at most that long. The repository cannot say more.
- **Now:** beta ver06, 2,494 lines, 103,062 characters, 74 PPL routines.
- **Changed on 5 days** (29 November, 7 December, 13 December, 22 December, 23 December), in 10 commits that touch a file of its name.
- **6 notes of changes**, one for each version: `docs/changes/RegressLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_RegressLab.py`** (333 lines): 206 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_RegressLab.py` (24 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_RegressLab_beta_ver01.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver06: Check, the first page, and the page after it, 23 Dec 2026 (beta ver05: Check, and all 8 of HP's published examples as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
