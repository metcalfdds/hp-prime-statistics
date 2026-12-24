# TTestLabG_beta_ver06: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round133/build.py TTestLabG` builds this version from beta ver05.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Did birthdays in the two halves of the year receive different mean draft lottery numbers? Choose Example: draft lottery. Follow the five result screens."

The new first page of Help: "The difference uses the January-June mean minus the July-December mean. A positive difference means the first half drew larger numbers on average. Lower numbers placed men nearer the front of the draft order."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_TTestLabG.py`: 36 checks, 0 failed.
- `verify/standard/tests/test_TTestLabG.py`: 53 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
