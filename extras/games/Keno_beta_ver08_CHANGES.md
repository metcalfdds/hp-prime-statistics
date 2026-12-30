# Keno_beta_ver08: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 3 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `lose 5, 10 or 5 cents on average.  At keno the house pays` | `lose 5, 10, or 5 cents on average.  At keno the house pays` |
| `4/9: The long run, the mean and the median` | `4/9: The long run, the mean, and the median` |
| `wheat or rice?  How do the hops taste?` | `wheat, or rice?  How do the hops taste?` |

## Checks

- `verify/round105/test/test_Keno.py`: 7 checks, 0 failed.
- `verify/standard/tests/test_Keno.py`: 106 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver07 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
