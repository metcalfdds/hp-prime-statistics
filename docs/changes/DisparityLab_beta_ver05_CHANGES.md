# DisparityLab_beta_ver05: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver04 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 4 texts below changed. The page Method, Limits, and Sources names the version, and it names this one. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Exactly 80%, 2 SDs or 0.05 gives no flag for that check.  Near a` | `Exactly 80%, 2 SDs, or 0.05 gives no flag for that check.  Near a` |
| `ratio as a percent, gap in SDs, both p-values, flag count and` | `ratio as a percent, gap in SDs, both p-values, flag count, and` |
| `Tap Valid, Too far or Mix-up.` | `Tap Valid, Too far, or Mix-up.` |
| `forensic or legal use.` | `forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_DisparityLab.py`: 78 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver04 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver04 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
