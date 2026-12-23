# CICatcher_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_CICatcher.py` builds this version from beta ver03.

## What changed

For a proportion the line under the chart says what each of the three intervals does with the level (Wald often catches fewer, Exact never fewer, Wilson about so many on average); with a large n the tiles for yes and no can be told apart; a line that just misses has as many decimals as it takes to see it; and help page 4 no longer tears "87.6 %" apart.

## Checks

- `verify/standard/tests/test_CICatcher.py`: 108 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
