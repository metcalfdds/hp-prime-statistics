# Round 95 (20 December 2026): DrugSampLab beta ver02, starter pack v44, Prime Loader v3l

Roger decided that the drug-sampling program is called DrugSampLab, to take the medical sense out of its name, and the Arbiter recorded it in the BUS (the Statisticles AI Workflow & Handoff Plan) on 20 December 2026, with Claude's part: the program's name, its file, the Prime Loader's entry and the program's own help and title text. Roger to Claude, the same day: "do the DrugSampLab rename now".

**The program was no longer called SeizureLab.** The BUS entry speaks of renaming SeizureLab, but that program was renamed ExhibitLab on 4 November 2026 (beta 1d), when Roger first asked for a name without "seizure", and it was ExhibitLab beta ver01 until this round. So this round renames ExhibitLab to DrugSampLab, and the Loader takes off copies under both old names.

## DrugSampLab beta ver02

ExhibitLab beta ver01 under its new name. Its version number goes on from ExhibitLab's, as ExhibitLab's went on from SeizureLab's.

- `make_drugsamplab_ver02.py` builds it from ExhibitLab beta ver01 by exact replacements: the banner, the Launch line, the credit for AI assistance in the house's words, a version note, the line on the Triola programs, the title page's frame, the eight help pages' headers, the EXPORT, the menu's title and the line returned to Home. The menu's title is "DrugSampLab N=100, c=0.95" now, because a CHOOSE title shows 31 characters, and the old form had already lost its end once N had four digits. The Home exports keep their names (EX_N to EX_TLB) and the routines keep their sz_ names.
- `../verify_DrugSampLab_beta_ver02.py`: 27 passed, 0 failed (its output is beside it), with 300 runs of the monkey test (`monkey_DrugSampLab_beta_ver02.txt`).
- `gate_DrugSampLab_beta_ver02.txt`: PASS, the kit's lint 0 errors.
- The Virtual Calculator (`vc/vc_record.txt`): Check gave "No errors in the program". The checked file, collected before anything ran, is `checked/DrugSampLab_beta_ver02_checked.zip`. A tour showed the new name on the title page, the menu, help page 1 and the line returned to Home (`vc/t04_title.png` to `vc/t08_home.png`).
- `docs/changes/DrugSampLab_beta_ver02_CHANGES.md` has the lines and the device checklist.

## Starter pack v44, and the pack builder v10

Two passes (`pack_v44_pass1_output.txt`, `pack_v44_pass2_output.txt`): every file is v43's but DrugSampLab's, which takes ExhibitLab's place, and `READ_ME_FIRST.txt`. `docs/changes/StarterPack_v44_NOTES.md`. `tools/make_pack_index_v1.py` wrote `starter-pack/index.html` again.

**The pack's step 2 did not cover a new name.** Step 2 tells a student who copies the files by hand to move the older copies out first. Its rule for an older copy, "a file with no label in its name ... or with a lower number in its label", does not catch `ExhibitLab_beta_ver01.hpprgm`, which holds every routine of DrugSampLab under the same names. `make_pack_tool_v10.py` made `tools/make_starter_pack_v10.py` from v9 (and removed v9) with one sentence more: "DrugSampLab was called ExhibitLab, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and SeizureLab.hpprgm are older copies of it too."

## The Prime Loader v3l, and its tests

- `make_v3l.py` made `prime-loader/build_loader_v3l.py` and `loader_template_v3l.html` from v3k's. The catalog's entry is DrugSampLab, Volume III lists it after DNAMixLR, and `RENAMED` puts its old names (SeizureLab, ExhibitLab, ExhibitLab_beta_ver01, oldest first) after its own older names, so that the page takes them off on both routes. `build_loader_v3l_output.txt`: the largest Sample, Sample 5 (Volume III), is 1,459,090 characters, under the hard limit of 1,500,000. `tools/make_site_pages_v1.py` wrote `program-index/` and `math-labs/` again from the new page.
- **The Loader's test.** `test_loader_v3k_on_v3l_output.txt` is the old test's run on the new page: 187 PASS and 5 FAIL, the failures being the page's version (four places), the label check, which did not allow a program's old names, and the cable's counts. `make_test_v3l.py` makes `prime-loader/tests/test_loader_v3l.js` from it by exact replacements, and adds check 5d: with ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and SeizureLab.hpprgm on the Virtual Calculator, loading DrugSampLab moves all three into the backup, byte for byte, and the report names them. No check is dropped. `test_loader_v3l_output.txt` is its run on v3l and pack v44: 194 PASS, 0 FAIL (round 93's test had 192; the two more are check 5d). `pages_a11y_output.txt`: the accessibility check of the two pages.
- The cable's own test: `make_usbtest_r95.py` gives A18, F1 and F2 the new counts (6,659,073 characters, 211,489 reports of a G1, 13,054 of a G2): 92 PASS and 3 FAIL before (`usbtest_before_output.txt`), 95 PASS after (`usbtest_after_output.txt`).
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed.

## Run on Windows

Earlier rounds ran these checks on a Linux machine. This round ran them on Roger's Windows 11 PC, and four things were needed that the scripts do not say:

- **SciPy**, for the harness's statistics functions (`pip install scipy`, here into a separate Python environment).
- **`monkey_win.py`**: the monkey stops a run that takes too long with `signal.alarm`, which Windows does not have. This wrapper runs `tools/monkey_v1b.py` unchanged with a timer thread in its place; a run that never ends was stopped after its seconds and reported as FREEZE. `verify_DrugSampLab_beta_ver02.py` uses it where `signal.SIGALRM` is missing.
- **Node.js and Playwright** (Node 26.15.1 from nodejs.org, its SHA-256 checked against nodejs.org's list; Playwright 1.66.1 and its Chromium), and an `unzip` on the PATH, which the Loader's test calls.
- **hp-prime-kit with `hpkit/usb.py`**, for the cable test's reference: the copy in `Community_Library` (1 October 2026) has none, so the kit's GitHub repository (commit b455e82, 9 November 2026) was used, with `HPKIT` naming it.

Python's output on Windows needs `-X utf8`, because the pages show p with a subscript 0.

## Left for later

- **DataLoad's help page 4** (written "page 3" here at first; beta 1i made help four pages) lists "FitCheck, ExhibitLab" among the programs that read its lists. Changing it needs DataLoad beta ver02, a new Data Loader page (its steps name DataLoad as the Program Catalog shows it) and a new capture of the book's figure of that page. Round 96 did the first two (`../round96/README.md`).
- The book's manuscript, its Appendix F draft (`docs/book/Appendix_F_For_HP_programmers_Draft105.md`) and the website name ExhibitLab. They belong to the book's and the website's writers, and the BUS entry of this round says where.
- The screens still use the word "seizure" where it means the drugs a laboratory receives (the set-up form's title, "Seizure and claim", and help page 2), as the forensic guidelines do. Only the program's name changed.
