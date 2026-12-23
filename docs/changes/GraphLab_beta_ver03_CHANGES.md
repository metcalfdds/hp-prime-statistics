# GraphLab_beta_ver03: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver02 still holds, except where a line here says otherwise. `verify/round127/fix_GraphLab.py` builds this version from beta ver02.

## What changed

Right after Worst or Honest the note took the place of the sentence that says what the axis does to the bars. The note says both now.

## Checks

- `verify/standard/tests/test_GraphLab.py`: 24 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
