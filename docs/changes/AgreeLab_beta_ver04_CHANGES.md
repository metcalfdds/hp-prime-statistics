# AgreeLab_beta_ver04: changes (22 December 2026)

Round 114: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `AgreeLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round114/fix_AgreeLab.py` builds this version from beta ver03.

## What changed

1. **A note from another page no longer stays on the tiles.** After a tap on an ICC, "ICC(2,1) = 0.946, 95% CI 0.857 to 0.980" stood under the table of the MS diagnoses, in the place of the data's source. A note now goes with the page that made it.
2. **The tiles, the numbers and the null curve say in a sentence what they mean:** "They agreed on 43% of the items; coincidence would give 28%.", "Of the agreement possible beyond coincidence they reached 21%.", and "Coincidence alone would rarely give a kappa this big."
3. **PABAK's box says what 1 and 0 mean.** It said that PABAK runs "from -1 to 1". That holds for 2 categories; for the opening table of 4 it runs from -0.333.
4. **A limit of agreement's SE is credited to Bland and Altman (1999),** whose formula it is. The page and help 7 said 1986; that paper's formula gives 16.28 where the page shows 16.40.
5. **No trend is worked out when every mean is the same.** Rounding in the average of the means left a slope of -0.2028 with an SE of 1.353E14 and "no evidence of a trend" for two raters whose values always add up to 5. The page now says "No trend test: every mean is the same."
6. **A tile on the diagonal of the weights says "the same category: full credit",** and one step is "1 category apart". It said "0 categories apart. A disagreement this far apart earns 100%".
7. **A count too wide for its tile is written short, 12k or .1M,** with "k = thousands" under the table. It lost its last digits: 99,999 read 99,9 in a table of 4 categories.
8. **A p-value is for a kappa "this big or bigger".** Three places said "this big".
9. **"Working" shows** while long lists are read, and before 300 or more values are drawn (up to about 6 s on a G1 by the count of steps).
10. **Help explains SE, mean squares, and the prevalence and bias index,** and opens at the page about the chart on the screen.
11. **The opening page says in plain words what kappa is and what to do first.** It was a list of methods.
12. **The last soft key is "Menu"** for many raters and for measured values. The forms come back after a refusal. A key or a tap without a job draws nothing. Titles too long for their band are shortened, so none ends in two dots.

No kappa, ICC, interval, limit of agreement or p-value changed for the same entries.

## For the book and the pages

- If the text says that PABAK runs from -1 to 1, that is for 2 categories only.
- If it credits the interval for a limit of agreement to Bland and Altman (1986), the formula is from 1999.
- The tiles' page has a sentence where the source of the data stood; the source is on the page Kappa.
- The two made-up tables are called "made up", not "illustrative", in their titles.
- The soft key "Back" is "Menu" for measured values; for many raters the two changed places.
- A picture of the opening page, the tiles, the numbers, the null curve or the help needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_AgreeLab.py`: 134 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round114/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round114/calculator_check.md` has the steps.
- Limits: Bland and Altman (1999) was not opened again: the credit rests on the program's own notes and on the two formulas worked out side by side. The other papers were not opened again either.

## Choices that the screen explains

- The words of Landis and Koch (1977) stand beside kappa: the page says "a convention, not a test", and help page 8 explains.
- The interval for a limit of agreement is approximate: the page says so for n below 30, and help page 7 gives how often it covers.
