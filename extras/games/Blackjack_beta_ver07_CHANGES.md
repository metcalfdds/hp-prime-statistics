# Blackjack_beta_ver07: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 7 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Your turn: tap Hit, Stand or Double.` | `Your turn: tap Hit, Stand, or Double.` |
| `2 to 10 count their number, J, Q and K count 10, and an ace` | `2 to 10 count their number, J, Q, and K count 10, and an ace` |
| `in a full deck, every time), and no splitting, surrender` | `in a full deck, every time), and no splitting, surrender,` |
| `lose 5, 10 or 5 cents on average.  At blackjack the house` | `lose 5, 10, or 5 cents on average.  At blackjack the house` |
| `Ground, Roger Baldwin, Wilbert Cantey, Herbert Maisel and` | `Ground, Roger Baldwin, Wilbert Cantey, Herbert Maisel, and` |
| `wheat or rice?  How do the hops taste?` | `wheat, or rice?  How do the hops taste?` |
| `Finish this hand first: tap Hit, Stand or Double.` | `Finish this hand first: tap Hit, Stand, or Double.` |

## Checks

- `verify/round105/test/test_Blackjack.py`: 4 checks, 0 failed.
- `verify/standard/tests/test_Blackjack.py`: 103 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver06 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
