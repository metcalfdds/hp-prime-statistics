# Round 136 (23 December 2026): the student downloads, built again with round 135

Round 135 gave 27 programs the next version: each now says in words the short forms that its screens use. The downloads still held the versions before that. **No program changed in this round.**

| Download | Before | Now |
|---|---|---|
| Starter pack | v50 | **v51**: the 27 programs of round 135 in their new version (`docs/changes/StarterPack_v51_NOTES.md` lists them); the other 38 files are v50's, byte for byte |
| Prime Loader | v3u | **v3v**: built from v51. One number in its build changed (see "StatDist and the 250,000") |
| Data Loader | v13 | **v14**: its page names DataLoad as the Program Catalog shows it, and that name is now `DataLoad_beta_ver06` |
| Program index, Math Labs page | made from v3u | made from v3v; all 64 links go to today's files |
| Math Labs' zip, CipherLab's zip, the games and the showcase programs | of round 134 | not changed: round 135 did not change them |

## The Virtual Calculator

Each of the 27 programs was Checked alone on a clean Virtual Calculator, five calculators side by side: **"No errors in the program", 27 of 27.** Nothing was run on these files. The file each calculator wrote back is the one in the downloads. `vc/vc_record.txt` says how and gives each file's SHA-256, a long number worked out from the file that changes if anything in the file changes. `vc/checks_27.png` shows the 27 screens.

The pages that round 135 changed were then run and read on other calculators, whose files were thrown away: `verify/round135/calculator_check.md`.

## The ten Samples are as they were

A Sample is a part of the course that the Prime Loader puts on a real calculator in one go. Each Sample holds the programs it held, under the same number, and each is under Roger's limit of 1,500,000 characters:

| Sample | Programs | Characters by cable | In v3u |
|---|---|---|---|
| 1. Volume I (data, probability, and distributions) | 13 | 1,389,532 | 1,384,684 |
| 2. Volume I (sampling, estimates, and tests for means) | 8 | 974,459 | 970,949 |
| 3. Volume I (counts, relationships, and groups) | 8 | 1,209,265 | 1,205,284 |
| 4. Volume II (research methods) | 12 | 552,452 | 551,721 |
| 5. Volume III (evidence and likelihood ratios) | 8 | 780,601 | 779,934 |
| 6. Volume III (data, error rates, and risk) | 7 | 821,412 | 818,857 |
| 7. Volume III (FDAES by itself) | 1 | 294,002 | 293,397 |
| 8. Volume III (FinanceLab by itself) | 1 | 323,372 | 322,968 |
| 9. Volume IV (advanced statistics) | 7 | 858,577 | 858,577 |
| 10. Volume IV (EpiStats by itself) | 1 | 322,182 | 322,182 |

## StatDist and the 250,000

The Loader's build puts a program of more than a set number of characters in a Sample by itself. The number was 250,000, and three programs were over it: FDAES, FinanceLab and EpiStats.

**StatDist grew past it.** With its new words StatDist is 250,368 characters by the cable; it was 249,561. The build stopped, because StatDist would have left Sample 1 for a Sample of its own, which the build does not allow for a program of Volume I. An eleventh Sample would also have changed the page and the numbers of the Samples that students and the book know.

**The number is now 260,000** (`ALONE_AT` in `build_loader_v3v.py`). It was chosen in round 72, not measured: EpiStats, at 322,000 characters, is the only long program that a real calculator has been seen to refuse with other programs sent behind it. The same three programs go alone as before, and StatDist stays in Sample 1 with twelve others. The test `test_loader_v3v.js` holds the new number.

**What this does not show:** that a real calculator takes a 250,368-character program with others behind it as it took one of 249,561. Nothing says it would not; no one has tried it.

## Making room

Before a Sample goes on by the cable, the page takes the older copies of every program off, one name every 0.3 seconds. There are 485 names now, where v3u had 458, because 27 programs took a new version. Before Sample 1 that is 472 names, or 2 minutes 22 seconds, before the first program is sent (2 minutes 14 in v3u). The page says that a part of the course "takes three or four minutes", and no sentence of the page changed.

Roger's choice from round 134 is still open: take off only the names that were in a download at some time, or send the deletes closer together after a trial on a real G1 and G2.

## Tests

| Test | Result |
|---|---|
| Every program in the downloads against the repository's text (`compare_downloads.py`) | 20 PASS, 0 FAIL |
| The Prime Loader in Chromium (`prime-loader/tests/test_loader_v3v.js`) | 200 PASS, 0 FAIL (57 minutes) |
| The cable's code with today's programs, against a pretend calculator (`prime-loader/usb/tests/test_usb_core_v3d.js`) | 95 PASS, 0 FAIL |
| The Data Loader's page (`data-loader/tests/page_check_v14.js`), which reads the new Prime Loader, and its core | 50 PASS, 0 FAIL; 34 PASS, 0 FAIL |
| Accessibility of the pages (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL |
| The repository's own check (`tools/current_check_v3.py`) | 0 failed |
| Every saved test of the programs (`verify/round*/test/`, `verify/standard/tests/`) | 124 tests, 11,457 checks passed, 0 failed |

The cable's test and the Loader's test have new numbers where they count the programs' characters and reports (`make_usbtest_r136.py`, `make_test_v3v.py`): 7,342,998 characters in all, 233,197 reports to a G1 and 14,384 to a G2. The pretend calculator is a program on a PC, not a calculator.

The Loader's page, the Data Loader's page, the program index and the Math Labs page were also opened in a browser at a phone's width (375 dots), from a server on this PC: each showed its new version and the new names, and none ran off the side of the screen. The Data Loader's table of pasted data is wider than a phone and scrolls sideways in its own box, as before.

## Not done

- **Not tried on a real G1 or G2.** A first load by the cable of Sample 1, the largest, would be the one to try: it would show whether StatDist goes on with the others as before, and whether "three or four minutes" is right.
- **The website is not changed, and nothing on it breaks.** Each button of its download page fetches the newest pack, the newest Prime Loader, or a program's file and source text from `main`, by the labels in `starter-pack/README.md`, and the page names no version of them. What round 134's account says of the three casino games and Sudoku there still holds.
- **The Math Labs' web pages and the PDF of their notes** have the wording from before round 133.

## Files

`make_v3v.py`, `make_test_v3v.py` and `make_usbtest_r136.py` made the new page's build and the tests from the last ones by exact replacements; `make_dl_v14.py` made the Data Loader's files; `make_docs.py` changed the documents and wrote the pack's notes; `vc/make_record.py` made the table of the Checks. Each `*_output.txt` is what the tool or the test of that name printed; folders outside the repository are left out of them.
