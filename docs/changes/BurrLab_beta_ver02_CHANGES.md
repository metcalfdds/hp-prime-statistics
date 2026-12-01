# BurrLab_beta_ver02: changes (30 November 2026)

Round 39 of 30 November 2026, the lines that programs return to the Program Catalog. When a program is run from the Program Catalog, the calculator shows the line that the program returns at its end in a box. The box shows the program's name as the catalog lists it, with its label (`BurrLab_beta_ver02`), and then the line in quotation marks; it wraps the words at the spaces at about 179 pixels of its 14-pixel font, shows five lines, and drops the rest without a mark (round 38 measured the box on twelve returned boxes; `tools/msgbox_fit_v1.py`, `returned_lines()`). Round 38's sweep of every line that the fleet returns in the harness (`verify/round38/returned_sweep.py`) found that BurrLab's line after a fit could take eight lines.

After a fit, beta ver01 returned the data set's full name, the three fitted parameters C, K and S of the Burr XII distribution, the log-likelihood (ln L), the AIC (Akaike's information criterion), the engine that did the fit (PPL or Python) and the fit's time. For the 2,156 Danish fire losses in bins, the harness's line was "BurrLab: Danish fire losses: all 2,156 in 60 log bins: Burr XII C = 1.138, K = 1.228, S = 1.023, ln L = −7,060.90, AIC = 14,127.79, engine: PPL (Python unavailable) (0.6 s)", which needs eight lines of the box, so that everything after "S =" would be lost (`verify/round39/vc_returned_dry_output.txt`). On the calculator, where the engine is Python, the line is a little shorter and still far over five lines.

## What changed

1. **The line after a fit** (lines 2399 to 2407, with a comment that says why). The line names the data set by its short name ("BJS months served", "Rossi weeks", "Danish 300", "Danish 2,156 binned" or "D1") and gives C, K, S and the fit's time: "BurrLab: Danish 2,156 binned: Burr XII C = 1.138, K = 1.228, S = 1.023 (0.6 s)". The time is left out when S is written with more than 11 characters (1,000,000,000 or more) or the fit took 10,000 seconds or more, so that the line takes five lines at most with the widest numbers that a fit can give (C from 0.0183 to 1,097 and K from 0.000006 to 1,202,604, the edges of the search). ln L, the AIC and the engine are not lost: the page of results shows all three (the engine in its badge, with the time), and they stay in Home after Quit, ln L and the AIC as BU_LL and BU_AIC, as help page 5 says, and the engine as BU_ENGINE.
2. **The opening page** shows "BurrLab beta ver02: the long right tail" (line 4693).
3. **The header.** The title line (line 17) says `beta ver02`, and a new entry heads the history (lines 18 to 28).

No other line changed. The file has 4,753 lines (ver01 had 4,736). The line that BurrLab returns when nothing was fitted ("BurrLab: no fit; explorer at C = 2.00, K = 1.50, S = 10.00") is as before.

## For the book

- No menu item moved, and no page changed but the opening page's version. Only the line that BurrLab returns after a fit is shorter; Home's history shows the same line.
- Draft 147 of the book quotes none of BurrLab's returned lines. The book's table of the *Statisticles* gives each program's version: when round 39 is merged, BurrLab's is beta ver02.

## Checks

- `verify/verify_round39_returned_v1.py` (one script for the round's four programs; its output is beside it): 47 checks, 0 failed. For BurrLab: T1 (`verify/round39/make_round39.py` writes the file from ver01 as main had it, and every changed line is one of its replacements), T2 (`case_scan_v3.py --strict`, the fleet's names, the screen text, the gate's record, and "ver01" only in comments), T3 (the code that builds the line, run at the widest values: 652 lines set, at most five lines each, where ver01's code at the same values needed more than five in 640 of them, up to ten), T4 (150 seeds of the same random keys on ver01 and ver02: every seed drew the same texts, boxes, menus and forms and left the same Home variables in both; 20 returned a new line, each in five lines or fewer, and every number of the new line stands in ver01's line for the same keys) and T5 (Esc at the first wait).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round39/gate_BurrLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test, 1,000 runs with lists: `verify/monkey_BurrLab_beta_ver02_output.txt`.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 30 Nov 2026: Program Catalog, Edit, Check at 18:24 under the name BurrLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round39/checked/BurrLab_beta_ver02_checked.zip`), and starter pack v33 holds it. Then, at 18:42 (`verify/round39/vc_returned.py`, `vc_record.txt`): run from the Program Catalog; Fit my data / a preset; Danish fire: 2,156 in bins; Enter on the data page; Esc on the page of results; Quit. The box showed the whole line in four lines, "BurrLab_beta_ver02 / "BurrLab: Danish 2,156 / binned: Burr XII C = 1.138, / K = 1.228, S = 1.023 (0.4 s)"", the C, K and S of the harness; the calculator fitted with Python in 0.4 s (`verify/round39/vc/BurrLab_returned_x3.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes three minutes:

1. Send Sample 7 (Advanced 2) with the Prime Loader (v2y), by the cable, or put `BurrLab_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `BurrLab_beta_ver02` is listed, and neither `BurrLab_beta_ver01` nor `BurrLab`.
2. Run it from the Program Catalog: the opening page says "BurrLab beta ver02". Enter, then Fit my data / a preset, then Danish fire: 2,156 in bins, then Enter on the data page. A bar shows the fit's progress; when the page of results is on the screen, press Esc, and then choose Quit.
3. The box shows four lines, the last one "K = 1.228, S = 1.023 (… s)"" with its closing quotation mark.

## Unresolved

- Not yet on a G1 or a G2.
- The box's five lines and its width of about 179 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
