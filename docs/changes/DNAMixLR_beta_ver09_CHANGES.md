# DNAMixLR_beta_ver09: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round133/build.py DNAMixLR` builds this version from beta ver08.

## What changed

A new page at the start gives a first activity; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Choose Load the worked example. What do the observed DNA alleles tell you about the two proposed sets of contributors? Compare the hypotheses before reading the LR."

The new first page of Help: "The likelihood ratio compares the probability of observing these alleles under the first contributor hypothesis with the probability under the second. An LR of 1 gives neither hypothesis an advantage. It is not a probability of guilt."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_DNAMixLR.py`: 18 checks, 0 failed.
- `verify/standard/tests/test_DNAMixLR.py`: 162 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
