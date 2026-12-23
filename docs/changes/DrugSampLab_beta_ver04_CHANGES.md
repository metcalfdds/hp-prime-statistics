# DrugSampLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_DrugSampLab.py` builds this version from beta ver03.

## What changed

The green line of the Tables page says "N = 1,000 needs 28" (it read "N = 1,000 28", like one number); the Weight page names the orange bar and the red line only when they are drawn; a posterior with a comma for thousands reads "Beta(6,753 and 3)"; and help page 3 says "Bayesian page" where it said "this page". And when every bar of the hypergeometric plot lies far out in the tail, the plot says so; its axis had labels of 200 zeros, cut at the edge.

## Checks

- `verify/standard/tests/test_DrugSampLab.py`: 152 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
