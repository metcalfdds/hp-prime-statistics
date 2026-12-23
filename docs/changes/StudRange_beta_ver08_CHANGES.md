# StudRange_beta_ver08: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round133/build.py StudRange` builds this version from beta ver07.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "How far apart must two group means be in a Tukey comparison? Choose Tukey HSD calculator and enter the requested group and error information."

The new first page of Help: "HSD is a threshold in the units of the outcome. Compare the absolute difference between the two group means with that threshold, using the significance level and group information you entered."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_StudRange.py`: 27 checks, 0 failed.
- `verify/standard/tests/test_StudRange.py`: 261 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
