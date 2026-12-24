# AnovaLab_beta_ver09: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round133/build.py AnovaLab` builds this version from beta ver08.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Which spray left the fewest insects per plot? Choose Load a preset, then Insect sprays (6). On the one-way ANOVA plot, compare counts for the six sprays."

The new first page of Help: "The overall F-test asks whether the population mean insect counts are equal across sprays. A small p-value indicates evidence of a difference somewhere. Use the pair comparisons to investigate which sprays differ."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_AnovaLab.py`: 20 checks, 0 failed.
- `verify/standard/tests/test_AnovaLab.py`: 98 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
