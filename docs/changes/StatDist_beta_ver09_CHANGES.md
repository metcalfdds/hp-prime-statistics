# StatDist_beta_ver09: changes (23 December 2026)

Round 138: a short form that round 135 found too late. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round138/build.py StatDist` builds this version from beta ver08.

## Why

Round 135 read every screen of Volumes I to III for words that a program uses and never says in full, and put them into 27 programs. Five more places were found after its downloads were built, and this is one of them. "sd" stood in eight places and was never said in words. Each now reads "std dev", the form's own word ("Std Dev"): the help lines of two Between forms, the two labels and the two forms of the log-normal, the two help lines of the Maxwell, the line under the picture and the line of the Numbers page.

## What changed

| Line | It read | It now reads | Measured |
|---|---|---|---|
| 2419 | `"Lower ≥ 0 (default = mean - sd)", "Upper (default = mean + sd)"` | `"Lower ≥ 0 (default = mean - std dev)", "Upper (default = mean + std dev)"` | the help line at the foot of a form: 36 characters at the longest, of 44 |
| 2421 | `"Lower ≥ 0 (default = mean - sd)", "Upper ≤ 1 (default = mean + sd)"` | `"Lower ≥ 0 (default = mean - std dev)", "Upper ≤ 1 (default = mean + std dev)"` | the help line at the foot of a form: 36 characters at the longest, of 44 |
| 2807 | `{"μ (log-mean):", "σ (log-sd):"},` | `{"μ (log-mean):", "σ (log std dev):"},` | the label of a field of a form: 93 pixels, of the 98 a form shows |
| 2812 | `{"μ (log-mean):", "σ (log-sd):", "X value:"},` | `{"μ (log-mean):", "σ (log std dev):", "X value:"},` | the label of a field of a form: 93 pixels, of the 98 a form shows |
| 3200 | `{"Scale (a):"}, {"Up to 1,000 (the sd of each axis)"}, {1});` | `{"Scale (a):"}, {"Up to 1,000 (the std dev of each axis)"}, {1});` | the help line at the foot of a form: 38 characters at the longest, of 44 |
| 3204 | `{"Scale (a):", "X value:"}, {"Up to 1,000 (the sd of each axis)", "0 to 10,000"},` | `{"Scale (a):", "X value:"}, {"Up to 1,000 (the std dev of each axis)", "0 to 10,000"},` | the help line at the foot of a form: 38 characters at the longest, of 44 |
| 4002 | `+ ", sd" + st_Cm(st_Eq(pnSd)), G1, 6, 167, 1, stGRN, 308);` | `+ ", std dev" + st_Cm(st_Eq(pnSd)), G1, 6, 167, 1, stGRN, 308);` | drawn in the small font: 214 pixels at the longest (`mean = 1,234,567.89, std dev = 1,234,567.89`), of 308 |
| 4447 | `"mean" + st_Eq(nuM) + ",  sd" + st_Eq(nuSd),` | `"mean" + st_Eq(nuM) + ",  std dev" + st_Eq(nuSd),` | not a text of its own: it goes with the line above |

No calculation, key or other page was changed.

## Checks

- `verify/round105/test/test_StatDist.py`: 44 checks, 0 failed.
- `verify/standard/tests/test_StatDist.py`: 315 checks, 0 failed. It opens every form of the 27 distributions and finds "sd" in none; it finds "σ (log std dev):" in the log-normal's form and "the std dev of each axis" in the Maxwell's; and it reads the number after "std dev" under each picture and on each Numbers page and compares it with the distribution's own.
- Every saved test: 125 tests, 11,489 checks, 0 failed (`verify/round138/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round138/static_checks_output.txt`).
- The Virtual Calculator: Check, and the pages with the changed words: the log-normal form, the line under its plot, the Numbers page, the Between forms of Beta and Gompertz, and the Maxwell form (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
