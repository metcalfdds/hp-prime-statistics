# NormExplorer_beta_ver04: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had something that beta ver03 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_NormExplorer.py` builds this version from beta ver03.

## What changed

1. **The first random run was the same on every new calculator.** Beta ver03 began MicroPython's random numbers from the calculator's own RANDOM. That differs after switching off and on, but RANDOM itself begins at the same place on a calculator that was never used, or was reset: seen in GaltonBoard, ErrorRate and StudRange, which began in the same way. The clock (TICKS) is added now, and they differ.

No probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NormExplorer.py`: 92 checks, 0 failed. The new checks fail on beta ver03.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Two factory-clean calculators gave different samples of 5,000 (mean 100.11 and SD 15.00, mean 100.06 and SD 14.92). The rest of the program is that of beta ver03, which was played the same day. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
