# FinanceLab_beta_ver21: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver20 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 10 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `, so the signs of PV, PMT and FV do not fit one loan or savings plan.  Nothing was changed.` | `, so the signs of PV, PMT, and FV do not fit one loan or savings plan.  Nothing was changed.` |
| `PV, PMT and FV are all 0, so every rate balances them: type at least two of them first.  Nothing was changed.` | `PV, PMT, and FV are all 0, so every rate balances them: type at least two of them first.  Nothing was changed.` |
| `PV, PMT and FV all have one sign, so no rate balances them: one of them needs the other sign (the 12C's Error 5).  Nothing was changed.` | `PV, PMT, and FV all have one sign, so no rate balances them: one of them needs the other sign (the 12C's Error 5).  Nothing was changed.` |
| `If PV, PMT and FV all have one sign, no interest rate can` | `If PV, PMT, and FV all have one sign, no interest rate can` |
| `FinanceLab help 4/6: n, End and Begin` | `FinanceLab help 4/6: n, End, and Begin` |
| `manuals, the 12c guide and the HP 10bII+ guide.` | `manuals, the 12c guide, and the HP 10bII+ guide.` |
| `the years take 5, 4, 3, 2 and 1 fifteenths of BASIS - SALV,` | `the years take 5, 4, 3, 2, and 1 fifteenths of BASIS - SALV,` |
| `12c guide, the 17BII, 19BII and 10bII+ manuals.` | `12c guide, the 17BII, 19BII, and 10bII+ manuals.` |
| `fit: no M, B or CORR` | `fit: no M, B, or CORR` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |

## Checks

- `verify/round105/test/test_FinanceLab.py`: 32 checks, 0 failed.
- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver20 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver20 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
