# StatDist_beta_ver05: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_StatDist.py` builds this version from beta ver04.

## What changed

1. **Student's t with a df below 1 stopped the program** with "Error: Invalid input". The form takes every df above 0, but the calculator's STUDENT_CDF refuses fewer than 1. Below 1 the area now comes from the program's own incomplete beta function.
2. **An x, a or b very far from the curve made the picture empty:** the plot stretched to reach it, until the curve was thinner than a pixel. A value more than 10 windows away no longer stretches the plot. The probability was right and is unchanged.

From df 1 on nothing changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StatDist.py`: 0 checks, 0 failed.
- 0 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
