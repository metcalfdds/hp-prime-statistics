# OCLab: notes for programmers

`programs/OCLab_beta_ver06.txt`. PPL only. One exported routine, `OCLab()`, and 72 private ones, all named `oc...`.

## What it does

OCLab draws operating characteristic (OC) curves and power curves, one curve for each sample size, with a marker that a finger drags.

- **A test of a mean** (z or t; two-sided, upper, or lower): up to five curves of P(do not reject H0) against the true mean. One key turns the chart over to power.
- **A sampling plan** (take n items, accept with c or fewer bad ones): up to three curves of P(accept) against the fraction defective, for one lot (hypergeometric) or an endless process (binomial).
- **Tails** shows every area at the marker side by side. **Find n** gives the smallest n that reaches a wanted power. **Find** gives the smallest plan that meets two risks.
- It leaves the list `OC_PA` in Home: for each curve, the probability at the marker.

## How it is built

- **State is in file-level variables, not parameters.** What is studied, the chart's window, the cached curves, and the last areas worked out each have their own block of variables at the top of the file. A page reads them and draws.
- **One routine works out every area:** `ocEval` (curve k at point x). The chart, the Tails page, and the two Finds all call it, so they cannot disagree.
- **Curves are cached.** `ocBuild` works the heights out once; `ocDraw` only draws. Both the OC heights and the power heights are kept, so turning the chart over costs nothing.
- **The numbers never subtract from 1.** Every probability is a lower tail or a sum of positive terms:
  - z-test (`ocZArea`): three calls of `NORMALD_CDF`, worked out for the positive side and mirrored.
  - sampling from a process: `BINOMIAL_CDF`, with the rejecting tail taken as the lower tail of the *good* items.
  - sampling from one lot (`ocHyp`): the hypergeometric terms are built outward from the most likely count, each from its neighbor by one multiplication. No factorials, no overflow.
- **The noncentral t has no command on the Prime, so OCLab integrates it** (`ocGLInit`, `ocTPrep`, `ocTArea`). With T = (Z + d)/S, each area is an integral. Two forms of the same integral are used, each where it is smooth: over S when the degrees of freedom are many, over Z when they are few and t crit is large (df 1 to 10).
- **The program makes its own table.** The 32 Gauss-Legendre nodes and weights are worked out when a t-test is first asked for (Newton's method on the Legendre polynomial). No table of digits is typed into the source.

## Decisions, and why

- **"Report both."** Roger's rule for every screen that prints a tail area. So the chart gives P(not reject) and P(reject) together, and the Tails page gives every area with a bar cut in the same proportions.
- **Small is not zero.** A probability below 0.00005 prints as "< 0.0001", and one near 1 as "> 0.9999". Only a value that is 0 or 1 by logic prints as 0.0000 or 1.0000.
- **Every limit is refused with a sentence that gives the range,** and the form comes back with what was typed. A menu's Esc and a form's Cancel change nothing.
- **Find searches plans with the binomial even when a lot is set.** The page says so, and says when the two are close. It was kept, and explained on the screen.
- **HP's own examples are in the menu, with credit.** Hewlett-Packard's HP-65 and HP-67/97 statistics programs worked out points of an OC curve for one plan. OCLab does that job new; none of their code is here. Their printed answers are in the test, all thirteen.

## What we learned

- **Simpson's rule was wrong by 0.09.** The first prototype integrated the noncentral t over S with Simpson's rule. At 1 degree of freedom, t crit is 12.7, and the step in the curve is far narrower than one Simpson panel. That is why there are two forms of the integral.
- **A grid checked at one df is not checked at every df.** The verify script sweeps every df from 1 to 9,999: 179,982 calls of `ocTArea`. The largest error against SciPy is 1.0E-10.
- **The reference can be wrong too.** SciPy's `nct` returns no number at some points (5,036 of the sweep's), so the script integrates those directly. And statsmodels' `solve_power` answered 6.1 where the answer is 8, because its root finder met those missing numbers.
- **A walk that stops early loses the tail.** The first `ocHyp` stopped adding terms below 1E-17 and returned a tail of 1.5E-33 as nothing. It now walks until it reaches c.
- **33 points spread over the whole chart are not enough.** With n = 4 beside n = 10,000, the steep curve was drawn at 0.73 where the true value is 0.02. The numbers were right; the line was not. Each curve now has its points where it falls.
- **A name in another case is the same name.** The first draft had a helper `ocLab`, which the Prime reads as the program's own `OCLab`. `tools/case_scan_v3.py` finds this; the gate did not run it then.
- **"Working" must show before the wait, not during it.** With a lot of 1,000,000 the screen stood still for about 9 seconds first.

## Limits, and what is not done

- With a lot of 1,000,000 and plans near n = 2,000 the chart takes over a minute on a G1, by a count of steps, and a move of the marker 1 to 2 seconds.
- Not run on a G1 or a G2 in this version.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 28 November 2026, 22:00 (commit `07e3f17`, "Round 24: OCLab beta ver01, the first candidate (OC curves and power curves)").
- **The commit before it** (merges not counted) was 1 h 57 min earlier ("Round 23: three kinds of versions, and one check that the site is current"). If work on this program began after that commit, its first version and its tests took at most that long. The repository cannot say more.
- **Now:** beta ver06, 2,227 lines, 89,328 characters, 73 PPL routines.
- **Changed on 6 days** (28 November, 29 November, 7 December, 13 December, 22 December, 23 December), in 12 commits that touch a file of its name.
- **6 notes of changes**, one for each version: `docs/changes/OCLab_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_OCLab.py`** (160 lines): 139 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_OCLab_beta_ver01.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver06: Check, the first page, and the page after it, 23 Dec 2026 (beta ver05: Check, and all 4 of HP's published examples as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
