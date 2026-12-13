# Round 81: "probability" and "proportion" on the screens of 48 programs, starter pack v38 and the Prime Loader v3e (13 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

On 12 December 2026 Roger read a draft of the book and wrote: "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability". The book was rewritten. Its figures are captures of the programs' screens, and the screens still said "chance" and "share", so on 13 December he wrote: "Well,change the wording in the programs" and "...and screenshots".

This round changes the words on the screens. Every text that a program of the main set puts on the screen now says "probability" for the chance of something; where chance did something, the text says what is random (a random draw, at random, random variation, random scatter, random guessing, a random match; for two raters, coincidence and the expected agreement); and it says "proportion" for a share of a whole. That is 561 changed lines in 48 of the 64 programs, each program's title line among them. Each of the 48 has the next number of its label. Only text inside quotation marks changed, and the headers: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line.

The round has three parts, which are three commits: the five programs whose screens are in the book's figures (TankLab, MontyLab, RiskLab, SampleLab and AgreeLab), then 29 programs, then 14.

## The 48 programs

| Program | Was | Is | Replacements in the build |
| --- | --- | --- | --- |
| AgreeLab | ver02 | ver03 | 31 |
| AnovaLab | ver01 | ver02 | 9 |
| BayesLab | ver01 | ver02 | 9 |
| BayesTree | ver02 | ver03 | 7 |
| BenfordLab | ver01 | ver02 | 16 |
| BiNorm3D | ver02 | ver03 | 2 |
| CICatcher | ver01 | ver02 | 12 |
| CentralLimit | ver01 | ver02 | 3 |
| ChiTable | ver01 | ver02 | 2 |
| CoinLab | ver02 | ver03 | 5 |
| ConfoundLab | ver01 | ver02 | 2 |
| CorrLab | ver02 | ver03 | 2 |
| DNAMixLR | ver02 | ver03 | 3 |
| DescribeLab | ver01 | ver02 | 4 |
| DesignChooser | ver01 | ver02 | 15 |
| DiceLab | ver02 | ver03 | 3 |
| EpiStats | ver01 | ver02 | 8 |
| ErrorRate | ver01 | ver02 | 11 |
| FishLab | ver03 | ver04 | 9 |
| FitCheck | ver03 | ver04 | 17 |
| GaltonBoard | ver01 | ver02 | 3 |
| GlassLab | ver02 | ver03 | 11 |
| HotSpotLab | ver01 | ver02 | 18 |
| IDLab | ver02 | ver03 | 23 |
| LRLab | ver03 | ver04 | 16 |
| LineupLab | ver02 | ver03 | 15 |
| MeasureLab | ver01 | ver02 | 2 |
| MetaLab | ver01 | ver02 | 16 |
| MontyLab | ver01 | ver02 | 9 |
| NetLab | ver02 | ver03 | 61 |
| NetworkLab | ver01 | ver02 | 2 |
| OCLab | ver01 | ver02 | 11 |
| ProfileLab | ver02 | ver03 | 40 |
| RRLab | ver01 | ver02 | 15 |
| RTMLab | ver01 | ver02 | 8 |
| RankLab | ver01 | ver02 | 7 |
| RateLab | ver01 | ver02 | 10 |
| RegressLab | ver01 | ver02 | 8 |
| ResampLab | ver01 | ver02 | 4 |
| RiskLab | ver01 | ver02 | 12 |
| SampleLab | ver01 | ver02 | 18 |
| ScatterLab | ver01 | ver02 | 5 |
| SeriesLab | ver01 | ver02 | 2 |
| StudRange | ver01 | ver02 | 1 |
| SurvLab | ver01 | ver02 | 2 |
| TDist3D | ver01 | ver02 | 2 |
| TankLab | ver01 | ver02 | 2 |
| TippettLab | ver03 | ver04 | 13 |

Sixteen programs did not change: 15 of them had neither word on a screen, and FDAES has only the verb ("the methods share root transparency").

**Texts that stay**, because the word is the verb "to share" or a name:

- CentralLimit: "Both panels share ONE x-axis"
- CoinLab: "Chance 12(3)"; "The difficulty of faking data.  Chance"
- DNAMixLR: "people in the same subpopulation share"
- DiceLab: "Chance 22(4)"
- FDAES: "the methods share root transparency"
- LRLab: "people share the"
- ProfileLab: "share ancestors"
- RankLab: "Tied values share the average of the ranks"
- SurvLab: "if both groups share one curve"; "the two groups share one survival curve"

## What a reader of the book needs to know

No menu item, soft key or page moved, and no number on any page changed. These names changed, each in its old place:

- GaltonBoard: the menu's seventh item is "Right-bounce probability p" (it was "Chance of a right bounce p").
- RateLab: the third soft key of the cities' page is "Towns" (it was "Chance"), and the menu's second item is "40 towns, one true rate" (it was "Chance and small towns").
- ProfileLab: the third soft key is "Father" (it was "Chance"); the page that it opens is titled "The probability that he is the father".
- NetLab: the menu's item and its page are "The tables of probabilities" (they were "The tables of chances").
- FitCheck: the menu items are "My counts D1, equally likely", "My counts D1, proportions D2", "D1 counts, equally likely" and "D1 counts, D2 proportions".
- LineupLab: the menu's item is "Type a percent, from 1 to 99%" (it was "Type a share, from 1 to 99%").
- RTMLab: the first slider is "Proportion that is luck" (it was "Share that is chance"). RRLab: the first slider is "The true proportion".

Each program's change note, `docs/changes/<file>_CHANGES.md`, lists every changed line, old beside new.

## The files

| File | What it is |
| --- | --- |
| `make_round81.py`, `batch_a.py`, `batch_b.py`, `batch_c.py`, `batch_d.py`, `r81lib.py` | the build: each new file from its file on `main` (`823b8f3`) by exact replacements, each with the number of times that it must match; the tables hold, for each program, the replacements, the header's entry, the lines to measure, the message boxes and the texts that stay. `--check` builds every file again and compares it with `programs/` |
| `fit.py`, `places.py` | the width of a text in pixels at the glyph widths of the Virtual Calculator (`../round11/glyph_widths_vc.json`), and the list of every text with one of the two words, with the room of its place |
| `draft.py`, `rules.py` | the word rules that proposed the new lines of the third part, and moved a line's last words to the next line where the line grew; every proposal was read before it went into a batch |
| `gates/` | the gate's record for each new file: PASS, the kit's lint 0 errors, 48 times |
| `../verify_round81_v1.py`, `../verify_round81_v1_output.txt`, `verify_record.json` | the round's check, 439 checks, 0 failed, and its record of the runs |
| `reflow_check.py`, `reflow_check_output.txt` | the pages of FitCheck and ResampLab, which break their paragraphs into lines themselves, built from the old file and from the new one |
| `check_log.txt`, `checked/`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the 48 Checks on the Virtual Calculator, and each Checked file, collected before anything ran |
| `vc_tour.py`, `vc_explore.py`, `vc/`, `vc_record.txt` | what was looked at on the Virtual Calculator, with the captures |
| `overlap_*.txt` | `tools/text_overlap_v1.py` on the first five programs |
| `pack_v38_pass1_output.txt`, `pack_v38_pass2_output.txt`, `pack_compare.py`, `pack_compare_output.txt` | starter pack v38, built in two passes (in the second, each of the 64 programs and the bonus is marked "checked"), and v38 beside v37: 18 files are v37's, byte for byte |
| `make_v3e.py`, `build_loader_v3e_output.txt`, `../../prime-loader/tests/test_loader_v3e_output.txt` | the Prime Loader v3e, v3d's page built from pack v38, and its test: 190 PASS, 0 FAIL |
| `make_usbtest_r81.py`, `../../prime-loader/usb/tests/test_usb_core_v3d_output.txt` | the cable's own test, which sends EpiStats by name and counts every program of `programs/`, with EpiStats's new name and the new counts: 95 PASS, 0 FAIL |
| `pages_a11y_output.txt`, `current_check_output.txt` | `tools/pages_a11y_v1.js` (32 PASS, 0 FAIL) and `tools/current_check_v1.py` (0 failed) |
| `mend_showcase.py` | the verify scripts of three showcase programs (FieldLab, TrussLab, MandelLab) read NetworkLab's routines from `programs/NetworkLab_beta_ver01.txt` and stopped when NetworkLab became beta ver02; each now reads NetworkLab's file under whatever label it has, and all three pass again |
| `make_notes_r81.py`, `make_docs_r81.py`, `make_ll_v7zzzp.py`, `facts.json` | the scripts that wrote the 48 change notes, the documents and Lessons Learned v7zzzp, and the facts of the Virtual Calculator that they quote |

## What was checked, and what was found

- **Every new file is its build, and only words changed (T1).** Each file of `programs/` is `make_round81.py`'s build of the file on `main`. Read back, with each replacement undone, it is that file. Every line that differs has the same code once the text inside its quotation marks is blanked.
- **No text on a screen of `programs/` says "chance" or "share" (T2)**, but the texts listed above. The gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` say of each new file what they said of the old one.
- **Every changed line fits (T3).** Each was measured at its widest in the room of its place: the width argument of its `TEXTOUT_P`, the widest line that the same helper draws, a message box's five lines, the five lines of the Program Catalog's box for a returned line, the 30 characters of a menu item, a soft key's slot.
- **The same keys give the same pages (T4).** 1,920 runs of random keys, the same on the old file and on the new one: 1,919 were the same in both, once the new words are read back as the old ones (1 more were ended by the 60-second clock of the computer and were not compared).
- **The lines that a program breaks itself.** FitCheck and ResampLab set a paragraph into lines when they draw it. `reflow_check.py` built those pages from both files: the same number of lines and pages in each.
- **The Virtual Calculator.** Each of the 48 was Checked: "No errors in the program". 23 of them were then run from the Program Catalog and taken to the changed places that only a calculator can show: the help line at the foot of an INPUT form, the items of a menu, a soft key's label and the box with the returned line. Every text showed whole (`vc_record.txt`, with the captures in `vc/`). The looks taught one thing: a form's help line is drawn from column 1 at the glyph widths of font 3, so it is measured in pixels, not counted in characters; two help lines of DNAMixLR beta ver02, of 58 and 58 characters, measure 387 and 359 pixels, more than the screen's 320, and are shorter in beta ver03 (290 and 298 pixels). The other 25 programs were Checked and not run there.
- **What the checks of the checking found.** The first runs of T4 failed for reasons of the script, not of a program: a new line that is the beginning of its old line was read back twice; a heading that is set against its right edge moved its left edge when its word changed; and a soft key's new name was applied to a label of a diagram with the same word. The script now reads the new run back one way only, compares a right-aligned text by its right edge, and keeps the soft keys in a record of their own. The first run over all 48 programs then failed for RiskLab at 8 of its 40 sets of keys, again for a reason of the script: RiskLab hands a changed text to a routine that glues it to "Fairness: " for a title, and the script did not read such a piece back. It does now (`glued_arg`), for that one text of the 48 programs, and the run was made again from the start. Lessons Learned v7zzzp has the rules (152 to 157).

## Not yet done

No G1 or G2 has run any of the 48 new versions. Each change note has a short device checklist.
