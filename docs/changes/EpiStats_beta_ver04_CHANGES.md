# EpiStats_beta_ver04: changes (22 December 2026)

Round 105: faults found by reading the program, each confirmed on a runner before it was mended. `verify/round105/fix/fix_EpiStats.py` builds the file from beta ver03 by exact, counted replacements. Line numbers are beta ver04's.

## What changed

1. **The tests page** (`es_Table2x2_Page2`, line 3300) said "* Significant at α = 0.05" for every table. It now reads the three *p*-values: "No p here is under 0.05: not significant at α = 0.05"; "* p < 0.05 in every test: significant at α = 0.05"; or "* marks p < 0.05.  The tests disagree: a borderline result."
2. **A cause stated from an association** (`es_Risk_Page1`, line 3578; `es_Risk_Page3`, line 3682). "Exposure INCREASES risk" (or DECREASES) is "Risk was higher (lower) in the exposed group", followed by whether the 95% CI of the RR includes 1. On page 3, "1 additional case occurs due to exposure" and the two "due to exposure" lines say "if the exposure is the cause".
3. **PPV and NPV that are 0/0** (`es_SS_Page1`, line 4607) read "0.0%". They read "undef (no Test+)" and "undef (no Test-)", and `EP_ppv`, `EP_npv` hold 999, as other undefined results do. `EP_sens` and `EP_spec` held 0 with an empty column; they hold 999 too.
4. **The power of a sample size** (lines 5759 and 5844). Under α/2 the formula squares a negative sum: a power of 0.0001 gave a larger n than 0.025. Both forms take a power from 0.5 to 0.999 and say so.
5. **Time** (`es_FisherExact`, line 990; `es_HyperFill`, line 2678). Four log-gammas a table are replaced by the ratio of neighboring tables, as `es_NCFill` does. For 500, 500, 500, 500 the results come in 5.6 s, not 24.3, and page 4 in 1.2 s, not 19.6, by the runner's count. "Working ..." comes first, there and before page 7 (`es_Busy`, line 1542).
6. **Help 14** (line 6304): the exact interval is "usually wider than Wilson". For 0 of 100 it is 0 to 3.62%, and Wilson's is 0 to 3.70%.
7. **999 was both a number and the code for "undefined".** The table 27, 1, 1, 37 has an OR of 999 and read "undef"; so did a waiting time of 999 or 9,999, an NNT of 999, and an ERR of 999%. Inside the program the code is now `esUD`, -1E99, which no result can take. When the program ends, `es_Home` (line 887) turns it into 999, so Home and help page 8 are as they were.
8. **Attributable fractions with no case among the exposed** read "0.0%"; they read "undef", on the risk pages and the rates page (lines 3536 and 4853), as the 2×2 module does.
9. **The forest plot** (line 5600): "OR = 1,005.00: no log-scale CI" is "OR = 1,005.00: CI too wide to draw". Page 1 gives that interval.
10. **The reason for no Breslow-Day test** (lines 5394 to 5400 and 5458 to 5462): when the M-H OR is undefined or 0, the page says so, and not "an empty row or column".
11. **A large Breslow-Day *p*** (line 5387): "Strata ORs homogeneous ... one adjusted OR is a fair summary" is "No sign that the strata ORs differ (Breslow-Day p = 0.21): one adjusted OR is fair, but small strata can hide a difference."
12. **Kappa with only one answer used** is 0/0. It read "1.000 (Almost Perfect)"; it reads "undef", with the reason, in both modules (lines 2641 and 4701).
13. **"2.00x higher"** is "2.00 times the risk in the unexposed group"; for a lower risk the ratio is also Re/Ru, the RR of page 2 ("0.25 times").
14. **An interval of percentages with a negative upper end** reads "(-81.0 to -19.0%)", not "(-81.0--19.0%)" (`es_FmtCI`, line 1655). Other intervals keep their form.
15. **A ratio above 9,999** is a whole number ("47,619") and no longer runs over "(tap)" (`es_FmtNum`, line 1620).
16. **Help 11** (line 6291): "A rare disease can make most positives false."
17. **Sample size for two means** (line 5924) adds "Normal approximation: a t-test needs slightly more." R's `power.t.test` gives 63.77 where the page gives 63.
18. **The note on page 7 of the 2×2 module** (line 2997): "The exact OR fixes all four totals, as Fisher's test does. / It is nearer to 1 than ad/bc; in a big table the two agree."

## For the book and the pages

- New captures: any figure of the tests page, the risk module's pages 1 and 3, the two-means sample size, the M-H summary, page 7 of the 2×2 module, help pages 1, 11 and 14, or the main menu (the version).
- A sentence that quotes "Exposure INCREASES risk", "x higher", "Strata ORs homogeneous" or "* Significant at α = 0.05" from the screen must follow the new words.
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 91: the length of the program (6,293 lines; now 6,465).
- `program-index/index.html` (line 148), `starter-pack/README.md` and the Prime Loader's pages name beta ver03.
- No guide, web page or book file in the repository repeats the old words or numbers.

## Checks

- `verify/round105/test/test_EpiStats.py` (output beside it), a runner on a PC: 43 PASS, 0 FAIL. Reference values from R: `fisher.test` for ten tables (for example 0.028393696 for 520, 480, 470, 530 and 0.00072900718 for 12, 5, 8, 30), also worked in whole-number arithmetic; `binom.test(0, 100)` 0.0362166926; `qnorm` for n = 46.1, 94.2 and 306.05 before rounding up; `power.t.test(delta=1, sd=2, power=.8)`; the Woolf interval of 27, 1, 1, 37, 59.79 to 16,691.54. For 300 random tables Fisher's *p* and the bars of page 4 are those of beta ver03.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error; the one layout note (the mosaic's row name under a narrow bar) was there in beta ver03.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver03.
- The times are the runner's statement counts at 0.17 ms each, not a clock on a calculator.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. 2×2 Table, 10, 10, 9, 11, page 3: "No p here is under 0.05: not significant at α = 0.05".
2. 2×2 Table, 500, 500, 500, 500: "Working ..." shows, and the results follow in a few seconds.
3. 2×2 Table, 27, 1, 1, 37: "OR = ad/bc = 999.000".
4. Risk Analysis, 10, 90, 9, 91: page 1 says that the 95% CI of the RR includes 1.
5. Sensitivity & Specificity, 0, 0, 10, 90: PPV reads "undef (no Test+)". Quit, and type EP_ppv in Home: 999.
6. Sample Size, Two Proportions, power 0.2: the form's message gives 0.5 to 0.999.

## A choice for Roger

- In Home, 999 still means "undefined" (help page 8), so an `EP_OR` that really is 999 cannot be told from it there; the screen shows which it is. The code is documented, so it was kept.

## Unresolved

- Page 7 of the largest table still takes about 4 s; it now says "Working ...".
- An OR of 100,000,000 or more would still touch the word "(tap)" on page 5.
