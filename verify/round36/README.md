# Round 36 (30 November 2026, late morning): TippettLab beta ver01

**What Roger asked.** "Go!" (30 November 2026, 09:31), after he merged round 35. The plan for the second volume of the Statisticles books, which he approved, puts TippettLab after GlassLab: Chapter 15, validating a likelihood-ratio method, with Tippett plots and the log-likelihood-ratio cost (Cllr), "two ways to show whether a method's LRs can be trusted". The plan says what the program shows (a Tippett plot), what goes in (two lists of LRs from a validation study, or a built-in practice set), what comes out (the two curves, how often the evidence was misleading, and Cllr) and what the student does (drags a line across the plot and reads both shares at that LR).

**What was done.** `candidates/TippettLab_beta_ver01.txt`, a new program written from the formulas of its sources, built from `TippettLab_template.txt` by `make_tippettlab_ver01.py`, which puts in GlassLab's 18 small routines that write numbers as text and wait for a key, word for word with the prefix changed. TippettLab needs no table: its seven practice sets are worked out on the calculator from the quantiles of the normal curve. Its first page is the Tippett plot, with a red line that a finger drags, in Aitken and Taroni's style or Morrison's, or as bars; its second page shows what Cllr charges each LR, with Cllr split into the part due to overlap (Cllr min, by the pool-adjacent-violators algorithm) and the part due to calibration; and the student can load two lists of LRs, shift and stretch them, or calibrate them (the best shift and stretch, as logistic regression finds them). Eight help pages, two pages of every number, and `TP_VALS` in Home.

The round also added fact 13 to `tools/prime_facts_v1.py`: a variable of the file and a routine spelled exactly alike are "Syntax Error" at the calculator's Check, which the first file taught (below), and the harness now refuses to load such a file.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/TippettLab_beta_ver01.txt`, `../../candidates/TippettLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (160,682 bytes, made by `verify/round25/make_checked_zip.py`). |
| `TippettLab_template.txt`, `make_tippettlab_ver01.py` | the program's source with one place for the helpers, and the build that fills it from GlassLab's. |
| `handbook_quotes.json` | short quotations, each under 15 words, of the *Handbook of Forensic Statistics* (pp. 23, 154, 158, 484 and 485) and of Aitken and Taroni (2004, pp. 132 and 328), for the numbers and words that the help pages take from them. |
| `tippett_ref.py` | TippettLab's arithmetic worked again in Python from the sources, not from the program: the practice sets, the misleading counts, Cllr with mpmath, Cllr min by PAV and, independently, by the convex hull of the ROC curve, the counts at a line, the chart's ends, and the best shift and stretch by SciPy's minimizer. |
| `tippett12_model.py` | the model of TippettLab's texts in the calculator's 12 digits: Python's decimal module at 12 digits, rounding half away from zero, each step in TippettLab's order, and the exact numbers beside them. |
| `../verify_TippettLab_beta_ver01.py`, `..._output.txt` | the verify script and its output: 59 checks, 0 failed (S, the source; A, the arithmetic; B, every key, tap, drag, form, refusal and menu; D, the layout). |
| `../monkey_TippettLab_beta_ver01_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py`): 1,000 runs, 1,000 OK, 1,059 s. |
| `monkey_labels_TippettLab.py`, `monkey_labels_TippettLab_output.txt` | TippettLab's labels under random use on the final file: 300 runs, PASS (4,319 different screens, 2,002 different texts). |
| `gate_TippettLab_beta_ver01.txt` | the gate's lines on the final file: PASS (the kit's lint 0 errors; its parser stops at `EXPORT TP_VALS;`, its known limit). |
| `first_check/` | the Virtual Calculator's "Syntax Error" box on the first file, and the editor after it. |
| `vc_TippettLab.py`, `vc/`, `vc_tour_log.txt`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator, ten stages from the opening page to Quit: 84 captures, its log, and the record of what was seen on all three files. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a digit of the final tour's pages, boxes and returned line beside the harness's for the same keys: 78 captures, 1,219 texts, 1,109 found by tesseract, 110 read by eye. `vc_numbers.py --dry` runs the tour's steps in the harness alone; it was run on the second file before its numbers were read. |
| `vc_look.py`, `vc_look_1.png` to `vc_look_4.png` | the 109 texts of pages that tesseract did not find, cut from their captures where the harness drew them: 38 different pictures, each read by eye. |
| `vc_first_file/` | the second file's source (the first that passed Check) and its tour: 83 captures, its log and its `vc_numbers` output; what its tour showed is below. |
| `make_ll_v7zzo.py` | Lessons Learned v7zzo from v7zzn, by exact replacements. |
| `make_docs_r36.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, and the numbers of the change note, read from these records. |
| (by hand) | fact 13 of `tools/prime_facts_v1.py`, and its sentence in `tools/README.md`. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzo has each)

- The first file's Check on the Virtual Calculator said "Syntax Error". The variable for Cllr min was named `tpCm`, and so is the routine that writes commas, which came from GlassLab's `glCm` with the prefix changed. The PC harness ran the file and the gate passed it; `tools/case_scan_v3.py --strict` reports such a pair, and it had not been run before the file went to the calculator (rule 67). The variables are `tpCmin` and `tpCcal` now. The same letters in another case pass Check (ChiTable's `csGRID` beside `csGrid`, ErrorRate's `erlCM` beside `erlCm`, GaltonBoard's `gbFOOT` and TestChooser's `tcHATCH`), so fact 13 refuses only names spelled exactly alike; the first version of fact 13 ignored case and refused those four programs, which is how that was found.
- The verify script first said that TippettLab's cost of an LR was 39% wrong near log₁₀ LR = 41. The reference was wrong: mpmath's `log(1 + 10^-41)` at 40 digits loses the 10^−41 that it adds to 1. With `mpmath.log1p` the largest difference is 4.2E−13 of the cost. The same check showed that the PC harness's numbers end near 1E−308, where the calculator's go on to 1E−499, so a check of very small numbers stops at 1E−300 (rule 68).
- Before any calculator saw it, the checks found a line of the panel 112 pixels wide in its 110 ("different: 13.8% above 1"), labels of the two axes that touched at the chart's corner and the cost page's top label touching the title, and Calibrate's message boxes, first worded "The best shift and stretch: none: ..." in up to five lines and now one plain sentence each in four lines or fewer; each was fixed.
- The second file's tour showed the best shift for practice set 1 written "−8.235E−5", a power of ten for a number that is 0 to three decimals; the blue curve of practice set 6, where every LR is 1, hidden under the magenta one; and help lines to reword. A worked-out shift or stretch has three decimals now, a hint under practice set 6's chart says that the two curves lie on top of each other, and the help reads as one sentence to a colour.

## Not done

- TippettLab has not run on a G1 or a G2. The change note's device checklist says what to look at first.
- The Handbook's Chapter 7 shows calibration with ECE plots (empirical cross-entropy across prior odds); TippettLab does not draw them, and gives the same split of Cllr into overlap and calibration as two numbers.
- The tour on the Virtual Calculator typed list numbers that are refused (D7 and D8 were empty, and D12 does not exist); lists that hold LRs were loaded only in the PC harness.
