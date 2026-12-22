# DiceLab_beta_ver06: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `DiceLab_beta_ver05_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_DiceLab.py` builds this version from beta ver05.

## What changed

1. **Ten rolls cost one point.** A roll used to cost 1 point, and for a die loaded 1 time in 4 the best play was then to guess at once. Now one roll costs 0.1 point, so points can have one decimal, and gathering evidence pays: 30 rolls cost 3 points and win back about 8 on average. The rolling page, the opening page and help page 1 say it.

Everything else is as it was: the dice, chi-square, p, Record, Many, the settings and `DI_VALS`, whose second number, the points, can now have a decimal.

## For the book and the pages

- Every place that says "each roll costs 1 point" now needs "10 rolls cost 1 point", and example scores change with it.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DiceLab.py`: 114 checks, 0 failed. A few numbers were compared with R (`verify/round123/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: The best number of rolls was worked out for a player who judges as well as the counts allow.
