# EpiStats_beta_ver05: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `EpiStats_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver04 with `verify/round107/patch/EpiStats.diff`.

## What changed

1. **A stratum without a ratio read "OR₁ = 999.000"** on the three stratified pages: one routine still gave the old code of item 7 of beta ver04's note. It reads "undef".
2. **A whole NNT was rounded up to the next number**: 4 of 12 against 2 of 12 said "6.00, round up: 7". It is worked from the counts (6).
3. **A table with an empty row or column** gave χ² = 0 and *p* = 1. Both are 0/0 and read "undef" (999 in Home), with "A row or column is empty: nothing can be tested." (line 3431).
4. **An RR or an RD whose standard error is 0** had an interval of no width, "(100.0-100.0%)". It says "no CI (SE = 0)", or "none (a zero count)" (`es_CIT`, line 1862).
5. **The words for kappa at 0.20, 0.40, 0.60 and 0.80** did not follow help page 7. They do, and both pages name Landis and Koch.
6. **A *p* too small for its decimals** read 0.00000; it reads "< 0.00001" (`es_PS`, line 1835). A *p* that rounds to 0.05 has the decimals that show its side (`es_PD`, line 1842).
7. **Long numbers lost their last digits** at the edge of their places: the counts under the risk bars from 10,000 up, and ratios and intervals from 1,000,000 up. The bars say "of 200,000", and the ends of such intervals are in scientific form (`es_Big`, line 1828).
8. **A person-time of 2.25** is shown as typed, and so is a level of 98.75%.
9. **"Suggests protective effect"** is "(RD below 0: the risk was lower in the exposed group)".
10. **Said on the screen now**: the 0.5 added to every cell when one is 0; "N < 20 or an expected count < 5: use Fisher's"; the 10 % rule for a rare disease; the factor of 1.5 as "our rule of thumb"; when no continuity correction is made (as in R); the formula of each sample size.
11. **`EpiStats2x2` from Home** refuses a list, a text and a count above 100,000 in words.

Every unusual entry of `verify/standard/README.md` was put in through the screens and compared with R. What was wrong is in the list above. The file has 6,559 lines.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.
- On the page of PPV against prevalence, the numbers under the plot and the sentence below lay on top of each other. Cause: they were 7 pixels apart.
- Half of a heading stood out above the box of worked arithmetic. Cause: the box began below the top of the heading.

## For the book and the pages

- New captures: any figure of the tests page, the risk module's pages 1 and 3, the two-means sample size, the M-H summary, page 7 of the 2×2 module, help pages 1, 11 and 14, or the main menu (the version).
- A sentence that quotes "Exposure INCREASES risk", "x higher", "Strata ORs homogeneous" or "* Significant at α = 0.05" from the screen must follow the new words.
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 91: the length of the program (6,293 lines; now 6,559).
- `program-index/index.html` (line 150), `starter-pack/README.md` and the Prime Loader's pages name beta ver03.
- No guide, web page or book file in the repository repeats the old words or numbers.

## Checks

- `verify/round105/test/test_EpiStats.py` (output beside it), a runner on a PC: 43 PASS, 0 FAIL. Reference values from R: `fisher.test` for ten tables (for example 0.028393696 for 520, 480, 470, 530 and 0.00072900718 for 12, 5, 8, 30), also worked in whole-number arithmetic; `binom.test(0, 100)` 0.0362166926; `qnorm` for n = 46.1, 94.2 and 306.05 before rounding up; `power.t.test(delta=1, sd=2, power=.8)`; the Woolf interval of 27, 1, 1, 37, 59.79 to 16,691.54. For 300 random tables Fisher's *p* and the bars of page 4 are those of beta ver03.
- `verify/standard/tests/test_EpiStats.py`: 54 PASS, 0 FAIL, 1,334 entries, against R (`chisq.test`, `fisher.test`, `mantelhaen.test`, `prop.test` and the formulas by hand). On the file as it was before items 1 to 11 it fails 17 checks and stops at a list given to `EpiStats2x2`.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver03.
- The times are the runner's statement counts at 0.17 ms each, not a clock on a calculator.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. 2×2 Table, 4, 8, 2, 10, the NNT page: "6.00", and no "round up: 7".

## A choice for Roger

- In Home, 999 still means "undefined" (help page 8), so an `EP_OR` that really is 999 cannot be told from it there; the screen shows which it is. The code is documented, so it was kept.
- The sample size for two proportions uses the pooled formula: 95 where R's `power.prop.test` gives 93. The page names its formula.
- Fisher's test is not worked for a total above 2,000.

## Unresolved

- Page 7 of the largest table still takes about 4 s; it now says "Working ...".
- Tables with a total above 2,000 have no Fisher test, and the CAS lines were not tested here.
