# OCLab_beta_ver06: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round133/build.py OCLab` builds this version from beta ver05.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "How often will a test miss a change in the population mean? Drag the marker to a true mean and compare the curves for the sample sizes shown."

The new first page of Help: "At that mean, the OC curve gives the probability of failing to reject the null hypothesis. When the null is false, the complementary probability is power: the probability that the test detects that difference."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/standard/tests/test_OCLab.py`: 139 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
