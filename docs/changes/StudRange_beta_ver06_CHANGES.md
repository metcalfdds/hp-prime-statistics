# StudRange_beta_ver06: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had some things that beta ver05 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_StudRange.py` builds this version from beta ver05.

## What changed

1. **The p-value with more than 10 means** can be a hair off in its fifth decimal: with 100 means, df 3 and q = 7 it read 0.32895, and the right value is 0.32896. The program now uses twice the intervals there, which takes about three times as long.
2. **The first random run was the same on every new calculator.** Beta ver05 began MicroPython's random numbers from the calculator's own RANDOM. That differs after switching off and on, but RANDOM itself begins at the same place on a calculator that was never used, or was reset: two such calculators gave the same first H0 simulation. The clock (TICKS) is added now, and they differ.
3. **The box after Quit** has room for its last word. It ended "(engine: Python)" and lost the end of it; it ends "(Python)" now.

No critical value changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StudRange.py`: 243 checks, 0 failed. The new checks fail on beta ver05.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". p for 100 means, df 3, q 7 is 0.32896, ready in about 0.1 s on this PC (not a time for a real calculator); q crit for 40 means, df 120, α 0.01 is 6.3156 and HSD 3.1578. Two factory-clean calculators gave 4.8 % and 5.4 % in the first simulation; without the clock each one gave 5.0 %. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
