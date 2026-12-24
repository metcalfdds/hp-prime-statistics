# BayesTree_beta_ver10: changes (23 December 2026)

Round 138: a short form that round 135 found too late. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round138/build.py BayesTree` builds this version from beta ver09.

## Why

Round 135 read every screen of Volumes I to III for words that a program uses and never says in full, and put them into 27 programs. Five more places were found after its downloads were built, and this is one of them. The axes of the ROC picture read "TPR" and "FPR (1-spec)", and neither was said in words. The picture now says "True positive rate (sens)" above the top of its upright axis, to the right of the 1.0 that stands there, and "False positive rate (1 - spec)" under the level one; the line with d' and AUC moved to the right to make room.

## What changed

| Line | It read | It now reads | Measured |
|---|---|---|---|
| 2122 | `TEXTOUT_P("d'" + bt_Eq(bt_Cm(bt_fmtp(dp,3))) + ",  AUC" + bt_Eq(bt_Cm(bt_fmtp(auc,3))), G1, 84, 19, 1, RGB(200,0,200));` | `TEXTOUT_P("d'" + bt_Eq(bt_Cm(bt_fmtp(dp,3))) + ",  AUC" + bt_Eq(bt_Cm(bt_fmtp(auc,3))), G1, 184, 19, 1, RGB(200,0,200));` | drawn in the small font: 121 pixels at the longest (`d' = -6.180,  AUC < 0.001`), of 132 |
| 2164 | `TEXTOUT_P("FPR (1-spec)", G1, 140, 212, 1, RGB(255,0,0));` | `TEXTOUT_P("False positive rate (1 - spec)", G1, 100, 212, 1, RGB(255,0,0));` | drawn in the small font: 130 pixels at the longest (`False positive rate (1 - spec)`), of 216 |
| 2165 | `TEXTOUT_P("TPR", G1, 8, 108, 1, RGB(0,140,60));` | `TEXTOUT_P("True positive rate (sens)", G1, 44, 19, 1, RGB(0,140,60));` | drawn in the small font: 109 pixels at the longest (`True positive rate (sens)`), of 136 |

No calculation, key or other page was changed.

## Checks

- `verify/round105/test/test_BayesTree.py`: 25 checks, 0 failed.
- `verify/standard/tests/test_BayesTree.py`: 187 checks, 0 failed. It finds both names on the ROC picture and neither "TPR" nor "FPR"; and it draws the picture with ordinary numbers and with three sets of extreme ones and finds no text lying on another, with the name of the upright axis at its place.
- Every saved test: 125 tests, 11,489 checks, 0 failed (`verify/round138/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver09 (`verify/round138/static_checks_output.txt`).
- The Virtual Calculator: Check, and the ROC picture with its two axis names, at the start and with the marker moved 22 steps (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
