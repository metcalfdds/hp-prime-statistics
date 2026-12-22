# FinanceLab_beta_ver14: changes (22 December 2026)

Round 126: found by looking for ResampLab's fault in the other programs. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_FinanceLab.py` builds this version from beta ver13.

## What changed

1. **A stop at an empty text.** With the name of a value left empty, the program searched in an empty text, which the calculator refuses. It now looks first whether there is a text.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FinanceLab.py`: 0 checks, 0 failed.
- 0 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
