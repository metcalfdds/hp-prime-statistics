# FitCheck_beta_ver02: changes (30 November 2026)

Round 39 of 30 November 2026, the lines that programs return to the Program Catalog. When a program is run from the Program Catalog, the calculator shows the line that the program returns at its end in a box. The box shows the program's name as the catalog lists it, with its label (`FitCheck_beta_ver02`), and then the line in quotation marks; it wraps the words at the spaces at about 179 pixels of its 14-pixel font, shows five lines, and drops the rest without a mark (round 38 measured the box on twelve returned boxes; `tools/msgbox_fit_v1.py`, `returned_lines()`). Round 38's sweep of every line that the fleet returns in the harness (`verify/round38/returned_sweep.py`) found that FitCheck's line could take six lines.

FitCheck's line names every test that the session ran: the chi-square goodness-of-fit test, the Shapiro-Wilk test of a loaded sample (its W), Dixon's outlier test when its page was opened, the exact binomial test, and, for a sample in bins (crimtab), its skewness and excess kurtosis. With the fit beside Dixon's test or beside a sample in bins, beta ver01's line took six or seven lines of the box, and the last test was lost; with the fit, a sample and the binomial test, it took six when the chi-square was 10,000,000 or more. For the Richmond homicides, Darwin's differences with Dixon's test, and the Castaneda jury, the line was "FitCheck: χ²(2) = 1.518, p = 0.4682; W = 0.9008, p = 0.0978; Dixon r22 = 0.593, p = 0.0321 (either end); binomial p < 0.0001;", which needs six lines, so that the binomial test would be lost (`verify/round39/vc_returned_dry_output.txt`).

## What changed

1. **The line returned at Quit** (lines 3933 to 3949, with a comment that says why). When the session has a chi-square fit and a loaded sample, and also Dixon's test, a sample in bins or the binomial test, the line gives each test's p-value alone: "FitCheck: χ² fit p = 0.4682; Shapiro-Wilk p = 0.0978; Dixon p = 0.0321 (either end); binomial p < 0.0001", which takes five lines at most. A fit with no p-value says "χ² fit: no test", as its page does, and a sample in bins gives "binned, skewness +0.050, excess kurtosis +0.170". The numbers that the line leaves out stay in Home after Quit (FC_X2, FC_DF, FC_W, FC_R and the rest), as the help's page "Home variables" lists them. Every other line is as before (lines 3915 to 3932), and takes five lines at most with the widest numbers.
2. **Four names.** The file-level variable `fcPr` (the expected proportions) is `fcPrp` (lines 283, 284, 868, 911, 949 and 974), and the parameters `lhn` of `fc_LHyp` and `fhn` and `fhk` of `fc_Fisher` are `lhSn`, `fhSn` and `fhSk` (lines 1714 to 1734), because each had the same letters as another name of the file in a different case (`fcPR`, the plot's right edge; `lhN`, `fhN` and `fhK`), which `tools/case_scan_v3.py --strict` reports as an error. The calculator tells such names apart, so nothing ran differently. The comments above the two routines (lines 1714 and 1722) say which parameter is n and which is k.
3. **The opening page** shows "FitCheck - beta ver02" (line 3732).
4. **The header.** The title line (line 17) says `beta ver02`, and a new entry heads the history (lines 18 to 32).

No other line changed. The file has 3,953 lines (ver01 had 3,921).

## For the book

- No menu item moved, and no page changed but the opening page's version. Only the line that FitCheck returns at Quit is shorter when the session ran several tests; Home's history shows the same line.
- Draft 147 of the book quotes none of FitCheck's returned lines. The book's table of the *Statisticles* gives each program's version: when round 39 is merged, FitCheck's is beta ver02.

## Checks

- `verify/verify_round39_returned_v1.py` (one script for the round's four programs; its output is beside it): 47 checks, 0 failed. For FitCheck: T1 (`verify/round39/make_round39.py` writes the file from ver01 as main had it, and every changed line is one of its replacements), T2 (`case_scan_v3.py --strict`, the fleet's names, the screen text, the gate's record, and "ver01" only in comments), T3 (the code that builds the line, run at the widest values of every combination of tests: 6,912 lines set, at most five lines each, where ver01's code at the same values needed more than five in 918 of them, up to seven), T4 (150 seeds of the same random keys on ver01 and ver02: every seed drew the same texts, boxes, menus and forms and left the same Home variables in both; 18 returned a new line, each in five lines or fewer, and every number of the new line stands in ver01's line for the same keys) and T5 (Esc at the first wait).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round39/gate_FitCheck_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test, 1,000 runs with lists: `verify/monkey_FitCheck_beta_ver02_output.txt`, 1,000 OK.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 30 Nov 2026: Program Catalog, Edit, Check at 18:25 under the name FitCheck_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round39/checked/FitCheck_beta_ver02_checked.zip`), and starter pack v33 holds it. Then, at 18:44 (`verify/round39/vc_returned.py`, `vc_record.txt`): run from the Program Catalog; Load a preset, Richmond homicides, Menu; Load a preset, Darwin's differences, the soft key Outlier (Dixon's test), Menu; Load a preset, Castaneda v. Partida, Menu; Quit. The box showed the whole line in five lines, "FitCheck_beta_ver02 / "FitCheck: χ² fit p = 0.4682; / Shapiro-Wilk p = 0.0978; / Dixon p = 0.0321 (either / end); binomial p < 0.0001"", the lines that `returned_lines()` gives for the harness's line (`verify/round39/vc/FitCheck_returned_x3.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes three minutes:

1. Send any of Samples 1 to 4 with the Prime Loader (v2y), by the cable, or put `FitCheck_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `FitCheck_beta_ver02` is listed, and neither `FitCheck_beta_ver01` nor `FitCheck`.
2. Run it from the Program Catalog: the opening page says "FitCheck - beta ver02". Enter. Load a preset, Richmond homicides, Enter on its page, then the soft key Menu. Load a preset, Darwin's differences, Enter, then the soft key Outlier, then Menu. Load a preset, Castaneda v. Partida, Enter, then Menu. Quit.
3. The box shows five lines, the last one "end); binomial p < 0.0001"" with its closing quotation mark.

## Unresolved

- Not yet on a G1 or a G2.
- The box's five lines and its width of about 179 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
