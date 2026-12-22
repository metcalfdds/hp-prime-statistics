# RankLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_RankLab.py` builds this version from beta ver02 by 15 exact, counted replacements. The file has 5,165 lines (beta ver02 had 5,122).

## What changed

1. **The version**: the banner, line 17, the version notes, and the opening page, line 5081.
2. **Spearman with ties in x and in y, the Null page (lines 4152 to 4180, 4469)**: this null need not be symmetric, and its two-sided p is twice the smaller tail; the page colored both tails. For x = 1, 1, 1, 2, 3, 9 and y = 1, 1, 2, 1, 5, 7 the page said p = 0.1500 and the magenta bars held 0.125. Only the smaller tail is magenta (0.075), and the line says "magenta = the smaller tail; two-sided p = twice it", as the runs test has it. With ties in one list or none the null is symmetric and the picture is as it was. 60 small tables, each counted over every order in Python, agree.
3. **The runs test's ratio (lines 3342, 3343)** said "(below 1: like values cluster)" three lines above "p ≥ 0.05: no evidence against H₀" (the 1970 draft by day, p = 0.2286). It says "fewer runs than expected" or "more runs than expected".
4. **A key left over from a message (lines 4844 to 4847)**: the keys and the finger are emptied after every action, as ResampLab does since its beta 1a. In the runner a left-over Enter opened the menu of actions by itself; it was not tried on a calculator.
5. **The rank strip's caption (line 3419)**: "midrank above each value" is "midrank above a value where there is room": Darwin's strip shows 9 of its midranks. The footer already says that a tap on a dot explains it.
6. **The sign test's picture (line 3379)** is titled "Sign test: the differences"; it said "rank strip" and has no ranks.
7. **A negative median (line 2858)**: "d = D1 - -10,000" is "d = D1 - (-10,000)".
8. **A key or a tap that does nothing (lines 4803 to 4849)** drew the page again, 2.2 s on the Rossi strip (an estimate for a G1). A page is drawn after an action or a tap that picks something else. "Working ..." shows while a strip of more than 150 values is drawn (line 4528).

No statistic, p or effect size changed: the eleven presets give the same line and the same Home variables.

## For the book

New pictures: the opening page; any rank strip; the sign test's picture; the runs test's results; Spearman's Null page for data with ties in both lists (n of 7 or fewer); the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the README files and the web pages: nothing states the old words. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_RankLab.py`, its output beside it: 16 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Put 1, 1, 1, 2, 3, 9 in D1 and 1, 1, 2, 1, 5, 7 in D2. Use my data, Correlation, Null: only the right tail is magenta, and the line says "twice it".
2. Load Draft 1970: runs by day: "(below 1: fewer runs than expected)".
3. Load Mock jury, press -, and close the message with Enter: the page comes back and no menu opens.
4. Load Rossi, Plot: "Working ...", then the strip. Press a key with no use there: the page must not blink.
5. Use my data, One sample, median -5: the first line has "D1 - (-5)".

## A choice for Roger

- **"US judges: 3 criteria" as a Friedman test.** The page says that it "assumes independent blocks" and calls the 43 judges independent, though the same pool of lawyers rated them. The preset's note (beta 1a, after the second review) made the judges the blocks on purpose, as the honest design beside the halo preset. How far the lawyers' pools overlap was not looked up. The words were left.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The first drawing of the Rossi strip, and each new pick on it, still take 2.2 s, now with a word.
