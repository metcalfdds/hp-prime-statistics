# FitCheck_beta_ver05: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_FitCheck.py` builds this version from beta ver04 by 39 exact, counted replacements. The file has 4,465 lines (beta ver04 had 4,422). Seconds are estimates for a G1, 0.17 ms a statement. Line numbers are those of this version.

## What changed

1. **The version**: the banner, line 4, the version notes (line 17) and the opening page (line 4241).
2. **"Median = 10.5 < mean = 8.90" (line 2933)**: the sentence could show a median above the mean. It shows only when the numbers printed in it make it true.
3. **The lineup of 20 plots (lines 3232, 3241, 3266 and help at line 4210)**: the "1 time in 20" is right only for a person who has not seen a plot of the data, and FitCheck shows one before the lineup. The page says "One plot is your data. Let someone who has not seen it pick." After a right pick it says "If you had not seen a plot of your data before, this is evidence (p = 0.05: 1 time in 20) that they are not normal." Why and the help say the same.
4. **The exact test (line 3639)** said that a count this far from E "would almost never come from random selection alone", also for p = 0.035. It gives the number: "If H₀ were true, a count as unlikely as this would come up about 3.5% of the time." R's `binom.test` gives 0.0352. Below 0.0001 it says "less than 0.01%".
5. **Fewer than 8 values (line 2927)**: three values were called "light tails". The page says "Fewer than 8 values: too few to judge the shape."
6. **Benford's law, more than 200 values (line 1193)**: 1,000 values took 3.6 s with no word on the screen. It says "Counting the digits of 1,000 values" first.
7. **The lineup with many values (lines 3110 to 3208, 3275, 3319)**: the 20 plots of 432 values took 11.7 s (Q-Q) and 9.6 s (histograms), and the same again at each change between the two. They take 3.2 s and 5.5 s, "Working: drawing the 20 plots" shows first, and each set is kept, so a change back is immediate. The pictures are the same, dot for dot.
8. **The first two digits, numbers below 10 (lines 4014, 4022, 4174)**: 5.23 was left out because it has "no second digit", which it has. The reason is now "This test takes numbers of 10 or more". What is left out did not change.
9. **"x is 0.00 SD below E" (line 3605)** when x equals E: "x is exactly E".
10. **The axis for n = 1 and n = 2 (line 3536)** read 0, 1, 1. Each whole number stands once.
11. **The Rossi ages (line 3821)**: "most were in their early twenties" is "about half were 20 to 24". It is 212 of 432, 49%.
12. **American spelling (lines 2189, 3752, 3753)**: check, defense. They were cheque, defence.

No statistic, p-value or critical value changed.

## For the book

New captures for a picture of the lineup, of its Why page, of the exact test's page of words, of "Check amounts" and "Rossi ages", and of the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 94) gives its length as 3,913 lines, already the length of an older version. `docs/README-history.md` (line 250; "cheques" there and at line 74) describes beta ver04. Pages that name the version and still carry beta ver04: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_FitCheck.py`, its output beside it: 30 passed, 0 failed. It plays the entries that showed each fault on beta ver04 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The exact test's rates are compared with R's `binom.test`.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver04 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Normality, Preset: Rossi ages, then the lineup: "Working: drawing the 20 plots", then "Let someone who has not seen it pick." Tap Hist, then Q-Q: the Q-Q plots come back at once.
2. Pick the plot of the data: the two red lines begin "If you had not seen a plot of your data before".
3. Type 1, 2, 3 into D1 and test normality: "Fewer than 8 values: too few to judge the shape."
4. The exact binomial test, x = 61, n = 100, p₀ = 0.5: "about 3.5% of the time". With x = 50: "x is exactly E".
5. Benford's law, first two digits, with 5.23 in D1: the box says "This test takes numbers of 10 or more".

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- Making the lineup's 19 random samples of 432 values still takes about 27 s. It counts them on the screen while it works. Fewer or smaller samples would change what the lineup shows.
