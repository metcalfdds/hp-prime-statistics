# TrendTest_beta_ver02: changes (30 November 2026)

Round 39 of 30 November 2026, the lines that programs return to the Program Catalog. When a program is run from the Program Catalog, the calculator shows the line that the program returns at its end in a box. The box shows the program's name as the catalog lists it, with its label (`TrendTest_beta_ver02`), and then the line in quotation marks; it wraps the words at the spaces at about 179 pixels of its 14-pixel font, shows five lines, and drops the rest without a mark (round 38 measured the box on twelve returned boxes; `tools/msgbox_fit_v1.py`, `returned_lines()`). Round 38's sweep of every line that the fleet returns in the harness (`verify/round38/returned_sweep.py`) found that TrendTest's line could take six lines.

TrendTest's line gives the chi-square for linear trend with its p-value, Pearson's chi-square, and a note when the scores are not the ones entered (1,2,3... or midranks) and when the counts were edited on the plot. With both notes the line took six lines of the box, and "edited" was lost. For the snoring example with the scores 1,2,3... and the first level's count raised from 24 to 31 on the plot, beta ver01's line was "TrendTest: χ² trend = 60.0302 (1 df), p < 0.0001; Pearson χ² = 60.5978 (3 df); scores 1,2,3...; counts edited" (`verify/round39/vc_returned_dry_output.txt`).

## What changed

1. **The line returned at Quit** (lines 2313 to 2323, with a comment that says why). The line keeps its form when there is no note. With a note about the scores or the counts, it leaves the trend's degrees of freedom out and leaves Pearson's chi-square to TR_X2 in Home: "TrendTest: χ² trend = 60.0302, p < 0.0001; scores 1,2,3...; counts edited; Pearson χ² in TR_X2", which takes five lines at most with the largest numbers that TrendTest allows (a level's total is at most 99,999). The trend's chi-square always has 1 degree of freedom, which the page of results says ("Trend (1 df)").
2. **The header.** The title line (line 4) says `beta ver02`, and a new entry heads the history (lines 32 to 39).

No other line changed. The file has 2,328 lines (ver01 had 2,311). TrendTest shows its version on none of its pages, so no page changed.

## For the book

- No menu item moved, and no page changed. Only the line that TrendTest returns with a note about the scores or the counts is shorter; Home's history shows the same line.
- Draft 147 of the book quotes none of TrendTest's returned lines. The book's table of the *Statisticles* gives each program's version: when round 39 is merged, TrendTest's is beta ver02.

## Checks

- `verify/verify_round39_returned_v1.py` (one script for the round's four programs; its output is beside it): 47 checks, 0 failed. For TrendTest: T1 (`verify/round39/make_round39.py` writes the file from ver01 as main had it, and every changed line is one of its replacements), T2 (`case_scan_v3.py --strict`, the fleet's names, the screen text, the gate's record, and "ver01" only in comments), T3 (the code that builds the line, run at the widest values: 192 lines set, at most five lines each, where ver01's code at the same values needed six in 60 of them), T4 (150 seeds of the same random keys on ver01 and ver02: every seed drew the same texts, boxes, menus and forms and left the same Home variables in both; 25 returned a new line, each in five lines or fewer, and every number of the new line stands in ver01's line for the same keys) and T5 (Esc at the first wait).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round39/gate_TrendTest_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test, 1,000 runs with lists: `verify/monkey_TrendTest_beta_ver02_output.txt`, 1,000 OK.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 30 Nov 2026: Program Catalog, Edit, Check at 18:28 under the name TrendTest_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round39/checked/TrendTest_beta_ver02_checked.zip`), and starter pack v33 holds it. Then, at 18:39 (`verify/round39/vc_returned.py`, `vc_record.txt`): run from the Program Catalog; Examples, Snoring and heart disease; the soft key Scores (1,2,3...); the soft key Prop, and Up, which raised the first level's count from 24 to 31; the soft key Menu; Quit. The box showed the whole line in five lines, "TrendTest_beta_ver02 / "TrendTest: χ² trend = / 60.0302, p < 0.0001; scores / 1,2,3...; counts edited; / Pearson χ² in TR_X2"", the lines that `returned_lines()` gives for the harness's line (`verify/round39/vc/TrendTest_returned_x3.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes two minutes:

1. Send Sample 7 (Advanced 2) with the Prime Loader (v2y), by the cable, or put `TrendTest_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `TrendTest_beta_ver02` is listed, and neither `TrendTest_beta_ver01` nor `TrendTest`.
2. Run it from the Program Catalog. Examples, then Snoring and heart disease. Tap the soft key Scores once (the scores become 1,2,3...), then the soft key Prop, then press Up once (the first level's count goes up). Tap the soft key Menu, then choose Quit.
3. The box shows five lines, the last one "Pearson χ² in TR_X2"" with its closing quotation mark.

## Unresolved

- Not yet on a G1 or a G2.
- The box's five lines and its width of about 179 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
