# Round 43 (1 December 2026, late morning): IDLab beta ver01

**What Roger asked.** At 8:06 Roger answered the review of his papers, which had proposed two new programs for the second volume of the Statisticles books, on forensic statistics: "your ideas for new programs are great—go!" MetaLab, on meta-analysis, was the first (round 42). IDLab, on the statistics of a positive identification, is the second; it is built on the paper that Roger attached at 8:30, Steadman, Adams and Konigsberg (2006), "Statistical basis for positive identification in forensic anthropology". It is a ninth program for that volume, beyond the plan.

**What was done.** `candidates/IDLab_beta_ver01.txt`, a new program written from the paper's formulas and numbers. Its chart shows the likelihood ratio (LR) of each of five pieces of evidence that a skeleton found in an Iowa creek bed in 1999 is Mr. W. Johnson, missing since 1997 (sex, age, stature, the teeth and a healed leg fracture), on a scale of powers of ten, with their product, 3.16 million, and the chance that the skeleton is him if he is 1 of N people, 98.7% for the 40,479 adults reported missing in October 1999. A tap picks a piece and Drop leaves it out; Detail shows how each LR was found, with what-ifs for the femur's length, the number of people whose teeth matched, and the sample of fractures; Prior draws the chance against N from 1 to one billion, with the bars of two old sayings for a verdict; My LRs in D1 multiplies the student's own; twelve help pages; `ID_VALS` in Home. With it: its verify script, the monkey test, its labels under random use, directed runs, a Check and a tour on the Virtual Calculator, two diagnostics that put LRs into D1, its change note (`docs/changes/IDLab_beta_ver01_CHANGES.md`, with the device checklist), and Lessons Learned v7zzv.

**What the checks and the Virtual Calculator showed.** The renderer found that the page painted over the soft keys, and the reference found that a sentence about the stature LR was wrong; the verify script found a name that another program uses for a parameter, lines too wide for their room, a chance that 12 digits make exactly 1, and a returned line of six lines; each was fixed before the file went to the calculator. The final file's tour showed every number right, at the top of the range for the student's LRs too (a product of 1E200). The paper's own printed numbers differ from its inputs in four places, each from rounding or a misprint; IDLab works from the inputs, and the change note lists them.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/IDLab_beta_ver01.txt`, `../../candidates/IDLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (made by `verify/round25/make_checked_zip.py`). |
| `IDLab_template.txt`, `make_idlab.py` | the program without its helpers and tables, and the build that writes them in: MetaLab beta ver01's helpers with the prefix changed, and the paper's Tables 2 and 3 from `source_numbers.json` (`--check` says whether the program is exactly what it writes). |
| `source_numbers.json` | the numbers of Steadman, Adams and Konigsberg (2006) and of Adams (2003), two papers, with the short quotations, each under 15 words, that the help pages rest on. |
| `idlab_ref.py` | IDLab's numbers worked again in Python with no code of the program's: the five LRs, the stature densities, the product, the chance for N, and the program's rules for writing a number (mpmath, 40 digits). |
| `../verify_IDLab_beta_ver01.py`, `..._output.txt` | the verify script and its output (S, the source; A, the arithmetic, with a model of the Prime's 12 digits; B, every key, tap, page, refusal and menu; D, the layout; Z, the checked file). |
| `../monkey_IDLab_beta_ver01_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py --lists`, with random lists in D1 and D2). |
| `monkey_labels_IDLab.py`, `monkey_labels_IDLab_output.txt` | IDLab's labels under random use on the final file. |
| `reach_IDLab_output.txt` | how many of the monkey's sessions reached each page (`tools/monkey_reach_v1.py`). |
| `directed_r43.py`, `directed/`, `directed_r43_output.txt` | the directed monkey runs: sessions that start on each page with what-ifs, on the student's LRs and on the help pages, and then take the monkey's random keys (`tools/monkey_directed_v1.py`). |
| `gate_IDLab_beta_ver01.txt` | the gate's lines on the final file: PASS (the kit's lint 0 errors; its parser stops at `EXPORT ID_VALS;`, its known limit). |
| `make_idseed.py`, `../../diagnostics/IdSeedA_beta1.txt`, `../../diagnostics/IdSeedZ_beta1.txt` | two diagnostics, not Statisticles: four LRs into D1, and ten LRs of 1E20, the top of IDLab's range. |
| `vc_IDLab.py`, `vc/`, `vc_tour_log.txt`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator, seven stages: its captures, its log, and the record of what was seen. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a number of the tour's captures beside the text that the exact numbers give for that page. |
| `make_ll_v7zzv.py` | Lessons Learned v7zzv from v7zzu, by exact replacements. |
| `make_docs_r43.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, from these records. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzv has each)

- **The soft keys are drawn after the page** (rule 89). The chart called `DRAWMENU` before the `BLIT_P` that copies the page onto the screen, which paints over the soft keys. The harness showed nothing wrong; the renderer drew a chart without them.
- **A sentence about how a number behaves is checked by a sweep** (rule 90). A draft said that the stature LR grows for a femur far from the middle; the reference found it over 1 only from 476 to 543 mm, largest (7.6) at 509 mm.
- **A name is checked against every word of the fleet and the CAS** (rule 91). The helper `idS` was spelled like a parameter of TestChooser's, and `idN` like the CAS's `idn`; they are `idSd` and `idNp`.
- **A range keeps every number made from it inside the harness too** (rule 92). The student's LRs are from 1E−20 to 1E20, so that a product of ten and its odds stay within the PC's doubles.
- **A paper's printed numbers are worked again from its inputs** (rule 93): 3.14 million printed for 3.16 million, 1.08 for 1.09, 28.5 for 28.56, and 4,693 for 4,963.
- **A test value is held as the decimal that the calculator holds** (rule 94). The reference, given 0.0015 as a binary double, wrote 0.1% where the calculator writes 0.2%.
- **A chance that is not 1 stays below 1** (rule 74, again). In 12 digits LR/(LR + N − 1) can be exactly 1; IDLab writes "over 99.9%".

Not run on a G1 or a G2.
