# TTestLab_beta_ver05: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `TTestLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_TTestLab.py` builds this version from beta ver04.

## What changed

1. **The printed table takes the next smaller row.** A df that the table lacks used to take the closest row. When that row had the larger df, the table's t crit was a little too small. Now 39 takes row 30 and 59 takes row 40, as in TTestLabG. Step 3 says "(next smaller row)" when the df is not in the table, and help page 2 gives the rule and its reason.

The exact t crit, p, the decision, the steps, the forms and the examples are as they were.

## For the book and the pages

- Where the book or the lecture says "the closest row" for TTestLab, it now needs "the next smaller row". TTestLabG already says that.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TTestLab.py`: 51 checks, 0 failed. A few numbers were compared with R (`verify/round123/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: The t values of the printed table were not read again.
