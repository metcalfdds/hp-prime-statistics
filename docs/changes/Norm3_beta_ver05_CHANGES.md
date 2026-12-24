# Norm3_beta_ver05: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `python3 verify/round133/build.py Norm3` builds this version from beta ver04.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Suppose test scores have mean 100 and standard deviation 15. Enter Norm3(100,15,115). What fraction of scores would exceed 115?"

The new first page of Help: "The red area gives the fraction of scores above 115 under this normal model. The blue area gives the fraction at or below 115. These fractions describe scores in the group, not the percentage of test questions one person answered correctly."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_Norm3.py`: 15 checks, 0 failed.
- `verify/standard/tests/test_Norm3.py`: 104 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
