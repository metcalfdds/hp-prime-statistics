# BayesTree_beta_ver04: changes (22 December 2026)

Round 105 of 22 December 2026: faults found by reading the program. No number that the tree works with changed, and its limits are as they were. `verify/round105/fix/fix_BayesTree.py` builds this version from beta ver03 by exact, counted replacements.

## What changed

1. **The banner, line 4, and the history, lines 26 to 40**: beta ver04 and this round's entry.
2. **Enter counts past a limit (lines 3030 to 3038, 3349 to 3355; new routine `bt_OwnP`, line 927).** TP 8, FN 2, FP 0, TN 990 is a spec of 1. The tree takes 0.999, so its PPV is 0.890 where the counts give 8/8 = 1. Nothing said so. A very rare condition is changed too: 1, 0, 5, 49,994 shows PPV 0.091 for 1/6 = 0.167. The tree's numbers are the same, but now:
   - a box says that the counts go past the tree's limits, and gives their own PPV and NPV;
   - a red line under the tree, "Your counts: PPV = 1.000, NPV = 0.998", stays in the place of the key line until a value is changed.
3. **Enter values and Second test (lines 2962 to 2965 and 3068 to 3070).** A typed sens or spec of 1, or a prior of 0 or 1, was moved to the nearest limit without a word. A box says it.
4. **Forensic labels, a prior above 0.1 (new routine `bt_OneIn`, line 919; used at 1412 to 1415, 1530 to 1532, 1894, 2590, 2593, 3158 and 3311; help page 4, line 2758).** "1 in N" had N as a whole number, so 0.7 read "1 in 1" and 0.4 "1 in 3". Above 0.1 the prior is written as a proportion: "prior 0.700". At 0.1 and below, "1 in 10" and so on, as before. The break-even lines do the same ("below prior 0.357" for "below 1 in 3").
5. **Two tests (lines 1439 to 1443 and 1542).** A tap on D+ said "Before any test is run.  The prior is the prevalence." It says "After test 1, before test 2: everyone here was positive on test 1.  The prior is test 1's PPV."
6. **The numbers on the branches (lines 3225 to 3228).** The branch line ran through the last digits of 1 − sens, 1 − spec and spec. They have white behind them.
7. **Plain words.** The false positives' page (lines 1504 to 1506): "Few per person, but many people." is "The test may be seldom wrong about one person, but it is used on many people." Diagnostics (lines 1797 and 1798): "All are cell-proportion functions: valid for expected (forward) AND observed (counts) tables." is "All of these come from the four counts in the 2×2 table, whether you typed them or the tree worked them out."

The file has 3,564 lines (beta ver03 had 3,494).

## Worked example

Item 2, TP 8, FN 2, FP 0, TN 990:

1. The counts themselves: PPV = 8 / (8 + 0) = 1. NPV = 990 / (990 + 2) = 0.998.
2. What the tree takes: N = 1,000, prior = 10/1,000 = 0.01, sens = 8/10 = 0.8, spec = 990/990 = 1, which its limit makes 0.999.
3. The tree: true positives 10 × 0.8 = 8; false positives 990 × 0.001 = 0.99. PPV = 8 / 8.99 = 0.890.
4. The difference is 0.99 of a false positive that the student did not count.

R: 1.000000 and 0.997984 for the counts, 0.889878 and 0.997982 for the tree. The program shows 0.890 and 0.998 on the tree and 1.000 and 0.998 in the box and the red line.

The rare one, 1, 0, 5, 49,994: the counts give 1 / (1 + 5) = 0.167. The tree takes the prior 1/50,000 as 0.0001 (5 people), sens 0.999 and spec 0.999 (50 false positives): 4.995 / (4.995 + 49.995) = 0.091. R: 0.166667 and 0.090835.

Item 4, the break-even prior with sens 0.9 and spec 0.5: LR+ = 0.9 / 0.5 = 1.8; 1 / (1 + 1.8) = 0.357, which "1 in 3" (0.333) does not say.

## For the book and the pages

- Every figure of the tree needs a new capture, because of the white behind three numbers. So do the false positives' page, Diagnostics, help page 4 and any forensic screen with a prior above 0.1.
- `docs/book/`, the guides, the README files and the `*.html` pages: none has the old sentences or a count example with a 0. `docs/historical-cross-checks.md`, line 79, shows an NPV of "1.000 (exact 0.99974)", which is still what the program prints.
- The file's name and version stand in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader; not edited here.

## Checks

- `verify/round105/test/test_BayesTree.py` (output beside it): 25 checks, 0 failed, on a runner on a PC, both versions side by side, with R. Over 60 random settings the tree, Diagnostics and the 2×2 view are the same in both versions but for the reworded note.
- `ppl2.py`, six students who press everything, with and without lists: no error, nothing off the screen. They send no press on the tree itself; the test script does.
- The three new boxes take five lines or fewer (`tools/msgbox_fit_v1.py`).
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver03 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2. The runner has no CAS, so every badge read "decimal".

## On a G1 or a G2

1. Enter counts 8, 2, 0, 990: the box, whole, and then the red line under the tree. Press +: the red line gives way to the key line.
2. Enter values with sens 1: the box says that the nearest limit is used.
3. Look at 0.100, 0.050 and 0.950 beside the lower branches: no line runs through them.
4. Forensic labels, then Enter values with prior 0.7: "prior 0.700" in the strip. Tap "0.700" on the upper branch.
5. Second test, OK, then tap D+: "After test 1, before test 2".
6. More, Diag: the last lines are whole.

## Unresolved

- **A choice for Roger: the 0.999 limit.** With it, the PPV of typed counts with a 0 is not the counts' own. The program now says so; the Exact page still works with 0.999 ("PPV = 800/899").
- **A choice for Roger: "NPV = 1.000"** for 0.99989, or "> 0.999" (open since beta 8e, B4). The new red line rounds the same way.
- A tap on a form's OK that could be read afterwards as a soft key: not confirmed. The runner cannot show it, and the notes say that the soft keys worked on the Virtual Calculator. Left as it is.
