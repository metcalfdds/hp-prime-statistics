# BayesTree_beta_ver02: changes (30 November 2026)

Round 39 of 30 November 2026, the lines that programs return to the Program Catalog. When a program is run from the Program Catalog, the calculator shows the line that the program returns at its end in a box. The box shows the program's name as the catalog lists it, with its label (`BayesTree_beta_ver02`), and then the line in quotation marks; it wraps the words at the spaces at about 179 pixels of its 14-pixel font, shows five lines, and drops the rest without a mark (round 38 measured the box on twelve returned boxes; `tools/msgbox_fit_v1.py`, `returned_lines()`). Round 38's sweep of every line that the fleet returns in the harness (`verify/round38/returned_sweep.py`) found that BayesTree's line after two tests could take six lines.

After a second test, beta ver01 returned the PPV (the positive predictive value: the chance that a person who tests positive has the condition) with its exact fraction, the NPV (the negative predictive value), test 2's prior, sensitivity and specificity, and then "after 2 tests from prior" and the prior before test 1. With the tree's first values and a second test like the first, that line was "BayesTree: PPV = 0.973 = 36/37, NPV = 0.826 (prior 0.667, sens 0.900, spec 0.950), after 2 tests from prior 0.100", which needs six lines of the box, so that "0.100", the prior before test 1, would be lost (`verify/round39/vc_returned_dry_output.txt`).

## What changed

1. **The line after two tests** (lines 3474 to 3483, with a comment that says why). After two tests the line gives the PPV and the NPV, the prior before test 1, and test 2's sensitivity and specificity, with no exact fraction: "BayesTree: PPV = 0.973, NPV = 0.826 after 2 tests from prior 0.100 (test 2: sens 0.900, spec 0.950)". Test 2's prior is not in the line, because it is test 1's PPV, which the tree shows. With one test the line is as before (lines 3484 to 3486), exact fraction and all, and takes five lines at most with the widest numbers.
2. **A name.** The parameter `cbL` of `bt_Crumb` is `cbLs` (lines 917 and 922), because the local variable `cBl` of `bt_ExactView` had the same letters in a different case, which `tools/case_scan_v3.py --strict` reports as an error. The calculator tells such names apart, so nothing ran differently.
3. **The header.** The title line (line 4) says `beta ver02`, and a new entry heads the history (lines 26 to 37).

No other line changed. The file has 3,488 lines (ver01 had 3,466).

## For the book

- No menu item moved, and no page changed. Only the line that BayesTree returns after two tests is shorter; Home's history shows the same line.
- Draft 147 of the book quotes none of BayesTree's returned lines. The book's table of the *Statisticles* gives each program's version: when round 39 is merged, BayesTree's is beta ver02.

## Checks

- `verify/verify_round39_returned_v1.py` (one script for the round's four programs; its output, `verify_round39_returned_v1_output.txt`, is beside it): 47 checks, 0 failed. For BayesTree: T1 (`verify/round39/make_round39.py` writes the file from ver01 as main had it, and every changed line is one of its replacements), T2 (`case_scan_v3.py --strict`, the fleet's names, the screen text, the gate's record, and "ver01" only in comments), T3 (the code that builds the line, run at the widest values: 1,296 lines set, at most five lines each, where ver01's code at the same values needed six in 648 of them), T4 (150 seeds of the same random keys on ver01 and ver02: every seed drew the same texts, boxes, menus and forms and left the same Home variables in both; 6 returned a new line, each in five lines or fewer, and every number of the new line stands in ver01's line for the same keys) and T5 (Esc at the first wait).
- `tools/ppl_gate_v1e.py` against ver01 (`verify/round39/gate_BayesTree_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test, 1,000 runs with lists: `verify/monkey_BayesTree_beta_ver02_output.txt`.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 30 Nov 2026: Program Catalog, Edit, Check at 18:21 under the name BayesTree_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round39/checked/BayesTree_beta_ver02_checked.zip`), and starter pack v33 holds it. Then, at 18:42 (`verify/round39/vc_returned.py`, `vc_record.txt`): run from the Program Catalog; BayesTree opens its Options menu first, as it always has; Second test, and OK on its form; Esc on the tree. The box showed the whole line in five lines, "BayesTree_beta_ver02 / "BayesTree: PPV = 0.973, / NPV = 0.826 after 2 tests / from prior 0.100 (test 2: / sens 0.900, spec 0.950)"", the lines that `returned_lines()` gives for the harness's line (`verify/round39/vc/BayesTree_returned_x3.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes two minutes:

1. Send Sample 2 (Chapters 4–6) with the Prime Loader (v2y), by the cable, or put `BayesTree_beta_ver02.hpprgm` on with the Connectivity Kit. Shift, Program: `BayesTree_beta_ver02` is listed, and neither `BayesTree_beta_ver01` nor `BayesTree`.
2. Run it from the Program Catalog. The Options menu opens first: choose Second test, and press OK on its form.
3. Press Esc on the tree. The box shows five lines, the last one "sens 0.900, spec 0.950)"" with its closing quotation mark.

## Unresolved

- Not yet on a G1 or a G2.
- The box's five lines and its width of about 179 pixels were measured on the Virtual Calculator only; whether a G1's or a G2's box wraps its words at the same width has not been seen.
