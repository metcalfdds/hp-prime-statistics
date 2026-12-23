# BenfordLab_beta_ver05: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `python3 verify/round133/build.py BenfordLab` builds this version from beta ver04.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Which digit appears first in each check amount? Open the Arizona checks example and compare the observed first-digit counts with the Benford counts."

The new first page of Help: "Each check contributes one first nonzero digit. Compare the observed and expected counts for the same digit. A discrepancy is a reason to examine the records and the suitability of the model; it does not establish fraud."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_BenfordLab.py`: 17 checks, 0 failed.
- `verify/standard/tests/test_BenfordLab.py`: 117 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
