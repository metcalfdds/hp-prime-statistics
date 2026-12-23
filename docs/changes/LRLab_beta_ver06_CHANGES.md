# LRLab_beta_ver06: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round133/build.py LRLab` builds this version from beta ver05.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Which account better predicts the observed measurement? Drag the red line to choose a measurement and compare the two curves at that point."

The new first page of Help: "LR compares the evidence under the prosecution account with the evidence under the defense account. An LR of 5 means the observed evidence is five times as likely under the first account. It does not give the odds that the first account is true."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/standard/tests/test_LRLab.py`: 118 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
