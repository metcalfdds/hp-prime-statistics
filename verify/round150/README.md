# Round 150: a comma before the last "and" or "or" of a list (30 December 2026)

## Why

Roger, 30 December 2026, 10:35 AM: "House style is to use the Oxford comma--sweep everything for that". The Oxford comma, which is also called the serial comma, is the comma before the last "and" or "or" of a list of three or more things, as in "red, white, and blue". The *Publication Manual of the American Psychological Association*, which the books follow, asks for it too.

The programs are held, but for fixes that Roger asks for. This is one.

## What was done

1. **458 texts in 97 programs**: the 71 *Statisticles*, the candidate DisparityLab, four of the six showcase programs, the three games, Sudoku, RetroRPN, eleven of the twelve Math Labs, and the five parts of CipherLab. SpatterLab, TrussLab, and CollatzLab_Claude have no such list and keep their versions. `lines.json` has each text as it was and as it is, `commas.json` each place, and `docs/changes/` a note for each program. No calculation and no key was changed.
2. **The warning on the first screens** has the comma now: "Teaching aid only. Not validated for clinical, forensic, or legal use."
3. **Four texts needed a little more than a comma** to fit their places: one line each of EpiStats, RankLab, and CipherLab4_Claude, and the warning of GaltonBoard, which starts two pixels farther to the left (`EXTRA` in `build.py`).
4. **The web pages, the READMEs, and the guides** of this repository have the comma too: the front page, the program index, the pages of the Math Labs and CipherLab, the Prime Loader, the Data Loader, and the directions of the Beta Bundle.
5. **Back and Home.** Every page of the site that stays open has the two floating buttons that the pages of Statisticles.com have had since 29 December (Roger, that evening: "One thing I noticed is that I would like all our pages to have a "Back" button and a "Home" button"). The code is `tools/back_home_v1.html`.
6. **`tools/oxford_comma_v1.py`** is new. A script cannot tell a list ("red, white and blue") from a pair after a comma ("in 1977, Landis and Koch"), so it names each place that may be a list, and a person reads it. The places that were read and are pairs are in `tools/oxford_comma_looked_at_v1.json`.
7. **Three of the six combined labs** (`math-theory-combined/`: CollatzLab, PerfectNumberLab, and TwinPrimeLab) have the comma in four lines. They keep "review build 1", because they are in no download, and their own tests pass.
8. **The downloads**: starter pack v60, the Prime Loader v4f, the Data Loader v18, the zips of the Math Labs and CipherLab, a checked zip for each other program with a new version, and Beta Bundle 6.

## What was left as it was

- **The comments of the programs** (the notes at the head of each file and beside the code, which no student sees on a screen): about 6,700 places where a script sees "and" or "or" after a comma, most of them pairs. The credit and the disclaimer in each head do have the comma.
- **The Lessons Learned, `CLAUDE.md`, the change notes, and the dated records** in `docs/dev/` and `verify/`. New ones are written with it.
- **Quotations, titles of other people's works, and names of firms** keep the commas that they have.
- **The programs for the HP 50g.** A few of their messages have such a list ("The base rate, sensitivity and specificity must ..."). The file that goes on the calculator is made on the HP 50g emulator, so they get the comma with their next version. The programs for the NumWorks have no such list on their screens.
- **ChatGPT's own programs** in `extras/number-theory-chatgpt/`.
- **ResampLab's first screen** gives 25 December 2026 as the date of its version, which was the date of beta ver10. Its next version should give its own.
- **The pictures of screens** in the books, on the website, and on the slides show the lines as they were.

## The files

| File | What it is |
|---|---|
| `commas.json`, `build.py` | the places as data, and the script that puts the commas in. It measures every changed line in the calculator's letter widths and stops when one does not fit. |
| `record.py`, `lines.json`, `built.json` | every text as it was and as it is, and the version of each program |
| `update_tests.py` | the saved tests: the new file names, versions, and words |
| `make_round150.py` | the tools, the pages, and the READMEs under their new numbers |
| `static_checks.py`, `random_use.py`, `opening_check.py`, `compare_downloads.py`, `icons_check.js`, `cable_time_estimate.py` | the checks below |
| `make_notes.py`, `make_docs.py`, `make_v4f.py`, `make_zips.py`, `update_results.py`, `count_checks.py` | the notes, the documents, the tests of the Loader, the zips, and the table of results |
| `calculator_check.md`, `calculator/` | what was seen on the Virtual Calculator |

## The results

| Check | Result | Saved output |
|---|---|---|
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,263 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| Every changed line in the calculator's letter widths (`build.py`) | each fits its place | `build_output.txt` |
| No list without the comma that has not been looked at (`tools/oxford_comma_v1.py`) | 0 new | `oxford_comma_output.txt` |
| The gate, the case scan, and the screen text, each file beside the one it replaces (`static_checks.py`) | the same findings in 97 of 97 | `static_checks_output.txt` |
| Random use, 20 sessions of 120 keys and taps, each file beside the one it replaces (`random_use.py`) | the same in 97 of 97 | `random_use_output.txt` |
| The first screens of all 71, and the two calls with numbers (`opening_check.py`) | the approved warning on 71 of 71, and in a message box at 2 of 2 calls | `opening_check_output.txt`, `opening_check.json` |
| Clear instructions and no exact number of our programs (`tools/clear_words_v1.py`, `verify/round149/count_words.py`) | 0 and 0 | `clear_words_output.txt`, `count_words_output.txt` |
| Names across all folders (`tools/fleet_names_v2.py`) | 0 collisions | `fleet_names_output.txt` |
| The Virtual Calculator: Check, and the first screen | "No errors in the program", 97 of 97; the first screen after Run of 97 of 97 was looked at | `calculator_check.md` |
| Starter pack v60, both passes | every file "read back: same" | `pack_v60_pass1_output.txt`, `pack_v60_pass2_output.txt` |
| The Prime Loader's page in Chromium (`test_loader_v4f.js`) | 203 PASS, 0 FAIL | `test_loader_v4f_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder and page | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v18_output.txt` |
| Both pages against WCAG 2.1 AA | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The icon, Back, and Home on the web pages | 115 PASS, 0 FAIL | `icons_check_output.txt` |
| The downloads against the repository's text and against pack v59 (`compare_downloads.py`) | 26 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 6 (`tools/make_beta_bundle_v3.py --check`) | every file is today's | `beta_bundle_check_output.txt` |

The saved tests and the checks of the programs run in a simulation on a PC. **Nothing here was tried on a G1, a G2, an iPhone, or an iPad, and the Prime Loader v4f was not tried on a real calculator's cable.**

## The numbers of the Loader

| | v4e | v4f |
|---|---|---|
| Characters of the 71 programs by the cable | 7,967,128 | 7,992,877 |
| Reports of a G1 | 253,025 | 253,843 |
| Reports of a G2 | 15,616 | 15,668 |
| Names, today's and the older ones | 657 | 728 |

The largest Sample is Sample 1, 1,415,178 characters; the limit is 1,500,000. By the page's own waits no Sample can take less than 3 minutes 43 seconds, and the longest on a G1 no less than 4 minutes 37, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page's "three to five minutes" stays.

Each round that gives all 71 programs a new version adds 71 older names, which the page takes off a calculator before a Sample goes on, and that is 21 seconds more for each Sample. After two more such rounds the longest Sample would need more than five minutes, and the page's sentence would have to change.
