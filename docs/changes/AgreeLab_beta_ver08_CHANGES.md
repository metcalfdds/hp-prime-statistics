# AgreeLab_beta_ver08: changes (23 December 2026)

Round 138: a short form that round 135 found too late. Everything in the note of beta ver07 still holds, except where a line here says otherwise. `python3 verify/round138/build.py AgreeLab` builds this version from beta ver07.

## Why

Round 135 read every screen of Volumes I to III for words that a program uses and never says in full, and put them into 27 programs. Five more places were found after its downloads were built, and this is one of them. "ANOVA" stood once, under the picture of the intraclass correlations, and was never said in words. The two lines there now read "...; mean squares (MS): targets ...," and "raters ..., error ... (two-way analysis of variance)".

## What changed

| Line | It read | It now reads | Measured |
|---|---|---|---|
| 2597 | `" raters; MS: targets " + ag_Gn(agMS(1)) + ",", 4, 166,` | `" raters; mean squares (MS): targets " + ag_Gn(agMS(1)) + ",", 4, 166,` | drawn in the small font: 301 pixels at the longest (`n = 100 targets, k = 10 raters; mean squares (MS): targets 123.45,`), of 312 |
| 2598 | `" (MS = mean square, two-way ANOVA)", 4, 178,` | `" (two-way analysis of variance)", 4, 178,` | drawn in the small font: 268 pixels at the longest (`raters 123.45, error 123.45 (two-way analysis of variance)`), of 312 |

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_AgreeLab.py`: 141 checks, 0 failed. It opens the intraclass correlations page and finds the line "raters ..., error ... (two-way analysis of variance)" with the numbers worked out again.
- Every saved test: 125 tests, 11,489 checks, 0 failed (`verify/round138/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver07 (`verify/round138/static_checks_output.txt`).
- The Virtual Calculator: Check, and the intraclass correlations page with its two changed lines (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
