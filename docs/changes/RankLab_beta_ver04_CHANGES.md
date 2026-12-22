# RankLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `RankLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/RankLab.diff`.

## What changed

1. **Values that differ only in the 9th digit or later (line 4070)**: the axis of each picture was drawn without end. Its step is never so small now that 12 digits lose it.
2. **Axis numbers of 10,000 and more (line 4078)** were cut ("20,00"). They are whole; where one cannot fit it is left out, and none lies on another.
3. **Small numbers (line 684)**: 0.00001 read 0. Numbers below 0.1 have 4 significant digits. A typed median of 0.123456 read 0.1235; it is shown as typed.
4. **The runs test with two kinds of nearly the same name (line 2357)**: 0.12345 and 0.12346 had one name, and long names were cut. They are called "larger" and "smaller".
5. **The runs test on values near 100,000,000 (lines 892, 2360)**: the median lost its last digit, so a value could be left out as "equal to the median" when it was not. The median is worked from the difference of the two middle values; where even that needs a 13th digit, a sentence says so and what to do.
6. **More than 10,000 values in the groups (line 2837)** stopped the program. They are refused with a sentence.
7. **A range of -5 to 0 (line 3658)** read "-5-0". It reads "-5 to 0".
8. **A p of 0.049996 (line 718)** read "p = 0.0500" beside "p < 0.05". A p that rounds to 0.0500 has 6 decimals.
9. **A list that holds a value beyond 100,000,000 in size, or closer to 0 than 0.000001 (line 2793)**, is left out with a sentence.
10. **Help page 8 (line 5111)** gives the reason for the limits on n, the size of the values, the rule for the quartiles (R's type 7) and the 10 decimals of the differences.

No statistic, p or effect size of the presets changed.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.
- The tallest stack of the Rossi data hid a letter of the line above the strip. Cause: the line was drawn before the stacks.

## For the book

New pictures: the opening page; any rank strip; the sign test's picture; the runs test's results; Spearman's Null page for data with ties in both lists (n of 7 or fewer); the Program Catalog.

Help page 8, any plot whose axis reaches 10,000, and the box plot with its range.

## For the book and the pages

Searched `docs/book/`, the README files and the web pages: nothing states the old words. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_RankLab.py`, its output beside it: 16 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/standard/tests/test_RankLab.py`: 41 passed, 0 failed, 622 entries tried. It compares with values worked out in Python, some confirmed in R.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: one note that beta ver02 did not have, on the text of a typed median, which drops zeros at its end on purpose. No new routine name is used by another program.

## A choice for Roger

- **"US judges: 3 criteria" as a Friedman test.** The page says that it "assumes independent blocks" and calls the 43 judges independent, though the same pool of lawyers rated them. The preset's note (beta 1a, after the second review) made the judges the blocks on purpose, as the honest design beside the halo preset. How far the lawyers' pools overlap was not looked up. The words were left.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The first drawing of the Rossi strip, and each new pick on it, still take 2.2 s, now with a word.
- The draft lottery numbers were checked only against themselves (1 to 366, once each) and as R works them; no outside copy of the list was at hand.
