# FinanceLab_beta_ver14: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `FinanceLab_beta_ver13_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_b.py` builds this version from beta ver13.

## What changed

1. **The break-even chart** refused a UNITS, PRICE, COST or FIXED that came out below 0, but drew it when another key had been pressed for the answer. It refuses it in both cases now.
2. **Why a model of the forecast cannot be fitted.** With x values too close together for 12 digits the menu of models stopped the program with "Error: Invalid input", because the calculator's INSTRING refuses an empty first text. The menu now says "x too close for 12 digits".

No number changed.

## For the book and the pages

- Nothing in the book or on the pages was found that shows this case.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FinanceLab.py`: 83 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: True speed was not tried.
