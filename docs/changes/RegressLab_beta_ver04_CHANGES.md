# RegressLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `RegressLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/RegressLab.diff`.

## What changed

1. **A number that is 0 was printed as rounding dust.** x = 1 to 5 and y = 2, 1, 3, 1, 2 have a slope of exactly 0. The Coefs page said b 2.530E-12 and Tails F = 6.857E-23 (12 digits). They say 0. What lies below 1E-10 of y's own scatter counts as 0, by the rule that already decided "passes through every point"; when terms nearly match, the limit for a residual rises to 1E-5 at most. Help page 6 says so.
2. **y near 1,000,000 lost digits.** y = 1,000,003, 1,000,006, ... 1,000,015 on a straight line gave "R² > 0.9999, s 1.605E-6" and tests; and an R² of 0.48465 printed 0.4846. y is centred at its mean before the fit, as every x already was, and the mean goes back into the constant. The answer is "passes through every point", and 0.4847.
3. **A band with no width.** For y = 100.01 to 100.06 the page said "95% for the mean: 100.0 to 100.0". It says 100.024 to 100.046, with ŷ 100.035 beside it; where so many decimals do not fit, it gives the half-width: "ŷ ± 2.724" or "b ± 0.0151".
4. **y less the fit did not give the residual shown**: y 90.00, ŷ 90.00, residual 2.139E-4. Both keep enough decimals now: 90.00000 and 89.99979.
5. **The marker.** A typed x of 8.3777 was moved to 8.4 without a word; it stays 8.3777. At the edges the page said "At x = 6.9" and gave the fit at 6.93; it gives the fit at the x it shows.
6. **An axis with the same label at every mark**: x from 1,000,001 to 1,000,005 had five marks "1E6". They read 1,000,001, 1,000,003, and a label that does not fit is left out.
7. **"x has too few different values"** stood for x = 1, 2, 3, 4, 5, 1000 as well, which has six. It says "too few different x values, or too close together".
8. **A point with no Cook's D** says why: "no Cook's D: h near 1" or "no Cook's D: s is 0". The limit for h is within 1E-6 of 1 (it was 1E-7), because 12 digits cannot give four right digits of D beyond it.
9. **Help.** Page 3: "Adding a term never lowers R²" (it said "always raises", and a coefficient of 0 leaves R² where it is). Page 5 gives the reason for 2p/n (twice the mean leverage) and for ±2s, and calls 1 and 4/n rules of thumb for D. Page 6 names the limits of 12 digits. Every number: "Work with RG_B in Home: it keeps every digit, and the equation shows four." Model, several predictors: "Each coefficient can depend on what else is in."
10. **A t of 10,000 or more** is printed as a whole number, which fits its column.

None of these nine changed a coefficient, a test, an interval or a band.

Every unusual entry of `verify/standard/README.md` was put in through the screens, once as it is and once with every step rounded to 12 digits, and every number on every page was compared with exact fractions. What was wrong is in the list above. The file has 2,236 lines.

The numbers of the three examples are the old ones. Four points of Galileo's curves, stack loss and state crime show y and ŷ with one or two decimals more.

## For the book

New pictures: the opening page; the Data menu; help pages 3, 5 and 6; any page with Galileo's degree 5 (chart, Model, Every number, and the line in the catalog's box); the marker's form; Every number; the Model page of several predictors; the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the README files and the web pages for the old words and for "R² 1.0000". Only `docs/changes/RegressLab_beta_ver01_CHANGES.md` has it, for a fit through every point, where it stands. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_RegressLab.py`, its output beside it: 24 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/standard/tests/test_RegressLab.py`: 193 passed, 0 failed. 175 sessions through the screens and 400 fits called directly, against exact fractions and R.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Tap the numbers at the right: the form names the two ends; type the lower one: it is taken. Type 550.25: the page says At x = 550.25.
2. Put 1, 2, 3, 4, 5 in C1 and 2, 1, 3, 1, 2 in C2. Data, My lists: a curve, y = C2, x = C1, then Coefs: b of x is 0.
3. Help pages 5 and 6 fit inside their frames.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- With 500 points one + still takes 15 to 18 s on a G1, now with a word.
- s, the typical miss, is explained on no page.
