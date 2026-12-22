# FinanceLab_beta_ver14: changes (22 December 2026)

Round 126: found by looking for ResampLab's fault in the other programs, then seen on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_FinanceLab.py` builds this version from beta ver13.

## What changed

1. **Forecasting: the touch key Model stopped the program** when the x values lie close together for their size, as dates typed as 20261201, 20261202, 20261203 do. The calculator refuses to search in an empty text. The menu now opens, and it says "x too close for 12 digits" beside the models that cannot be fitted.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FinanceLab.py`: 81 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". With x = 20261201, 20261202, 20261203, and with 100000, 100000.1, 100000.3, the menu opens and LOG and PWR say "x too close for 12 digits". Beta ver13 stopped there with "Error: Invalid input". No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
