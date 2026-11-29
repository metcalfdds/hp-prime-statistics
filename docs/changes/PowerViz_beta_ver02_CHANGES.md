# PowerViz_beta_ver02: changes (29 November 2026)

Round 29 of 29 November 2026, the message boxes. A message box on the HP Prime wraps its own words, shows five lines, and drops the rest without a mark (Lessons Learned v7zzg §3; `tools/msgbox_fit_v1.py`; fact 12 of `tools/prime_facts_v1.py`). Round 28 found this with DescribeLab, and round 29 looked at every box of the fleet. The box that PowerViz shows when it ends needed six lines with every test, and the Virtual Calculator showed it without its last words: "Exported: EP_PWR EP_NPG" stood on its fifth line, and "EP_ALPHA EP_DELTA EP_ZCRIT" were not on the screen (`verify/round29/vc_before/powerviz_exit_box.png`). A student who read that box was not told about three of the five numbers that PowerViz had just put into Home.

## What changed

1. **The box at the end is now two boxes** (lines 4226 to 4237). The first is the result in five lines, one item a line: the test and its sides ("2-Sample Means (z), 1-sided"); n and alpha ("n = 30 per group, α = 0.050"); the effect; d or h; the power and beta ("POWER = 0.3617   (β = 0.6383)"). Each of those lines fits one line of the box with the longest values a student can give: n = 5,000 per group, or n₁ = n₂ = 5,000, an effect of −20,000.0000, and a d of −2,000,000.000, which is the largest that PowerViz allows, because a mean is at most 10,000 and sigma at least a millionth of it. The second box says, in a whole sentence, "PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations.", and takes four lines.
2. **The old box needed six lines with every test, and seven with some.** Its last line, "Exported: EP_PWR EP_NPG EP_ALPHA EP_DELTA EP_ZCRIT", always took two lines of the box, and the line of n took two more in tests 2 and 5 as they open, and in test 3 with n₁ = n₂ = 5,000 (counted with the model in `verify/round29/verify_round29_boxes_v1.py`, T3c; the monkey's sweep of the old file found 84 different boxes of six or seven lines in 100 runs, `verify/round29/msgbox_sweep_three_225px.txt`).
3. **The header.** The title line (line 4) says `beta ver02`, and a new entry heads the history (lines 35 to 42). A comment beside the new boxes (lines 4226 to 4231) says why they are two.

No other line changed. The file has 4,240 lines (ver01 had 4,225).

## For the book

- No menu item moved, and no page of the program changed. Only the last box's words changed, and it is now two boxes: a student presses OK twice where it was once.
- Draft 129 of the book, the newest draft read in this session, quotes neither the old box nor the new ones. The newest draft was not at hand to check.

## Checks

- `verify/round29/verify_round29_boxes_v1.py` (one script for the round's four programs; its output is beside it). For PowerViz: T1 (only the box and comments changed, and `make_round29.py` writes the file byte for byte from ver01 on main), T2 (the label), T3 (each of the five tests ends with the two boxes, five lines and four, and each line of the result fits one line at its widest), T3b (the largest d a student can reach is 2,000,000: 84 cases at the edges of what pv_BadMsg takes), T3c (the old box, as above), T8 and T9 (the monkey: 300 runs, every one OK, and no box over five lines in the first 100), T10 (a run with nothing but Esc ends with no warning), T11 (the Virtual Calculator, below) and T12 (every box of the fleet at its widest).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round29/gate_PowerViz_beta_ver02.txt`): PASS, with the same tally as ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 29 Nov 2026: Program Catalog, Edit, Check at 09:23 under the name PowerViz_beta_ver02: "No errors in the program". That Checked file was collected before anything ran, and starter pack v31 holds it. Then each of the five tests was run from the catalog, its form taken with OK and its page left with Esc (`verify/round29/vc_after.py`; captures in `verify/round29/vc_after/`): each showed the result in five lines and then the sentence in four, nothing cut, and the lines are the ones the model gives the harness's text for the same keys (`verify/round29/vc_after_check.txt`).
- The tour of the first ver02 file, whose code is this file's line for line (a comment changed after it), is in `verify/round29/vc_after_earlier_files/`, with the same result.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes three minutes:

1. Send it with the Prime Loader (v2v), by the cable, or put `PowerViz_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `PowerViz_beta_ver02` is listed, and neither `PowerViz_beta_ver01` nor `PowerViz` (the Loader takes the older copies away; by hand, tap the name, More, Delete).
2. Run it, choose 2-Sample Means (z), tap OK on the form, and press Esc on the page.
3. The first box has five lines, ending with "POWER = ... (β = ...)". OK. The second box reads "PowerViz stored its results in Home as EP_PWR, EP_NPG, EP_ALPHA, EP_DELTA and EP_ZCRIT, for use in other calculations." in four lines, nothing cut. OK.
4. In Home, type EP_ZCRIT and Enter: it gives the critical value that the page showed.

## Unresolved

- Not yet on a G1 or a G2.
- A box's five lines and its width of 225 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
