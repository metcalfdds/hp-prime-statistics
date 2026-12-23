# StatDist_beta_ver07: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver06 still holds, except where a line here says otherwise. `python3 verify/round133/build.py StatDist` builds this version from beta ver06.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Choose a discrete distribution for counts. To find the probability of at least two events, choose the upper tail and use 1 as the cutoff. Which event counts are shaded?"

The new first page of Help: "The upper tail here means strictly greater than the cutoff. More than 1 event includes 2, 3, and every larger possible count. More than 2 events starts at 3. Read the shaded bars before reporting the probability."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_StatDist.py`: 44 checks, 0 failed.
- `verify/standard/tests/test_StatDist.py`: 314 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
