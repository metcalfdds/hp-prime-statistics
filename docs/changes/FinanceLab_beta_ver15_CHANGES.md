# FinanceLab_beta_ver15: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had something that beta ver14 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_FinanceLab.py` builds this version from beta ver14.

## What changed

1. **The break-even chart was drawn for values that no business can have.** Beta ver14 refused it only when the value just worked out was below 0. With PRICE 200 and COST 250 the UNITS are −3,200; after the key PROFIT the chart was drawn all the same. It is now refused whenever UNITS, PRICE, COST or FIXED is below 0, and the box names it. PROFIT may be below 0: that is a loss.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed. The new checks fail on beta ver14.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". With PRICE 200 and COST 250 the chart is refused after UNITS ("came out below 0") and after PROFIT ("is below 0"). Forecasting with x = 20261201, 20261202, 20261203: the menu opens as in beta ver14. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
