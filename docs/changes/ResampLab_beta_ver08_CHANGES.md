# ResampLab_beta_ver08: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round133/build.py ResampLab` builds this version from beta ver07.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Could random reassignment of the photo labels produce this difference in mean prison sentences? Use the mock-jury example and tap Once, then x1000."

The new first page of Help: "Each shuffle makes a new difference between group means, measured in years. Compare those differences with the observed difference. This comparison shows how unusual the observed gap is if the labels have no effect."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_ResampLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_ResampLab.py`: 53 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
