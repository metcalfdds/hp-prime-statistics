# BurrLab_beta_ver10: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round133/build.py BurrLab` builds this version from beta ver09.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "How can a few unusually large measurements affect the shape of a distribution? Choose Explore the Burr XII. Change one shape setting and watch the right tail."

The new first page of Help: "The horizontal axis is the measurement. The tail beyond a cutoff represents the proportion of observations the model predicts above that value. A model prediction depends on the fitted distribution."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_BurrLab.py`: 19 checks, 0 failed.
- `verify/standard/tests/test_BurrLab.py`: 81 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
