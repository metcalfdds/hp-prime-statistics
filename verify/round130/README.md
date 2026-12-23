# Round 130 (23 December 2026): the student downloads, built again with rounds 127 and 129

Rounds 127 and 129 changed programs after round 128 had built the downloads. Roger was asked whether to build them again with these versions, as a draft pull request, and said yes. **No program changed in this round.**

| Download | Before | Now |
|---|---|---|
| Starter pack | v48 | **v49**: 31 of the 64 programs in a newer version (`docs/changes/StarterPack_v49_NOTES.md` lists them) |
| Prime Loader | v3s | **v3t**: the same 31, and five Math Labs |
| Math Labs' zip | versions of round 128 | FirstDigitLab, LogicLab and TwinPrimeLab 1.04; PiDigitsLab 1.03; PvsNPLab 1.02; the other seven as they were |
| CipherLab's zip | versions of round 128 | Part 1 1.05, Part 2 1.07, Part 3 1.04, Part 4 1.05, Part 5 1.04 |
| Program index, Math Labs page | made from v3s | made from v3t |
| Data Loader | v12 | v12: DataLoad has not changed, so its page has not either |

Twelve of the 31 have Hewlett-Packard's published examples, with credit (round 129). The others, the Math Labs and CipherLab have the small faults mended that the check of all the programs had found (round 127).

## The Virtual Calculator

Each of the 41 programs with a new version was Checked alone on a clean Virtual Calculator: **"No errors in the program", 41 of 41.** Nothing was run. The file each calculator wrote back is the one in the downloads. `vc/vc_record.txt` says how and gives each file's SHA-256, a long number worked out from the file that changes if anything in the file changes. `vc/checks_41.png` shows the 41 screens. The other 41 files in the downloads are round 128's, byte for byte.

## The ten Samples are as they were

A Sample is a part of the course that the Prime Loader puts on a real calculator in one go. Each Sample holds the programs it held, under the same number, and each is under Roger's limit of 1,500,000 characters:

| Sample | Programs | Characters by cable |
|---|---|---|
| 1. Volume I (data, probability, and distributions) | 13 | 1,364,072 |
| 2. Volume I (sampling, estimates, and tests for means) | 8 | 960,376 |
| 3. Volume I (counts, relationships, and groups) | 8 | 1,192,909 |
| 4. Volume II (research methods) | 12 | 535,913 |
| 5. Volume III (evidence and likelihood ratios) | 8 | 768,961 |
| 6. Volume III (data, error rates, and risk) | 7 | 809,089 |
| 7. Volume III (FDAES by itself) | 1 | 291,421 |
| 8. Volume III (FinanceLab by itself) | 1 | 324,063 |
| 9. Volume IV (advanced statistics) | 7 | 848,272 |
| 10. Volume IV (EpiStats by itself) | 1 | 320,206 |

## Making room takes a little longer with every new version

Before a Sample goes on by the cable, the page takes the older copies of every program off, one name every 0.3 seconds. There are 394 names now, where v3s had 358. Before Sample 1 that is 381 names, or just under two minutes. The page counts them as it goes, and it says that a part of the course "takes two or three minutes". Many of these names are versions that were in no download, only as text on GitHub. Leaving those out would make it shorter; that is a choice for a later round, as round 128 said.

## Tests

| Test | Result |
|---|---|
| Every program in the downloads against the repository's text (`compare_downloads.py`) | 8 PASS, 0 FAIL |
| The Prime Loader in Chromium (`prime-loader/tests/test_loader_v3t.js`) | 200 PASS, 0 FAIL |
| The cable's code with today's programs, against a pretend calculator (`prime-loader/usb/tests/test_usb_core_v3d.js`) | 95 PASS, 0 FAIL |
| The Data Loader's page (`data-loader/tests/page_check_v12.js`), which reads the new Prime Loader, and its core | 50 PASS, 0 FAIL; 34 PASS, 0 FAIL |
| Accessibility of the pages (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL |
| The repository's own check (`tools/current_check_v3.py`) | 0 failed |

The cable's test has new numbers where it counts the programs' characters and reports (`make_usbtest_r130.py`). With only EpiStats' name changed it had 7 FAIL, all of them those counts (`usbtest_before_output.txt`). The pretend calculator is a program on a PC, not a calculator.

## Not done

- **Not tried on a real G1 or G2.** A first load by the cable of Sample 1, the largest, would be the one to try.
- **The website is not changed, and its download page needs no change for this.** Its buttons fetch the newest pack and the newest Prime Loader from their fixed addresses, and the page names no version of either (looked at on 23 December 2026).
- **The games and the showcase programs** (`extras/games/`, `extras/showcase/`) have newer texts than the checked zips beside them. They are in none of these downloads.

## Files

`make_v3t.py`, `make_test_v3t.py` and `make_usbtest_r130.py` made the new page's build and the tests from the last ones by exact replacements; `make_zips.py` wrote the two zips; `make_docs.py` changed the documents and wrote the pack's notes; `vc/make_record.py` made the table of the Checks. Each `*_output.txt` is what the tool or the test of that name printed; folders outside the repository are left out of them.
