# FinanceLab_beta_ver15: changes (22 December 2026)

Pull request 133. Beta ver14 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver13, by `fix_FinanceLab.py` and `fix2_FinanceLab.py` in `verify/round126b/`. The list below is everything that changed since beta ver13. The change notes up to beta ver13 still hold, except where a line here says otherwise.

## What changed since beta ver13

1. **Forecasting: the touch key Model stopped the program** when the x values lie close together for their size, as dates typed as 20261201, 20261202, 20261203 do. The calculator refuses to search in an empty text. The menu now opens, and it says "x too close for 12 digits" beside the models that cannot be fitted.
2. **The break-even chart was drawn for values that no business can have.** Beta ver13 refused it only when the value just worked out was below 0. With PRICE 200 and COST 250 the UNITS are −3,200; after the key PROFIT the chart was drawn all the same. It is now refused whenever UNITS, PRICE, COST or FIXED is below 0, and the box names it. PROFIT may be below 0: that is a loss.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". With PRICE 200 and COST 250 the chart is refused after UNITS ("came out below 0") and after PROFIT ("is below 0"). Forecasting with x = 20261201, 20261202, 20261203: the menu opens. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
