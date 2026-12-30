# BurrLab_beta_ver13: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver12 still holds, except where a line here says otherwise.

## Why

Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

## What changed

In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks. The 8 texts below changed. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `Rossi, Berk & Lenihan (1980) via Allison (1995) / R carData (rossi.csv),` | `Rossi, Berk, & Lenihan (1980) via Allison (1995) / R carData (rossi.csv),` |
| `program IX-1, page 2: 34, 60, 75, 95, 119 and 158 hours` | `program IX-1, page 2: 34, 60, 75, 95, 119, and 158 hours` |
| `): the tail is not a power law. Compare the AIC table. Explore, Rare and the CAS page show its Weibull-equivalent at K = 50.` | `): the tail is not a power law. Compare the AIC table. Explore, Rare, and the CAS page show its Weibull-equivalent at K = 50.` |
| `Explore: the buttons choose C, K, S or x` | `Explore: the buttons choose C, K, S, or x` |
| `Fit: maximum likelihood (a profile Nelder-Mead over C and S with K solved exactly), SEs from the observed information, then lognormal, Weibull, gamma, exponential and Lomax by their own MLEs, compared by AIC. If the best fit is at the Weibull or Pareto limit, the fit is named that.` | `Fit: maximum likelihood (a profile Nelder-Mead over C and S with K solved exactly), SEs from the observed information, then lognormal, Weibull, gamma, exponential, and Lomax by their own MLEs, compared by AIC. If the best fit is at the Weibull or Pareto limit, the fit is named that.` |
| `The arrow keys, + and − change the numbers, 0 picks the next one, Enter opens the menu, and Esc goes back. On Quit, Home has C, K, S, ln L and AIC in BU_C, BU_K, BU_S, BU_LL, BU_AIC.` | `The arrow keys, + and − change the numbers, 0 picks the next one, Enter opens the menu, and Esc goes back. On Quit, Home has C, K, S, ln L, and AIC in BU_C, BU_K, BU_S, BU_LL, BU_AIC.` |
| `DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use.` | `DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical, or legal use.` |
| `Teaching aid only. Not validated for clinical, forensic or legal use. Do not rely on its results for legal purposes.` | `Teaching aid only. Not validated for clinical, forensic, or legal use. Do not rely on its results for legal purposes.` |

## Checks

- `verify/round105/test/test_BurrLab.py`: 19 checks, 0 failed.
- `verify/standard/tests/test_BurrLab.py`: 81 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round150/all_tests_output.txt`).
- `verify/round150/build.py` measured every changed line in the calculator's letter widths: each fits its place.
- The gate, the case scan, and the screen-text check give this file what they gave beta ver12 (`verify/round150/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver12 end every session the same way (`verify/round150/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first screen after Run was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.
