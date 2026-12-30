# DescribeLab_beta_ver08: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver07 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 7 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `class, a row of the statistics or the ogive's percent.` | `class, a row of the statistics, or the ogive's percent.` |
| `the ogive, Help and Quit.  Press Esc to leave DescribeLab.` | `the ogive, Help, and Quit.  Press Esc to leave DescribeLab.` |
| `14.5 = 3.  Data in steps of 0.1, 0.01, 0.001 or` | `14.5 = 3.  Data in steps of 0.1, 0.01, 0.001, or` |
| `6 and 8 times a power of ten.  + and` | `6, and 8 times a power of ten.  + and` |
| `Cum % and %, so a class's name and f always stay.` | `Cum %, and %, so a class's name and f always stay.` |
| `followed for a year (Rossi, Berk and Lenihan 1980): their` | `followed for a year (Rossi, Berk, and Lenihan 1980): their` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/standard/tests/test_DescribeLab.py`: 90 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver07 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver07 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
