# FinanceLab_beta_ver18: changes (23 December 2026)

Round 138: a short form that round 135 found too late. Everything in the note of beta ver17 still holds, except where a line here says otherwise. `python3 verify/round138/build.py FinanceLab` builds this version from beta ver17.

## Why

Round 135 read every screen of Volumes I to III for words that a program uses and never says in full, and put them into 27 programs. Five more places were found after its downloads were built, and this is one of them. "CORR" stands in ten places of the forecasting pages (it is the name of the key on the HP 19BII), and no page said what it is. The first Help page of forecasting now reads "CORR, the correlation coefficient, describes the fitted relationship on the model's scale."; the five lines of that paragraph were set again to make room, and no other word of them changed.

## What changed

| Line | It read | It now reads | Measured |
|---|---|---|---|
| 5718 | `fyLn("a chosen number of minutes. CORR describes the fitted", 56, fyBLK);` | `fyLn("a chosen number of minutes. CORR, the correlation coefficient,", 56, fyBLK);` | drawn in the small font: 289 pixels at the longest (`a chosen number of minutes. CORR, the correlation coefficient,`), of 296 |
| 5719 | `fyLn("relationship on the model's scale. Two distinct pairs can fall", 69, fyBLK);` | `fyLn("describes the fitted relationship on the model's scale. Two", 69, fyBLK);` | drawn in the small font: 267 pixels at the longest (`describes the fitted relationship on the model's scale. Two`), of 296 |
| 5720 | `fyLn("exactly on a line all by themselves. A perfect fit to two points", 82, fyBLK);` | `fyLn("distinct pairs can fall exactly on a line all by themselves. A", 82, fyBLK);` | drawn in the small font: 267 pixels at the longest (`distinct pairs can fall exactly on a line all by themselves. A`), of 296 |
| 5721 | `fyLn("tells you little about the next week. A ? marks a value the", 95, fyBLK);` | `fyLn("perfect fit to two points tells you little about the next week.", 95, fyBLK);` | drawn in the small font: 267 pixels at the longest (`perfect fit to two points tells you little about the next week.`), of 296 |
| 5722 | `fyLn("calculator cannot resolve.", 108, fyBLK);` | `fyLn("A ? marks a value the calculator cannot resolve.", 108, fyBLK);` | drawn in the small font: 217 pixels at the longest (`A ? marks a value the calculator cannot resolve.`), of 296 |

No calculation, key or other page was changed.

## Checks

- `verify/round105/test/test_FinanceLab.py`: 32 checks, 0 failed.
- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed. It opens Forecasting's Help and finds the sentence "CORR, the correlation coefficient, describes the fitted relationship on the model's scale."
- Every saved test: 125 tests, 11,489 checks, 0 failed (`verify/round138/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver17 (`verify/round138/static_checks_output.txt`).
- The Virtual Calculator: Check, and Forecasting's Help page 1/2 with its changed paragraph (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
