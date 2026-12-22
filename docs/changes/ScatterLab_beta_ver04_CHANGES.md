# ScatterLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ScatterLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/ScatterLab.diff`.

## What changed

1. **C1 or C2 with something that is not a number (line 1880)** stopped the program with an error. It says "C1 or C2 holds something that is not a number. Every entry must be one number. Nothing was loaded."
2. **Lists of different lengths (line 1909)** lost the end of the longer one with no word. It says "C1 has 6 numbers, C2 has 5: check the pairs."
3. **Small numbers.** For y from 0.0002 to 0.0009 the panel said "SSE = 0.00"; it is 8E-8. A number below 0.001 is written with a power of ten. Rounding in the 12th digit counts as 0: an intercept of 0 read 2.000E-11.
4. **An r that is not 1 read 1.000** (0.999999999 for six points close to a line). It gets decimals until it no longer reads 1 (line 562).
5. **The selected point** read (1.2, 3.14) for (1.23456, 3.14159), with the residual of the full numbers beside it. Every decimal that fits is shown (line 573), and h has three decimals.
6. **"Low leverage: little pull"** stood for points above the average leverage, for example h = 0.486 with 5 points. It says "Leverage above the average, 2/n: some pull." (line 1433).
7. **"Near x̄: the line barely moves"**: with 4 points it lifts by a quarter of the point's move. It says "the line lifts by 1/n of its move, hardly tilts." (line 1429).
8. **Every y equal**: the text left in Home said "r = 0.0000". It says "r undefined" (line 2883).
9. **Guess**, when points are deleted until no line is left: "Least squares 0.00" stood there. It says that 3 points are needed.
10. **Sums of 1E12 or more** on the page of the normal equations are written with a power of ten; the runner drew them past the frame.
11. **Choices named**: help 1 (what the interval for ρ assumes), help 4 (where the far-out point goes, and "near" = within half an SD), help 6 (a tap or a drag is rounded to one digit more than the ticks), the form (larger numbers can come from C1 and C2), the calculus page (1,970 characters for the CAS).

None of these eight changed a line, an r, the SSE of a real scatter, a test or an interval.

Every unusual entry of `verify/standard/README.md` was put in through the screens, once as it is and once with every step rounded to 12 digits, and compared with exact fractions.

The five built-in data sets keep every number.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.

## For the book

New pictures: the inference page; any plot with a point selected; help pages 1, 4, 6 and 7; a data set shown after a point was moved, added or deleted; the far-out point with 5 points or fewer; the Program Catalog.

## For the book and the pages

`docs/scatterlab-guide.md` said "High leverage (h > 4/n)" and nothing of the arrow keys' rounding: four places of it were brought up to date. Nothing else in `docs/book/`, the README files or the web pages states the old behaviour. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_ScatterLab.py`, its output beside it: 29 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python. The runner has no CAS, so the calculus page was not run.
- `verify/standard/tests/test_ScatterLab.py`: 170 passed, 0 failed. 156 sessions through the screens and 1,497 fits called directly.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Put 1, 2, 3, 4, 5, 6 in C1 and 1, 3, 2, 5, 4 in C2. Data, Load: a red line names both lengths.

## A choice for Roger

- **Esc in Add mode quits at once**, and the typed points are gone at the next start. The note line and help page 6 say "Esc = quit", so it is on purpose; a question before leaving would be new.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version. Item 4 of beta ver03's note's remainder was found by 12-digit arithmetic on a PC, not on a calculator.
- Fisher's z is named on the inference page and explained in one line of help page 1.
