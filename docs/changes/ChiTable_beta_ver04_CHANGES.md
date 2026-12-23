# ChiTable_beta_ver04: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `verify/round127/fix_ChiTable.py` builds this version from beta ver03.

## What changed

A negative ad - bc is written in brackets before it is squared; page 3 calls V large "in this sample" when the test does not reject, as page 5 does; the page with a tenth of the data no longer speaks of the same percentages when rounding has changed them; and a line of help page 8 lost its full stop at the edge.

## Checks

- `verify/standard/tests/test_ChiTable.py`: 105 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
