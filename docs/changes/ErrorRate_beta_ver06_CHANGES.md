# ErrorRate_beta_ver06: changes (22 December 2026)

Round 126: pull request 132 mended the same programs, and it had some things that beta ver05 had not. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix2_ErrorRate.py` builds this version from beta ver05.

## What changed

1. **Bayes with the upper bound far to the left:** the word "density" lay under the label "95 %". It is left out there now. Example: 0 errors in 1 test with the prior Beta(1, 99).
2. **The first random run was the same on every new calculator.** Beta ver05 began MicroPython's random numbers from the calculator's own RANDOM. That differs after switching off and on, but RANDOM itself begins at the same place on a calculator that was never used, or was reset: two such calculators gave the same first simulation. The clock (TICKS) is added now, and they differ.

No limit or probability changed.

## For the book and the pages

- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ErrorRate.py`: 95 checks, 0 failed. The new checks fail on beta ver05.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge. 54 of them ended early, where the program asks the calculator's algebra (CAS), which the PC does not have.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". With 0 errors in 1 test and the prior Beta(1, 99) "95 %" can be read and "density" is not there; with Beta(1, 1) it is. Two factory-clean calculators gave 2,143 and 2,209 samples without an error; without the clock each one gave 2,123. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
