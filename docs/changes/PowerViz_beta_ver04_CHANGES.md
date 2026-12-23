# PowerViz_beta_ver04: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126b/fix_PowerViz.py` builds this version from beta ver03.

## What changed

1. **A formula lost its last digit at the edge of the screen.** "Where n comes from", two means with unequal σ and n: the line with your numbers ended in "^2/2" where it is "^2/22", so a student who works it out gets 3,140 and not 285.43. The width was measured before the thousands commas went in. It is measured with them now, by the calculator's own letter widths, and a line that is too wide goes on below.
2. **The last lines of that page.** When there are more than 15 lines they stand closer, up to 18, so "trying n: n₈₀ > 5,000" is no longer cut off.
3. **Power vs sample size:** the curve ran through the word "formula:". The label stands under the 0.80 line now, where the curve cannot be.

No number changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_PowerViz.py`: 111 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 17 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". The line with the numbers ends in "^2/22", a much longer one (√4,862,349,399,358/42,636 twice) is whole on three lines, "n₈₀ > 5,000" is there, and the label "formula: 55.6 → 56" is clear of the curve. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
