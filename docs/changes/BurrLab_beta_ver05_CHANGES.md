# BurrLab_beta_ver05: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `BurrLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver04 with `verify/round107/patch/BurrLab.diff`.

## What changed

1. **The fit of values close together** (`bu_ProfT`, line 1684, and the same lines of the MicroPython engine, line 1216). ln(1 + z) lost its digits for a small z, so K could run to 4,100,000,000,000 with a ln L that no Burr has: up to 76 units above the true maximum in the lists tried, with an AIC to match. The series is used for z below 0.0001, and the search starts at a larger C when the values lie within a few percent of one another (`bu_FitPPL`, line 2155). The step for the standard errors of such a fit was wider than the data, and the page said "No SEs: the information matrix was not positive definite"; it gives them.
2. **At the Weibull limit** (line 2427) the fit has the Weibull's own k, scale and ln L. With a small C the search stopped short of them, and "the Weibull wins by exactly 2" stood beside other numbers. The sentence is "so the Weibull beats it by exactly 2."
3. **Values very close together were called a Pareto floor.** The page now says "The search ran to the end of its range (C from 0.02 to 1,100): no best fit was reached, so do not use these numbers. Values very close together do this.", and the AIC table and the survival page follow.
4. **The moments page stopped the program** for an S under 0.0005 (a fit to values near 0.0001), and gave E[X³] = 0 for K×C = 3.0003. C, K and S are taken to 3 decimals, or 3 figures when small, and every line uses the same rounded numbers (`bu_RDec`, line 4701).
5. **How rare is this?** (line 4648) refused the value that its own form opened with when the data go above 10,000. The upper limit follows the data and is named. Without data it no longer opens on "x = beyond range".
6. **Small and large numbers** (`bu_Num`, line 791): 0.00015 read 0.0002, and S of 0.00004 read "< 0.0001". Below 0.001 and from 1E12 numbers are in scientific form.
7. **K×C beside 1, 2 and 3** (`bu_KC`, line 1669): "K×C = 2.00: mean and variance exist" is "K×C = 2.004: ...".
8. **"1 in N"** (`bu_OneIn`, line 861): 0.4 read "1 in 3"; it reads "1 in 2.5". A percentile that rounds to 0 or 100 reads "< 0.1" or "> 99.9".
9. **"P(X > x₀) = > 0.9999"** is "P(X > x₀) > 0.9999".
10. **C, K and S beyond the ends of Explore**, as a fit can leave them, moved the wrong way at a step or a drag (item 6 of beta ver04's note mended K alone).
11. **Smaller things**: the data page says "Enter = fit" only where Enter fits; the line at Quit names a limit; without a fit `BU_LL` and `BU_AIC` are 0, not those of an earlier fit; "Both" compares C alone at a large K; D1 takes values from 0.000001 to 1,000,000,000.
12. **Said on the help pages now**: the ranges of C, K and S and their reason; where a plot ends; the 18 starts and what they can miss; the rule for the Weibull limit; the bins, the log scale and the plotting positions; 5 to 1,000 values; 2,000 draws; N to two figures. The AIC page explains its mark "exp".

These changes changed no fit and no formula.

Every unusual entry of `verify/standard/README.md` was put in through the screens, with every step rounded to 12 digits, and compared with R and with closed forms; the MicroPython text of the program was run beside the PPL engine. What was wrong is in the list above. The file has 4,889 lines.

The four presets give the same C, K, S, ln L and AIC as before, to the digits shown.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.
- Back from the explorer, the results page showed the explorer's touch keys, which still did the work of its own. Cause: the names were set once, before the page was first drawn.
- In the explorer the words mode, median and mean lost letters to the lines beside them. Cause: each word was drawn before the next line.

## For the book and the pages

- New captures: help pages 1 to 5, the moments page, the AIC table when Lomax is marked "exp" or the fit is at the Weibull limit (Rossi).
- `docs/lessons-learned_v7zzzw.md` says that D1 refuses a number of more than 50 digits; in BurrLab the limit is now 1,000,000,000.
- A figure of the Rossi hazard page, of the Weibull animation, or of the opening page (the version) needs a new capture.
- A printed value from How rare is this? that was read after Explore had been used on the same fit would have come from the explorer's shape; read straight after the fit, it stands.
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 85: the length of the program (4,728 lines; now 4,889).
- `program-index/index.html` (line 149), `starter-pack/README.md` and the Prime Loader's pages name beta ver03.
- `docs/burrlab-guide.md` says "under the fit", which now holds; it needs no change.

## Checks

- `verify/round105/test/test_BurrLab.py` (output beside it), a runner on a PC: 19 PASS, 0 FAIL. R (`optim` on the 41 BJS values) gives C 10.84034, K 0.898092, S 150.1382 and P(X > 216) = 0.02848689, and 0.0000989 for the starting shape. The runner has no MicroPython, so the fits here are the PPL engine's.
- `verify/standard/tests/test_BurrLab.py`: 75 PASS, 0 FAIL, 3,364 entries, against R (`optim` from 180 starts, `dweibull`, `dlnorm`, `dgamma`) and closed forms. The PPL engine and the program's MicroPython text, run by Python on a PC, give the same fits. On the file as it was before items 1 to 12 it gives 31 FAIL.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver03.
- Item 11 of beta ver04's note was confirmed against the house rule by reading, not by seeing a key left over.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Put 50.213, 50.258, 50.773, 50.329, 50.296, 50.073 in D1 and fit My data: C = 951.0, K = 0.2836, ln L = 1.74, each of C, K, S with its SE.
2. Put 1, 2, 3, 4, 5, each divided by 10,000, in D1, fit, Esc, Exact moments: the page opens.

## A choice for Roger

- The search climbs from the best of 18 starts. In a small sample a curve cut off at the smallest value can have a higher ln L, and the search can stop at the ordinary best fit below it: for eleven values from 2.2 to 6.6 and one of 900 it gives ln L -35.27, and the end of the range has -34.75. Help page 4 says so. More starts would take longer.
- C and K stop at 50 and S at 1,000 in Explore; D1 takes 5 to 1,000 values.

## Unresolved

- The CAS lines of the moments page and the speed of MicroPython were not tested here.
