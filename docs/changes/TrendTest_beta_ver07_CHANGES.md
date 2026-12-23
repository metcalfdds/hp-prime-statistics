# TrendTest_beta_ver07: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver06 still holds, except where a line here says otherwise. `python3 verify/round133/build.py TrendTest` builds this version from beta ver06.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Does the proportion with an outcome change across ordered exposure levels? Choose a built-in example. For each level, compare people with the outcome with everyone at that level."

The new first page of Help: "A larger case count may simply mean that a level contains more people. Compare the proportions across levels. The trend test evaluates an ordered change under its model."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/standard/tests/test_TrendTest.py`: 105 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
