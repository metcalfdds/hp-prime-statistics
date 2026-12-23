# CheckLab_beta_ver03: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver02 still holds, except where a line here says otherwise. `verify/round127/fix_CheckLab.py` builds this version from beta ver02.

## What changed

A p-value that four decimals would show as 0.0500 has as many decimals as it takes to see on which side of 0.05 it lies ("0.05004"); and help page 3 names the magenta line, which is not the last one of the page.

## Checks

- `verify/standard/tests/test_CheckLab.py`: 240 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
