# StudRange_beta_ver06: changes (22 December 2026)

Pull request 133. Beta ver05 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver04, by `fix_StudRange.py` and `fix2_StudRange.py` in `verify/round126b/`. The list below is everything that changed since beta ver04. The change notes up to beta ver04 still hold, except where a line here says otherwise.

## What changed since beta ver04

1. **q crit and HSD were wrong with many means.** At α = 0.01 with 36 means or more, and at α = 0.05 with 81 or more, the search for q crit left the curve, gave up after 30 rounds and handed back its last guess without a word. Example: 40 means, df 120, α 0.01 gave 7.0748, and the right value is 6.3156. With 34 means or fewer no wrong value was found. The search now stays between two bounds and cannot leave.
2. **The last decimals.** With more than 30 means, and at df 4 to 19 with more than 20 means or an α below 0.005, the program now works on a finer grid. With 100 means and df 4 the old grid was off by up to 0.06%. With 100 means and only 1 to 3 df the last decimal shown can still be off by a few units, at most 5 parts in a million.
3. **The p-value with more than 10 means** could be a hair off in its fifth decimal: with 100 means, df 3 and q = 7 the intervals used up to now give 0.32895, and the right value is 0.32896. The program now uses twice as many there, which takes about three times as long.
4. **The box after Quit** has room for its last word. It ended "(engine: Python)" and lost the end of it; it ends "(Python)" now.
5. **The first H0 simulation was the same after every start of the calculator.** MicroPython's random numbers begin at the same place each time the calculator is switched on, and PPL's own RANDOM begins at the same place on a calculator that is new or was reset. They now start from RANDOM and the clock (TICKS) together.

No other number changed.

## For the book and the pages

- Any q crit or HSD in the book that StudRange gave for 36 means or more has to be looked up again. The usual tables stop at 20 means, so none is expected.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StudRange.py`: 243 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". p for 100 means, df 3, q 7 is 0.32896, ready in about 0.1 s on this PC (not a time for a real calculator); q crit for 40 means, df 120, α 0.01 is 6.3156 and HSD 3.1578. Two factory-clean calculators gave 4.8 % and 5.4 % in the first simulation; without the clock each one gave 5.0 %. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
