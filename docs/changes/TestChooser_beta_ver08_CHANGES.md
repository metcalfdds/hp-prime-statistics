# TestChooser_beta_ver08: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round133/build.py TestChooser` builds this version from beta ver07.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Which test fits your study? Start with what you recorded for each person, then say whether the observations come from separate groups or the same people measured again."

The new first page of Help: "The suggested test follows from the outcome type and study design you chose. Check its assumptions and identify the quantity it compares before using it on your own data."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_TestChooser.py`: 17 checks, 0 failed.
- `verify/standard/tests/test_TestChooser.py`: 53 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
