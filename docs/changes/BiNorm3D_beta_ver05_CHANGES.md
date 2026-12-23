# BiNorm3D_beta_ver05: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver04 still holds, except where a line here says otherwise. `verify/round127/fix_BiNorm3D.py` builds this version from beta ver04.

## What changed

The sentence under the slice left the signs out: with a negative rho it said "average y only 1.13" under a top at y = -1.13. It now gives both numbers with their signs. And a line of help page 3 lost its full stop at the edge.

## Checks

- `verify/standard/tests/test_BiNorm3D.py`: 154 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
