# StudRange_beta_ver05: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `StudRange_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_a.py` builds this version from beta ver04.

## What changed

1. **A critical value that was wrong.** With about 36 means or more, q crit and the HSD could be far too large: α = 0.01, k = 40, df = 120 gave 7.0748, and the right value is 6.3156. The search used a secant line that could leave the answer and not come back; after 30 rounds it gave its last guess without a word. The new search always keeps the answer between two values, and needs at most 15 rounds.
2. **More than 10 means.** q crit and the p-value use twice the intervals, so that their last decimals are right too: at α = 0.001, k = 100, df = 60 the old value was off by 0.0002. This takes about three times as long.
3. **The simulation starts from the clock.** The calculator's MicroPython starts with the same random numbers each time the calculator is switched on, so a class could all get the same samples.

For up to 34 means no q crit was found wrong before, and none changed in its four decimals.

## For the book and the pages

- Any q crit or HSD in the book or on a page with more than 34 means should be worked out again. None was found.
- `docs/studrange-guide.md` describes the new search.
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StudRange.py`: 245 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: 660 critical values (α from 0.001 to 0.2, k from 2 to 100, df from 3 to infinity) agree with a finer integration in Python to four decimals, and R confirms 6.3156. The MicroPython part ran in Python on a PC, not on a calculator, and its time was not measured.
