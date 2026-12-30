# DrugSampLab_beta_ver08: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 5 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Type n, mean and SD` | `Type n, mean, and SD` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |
| `= 0.90, c = 0.95 and no negatives is` | `= 0.90, c = 0.95, and no negatives is` |
| `Weight (section 7): set N = 100, then type n = 23, mean 0.265 g` | `Weight (section 7): set N = 100, then type n = 23, mean 0.265 g,` |
| `(Bayes), EX_TOT and EX_TLB (total weight and its lower bound).` | `(Bayes), EX_TOT, and EX_TLB (total weight and its lower bound).` |

## Checks

- `verify/standard/tests/test_DrugSampLab.py`: 152 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver07 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
