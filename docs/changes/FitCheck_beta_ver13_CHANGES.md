# FitCheck_beta_ver13: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver12 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 12 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `(n) + 1 of them (Sturges), 1, 2 or 5 times a power of ten wide, labeled by their midpoints; the end cells are open.` | `(n) + 1 of them (Sturges), 1, 2, or 5 times a power of ten wide, labeled by their midpoints; the end cells are open.` |
| `and D for n =` | `, and D for n =` |
| `and D assume distinct raw values; thousands of ties break` | `, and D assume distinct raw values; thousands of ties break` |
| `Days in 1991 with 0, 1, 2 and 3 homicides in Richmond, Va: 268, 79, 17, 1 (365 days, 116 homicides).` | `Days in 1991 with 0, 1, 2, and 3 homicides in Richmond, Va: 268, 79, 17, 1 (365 days, 116 homicides).` |
| `Rossi, Berk & Lenihan (1980) Money, Work, and Crime; via Allison (1995) / R carData` | `Rossi, Berk, & Lenihan (1980) Money, Work, and Crime; via Allison (1995) / R carData` |
| `Illustrative numbers: 100 groups of 4 trials; 6, 27, 42, 20 and 5 groups had 0, 1, 2, 3 and 4 successes.` | `Illustrative numbers: 100 groups of 4 trials; 6, 27, 42, 20, and 5 groups had 0, 1, 2, 3, and 4 successes.` |
| `).  Tap a bar, a row or a point to read it.  The left and right arrow keys move` | `).  Tap a bar, a row, or a point to read it.  The left and right arrow keys move` |
| `FitCheck does on the Prime what Triola's TI-83/84 goodness-of-fit and normality programs do (X2GOF, GOFPOISS, GOFBIN, GOFNORML, X2NORM2, KOLSMIR, CVMTEST1, NMLPROB, BENFORD and others).` | `FitCheck does on the Prime what Triola's TI-83/84 goodness-of-fit and normality programs do (X2GOF, GOFPOISS, GOFBIN, GOFNORML, X2NORM2, KOLSMIR, CVMTEST1, NMLPROB, BENFORD, and others).` |
| `DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes.` | `DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical, or legal use; do not rely on its results for legal purposes.` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |
| `Load a sample first: the Normality item, a preset (Rossi, crimtab) or your values in D1.` | `Load a sample first: the Normality item, a preset (Rossi, crimtab), or your values in D1.` |
| `Type x, n and p` | `Type x, n, and p` |

## Checks

- `verify/round105/test/test_FitCheck.py`: 30 checks, 0 failed.
- `verify/standard/tests/test_FitCheck.py`: 300 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver12 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver12 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
