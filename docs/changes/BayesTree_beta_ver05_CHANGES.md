# BayesTree_beta_ver05: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `BayesTree_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver04 with `verify/round107/patch/BayesTree.diff`.

## What changed

1. **Typed decimals (lines 3035 to 3038 and 3100 to 3104).** A count of 8.7 was used as 8, and an N of 1000.7 as 1000, without a word. Both are refused. The refusals of a wrong count, of an empty row and of a number with more than 50 digits name what is allowed (lines 1296 and 3112).
2. **"Shown rounded" (new routine `bt_Rnd`, line 961; used at 1694 to 1699, 1712 to 1715, 1764 to 1772 and 3284 to 3288).** With prior 0.01, sens and spec 0.95 and N 1,000 the tree shows 10 true and 50 false positives and a PPV of 0.161, but 10/60 is 0.167. The PPV comes from the counts before rounding. The tree now says "shown rounded" when a number on it is rounded, and the 2×2 table and the page of a tapped box say it in a sentence.
3. **The break-even prior (lines 852 to 863, 943 to 951, 1957, 2657 to 2664, 2774 and 3407; new routine `bt_BeN`).**
    - "36 %" for 35.7 % made the sentence beside it false for a prior of 0.358. From 10 % up it has one decimal.
    - "Below 1 in 12, most matches are not the source" was false for 1 in 12.1, because the break-even is 1 in 12.4. Below 100, N has one decimal and is rounded up.
    - With two near-certain tests the page read "prior < 0.0001 = 0.0056 %" and "0.000 %". It shows the digits that are there.
4. **The odds line and the LRs (lines 1308 to 1319, 2330 to 2332, 2769 to 2771, 3424 to 3432 and 3441).** "0.010 × LR+ = 0.192" with LR+ 19.000 does not multiply out. It reads "0.01010 × LR+ = 0.1919". An LR below 1 has four digits.
5. **Icons (lines 2434 to 2447).** The PPV of whole people is not the tree's: 1/51 = 0.020 where the tree has 0.018. The page adds "(before rounding = 0.018)".
6. **Diagnostics (lines 1816, 1835 and 1850).** "At the 0.999 cap" came from 0.9985 up; it comes only at the cap. "undef (J near 0)" is "2,000 or more (J near 0)", because the number is defined. J has five decimals when three do not hold it.
7. **ROC (lines 2065 and 2178).** Left at a spec of 0.999 moved it down to 0.990; it stays. "d' > -0.001" for a test that does nothing is "0.000".
8. **The limits are explained (help page 2, lines 2813 to 2817; the Exact page, lines 2694 to 2698).** Help says "Limits: prior 0.0001 to 0.999; sens and spec 0.01 to 0.999 (from typed counts 0.001 to 0.999), so that nothing is divided by 0." The Exact page has a red line when a value stands at a limit.
9. **Help page 3 (lines 2822 and 2823)** says that the ROC page assumes normal curves with the same SD.

The file has 3,660 lines (beta ver04 had 3,564).

## Worked example

Item 2, prior 0.01, sens 0.95, spec 0.95, N 1,000:

1. With the condition: 1,000 × 0.01 = 10. True positives: 10 × 0.95 = 9.5, shown as 10.
2. Without it: 990. False positives: 990 × 0.05 = 49.5, shown as 50.
3. PPV = 9.5 / (9.5 + 49.5) = 9.5 / 59 = 0.161. From the rounded counts, 10 / 60 = 0.167.

R: 0.1610169. The program shows 0.161 and "shown rounded".

Item 3, sens 0.9 and spec 0.5:

1. The break-even prior is 0.5 / (0.9 + 0.5) = 0.5 / 1.4 = 0.357143 = 35.7 %.
2. Take a prior of 0.358, which is below 36 %. True positives per person: 0.358 × 0.9 = 0.3222. False positives: 0.642 × 0.5 = 0.3210.
3. PPV = 0.3222 / 0.6432 = 0.50093, above one half. So "below 36 %" was false, and "below 35.7 %" is true.

## For the book and the pages

- Every figure of the tree needs a new capture, because of the white behind three numbers. So do the false positives' page, Diagnostics, help pages 2 to 4, the 2×2 table, the pages of the tapped boxes, the icons, the Exact page's break-even lines and any forensic screen with "1 in N".
- `docs/book/`, the guides, the README files and the `*.html` pages: none has the old sentences, "36 %", "0.010 × LR+" or a count example with a 0. `docs/historical-cross-checks.md`, line 79, shows an NPV of "1.000 (exact 0.99974)", which is still what the program prints.
- The file's name and version stand in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader; not edited here.

## Checks

- `verify/standard/tests/test_BayesTree.py`: 178 checks, 0 failed, with 28,886 entries (every form, the soft keys, the slider, the ROC page), each against the wanted answer or a refusal. The expected numbers are exact fractions; R gave the same predictive values, ROC areas and Diagnostics. The test fails on the version before items 1 to 9 and on four copies with a fault put in.
- `verify/round105/test/test_BayesTree.py` (output beside it): 25 checks, 0 failed, on a runner on a PC, both versions side by side, with R. Over 60 random settings the tree, Diagnostics and the 2×2 view are the same in both versions but for the reworded notes and the added digits.
- `ppl2.py`, six students who press everything, with and without lists: no error, nothing off the screen. They send no press on the tree itself; the test script does.
- The three new boxes take five lines or fewer (`tools/msgbox_fit_v1.py`).
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver03 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2. The runner has no CAS, so every badge read "decimal".

## On a G1 or a G2

1. Enter values: prior 0.01, sens and spec 0.95, N 1,000. "shown rounded" stands clear of the numbers near it, and the odds line reads "0.01010 × LR+ = 0.1919", whole.
2. Enter counts 8.7, 2, 1, 9: refused, and the tree is as it was.
3. Help, page 2: the four lines on the limits and on "shown rounded" are on the screen.

## Unresolved

- **A choice for Roger: the 0.999 limit.** With it, the PPV of typed counts with a 0 is not the counts' own. The program now says so, on the tree, in the help and on the Exact page, which still works with 0.999 ("PPV = 800/899").
- **A choice for Roger: "NPV = 1.000"** for 0.99989, or "> 0.999" (open since beta 8e, B4). The new red line rounds the same way.
- A tap on a form's OK that could be read afterwards as a soft key: not confirmed. The runner cannot show it, and the notes say that the soft keys worked on the Virtual Calculator. Left as it is.
