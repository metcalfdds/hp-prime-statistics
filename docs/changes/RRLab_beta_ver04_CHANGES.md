# RRLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_RRLab.py` builds this version from beta ver03.

## What changed

With a true proportion of 100% the page said "about 100% have the trait" and, below it, "Nobody can tell why a person said yes". It now says that a yes hides nothing when all have the trait. With seed 0 the note no longer speaks of a new seed.

## Checks

- `verify/standard/tests/test_RRLab.py`: 28 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
