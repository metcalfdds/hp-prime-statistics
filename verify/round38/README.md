# Round 38 (30 November 2026, late afternoon): NetLab beta ver01

**What Roger asked.** "go ahead with another Statisticle" (30 November 2026, 15:05), after he merged round 37. The plan for the second volume of the Statisticles books, which he approved, ends with NetLab, for the volume's appendix: "A small network of three or four parts, drawn on the screen", from Lucy's section 17.1, the *Handbook of Forensic Statistics*' Chapter 8 and Aitken and Taroni's Chapter 14.

**What was done.** `candidates/NetLab_beta_ver01.txt`, a new program written from the tables and formulas of its sources, built from `NetLab_template.txt` by `make_netlab_ver01.py`, which puts in GlassLab's 12 small routines that write numbers as text and wait for a key, word for word with the prefix changed, and writes the two networks (from `networks.json`), the eight rows of Aitken and Taroni's Table 13.8 and the ten help pages. A Bayesian network is drawn as boxes and arrows: a tap on a state says that it is known, and every box works out its chances again. Two networks: the *Handbook*'s hit-and-run cab, with an eyewitness, a flake of paint and two fleets of cabs (Example 8.1, by Dawid and Mortera), and a reported DNA match that a mistake in the laboratory could explain (Aitken and Taroni, section 13.11 and Table 13.8, after Thompson, Taroni and Aitken, 2003). Steps shows the question's chance after each piece of evidence with each piece's likelihood ratio; Tables shows every table and changes it; Every shows every row and how the rows add up; ten help pages; `NW_VALS` in Home.

**What the Virtual Calculator's tour found.** NetLab's first file returned a line that did not fit the Program Catalog's box: the box sets the program's name with its label first, and it showed five lines and not the sixth, "see NW_VALS". The verify scripts of the candidates had counted 26 characters a line and had left out the name. The twelve returned boxes of the tours of rounds 24 to 38 give the box's width (179 pixels of its 14-pixel font shown whole, 182 broken), `tools/msgbox_fit_v1.py` has a routine that sets a returned line as the box does, `returned_lines()`, and NetLab's line is shorter now. `returned_sweep.py` then ran every program of the fleet in the harness and set every line it returned with that routine; what it found is below.

## The records

| File | What it is |
| --- | --- |
| `../../candidates/NetLab_beta_ver01.txt`, `../../candidates/NetLab_beta_ver01_checked.zip` | the program, and the file that the Virtual Calculator wrote back after Check, collected before anything ran (made by `verify/round25/make_checked_zip.py`). |
| `NetLab_template.txt`, `make_netlab_ver01.py`, `networks.json` | the program's source with four places to fill, the build that fills them (GlassLab's helpers, the two networks, the rows of Table 13.8 and the help pages, each line of help laid out at the calculator's glyph widths), and the two networks' boxes, tables, places on the screen and the numbers that the books print. |
| `source_quotes.json` | short quotations, each under 15 words, of the *Handbook* (Chapter 8), of Aitken and Taroni (2004) and of Lucy (2005), for the facts and the page numbers that the help pages and the header take from them. |
| `net_ref.py` | NetLab's arithmetic worked again in Python in exact fractions: every row, every state's chance, the odds, the LR and the steps; it finds every number that the two books print from their tables (0 failed). |
| `net12_model.py` | the model of NetLab's texts in the calculator's 12 digits: Python's decimal module at 12 digits, rounding half away from zero, each step in NetLab's order, and the exact numbers' texts beside them. |
| `../verify_NetLab_beta_ver01.py`, `..._output.txt` | the verify script and its output (S, the source; A, the arithmetic; B, every key, tap, form, refusal and menu; D, the layout; Z, the checked file). |
| `../monkey_NetLab_beta_ver01_output.txt` | the monkey test on the final file (`tools/monkey_v1b.py`). |
| `monkey_labels_NetLab.py`, `monkey_labels_NetLab_output.txt` | NetLab's labels under random use on the final file. |
| `gate_NetLab_beta_ver01.txt` | the gate's lines on the final file: PASS (the kit's lint 0 errors; its parser stops at `EXPORT NW_VALS;`, its known limit). |
| `vc_NetLab.py`, `vc/`, `vc_tour_log.txt`, `final_check_1638.png`, `vc_record.txt` | the final file's tour on the cloud Virtual Calculator, eight stages from the opening page to Quit: its captures, its log, the Check's box, and the record of what was seen on all three files. |
| `vc_numbers.py`, `vc_numbers_output.txt` | every text with a digit of the final tour's pages, boxes and returned line beside the harness's for the same keys. `vc_numbers.py --dry` runs the tour's steps in the harness alone; it was run before the tours. |
| `vc_look.py`, `vc_look_1.png` | the texts of pages that tesseract did not find, cut from their captures where the harness drew them, each read by eye. |
| `vc_first_file/` | the first file's source and its tour: its captures and its log. Its returned box is `vc_first_file/vc/quit_returned.png`. |
| `vc_second_file/` | the second file's source (read back from its checked file), the log of its tour, its `vc_numbers` output and its returned box, the first box that `returned_lines()` was set beside. |
| `returned_sweep.py`, `returned_sweep_output.txt` | every program of `programs/`, the bonus and every candidate run in the harness, once with Esc at the first wait and 100 times under the monkey, and every different line it returned set as the Program Catalog's box sets it. |
| `make_ll_v7zzq.py` | Lessons Learned v7zzq from v7zzp, by exact replacements. |
| `make_docs_r38.py` | the front README, `CLAUDE.md`, `START_HERE.md`, `docs/README.md`, `verify/README.md`, `docs/test-status.md` and `candidates/README.md`, from these records. |

## What went wrong on the way, and what it taught (Lessons Learned v7zzq has each)

- **The returned line** (rule 72). The first file's line on the DNA network took six lines of the Program Catalog's box, which shows five; the 26-character count of the verify scripts had called it five, and had set it after "NetLab()", not after the name with its label. `returned_lines()` now sets a line at 179 pixels, after the name as the catalog lists it, and its lines for NetLab's final line were the calculator's, line for line.
- **A sign alone at the end of a line** (rule 73). The box breaks its lines at spaces, so "> 99.9%" can leave ">" at the end of one line and "99.9%" on the next; NetLab's returned line writes "over 99.9%" and "under 0.1%".
- **A chance that 12 digits make 1** (rule 74). The model of 12 digits found chances that are not 1 by the tables (the other state's rows still had chances above 0) printed as "100%", because 12 digits had rounded them to 1; NetLab keeps such a chance at 0.99999999999 (`nwUnder1`).
- **Near ties** (rule 62, which stands). Over 300 random sets of tables, 404 of 406,812 texts (0.10%) were written by the model differently from the exact numbers' texts; every one of them lies within one unit of its 12th digit of a place where the text changes, 390 of them exactly on it. The model's numbers were off by up to 8.6 units of their 12th digit, and the first version of the check counted texts within 10 units apart for that reason; one unit is enough, as the fleet's rule 62 says.
- **A prefix free of every other program's words** (§5). The first choices for NetLab's prefix, `nl` and `nt`, are the first letters of locals of RankLab and of others (`nlCm`, `nlK`, `ntK`), which GlassLab's helpers would have become; `nw` is spelled like no word of another program, and the verify script (S8) checks every one of NetLab's names against every word of the other 41 programs and the bonus.
- **Before any calculator saw it**: the gate's check found a parameter spelled like the built-in `INV`; the rows of Table 13.8 were built after the menu that lists them; a table's tiny numbers were written as 0; four lines were wider than their room; the page of the tables set a box's name over its numbers; a refusal took six lines of its box; and one help sentence used an idiom.
- **The tour's own check** (§16). Tesseract read "Tap a state" as "TapaState", and the tour stopped at its check of the note; the tour's checks ignore case now.
- **Six help sentences made plainer** after the second file's help was read whole: what "it" and "its" refer to is said each time, and "the other way round" is gone.

## Not done

- NetLab has not run on a G1 or a G2. The change note's device checklist says what to look at first.
- The returned lines of the fleet that `returned_sweep.py` found too long for the Program Catalog's box are listed in `returned_sweep_output.txt`; no program of `programs/` was changed in this round.
- The second volume's text for NetLab, its appendix, is not written yet.
