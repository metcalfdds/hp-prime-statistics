# Round 96 (20 December 2026): DataLoad beta ver02, starter pack v45, the Data Loader v11, the Prime Loader v3m

Round 95 renamed ExhibitLab DrugSampLab, and left one place in the programs that still named ExhibitLab: DataLoad's help page 4, "Then run", which lists the programs that read what DataLoad loads. (Round 95's notes called it page 3, as the note of beta 1d does; beta 1i made help four pages.) Roger to Claude, the same evening: "Go ahead with the next request if we can get done". This round changes that line, and everything that names DataLoad by its label changes with it.

## DataLoad beta ver02

- `make_dataload_ver02.py` builds it from beta ver01 by exact replacements: the banner, the credit for AI assistance (its months), a version note, and the help line, which now reads "FitCheck, DrugSampLab". No statement, number or other word on the screen changed.
- `../verify_DataLoad_beta_ver02.py`: 20 passed, 0 failed (its output is beside it), with 300 runs of the monkey test, writing the D and C lists (`monkey_DataLoad_beta_ver02.txt`; on Windows under `../round95/monkey_win.py`).
- `gate_DataLoad_beta_ver02.txt`: PASS, the kit's lint 0 errors, the same tallies as beta ver01.
- The Virtual Calculator (`vc/vc_record.txt`): Check gave "No errors in the program". The checked file, collected before anything ran, is `checked/DataLoad_beta_ver02_checked.zip`. A tour showed the menu, the four help pages (`vc/t08_help4.png` is page 4, with the new line) and the line returned to Home.
- `docs/changes/DataLoad_beta_ver02_CHANGES.md` has the lines, what the book's Figure A.6 would show now, and the device checklist.

## Starter pack v45

Two passes (`pack_v45_pass1_output.txt`, `pack_v45_pass2_output.txt`, 65 checked lines). Every file is v44's, byte for byte, but DataLoad's, which takes beta ver01's place, and `READ_ME_FIRST.txt`, whose version line and DataLoad line changed. `docs/changes/StarterPack_v45_NOTES.md`. `tools/make_pack_index_v1.py` wrote `starter-pack/index.html` again. The pack builder is still v10.

## The Data Loader v11

The Data Loader names DataLoad as the Program Catalog shows it, in step 4 and in two lines of the note that goes into the zip, and reads the label from `programs/`. `make_dl_v11.py` made `data-loader/build_page_v11.py` and `tests/page_check_v11.js` from v10's with the new names and a note, and `page_template_v11.html` as v10's template word for word. The built page differs from v10's in those three lines only. `data-loader/tests/page_check_v11_output.txt`: 50 PASS, 0 FAIL. The v10 page, build and template are gone.

## The Prime Loader v3m, and its tests

- `make_v3m.py` made `prime-loader/build_loader_v3m.py` and `loader_template_v3m.html` from v3l's: their names and the version note, nothing else, because the build reads each label from `programs/` and links the newest Data Loader page (it stops when that page names another DataLoad than `programs/` holds). `build_loader_v3m_output.txt`: Sample 1, which carries DataLoad, is 1,261,878 characters; the largest Sample is still Sample 5, 1,459,090, under the limit of 1,500,000. DataLoad's older names are DataLoad and DataLoad_beta_ver01. `tools/make_site_pages_v1.py` wrote `program-index/` and `math-labs/` again. The v3l page, build and template are gone; its test stays.
- **The Loader's test.** `make_test_v3m.py` makes `prime-loader/tests/test_loader_v3m.js` from v3l's: the page's version and the cable's counts (6,659,658 characters, 211,507 reports of a G1 and 13,055 of a G2, under 214 names). No check is dropped. `test_loader_v3m_output.txt`: the run was under way when the round was first committed (142 PASS, 0 FAIL by then); its whole output follows in the next commit.
- **The cable's own test** sends DataLoad as its program of middle size, by its name in the pack. `make_usbtest_r96.py` gives its code the new name (31 places) and DataLoad's new size (49,521 characters, 99,090 bytes in 97 reports, a reply of 99,056 bytes), and A18, F1 and F2 the new counts. `usbtest_before_output.txt` is the run with only the name and the characters changed: 90 PASS and 5 FAIL (A18, D6, E2, F1 and F2), whose printed numbers gave the rest. `usbtest_after_output.txt`: 95 PASS, 0 FAIL. The reference was built with hp-prime-kit's GitHub copy (b455e82), as in round 95.
- `pages_a11y_output.txt`: `tools/pages_a11y_v1.js` on the Loader v3m and the Data Loader v11, 32 PASS, 0 FAIL.
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed: among its checks, the site's Prime Loader is v3m and carries pack v45 file for file, and the site's Data Loader is v11 and names `DataLoad_beta_ver02`.

## Also in this round

Round 95's notes said "help page 3" for DataLoad's page that names the programs; `docs/changes/DrugSampLab_beta_ver02_CHANGES.md` and `../round95/README.md` now say page 4 and point here.

## Left for later

- **Figure A.6** of the book's Appendix A shows `DataLoad_beta_ver01` in the Program Catalog. A new capture would show `DataLoad_beta_ver02`, 98 KB as copied in and 104 KB once checked and run on the Virtual Calculator. The figure, its caption and the text around it belong to the book's writer; the BUS entry of this round says so.
- The book's manuscript, its Appendix F draft and the website still name ExhibitLab (round 95's note).
