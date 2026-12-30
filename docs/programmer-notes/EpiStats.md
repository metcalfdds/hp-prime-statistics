# EpiStats: notes for programmers

`programs/EpiStats_beta_ver09.txt`. PPL, with pages that ask the CAS. The largest program of the collection: 141 routines, named `es_...`. Two routines are exported: `EpiStats()` and `EpiStats2x2`.

## What it does

EpiStats is a set of seven modules for the statistics of epidemiology:

1. the 2 by 2 table: chi-square, Fisher's exact test, the odds ratio, a mosaic plot;
2. risk analysis for a cohort study: risk ratio, risk difference, number needed to treat;
3. sensitivity and specificity: predictive values, a plot of PPV against prevalence, exact intervals beside Wilson's;
4. incidence rates from person-time;
5. stratified analysis by Mantel-Haenszel;
6. a sample size calculator;
7. help.

## How it is built

- **One entry grid for every table.** Counts are typed into a 2 by 2 grid on the screen, cell by cell or all four at once. The grid's geometry is shared by the drawing and the touch code. Its touch and drawing idioms are copied from ChiTable, which had run on a G2 and a G1.
- **Each module is a run of pages** that read the same typed table. A module refuses, at entry, a table that it cannot analyse (a row of zeros has no risk), and says why.
- **The CAS gives exact fractions on a few pages,** with a fallback and a badge: "exact (CAS)" or "decimal". Help F, "Where the SE comes from", shows a derivative and a sum of fractions as the CAS writes them.
- **Its own code for "undefined".** A result that does not exist is stored as -1E99, which no result can take, and shown as the word "undef".
- **Every tail is worked out directly.** P(chi-square with 1 df > x) is `2 NORMALD_CDF(-sqrt x)`, not 1 minus a CDF.

## Decisions, and why

- **A small table is sent to Fisher's test:** a total under 20, or an expected count under 5. The usual rule of thumb; the page names it.
- **0.5 is added to every cell for the interval of the odds ratio when one cell is 0** (Haldane's correction). The page says so.
- **The sample size for two proportions uses the pooled formula: 95 where R gives 93.** Both formulas are in the textbooks. The page names its formula.
- **Rules of the program's own are called that.** Strata whose odds ratios differ by a factor of 1.5 are pointed out as "our rule of thumb".
- **Tables with a total above 2,000 have no Fisher test,** for time.
- **Form labels are measured, not counted.** A label of a form must fit 98 pixels, or the calculator cuts it. "Cases (expose..." and "Cases (unexpo..." looked alike; "Person-Time ..." twice looked the same.

## What we learned

- **A number must not double as a code.** 999 stood for "undefined" from the first version. Then an odds ratio of exactly 999 read "undefined", and a stratum without an odds ratio showed "OR = 999.000". The code is now a value that no result can take.
- **A badge can be right by luck.** `CAS(s)` with a string variable hands the text back unevaluated. On one page the input is itself the answer, so the page would have shown the right text under the badge "exact (CAS)" without the CAS having done anything. On another it would have shown an unevaluated derivative as if it were the answer. A probe on the Virtual Calculator found the call form that works.
- **A fallback that never runs on the test machine is untested.** The CAS never failed on the Virtual Calculator, so the fallback ran only on the PC. Its first form would have stopped the program: it searched an empty string, which is an error on the Prime.
- **0 divided by 0 stored as 0 gives a false result.** A table with an empty row gave chi-square 0 and p = 1. Nothing can be tested there, and the page now says so. PPV of 0/0 read 0.0%.
- **Rounding up after rounding error.** A number needed to treat of exactly 6 became 7: an error in the twelfth digit, then a round up.
- **Two lists of limits that disagree at the edges.** A kappa of exactly 0.20, 0.40, 0.60, or 0.80 got another word on the page than in Help.
- **A key to the stars printed without a star.** "Significant" stood on the tests page for every table.
- **A formula outside its range.** The sample size for a power near 0 was wrong: below half of alpha the formula squares a negative number, and the form took any power.
- **The same wrong key number as in StudRange** (42 for the 0 key), in the program and in the PC runner alike.

## Limits, and what is not done

- The lines with exact fractions from the CAS are not run on the PC; the runner has no CAS.
- The PC runner rounds every step to 12 digits here. That is a model of the calculator's arithmetic, not the calculator.
- The 2 by 2 path ran on the Virtual Calculator in October with every number equal to SciPy's; no version has run on a G1 or a G2.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 17 October 2026, 10:56 (commit `7e3c4e6`, "Touch, graphics and CAS versions, checked on the Virtual Calculator; Lessons Learned v7h").
- **Now:** beta ver09, 6,800 lines, 322,183 characters, 141 PPL routines.
- **Changed on 17 days** (17 October, 19 October, 21 October, 2 November, 3 November, 5 November, 9 November, 13 November, 17 November, 22 November, 23 November, 28 November, 7 December, 13 December, 21 December, 22 December, 23 December), in 28 commits that touch a file of its name.
- **25 notes of changes**, one for each version: `docs/changes/EpiStats_*`.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_EpiStats.py`** (317 lines): 71 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_EpiStats.py` (43 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 6 (`verify_EpiStats_v1.7f.py`, `verify_EpiStats_v1.7g.py`, `verify_EpiStats_v1.7h.py`, the newest three).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 3.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver09: Check, the first page, and the page after it, 23 Dec 2026 (beta ver08: Check, and all 5 of HP's published examples as listed, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
