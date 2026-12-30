# PowerViz_beta_ver09: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver08 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 11 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `means, SDs and n's, so it cannot work out that` | `means, SDs, and n's, so it cannot work out that` |
| `(Delacre, Lakens & Leys 2017).` | `(Delacre, Lakens, & Leys 2017).` |
| `Both groups have no spread (every value the same): no t-test, no Levene's test and no d.` | `Both groups have no spread (every value the same): no t-test, no Levene's test, and no d.` |
| `Menu has the effect-size view, the n formula, a test and help.` | `Menu has the effect-size view, the n formula, a test, and help.` |
| `Tap the number after μ, p, d or h to type another effect.` | `Tap the number after μ, p, d, or h to type another effect.` |
| `box shows n, μ and σ for each group` | `box shows n, μ, and σ for each group` |
| `The arrow keys, a drag and Pow-n change n₁; n₂ keeps the ratio` | `The arrow keys, a drag, and Pow-n change n₁; n₂ keeps the ratio` |
| `PowerViz has means, SDs and n.` | `PowerViz has means, SDs, and n.` |
| `Levene's test, the pooled and Welch t-tests and Cohen's d for` | `Levene's test, the pooled and Welch t-tests, and Cohen's d for` |
| `Teaching aid only. Not validated for clinical, forensic or legal use.` | `Teaching aid only. Not validated for clinical, forensic, or legal use.` |
| `PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations.` | `PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA, and EP_ZCRIT, for use in other calculations.` |

## Checks

- `verify/standard/tests/test_PowerViz.py`: 111 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver08 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver08 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
