# GlassLab_beta_ver04: changes (22 December 2026)

Round 112: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `GlassLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round112/fix_GlassLab.py` builds this version from beta ver03.

## What changed

1. **No "extremely strong support" where there are no windows.** For a window of 1.5400 and glass of 1.5401 the page showed LR = 6.698E878 and "extremely strong support for Hp", beside "not similar". The formula is right, but no window in the data has an index above 1.5343, so the LR is a quotient of two empty tails. When no window lies within 4 bump widths of a value, the page, Every number and Home now say "not reliable", and "do not use this LR".
2. **A sentence under every chart.** "The data are 54.35 times as likely if Hp is true as if Hd is." "One element outside is enough for the rule to tell them apart." "Not distinguishable does not mean that it is the same window." "Of pairs that differ by 10%, the rule calls 28.4% the same."
3. **Refusals name the limit.** "With the window's SD of 0.00004 the calculator's 12 digits allow a mean of at most 4,000." The form says −10,000 to 10,000, and the refusal did not say what would be taken.
4. **"Working ..." while a chart is worked out,** which takes up to 6 seconds on a G1. The chart of the refractive index is kept while the page of errors is on the screen, where it was worked out again.
5. **Lambert and Evett measured fragments,** so the page calls them fragments, not windows.
6. **Every number 2/2:** the glass found is written with five digits, like the columns beside it (ten digits ran over the next column), and twelve elements fit.
7. **A tiny probability is "< 1E−99" or "< 0.1%", never 0,** and one near 1 is "> 99.9%", never 100%. Neither end can be reached.
8. **Help opens at the page of the screen,** the page of errors has a Help key, and a tenth page explains the words and the signs. The two ends of k, of the chart and of the slider are said. A key without a job draws nothing.

No LR, Z, coincidence probability, interval or proportion changed.

## For the book and the pages

- Where the text says "extremely strong support" of values outside the data, or shows such a screen, it needs the new words.
- "2,269 windows" on the screen is now "2,269 fragments".
- Help has ten pages, not nine.
- A picture of any of the three pages needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GlassLab.py`: 153 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round112/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round112/calculator_check.md` has the steps.
- Limits: The sources' own tables were compared in November 2026 and not opened again. How long a chart takes was worked out from the number of steps, not measured.

## Choices that the screen explains

- "Not reliable" starts at 4 bump widths from the nearest window: help page 10 says so; a bump is practically 0 there.
- Three elements of Table 18.1 are outside where the Handbook says two: help page 8 gives the reason.
- The coincidence probability differs from Aitken and Taroni's Table 10.6: help page 8 gives the reason.
