# RankLab_beta_ver09: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round133/build.py RankLab` builds this version from beta ver08.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Did cross-fertilized plants grow taller than their paired comparisons? Load Darwin's plant example. Inspect the difference within each pair before reading the rank test."

The new first page of Help: "Each dot represents one pair of plants. The signed-rank test uses the direction of the height difference and the rank of its absolute size. A p-value describes evidence under the null hypothesis, not the size of the height difference."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_RankLab.py`: 16 checks, 0 failed.
- `verify/standard/tests/test_RankLab.py`: 65 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
