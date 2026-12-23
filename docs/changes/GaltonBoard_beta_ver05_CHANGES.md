# GaltonBoard_beta_ver05: changes (22 December 2026)

Pull request 133. Beta ver04 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver03, by `fix_GaltonBoard.py` and `fix2_GaltonBoard.py` in `verify/round126b/`. The list below is everything that changed since beta ver03. The change notes up to beta ver03 still hold, except where a line here says otherwise.

## What changed since beta ver03

1. **The first fast run was the same after every start of the calculator.** MicroPython's random numbers begin at the same place each time the calculator is switched on, and PPL's own RANDOM begins at the same place on a calculator that is new or was reset. They now start from RANDOM and the clock (TICKS) together.

No probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_GaltonBoard.py`: 83 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 64 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Two factory-clean calculators gave different counts (19, 158, 556 ... and 22, 177, 510 ...); without the clock both gave 17, 145, 582 ... The rest of the program is that of beta ver03. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
