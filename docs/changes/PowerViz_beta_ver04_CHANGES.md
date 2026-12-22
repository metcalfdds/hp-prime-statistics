# PowerViz_beta_ver04: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_PowerViz.py` builds this version from beta ver03.

## What changed

1. **A formula lost its last digit at the edge of the screen.** "Where n comes from", two means with unequal σ and n: the line with your numbers ended in "^2/2" where it is "^2/22", so a student who works it out gets 3,140 and not 285.43. The width was measured before the thousands commas went in. It is measured with them now, and a line that is too wide goes on below.
2. **The last lines of that page.** When there are more than 15 lines they stand closer, up to 17, so "trying n: n₈₀ > 5,000" is no longer cut off.
3. **Power vs sample size:** the curve ran through the word "formula:". The label stands under the 0.80 line now, where the curve cannot be.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_PowerViz.py`: 0 checks, 0 failed.
- 0 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
