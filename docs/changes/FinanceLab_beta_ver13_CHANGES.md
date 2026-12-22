# FinanceLab_beta_ver13: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `FinanceLab_beta_ver12_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver12 with `verify/round107/patch/FinanceLab.diff`.

## What changed

1. **Classic 12C, money with more than two decimals (line 1262)**: 100.005 was taken, shown as 100.01 and used as 100.005. It is refused, as on Cash flows. An amount that was solved for stands in its form to the cent.
2. **An answer of exactly half a cent (line 597)** lost its cents: two payments of 50 at 1.25% gave "FV = -101". It says -100.625.
3. **n with no payment (line 1020)**: from 6,000 to 10,000 at 1.5% the page spoke of a smaller last payment, and item 6 of beta ver12's note gave "34 payments of 0.00, then one of 103.29". It says "the first whole period at which FV is reached", and item 6 of beta ver12's note says that there is no payment. When the last interest alone passes FV, the last payment has the other sign, and that is said (line 1515).
4. **Numbers that are not 0 and showed as 0.00 (lines 619, 677, 1895)**: a rate of 0.0000001 shows as 1.00E-7, and an answer below half a cent is called that. NOM% 0.00001 gave "EFF% = 0.00".
5. **Rounding in the 12th digit (lines 4951, 6302, 6537)**: with UNITS solved as 33.3333, PROFIT read "?" and the chart "a loss of 1.00002E-10". They read 0.00 and "no profit and no loss". A slope of exactly 0 read "M = ?".
6. **CORR (line 5254)** read 1.00 for 0.999993. It gets decimals until it no longer reads 1.
7. **Best fit (line 5466)**: with the two pairs (2, 3.3) and (5, 7.1) every model has CORR 1, and the 12th digit chose EXP. The first of equals, LIN, is taken. With every y equal the page said that no model can be fitted, though LIN is; it says that no model has a CORR.
8. **Bonds (line 2135)**: at 107.88 with a redemption value of 104 the page said "premium", and at 101.56 "discount", while help measured both from 100. With a value other than 100 it says "(above 104)" or "(below 104)".
9. **A typed number that went away without a word**: a PRICE with no yield, when the curve opens (line 2479); #P, when the loan has fewer payments (line 3572); YR#, when LIFE becomes shorter (line 4663). Each is said.
10. **Cash flows, TOTAL (line 2967)** was left out when the three numbers did not fit in one line. It moves to the line above.
11. **Amortization with an FV (line 3724)** no longer calls the last payment smaller when the balance is meant to end past 0. A chart's top label below 100 has two decimals.
12. **Break-even (line 6376)**: a PRICE below COST read "Each unit earns (PRICE - COST) = -2.00". It says "Each unit loses (COST - PRICE) = 2.00." With FIXED below 0 no break-even point is given.
13. **Limits and rules named in help**: the range searched for i, for IRR% and for YLD%; all the digits used though fewer show; simple interest with one coupon left; 181 or 182 days of 180 by the 30/360 count; three rates shown and ten kept; 1,200 payments and 260 bars, FV not used; two pairs always give a CORR of 1 or -1; what "?" means; which model is taken when two are equal; a year of 365 days.

The unusual entries of `verify/standard/README.md` were put in through the screens of all ten pages, half of them with every step rounded to 12 digits, and compared with 50-digit sums and exact fractions.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- Just after the start, Amortization said that PMT is 0 where Classic 12C shows "?". Cause: the test for 0 stood before the test for "?".

## For the book

New captures for a picture of Amortization, Depreciation's table, Break-even solved for UNITS, Cash flows help 2/3, a linear program with an endless edge, Forecasting, Classic 12C help 5/6 and 6/6, Bonds help 2/3 and 3/3, Cash flows help 3/3, Amortization help 2/2, Forecasting help 1/2 and 2/2, Order size help 2/2, the opening page and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/README-history.md` (line 345) describes beta ver11. Pages that name the version and still carry beta ver11: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page, `prime-loader/README.md` and `CLAUDE.md`. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/standard/tests/test_FinanceLab.py`: 81 passed, 0 failed, 25 to 45 seconds, 1,786 sessions on the screens of the ten pages, with arrows, taps and drags on the plots; three other sets of random entries also passed.
- `verify/round105/test/test_FinanceLab.py`, its output beside it: 32 passed, 0 failed. It plays the entries that showed each fault on beta ver11 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The rates are compared with R, the balances with a schedule in Python, and the linear programs' endless edges with 3,000 random problems.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver11 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Classic 12C: type PV = 100.005. It is refused. n 2, i 1.25, PMT 50, solve FV: -100.625.
2. Break-even: PRICE 3, COST 0, FIXED 100, PROFIT 0, solve UNITS, then PROFIT: 0.00. Plot: "no profit and no loss".
3. The new help lines: nothing is cut at the right edge or under the last line.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The first drawing of a long diagram (3.6 s for 1,035 periods) and of all the forecasting curves (4.8 s) still takes its time. It happens once.
