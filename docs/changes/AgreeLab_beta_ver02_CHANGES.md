# AgreeLab_beta_ver02: changes (29 November 2026)

Round 29 of 29 November 2026, the message boxes. A message box on the HP Prime wraps its own words, shows five lines, and drops the rest without a mark (Lessons Learned v7zzg §3; `tools/msgbox_fit_v1.py`; fact 12 of `tools/prime_facts_v1.py`). A tap on an ICC's row of AgreeLab's ICC page showed what that ICC measures and its F-test in one box. With Shrout and Fleiss's judges (the preset), the box for ICC(2,1) took five lines on the Virtual Calculator, its fourth line 225 pixels wide, the widest line yet seen whole (`verify/round29/vc_before/agreelab_icc21_box.png`). With a larger F the same box needs six lines, and the last words of the test would be lost: with F = 123.45 on 5 and 15 df, or F = 245.67 on 29 and 87 df, the sixth line is "0).", the end of "(H₀: ICC = 0).". ICC(3,1)'s box needs six only with a far larger F and more targets (F = 1,234,567.89 on 9,999 and 89,991 df). These are counted with the model (`verify/round29/verify_round29_boxes_v1.py`, T5b); the monkey's 100 runs of the old file met none of them (`verify/round29/msgbox_sweep_three_225px.txt`).

## What changed

1. **What the ICC measures and its F-test are two boxes now.** `ag_IWhat` (lines 2468 to 2480) returns the description alone, and a new routine, `ag_ITest` (lines 2482 to 2491, with a comment that says why), returns the F-test in a whole sentence: "The F-test of H₀: ICC = 0 gives F = 11.03 on 5 and 15 df, p = 0.0001."; for an ICC whose denominator is 0, "Here the ICC is undefined, because its denominator is 0."; and for an F that is infinite, "Here F is infinite, because its denominator, a mean square, is 0." The old box had the clipped forms "Here it is undefined (denominator 0)." and "F is infinite (its denominator MS is 0)." The tap on a row (line 2793) shows the two boxes one after the other. Each takes five lines at most, the F-test's sentence even with F = 1,234,567.89 on 9,999 and 89,991 df.
2. **The header.** The title line (line 17) says `beta ver02`, a new entry heads the history (lines 52 to 60), and the opening page shows "AgreeLab - beta ver02" (line 3052).

No other line changed. The file has 3,105 lines (ver01 had 3,088).

## For the book

- No menu item moved. A tap on an ICC's row now shows two boxes, and a student presses OK twice where it was once; the second box is the F-test as a sentence ("gives F = 11.03 on 5 and 15 df", where the old box had "F = 11.03 on 5, 15 df").
- The opening page shows "AgreeLab - beta ver02". A figure of that page would show the new version.
- Draft 129 of the book, the newest draft read in this session, quotes neither the old box nor the new ones. The newest draft was not at hand to check.

## Checks

- `verify/round29/verify_round29_boxes_v1.py` (one script for the round's four programs; its output is beside it). For AgreeLab: T1 (only the boxes, the opening page's version and comments changed, and `make_round29.py` writes the file byte for byte from ver01 on main), T2 (the label, and the opening page shows it), T5 (with the Shrout-Fleiss preset, a tap on each of the six ICC rows shows the two boxes, the description as before and the F-test's sentence, five lines at most, with the widest F and df and the two sentences for an undefined ICC and an infinite F), T5b (the old box, as above), T7 (the model gives the Virtual Calculator's count of lines for the old ICC(2,1) box), T8 and T9 (the monkey: 300 runs, every one OK, and no box over five lines among the 47 different boxes of the first 100), T10 (a run with nothing but Esc ends with no warning), T11 (the Virtual Calculator, below) and T12 (every box of the fleet at its widest, among them the note of a tap on a tile, which takes four lines at most).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round29/gate_AgreeLab_beta_ver02.txt`): PASS, with the same tally as ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 29 Nov 2026: Program Catalog, Edit, Check at 09:23 under the name AgreeLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran, and starter pack v31 holds it. Then Load a preset, Shrout-Fleiss: 4 judges, and a tap on each of the six ICC rows (`verify/round29/vc_after.py`; captures in `verify/round29/vc_after/`): each showed the description in two to four lines and then the F-test in two, nothing cut, and the lines are the ones the model gives the harness's text for the same keys (`verify/round29/vc_after_check.txt`).
- The tour of the first ver02 file, whose code is this file's line for line (a comment changed after it), is in `verify/round29/vc_after_earlier_files/`, with the same result.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes two minutes:

1. Send it with the Prime Loader (v2v), by the cable, or put `AgreeLab_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `AgreeLab_beta_ver02` is listed, and neither `AgreeLab_beta_ver01` nor `AgreeLab`.
2. Run it: the opening page says "AgreeLab - beta ver02". Enter, then Load a preset, then Shrout-Fleiss: 4 judges.
3. Tap the ICC(2,1) row. The first box ends "...a rater's offset counts as error." OK. The second reads "The F-test of H₀: ICC = 0 gives F = 11.03 on 5 and 15 df, p = 0.0001." OK.

## Unresolved

- Not yet on a G1 or a G2.
- A box's five lines and its width of 225 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
