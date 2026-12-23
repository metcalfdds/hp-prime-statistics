# BayesTree_beta_ver08: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round133/build.py BayesTree` builds this version from beta ver07.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Among people who test positive, how many actually have the condition? Open Values, use the example settings, and follow the positive branches."

The new first page of Help: "Start with everyone who tested positive. Divide the number who have the condition and tested positive by the total number who tested positive. For the example with 90 true positives and 45 false positives, that is 90 out of 135."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_BayesTree.py`: 25 checks, 0 failed.
- `verify/standard/tests/test_BayesTree.py`: 185 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
