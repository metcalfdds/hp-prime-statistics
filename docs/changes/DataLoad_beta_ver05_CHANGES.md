# DataLoad_beta_ver05: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `python3 verify/round133/build.py DataLoad` builds this version from beta ver04.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Have columns of data in matrix M1? Open Statistics 1Var once. Run DataLoad. Select M1 and Lists: D, then Columns. Check which lists will be replaced before you confirm."

The new first page of Help: "Columns sends the first column to D1, the second to D2, and so on. If a row holds one student's before and after scores, keep complete rows. Otherwise you can accidentally pair one student's first score with someone else's second score."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_DataLoad.py`: 19 checks, 0 failed.
- `verify/standard/tests/test_DataLoad.py`: 115 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
