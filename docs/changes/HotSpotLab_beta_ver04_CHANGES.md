# HotSpotLab_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_HotSpotLab.py` builds this version from beta ver03.

## What changed

"The red square is the busiest one" was not true when several squares shared the highest count, which happens in two random maps of five. All of them now have the red edge, and the line says how many. With seed 0 the note no longer speaks of a new seed.

## Checks

- `verify/standard/tests/test_HotSpotLab.py`: 29 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
