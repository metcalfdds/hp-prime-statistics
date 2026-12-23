# SampDist_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_SampDist.py` builds this version from beta ver03.

## What changed

Under Compare sample sizes the three probabilities belong to the x that is shown (they belonged to the x before it was rounded); and with n = 1 the last picture says that the two curves are the same, where it spoke of a gray one that nobody could see.

## Checks

- `verify/standard/tests/test_SampDist.py`: 254 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
