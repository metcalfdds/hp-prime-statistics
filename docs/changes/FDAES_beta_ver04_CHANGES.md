# FDAES_beta_ver04: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `FDAES_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_FDAES.py` builds this version from beta ver03.

## What changed

1. **A warning when the methods disagree.** When the 95% intervals (2 SD) of two pooled methods do not overlap, the pool's page opens with three red lines that say so. The curve's title, the forest plot, the report and the line in Home say it too. Before, 11.74 and 100.54 years were pooled to 14.4 years with a verdict and no warning.
2. **"Pooled estimate" and "95% interval".** The pool uses no prior age, so it is a weighted mean and not a Bayesian posterior. The page, the menu item, the question after each method ("Add to the pool?"), the help and the line in Home now all use these words.

No mean, SD, weight, probability or cut-point changed. The SD is still multiplied by 1.25, as Roger chose to keep it.

## For the book and the pages

- Menu item "Bayesian Combination" is now "Pooled estimate"; the question "Add to Bayesian pool?" is now "Add to the pool?"; the page titles "BAYESIAN POSTERIOR" and "BAYESIAN FRAMEWORK" are "POOLED ESTIMATE" and "HOW THE POOL WORKS"; "95% CI" is "95% interval".
- A walk-through that pools ages far apart now shows the red warning first.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FDAES.py`: 101 checks, 0 failed. A few numbers were compared with R (`verify/round123/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: The published papers were not opened again.
