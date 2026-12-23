# ErrorRate_beta_ver06: changes (22 December 2026)

Pull request 133. Beta ver05 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver04, by `fix_ErrorRate.py` and `fix2_ErrorRate.py` in `verify/round126b/`. The list below is everything that changed since beta ver04. The change notes up to beta ver04 still hold, except where a line here says otherwise.

## What changed since beta ver04

1. **Bayes with the upper bound far to the left:** the word "density" lay under the label "95 %". It is left out there now. Example: 0 errors in 1 test with the prior Beta(1, 99).
2. **The first simulation was the same after every start of the calculator.** MicroPython's random numbers begin at the same place each time the calculator is switched on, and PPL's own RANDOM begins at the same place on a calculator that is new or was reset. They now start from RANDOM and the clock (TICKS) together.

No limit or probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ErrorRate.py`: 95 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 54 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". With 0 errors in 1 test and the prior Beta(1, 99) "95 %" can be read and "density" is not there; with Beta(1, 1) it is. Two factory-clean calculators gave 2,143 and 2,209 samples without an error; without the clock each one gave 2,123. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
