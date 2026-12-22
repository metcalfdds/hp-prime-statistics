# ResampLab_beta_ver06: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_ResampLab.py` builds this version from beta ver05.

## What changed

1. **"BCa details" stopped the program** when the data had not been through the jackknife yet, because the calculator refuses to search in an empty text. The page now opens.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ResampLab.py`: 0 checks, 0 failed.
- 0 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
