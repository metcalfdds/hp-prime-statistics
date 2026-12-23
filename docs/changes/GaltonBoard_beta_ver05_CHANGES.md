# GaltonBoard_beta_ver05: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had something that beta ver04 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_GaltonBoard.py` builds this version from beta ver04.

## What changed

1. **The first random run was the same on every new calculator.** Beta ver04 began MicroPython's random numbers from the calculator's own RANDOM. That differs after switching off and on, but RANDOM itself begins at the same place on a calculator that was never used, or was reset: two such calculators gave the same counts in the first fast run. The clock (TICKS) is added now, and they differ.

No probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GaltonBoard.py`: 83 checks, 0 failed. The new checks fail on beta ver04.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 64 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Two factory-clean calculators gave different counts (19, 158, 556 ... and 22, 177, 510 ...); with beta ver04 both gave 17, 145, 582 ... The rest of the program is that of beta ver04. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
