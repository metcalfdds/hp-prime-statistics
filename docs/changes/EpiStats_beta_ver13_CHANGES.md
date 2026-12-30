# EpiStats_beta_ver13: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver12 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 9 texts below changed. One line of a Help page also has the word "and" in it now ("..., and Yule's Q and Y"), because the list had none before its last part. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |
| `says by how much: the risk ratio, the odds ratio and the` | `says by how much: the risk ratio, the odds ratio, and the` |
| `page 11: P(E₁) = 0.95, P(A/E₁) = 0.005, P(E₂) = 0.05 and` | `page 11: P(E₁) = 0.95, P(A/E₁) = 0.005, P(E₂) = 0.05, and` |
| `Read E₂ as a disease, E₁ as no disease and A as a positive` | `Read E₂ as a disease, E₁ as no disease, and A as a positive` |
| `Tap a tile to see its O (observed), E (expected) and row %.` | `Tap a tile to see its O (observed), E (expected), and row %.` |
| `a, b, c and d to type its count, and then tap Run. Keep` | `a, b, c, and d to type its count, and then tap Run. Keep` |
| `Ratio or Risk Difference row to` | `Ratio, or Risk Difference row to` |
| `Tap a tile for its O, E and row %.` | `Tap a tile for its O, E, and row %.` |
| `kappa, McNemar (b vs c only), Yule's Q and Y.` | `kappa, McNemar (b vs c only), and Yule's Q and Y.` |

## Checks

- `verify/round105/test/test_EpiStats.py`: 43 checks, 0 failed.
- `verify/standard/tests/test_EpiStats.py`: 74 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver12 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver12 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
