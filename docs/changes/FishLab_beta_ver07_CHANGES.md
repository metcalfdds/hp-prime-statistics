# FishLab_beta_ver07: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver06 still holds, except where a line here says otherwise. `python3 verify/round133/build.py FishLab` builds this version from beta ver06.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "How many fish live in this pond? Tap Net 1 to catch, tag and release 40 fish. Tap Net 2 to catch 40 fish again. How many fish in the second net already have a tag?"

The new first page of Help: "If 10 of the 40 fish in the second net have tags, about one fish in four appears tagged. You tagged 40 fish, so a rough estimate is 160 fish in the pond. The game also shows an estimate adjusted for small catches."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/standard/tests/test_FishLab.py`: 53 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
