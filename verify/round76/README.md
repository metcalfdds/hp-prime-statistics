# Round 76: a tap on a program's name opens the program's text (9 December 2026, afternoon)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Roger had put three *Statisticles* on his iPad, and at 13:01 he wrote: "in the Programs list if i select the program with up/down arrows and click Run it runs. If I just tap on the screen it goes to Check. Does that sound right?" It is right. We tried it at once: on the Virtual Calculator 2.4.2 (build 2026-09-09), at 13:02, one tap on the name AnovaLab_beta_ver01, which was not highlighted, opened AnovaLab's text in the editor, whose soft keys are Cmds, Tmplt, Page, More and Check; Esc went back to the Program Catalog with AnovaLab highlighted, and Run then ran it with no Check. At 13:05 Roger wrote: "tapping on a progam not highlighted seems to go to Check", and, of the sentence about the Check screen that the Prime Loader page had carried since 18 November: "Replace it--woo hoo! we figured it out!"

So this round sets the instructions right wherever a page of ours told a reader to tap a program's name. **No program changed.**

## What was wrong, and what the pages say now

The old instruction, in the starter pack, on both pages and in the notes inside the showcase zips, was "tap the program, then tap Run". A reader who did that saw the program's text in the editor, with **Check** at the bottom right, and not the program. The Loader page explained that screen with Roger's sentence of 18 November:

> Occasionally a program will start on the Check screen, showing its text, instead of running. Tap Check; when that is finished (it says "No errors in the program"), tap OK, press Esc, and tap Run: it will run normally from then on. Right now we're not sure why it does that, but we're working on it.

The new instruction is "move the highlight to the program with the up and down arrow keys, then tap **Run**", and the first place on each page adds "Do not tap the program's name, because a tap opens the program's text instead of running the program; if that happens, press Esc, then tap Run." Where Roger's sentence stood, the Loader page now says:

> Do not tap a program's name to choose it, because a tap opens the program's text, with Check at the bottom right, instead of running the program. If that happens, press Esc, and then tap Run: the program is highlighted now, and it runs. That tap is why a program sometimes seemed to start on the Check screen. If Run ever does nothing, move the highlight to the program, tap Edit, tap Check (it says "No errors in the program"), tap OK, press Esc, and tap Run; once is enough.

The sentences that take a program off a calculator ("tap its name, tap More, then Delete") were wrong in the same way: **Delete** is in the menu of the Program Catalog's **More** key, and a tap on the name leaves the catalog for the editor, where **More** opens a different menu. They now begin with "move the highlight to its name with the up and down arrow keys".

**The calculator was doing what its User Guide says.** The guide's section on editing a program says to tap the program, or to highlight it with the arrow keys and press Enter, and that the Program Editor then opens; its section on running a program says to highlight the program in the Program Catalog and tap Run. Our own Lessons Learned, §16, has said since October "tap the program (it opens in the editor)", for the Check before a first run.

## The files

| File | What it is |
| --- | --- |
| `make_round76.py` | makes `tools/make_starter_pack_v9.py`, the Data Loader v10 (template, build and test) and the Prime Loader v3c (template, build and test) from the versions before, each by exact, counted replacements, and removes the versions before; it stops if a page still says "tap its name" |
| `pack_v36_output.txt`, `pack_v36_sha256.txt` | the build of starter pack v36: "checked files: 64 of 64", and the zip's SHA-256 |
| `pack_compare.py`, `pack_compare_output.txt` | starter pack v36 beside v35, file for file: 68 files the same byte for byte, and `READ_ME_FIRST.txt` different in its first line and in the two sentences |
| `build_loader_v3c_output.txt` | the build of the Prime Loader v3c from pack v36 |
| `../../prime-loader/tests/test_loader_v3c_output.txt` | the Loader's test in Chromium: 190 PASS, 0 FAIL |
| `test_core_v2_output.txt`, `../../data-loader/tests/page_check_v10_output.txt` | the Data Loader's two tests: 34 PASS, 0 FAIL, and 50 PASS, 0 FAIL |
| `pages_a11y_output.txt` | `tools/pages_a11y_v1.js` on the two pages: 0 FAIL |
| `current_check_output.txt` | `tools/current_check_v1.py`: 0 failed |
| `make_showcase_readme.py`, `make_showcase_readme_output.txt` | writes the `READ_ME_FIRST.txt` inside the checked zips of FieldLab, TrussLab and SpatterLab again, with the new instruction, and keeps each `.hpprgm` byte for byte (MandelLab's zip holds no such note) |
| `vc_tap_test.py`, `vc_record_r76.txt`, `vc_tap/` | the test on the Virtual Calculator, step by step, with a capture of each step |
| `make_docs_r76.py` | the round's documents: Lessons Learned v7zzzl (rule 141), `CLAUDE.md`, the READMEs, the pack's notes and this page |

## What the Virtual Calculator showed

The first test was made at 13:02, and it is the one described above; `vc_tap/0_first_test_1302_editor.png` is its capture of AnovaLab's text. A second test at 13:37, by `verify/round76/vc_tap_test.py`, which keeps a record (`verify/round76/vc_record_r76.txt`) and a capture of each step, showed the same with IconProbe_beta1, and it showed that one tap on a name that is already highlighted opens the text too. **Enter does what a tap does**: with a program highlighted, Enter opened the program's text on the Virtual Calculator, as the guide says, so no instruction of ours says to press Enter in the Program Catalog. The record's last line: a tap on a name that is not highlighted, the editor; Esc, the catalog, with that program highlighted; a tap on the highlighted name, the editor; Enter on the highlighted row, the editor; Run, the program's first page.

## What was tested, and what was not

- **Tested on the Virtual Calculator** 2.4.2 (build 2026-09-09): the tap, Esc and Run, as above.
- **Seen by Roger on his iPad** (HP Prime Pro): a tap on a name that is not highlighted goes to the screen with Check; the arrow keys and Run run the program.
- **Not tried on a G1 or a G2.** They run the same firmware as the Virtual Calculator, so we expect the same, and the new instruction is right either way.
- **The two pages** were opened in Chromium by their tests, which read the new sentences on the page; the accessibility check found nothing.
- **No program was Checked again**, because no program changed: every program file of pack v36 is v35's.

## What was left as it was

- **The device checklists of the change notes written before this round** say "tap it, tap Run". They are records, and they stay; Lessons Learned rule 141 says how to read them.
- **The checked zips of round 72** (`verify/round72/checked/`) carry the old sentence in their `READ_ME_FIRST.txt`. They are that round's records, and the programs inside them reach a reader through the starter pack and the Loader, whose instructions are the new ones.
- **The counts of "What ran afterwards"** in `prime-loader/usb/README.md` stand. How each program was chosen on 18 and 19 November, by a tap or by the arrow keys, was not written down, so the tap is the likely reason for the programs that "opened the editor at Run", and it is not a proved one.
- **The book** says "tap the program ... and tap Run" in most chapters. The manuscript is in the private repository, and its prose is ChatGPT's to edit; a note there gives the rule and a sentence to adapt.
