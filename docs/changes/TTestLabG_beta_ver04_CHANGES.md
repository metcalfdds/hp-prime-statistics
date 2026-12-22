# TTestLabG_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TTestLabG_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/TTestLabG.diff`.

## What changed

1. **A number of cases that is not whole (line 970)**: N = 10.5 was taken and cut to 10 without a word. It is refused: "N must be a whole number from 2 to 10,000. Choose Edit the numbers to change it." The forms' help lines say "whole number".
2. **Values that are all equal, with many decimals**: 1/3 typed seven times could give an SD of about 0.000000000002 and a t of about 400,000,000,000, which was rounding in the last of 12 digits. The SD is 0 and the page says that there is no t.
3. **α = 0.0005 (lines 1499 and below)**: step 5 showed "p < 0.001" beside "RETAIN H₀", which does not show why. It gives the digits of a p below 0.001 and says "below" or "above".
4. **A t or z past the end of the picture (line 1274)** was marked at the edge as if it lay there. It says "(off the plot)".
5. **"Pooled or separate?" (lines 1922, 1925)** said "only df differs". t crit and p differ too, and it says so.
6. **A p₀ with more than 5 decimals (line 1684)** was shown rounded on step 2, so the products there did not check. A line says so.
7. **Very large scores**: the sum and the means on step 2 were cut at the edge of their column. They are whole.
8. **Refusals**: those for the SD, for numbers that are too large and for μ₀ name the numbers that are allowed.
9. **Help page 2 (line 2459)**: "Numbers show 5 decimals at most; the program uses all of them."

No formula changed, and no choice was changed.

## For the book

- Every picture of a step (1 to 5) needs a new capture: the title line has "Esc = quit". So does "Pooled or separate?" if it shows equal N and s, and step 2 of the separate test, and the Program Catalog.
- Step 5 at α below 0.001, any page of "Pooled or separate?", help page 2.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words. No page states the old behaviour. `docs/README-history.md` (TTestLabG, "the hand shortcut") and Lessons Learned (tables past df 30) stay true. The line counts in Appendix F (Draft 105) were already those of older versions. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_TTestLabG.py`, its output beside it: 36 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/standard/tests/test_TTestLabG.py`: 52 passed, 0 failed, 1,021 entries tried. It compares with values worked out in Python, some confirmed in R.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## A choice for Roger

- **Esc on a step ends the program.** The reading would have Esc go to the step before. The program's notes (31 October) and its key list say that Esc quits, and round 99 kept that for the steps, so it was left and the steps say it. The typed numbers are not lost on the calculator: they are kept between runs, and the form shows them again.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The steps are still not explained in help (df in words, what p means): a new help page would be an addition, not a mend.
- The draft lottery numbers were checked only against themselves (1 to 366, once each) and as R works them; no outside copy of the list was at hand.
