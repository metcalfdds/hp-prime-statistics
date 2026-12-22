# StudRange_beta_ver05: changes (22 December 2026)

Round 126: found on the Virtual Calculator, and here numbers change. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_StudRange.py` builds this version from beta ver04.

## What changed

1. **q crit and HSD were wrong with many means.** At α = 0.01 with 36 means or more, and at α = 0.05 with 81 or more, the search for q crit left the curve, gave up after 30 rounds and handed back its last guess without a word. Example: 40 means, df 120, α 0.01 gave 7.0748, and the right value is 6.3156. With 34 means or fewer no wrong value was found. The search now stays between two bounds and cannot leave.
2. **The last decimals.** With more than 30 means, and at df 4 to 19 with more than 20 means or an α below 0.005, the program now works on a finer grid. With 100 means and df 4 the old grid was off by up to 0.06%. With 100 means and only 1 to 3 df the last decimal shown can still be off by a few units, at most 5 parts in a million.
3. **The H0 simulation gave the same first result after every start of the calculator.** MicroPython's random numbers begin at the same place each time the calculator is switched on. They now start from the calculator's own RANDOM, which differs.

No other number changed.

## For the book and the pages

- Any q crit or HSD in the book that StudRange gave for 36 means or more has to be looked up again. The usual tables stop at 20 means, so none is expected.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StudRange.py`: 242 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". q crit for 40 means, df 120, α 0.01 is 6.3156 and HSD 3.1578, and eight more values for many means agree with SciPy. The first simulation differs after each start. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
