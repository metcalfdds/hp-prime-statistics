# DesignChooser_beta_ver04: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `python3 verify/round133/build.py DesignChooser` builds this version from beta ver03.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "What kind of study could answer your research question? Choose the answer that describes your study at each step. Read the design at the end of the path."

The new first page of Help: "The suggested design follows from the answers you gave. Read its strength and limitation. Identify what you would measure, whom you would compare, and which other explanations the design would leave open."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/standard/tests/test_DesignChooser.py`: 25 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
