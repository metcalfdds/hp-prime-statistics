# FDAES_beta_ver07: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver06 still holds, except where a line here says otherwise. `python3 verify/round133/build.py FDAES` builds this version from beta ver06.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "What ages occur in the reference data for a given stage of tooth development? Use the setup choices for the reference example before selecting tooth stages."

The new first page of Help: "Read ages in years. Keep the reference group and method beside the estimate. People at the same stage can have different ages. The result cannot establish an individual's exact age or decide whether that person has reached a legal age."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_FDAES.py`: 33 checks, 0 failed.
- `verify/standard/tests/test_FDAES.py`: 105 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
