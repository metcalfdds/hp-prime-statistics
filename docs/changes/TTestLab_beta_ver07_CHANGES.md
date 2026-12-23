# TTestLab_beta_ver07: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver06 still holds, except where a line here says otherwise. `python3 verify/round133/build.py TTestLab` builds this version from beta ver06.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Do the two example groups differ in mean age at arrest? Choose Example: age at arrest. Follow the hypotheses, degrees of freedom, cutoff, statistic and conclusion."

The new first page of Help: "Read the difference in the order the groups appear. The sign tells you which group's mean age is higher. The p-value asks how unusual that difference would be under the equal-means model."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_TTestLab.py`: 40 checks, 0 failed.
- `verify/standard/tests/test_TTestLab.py`: 52 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
