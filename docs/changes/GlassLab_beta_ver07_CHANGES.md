# GlassLab_beta_ver07: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver06 still holds, except where a line here says otherwise. `python3 verify/round133/build.py GlassLab` builds this version from beta ver06.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "How closely do measurements of two glass samples agree? Use the example fragments. Compare the match-interval result with the likelihood ratio."

The new first page of Help: "A match interval asks whether a measurement falls inside a chosen range. The likelihood ratio compares support for a common source versus different sources. An interval match alone does not identify a particular window."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/standard/tests/test_GlassLab.py`: 178 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
