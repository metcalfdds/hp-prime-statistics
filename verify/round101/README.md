# Round 101 (21 December 2026): the ten programs of "probability" and "proportion", Checked, zipped, and the Prime Loader v3r

Pull request #120 changed the words on the screens of six Math Labs and four parts of CipherLab: they say "probability" and "proportion" where they said "chance" and "share", as the other Statisticles do (Roger, 21 December 2026). Only words in quotation marks and comments changed (`words_only.py`, below). Each program took its next version:

- EuclidLab_Claude, PerfectNumberLab_Claude, PiDigitsLab_Claude and PrimeRaceLab_Claude 1.01;
- FirstDigitLab_Claude and LogicLab_Claude 1.02;
- CipherLab1_Claude 1.02, CipherLab2_Claude 1.04, CipherLab4_Claude 1.02 and CipherLab5_Claude 1.01.

Roger then asked, on the same branch: "1) run and step through the ten changed programs on the Virtual Calculator; 2) put the checked calculator files into MathLabs_hpprgm.zip and CipherLab_hpprgm.zip; 3) rebuild the Prime Loader with them". This round does those three things.

## Only words changed

`words_only.py` and `words_only_output.txt` compare each of the ten programs with the file main had before pull request #120 (commit 266ae8e):

- With every quoted text emptied and every comment taken out, the two files are the same, line for line. No calculation, name or key changed.
- hp-prime-kit's lint finds the same errors and warnings, kind for kind, in main's file and the new one: 0 errors in the six Math Labs and CipherLab1, and in CipherLab2, 4 and 5 the one error ("unbalanced") that main's files have too.
- The quoted texts that still say "chance" or "share" are listed: "share" as a verb ("They share no factor", "share a birthday", "shared"), and the locked example message of CipherLab, whose words are the plain text the labs count. The rule keeps both.

## 1. The Virtual Calculator

`vc/vc_record.txt` says what was done, step by step, with the pictures it names in `vc/`.

- **Check.** hp-prime-kit wrote each program's file from its `.txt` (each "reads back correctly: True"). The ten files went into the calculator's folder with the calculator closed. In the calculator each was found in the Program Catalog, opened in the editor (its title and its new version line show) and Checked: **all ten gave "No errors in the program".**
- **The checked files.** The calculator was closed before anything ran, and the ten files it had written back were collected. Each holds the source of its `.txt`, character for character, and a compiled block, which the kit's own files did not have. They are kept in `checked/`, each in `<Name>_checked.zip`, dated when the calculator wrote it. Their SHA-256 values are in `vc/vc_record.txt` and `make_zips_output.txt`.
- **The step-through.** Each program was then run from the Program Catalog and walked, by key presses, to every screen whose words changed, and through its About pages. Every changed line of the ten programs' screens came up and reads as intended, and none is cut off, with one exception. PrimeRaceLab's red line "p < 0.05: evidence against equal proportions." cannot come up: `prime_race_p.py` shows that no N the lab takes, from 100 to 100,000, gives p < 0.05 in either of its tests. That line is shorter than its green twin, which did come up in the same place and font. What each walk showed is in `vc/vc_record.txt`.
- **Two walks went wrong and were done again.** The first steps for CipherLab2 and CipherLab4 tapped OK after a form that Enter had already closed. The steps after that ran on the wrong screens and typed into the calculator's own copy of each program in its editor. That happened after the checked files had been collected, so the zips are not affected. The two checked files were copied back into the calculator, and the walks were done again correctly (`vc/vc_record.txt`, part 3).
- At the end the calculator's folder was put back as it was before the round, file for file.

## 2. The two zips

`make_zips.py --checked verify/round101/checked` writes `math-theory-claude/MathLabs_hpprgm.zip` and `cipherlab/CipherLab_hpprgm.zip`. Before it writes, it checks each of the ten checked files again (the source is its `.txt`, and the compiled block is there). Each zip is rebuilt from the one on main: only the changed programs' files are replaced, and every other file stays byte for byte, with its date. The six other Math Labs and CipherLab3_Claude are unchanged. Each zip keeps main's way of writing an entry. In CipherLab's that means no permissions: Python's zipfile writes 600 when it is given none, so the script sets that field back to 0, and CipherLab3_Claude's entry is main's, byte for byte. `make_zips_output.txt` is its output, with the ten SHA-256 values.

## 3. The Prime Loader v3r

- `make_v3r.py` made `prime-loader/build_loader_v3r.py` and `loader_template_v3r.html` from v3q's by exact replacements: their names, a version note, and `LAB_VERSION`, which now gives the six Math Labs their new versions. v3q's build, template and page are gone, as v3p's went in round 100.
- `build_loader_v3r_output.txt`: the same as v3q's, except that the twelve Math Labs are 416,900 characters by the cable (415,556 in v3q), the embedded files are 2,564 bytes more (the six labs), and the page is 4,143,724 bytes. The 64 programs are starter pack v47's, so every Sample is as before, and the cable's own test, which tests the pack, was not run again. CipherLab is not in the Loader, as before.
- `catalog_diff_v3r.py` and its output compare the two built pages:
  - **The catalog** differs only in `loader` and in the six labs of this round (their versions, their sizes and where their source sits in the file). The other six labs are as before.
  - **The embedded files** are v3q's 78, with the six labs' files changed. Each embedded Math Lab is the Math Labs zip's, byte for byte.
  - **The rest of the page** differs in the template's version note only.
- `tools/make_site_pages_v1.py` wrote `math-labs/` and `program-index/` again; both now name v3r as their source.
- `current_check_output.txt`: `tools/current_check_v3.py`, 0 failed. Among its checks: the site's Prime Loader is v3r, and it carries pack v47 file for file and the Math Labs as their zip has them.
- `pages_a11y_v1_output.txt`: the accessibility check of the Prime Loader v3r and the Data Loader v11, 32 PASS, 0 FAIL.
- `make_test_v3r.py` makes `prime-loader/tests/test_loader_v3r.js` from v3q's: the page's version, FirstDigitLab_Claude 1.02 in part 15, and one new check there, that the six labs of this round are in the catalog with their new versions, the other six are 1.0, and all twelve are checked. No check is dropped. Part 15 already compares every Math Lab the page puts on the Virtual Calculator, and by the cable, with the Math Labs zip. `test_loader_v3r_output.txt`: 200 PASS, 0 FAIL (v3q's 199 and the new check).
- `make_loader_docs.py` puts v3r into `CLAUDE.md` and `prime-loader/README.md`, adds this round to CLAUDE.md's rule on the two words and to `verify/README.md`. It takes its counts from the saved outputs.

## The notes

`make_docs.py` changes the line "Not yet Checked on the Virtual Calculator in this version" in the ten notes files, and the sentences of `math-theory-claude/README.md` and `cipherlab/README.md` that said the zips and the Loader still held the earlier files.

## Left for later

- The ten new versions ran on the Virtual Calculator only, not yet on a G1 or a G2.
- A book figure or screen capture of one of the changed screens still shows the old words, and needs a new picture (round 81's rule: "…and screenshots").
- `math-labs/index.html` says all 12 Labs were tested on 18 December (LogicLab on 19 December), with every screen stepped through. The sentence is fixed in `tools/make_site_pages_v1.py` and does not name the versions of 20 and 21 December. Flagged, not changed.
