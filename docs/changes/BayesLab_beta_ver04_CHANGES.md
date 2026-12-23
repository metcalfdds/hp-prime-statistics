# BayesLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_BayesLab.py` builds this version from beta ver03.

## What changed

While cases were added one at a time, which is what the opening page asks for, the sentence that says what the picture means never showed. It now stands there after each case: "+1 success: with 95% probability p is ... to ... (shaded)."

## Checks

- `verify/standard/tests/test_BayesLab.py`: 109 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
