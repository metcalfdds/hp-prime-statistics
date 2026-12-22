# GaltonBoard_beta_ver04: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_GaltonBoard.py` builds this version from beta ver03.

## What changed

1. **The first fast run was the same after every start of the calculator.** MicroPython's random numbers now start from the calculator's own RANDOM.

No probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GaltonBoard.py`: 83 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 64 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". The bins of the first fast run differed after each of three starts, for p = 0.5 and for p = 0.55. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
