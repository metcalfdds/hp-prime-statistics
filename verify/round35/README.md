# Round 35 (30 November 2026, morning): GlassLab beta ver01

**What Roger asked.** "excellent no work on what?" (30 November 2026, 07:07), after he merged rounds 33 and 34. The plan for the second volume of the Statisticles books, which he approved, puts GlassLab after LRLab and ProfileLab: Chapter 9, glass, with the match interval (a yes or a no) beside the likelihood ratio (how strongly).

**What was done.** `candidates/GlassLab_beta_ver01.txt`, a new program written from the formulas of its sources, built from `GlassLab_template.txt` by `make_glasslab_ver01.py`, which writes Lambert and Evett's 108 different refractive indices and their counts, and the 32 Gauss-Legendre nodes, into it (no table was typed). Its three pages are the match interval of the ASTM standards for the elements of the *Handbook of Forensic Statistics*' Table 18.1, a row for each element with k dragged by a finger; how often that interval calls two windows that truly differ the same; and the likelihood ratio for the refractive index (Aitken and Taroni's equation 10.13), with a sum of bumps over Lambert and Evett's 2,269 windows whose width a finger drags, beside Evett's two-stage approach and its coincidence probability. The change note, `docs/changes/GlassLab_beta_ver01_CHANGES.md`, says what it does, what was read, how the numbers are made, its limits, its checks, and its device checklist.

The round also wrote `tools/case_scan_v3.py`, which reports any two names of a program that differ only in case, and fixed `tools/vc_cloud_v2/vcdrive.py`, which could not reach the last rows of a Program Catalog of 45 rows.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/GlassLab_beta_ver01.txt`, `../../candidates/GlassLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (225,990 bytes, made by `verify/round25/make_checked_zip.py`). |
| `GlassLab_template.txt`, `make_glasslab_ver01.py` | the program's source with two places for the tables, and the build that fills them. |
| `lambert_evett_1984.json` | Lambert and Evett's 2,269 refractive indices as Aitken and Taroni print them (2004, Table 10.5, p. 340): 108 values and their counts, read from the PDF's text and again from the page image by eye; the counts add up to 2,269. |
| `glass_ref.py` | GlassLab's arithmetic worked again in Python from the sources, not from the program: Table 18.1 as read from the page image, the match interval, the LR with bumps and with a normal curve, Z, the coincidence probability by the book's definitions and by its equation 4.8 as printed, and the share that the rule calls the same, by the program's rule and by an adaptive integral. |
| `glass12_model.py` | the model of GlassLab's texts in the calculator's 12 digits: Python's decimal module at 12 digits, rounding half away from zero, each step in GlassLab's order, and the exact numbers beside them. |
| `../verify_GlassLab_beta_ver01.py`, `..._output.txt` | the verify script and its output: 59 checks, 0 failed (S, the source; A, the arithmetic; B, every key, tap, drag, form, refusal and menu; D, the layout). |
| `../monkey_GlassLab_beta_ver01_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py`): 1,000 runs, 1,000 OK, 1,161 s. |
| `monkey_labels_GlassLab.py`, `monkey_labels_GlassLab_output.txt` | GlassLab's labels under random use on the final file: 300 runs, PASS (2,531 different screens, 4,177 different texts). |
| `gate_GlassLab_beta_ver01.txt` | the gate's lines on the final file: PASS (the kit's lint 0 errors; its parser stops at `EXPORT GL_VALS;`, its known limit). |
| `vc_GlassLab.py`, `vc/`, `vc_tour_log.txt`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator, twelve stages from the opening page to Quit: 89 captures, its log, and the record of what was seen on both files. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a digit of the final tour's pages, boxes and returned line beside the harness's for the same keys: 80 captures, 1,021 texts, 894 found by tesseract, 127 read by eye. `vc_numbers.py --dry` runs the tour's steps in the harness alone; it was run before the first tour. |
| `vc_look.py`, `vc_look_1.png` to `vc_look_7.png` | the 127 texts that tesseract did not find, cut from their captures where the harness drew them: 76 different pictures, each read by eye. |
| `vc_first_file/` | the first file's source and its whole tour: 88 captures, its log and its `vc_numbers` output, which showed three faults (below). |
| `make_ll_v7zzn.py` | Lessons Learned v7zzn from v7zzm, by exact replacements. |
| `make_docs_r35.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, and the numbers of the change note, read from these records. |
| (by hand) | `tools/case_scan_v3.py`; `tools/vc_cloud_v2/vcdrive.py` and the section of `tools/vc_cloud_v2/README.md` that says what changed. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzn has each)

- Four pairs of names differed only in case (`glOd` and `glOD`, `glOs` and `glOS`, and the variables `glPL` and `glPR` beside the routines `glPl` and `glPr`). The verify script, which looks a name up ignoring case, read `glOd` where it asked for `glOD`, and `tools/case_scan_v2.py` said nothing, because it compares only routines and EXPORTs by case. `case_scan_v3.py --strict` reports them; the verify script's S7 runs it (rules 44, 58 and 65).
- The check of the examples read the page that the program was on at the end of the run, after the harness's idle Esc, which goes from the page of errors to the first page; it reads the pages drawn now (rule 66).
- The labels under random use found "Z = −2,075,960: not similar", 126 pixels in the panel's 110, which the verify script's runs and the tour had never typed values for. The panel says "Z < −9,999" or "Z > 9,999" from 9,999.5 on, and B30 lays out the widest Z (rule 64).
- The first tour could not start: the driver never reached the last three of 45 rows of the Program Catalog (§16).
- The first file's tour showed a column of distances in SDs with zeros that were never worked out ("−0.0200" for −0.0228), Lucy's sum of bumps squeezed into the bottom tenth of its chart, and help pages that used ASTM, ICP-MS, micro-XRF, x̄ and P(E | Hp) without saying what they are (§12, §13). The final file has one rule for the distances, a chart that takes the curve's height for 12 different values or fewer, and nine help pages.
- Two slips in the sources, which GlassLab's help page 8 names: the *Handbook*'s Table 18.1 says that two elements are outside their intervals, where La is a third; and Aitken and Taroni's equation 4.8 has m and n the other way round from their own definitions, which their Table 10.6 follows.

## Not done

- GlassLab has not run on a G1 or a G2. The change note's device checklist says what to look at first.
- The ASTM standards themselves were not read; GlassLab follows them as the *Handbook* gives them.
- `tools/case_scan_v3.py` lists 35 pairs of names that differ only in case in 16 files of the fleet and the bonus, which have run and are left as they are; they would change with each program's next version.
