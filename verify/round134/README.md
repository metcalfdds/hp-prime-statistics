# Round 134 (23 December 2026): the student downloads, built again with round 133

Round 133 gave every program the next version: the opening page gives a first activity, and Help begins with a new page on how to read the result. The downloads still held the versions before that. Roger was asked what to do next, was given a plan with the downloads first, and said to go ahead. **No program changed in this round.**

| Download | Before | Now |
|---|---|---|
| Starter pack | v49 | **v50**: all 64 programs and Sudoku in the next version (`docs/changes/StarterPack_v50_NOTES.md` lists them) |
| Prime Loader | v3t | **v3u**: the same 65, and eleven Math Labs. One sentence of the page changed (see "Making room") |
| Data Loader | v12 | **v13**: its page names DataLoad as the Program Catalog shows it, and that name is now `DataLoad_beta_ver05` |
| Math Labs' zip | versions of round 130 | the eleven labs of round 133; PvsNPLab_Claude 1.02 as it was, byte for byte |
| CipherLab's zip | versions of round 130 | not changed: round 133 did not change CipherLab |
| Program index, Math Labs page | made from v3t | made from v3u; all 64 links go to today's files |
| Games and showcase programs | zips of versions from 6 to 17 December | a `_checked.zip` of today's version for each of the nine, with a note on how to load it |

## The Virtual Calculator

Each of the 85 programs was Checked alone on a clean Virtual Calculator, five calculators side by side: **"No errors in the program", 85 of 85.** Nothing was run. The file each calculator wrote back is the one in the downloads. `vc/vc_record.txt` says how and gives each file's SHA-256, a long number worked out from the file that changes if anything in the file changes. `vc/checks_85.png` shows the 85 screens.

The 85 are the 64 programs, Sudoku, eleven Math Labs, the three games and the six showcase programs. What was run of these versions on the Virtual Calculator in round 133, and what it showed, is in `verify/round133/calculator_check.md`.

## The ten Samples are as they were

A Sample is a part of the course that the Prime Loader puts on a real calculator in one go. Each Sample holds the programs it held, under the same number, and each is under Roger's limit of 1,500,000 characters:

| Sample | Programs | Characters by cable |
|---|---|---|
| 1. Volume I (data, probability, and distributions) | 13 | 1,384,684 |
| 2. Volume I (sampling, estimates, and tests for means) | 8 | 970,949 |
| 3. Volume I (counts, relationships, and groups) | 8 | 1,205,284 |
| 4. Volume II (research methods) | 12 | 551,721 |
| 5. Volume III (evidence and likelihood ratios) | 8 | 779,934 |
| 6. Volume III (data, error rates, and risk) | 7 | 818,857 |
| 7. Volume III (FDAES by itself) | 1 | 293,397 |
| 8. Volume III (FinanceLab by itself) | 1 | 322,968 |
| 9. Volume IV (advanced statistics) | 7 | 858,577 |
| 10. Volume IV (EpiStats by itself) | 1 | 322,182 |

## Making room now takes over two minutes, and the page says so

Before a Sample goes on by the cable, the page takes the older copies of every program off, one name every 0.3 seconds. There are 458 names now, where v3t had 394, because all 64 programs took a new version. Before Sample 1 that is 445 names, or 2 minutes 14 seconds, before the first program is sent. The page said that a part of the course "takes two or three minutes". It now says "three or four minutes". That is the only change in the page itself (`make_v3u.py`).

**This grows with every round that gives every program a new version: 64 more names, 19 more seconds.** Two ways to make it shorter, neither done here, and both a choice for Roger:

1. Take off only the names that were in a download at some time. Many of the 458 were only text on GitHub for a day or two. A student who pasted one of those into the Connectivity Kit by hand would then keep an older copy beside the new one.
2. Send the deletes closer together than 0.3 seconds. That gap is what a real G1 and a real G2 took on 17 November 2026, and a shorter one would have to be tried on both first.

## Tests

| Test | Result |
|---|---|
| Every program in the downloads against the repository's text (`compare_downloads.py`) | 20 PASS, 0 FAIL |
| The Prime Loader in Chromium (`prime-loader/tests/test_loader_v3u.js`) | 200 PASS, 0 FAIL (58 minutes) |
| The cable's code with today's programs, against a pretend calculator (`prime-loader/usb/tests/test_usb_core_v3d.js`) | 95 PASS, 0 FAIL |
| The Data Loader's page (`data-loader/tests/page_check_v13.js`), which reads the new Prime Loader, and its core | 50 PASS, 0 FAIL; 34 PASS, 0 FAIL |
| Accessibility of the pages (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL |
| The repository's own check (`tools/current_check_v3.py`) | 0 failed |
| Every saved test of the programs (`verify/round*/test/`, `verify/standard/tests/`) | 124 tests, 11,419 checks passed, 0 failed |

The cable's test has new numbers where it counts the programs' characters and reports (`make_usbtest_r134.py`). With only the three names changed (EpiStats, DataLoad, FinanceLab) it had 9 FAIL, all of them those counts (`usbtest_before_output.txt`). The pretend calculator is a program on a PC, not a calculator.

The Loader's page, the Data Loader's page and the program index were also opened in a browser at a phone's width, from a server on this PC: each showed its new version and the new names, and none ran off the side of the screen.

## Not done

- **Not tried on a real G1 or G2.** A first load by the cable of Sample 1, the largest, would be the one to try. It would also show whether "three or four minutes" is right.
- **The website is not changed, and nothing on it breaks.** Its download page was looked at on 23 December 2026, as it is served and in a browser. Each press of a button there fetches the newest pack, the newest Prime Loader, or a program's file and source text from `main`, by the labels in `starter-pack/README.md`, and the page names no version of them.
- **The website's three casino games stay at their first versions.** The download page asks for `Roulette_beta_ver01_checked.zip` and the two like it. Those leave `main` with this round, and the page's script then takes them from the commit of round 130, which it names as a second place to look. So the three buttons go on working, and go on giving beta ver01. Sudoku's Source text button gives beta ver01 too. To give today's versions the page needs the new names; that is an upload of the page, on Roger's yes.
- **The Math Labs' web pages and the PDF of their notes** have the wording from before round 133.
- **The older verify scripts of the showcase programs** (`verify/verify_ChaosLab_beta_ver03.py` and five like it) name a program text and a zip of an older version. Those texts were already gone before this round, so the scripts are a record and no longer run.

## Files

`make_v3u.py`, `make_test_v3u.py` and `make_usbtest_r134.py` made the new page's build and the tests from the last ones by exact replacements; `make_dl_v13.py` made the Data Loader's files; `make_zips.py` wrote the Math Labs' zip and the nine checked zips; `make_docs.py` changed the documents and wrote the pack's notes; `vc/make_record.py` made the table of the Checks. Each `*_output.txt` is what the tool or the test of that name printed; folders outside the repository are left out of them.
