# Round 153: CICatcher says "batting average" where it said "Promise" (31 December 2026)

## Why

The project decided on 25 December 2026 to "Use "batting average" throughout the series in place of "promise" when explaining confidence levels." Roger, 26 December 2026: "I don't like the 'promise' in the CICatcher... we're supposed to change that to the batting average analogy instead", and: "I don't care for "catches the truth" even though it's called CICatcher....say "capture" or something else." The slides of the CICatcher lesson have had the new words since that day, and the program still said "Promise" and "caught".

The programs have been held since 29 December 2026, so Roger was asked whether this wording should go into the program all the same. His answer, on 31 December 2026: "Yes change Disparity Lab footer and CICatcher wording".

## What changed in the program

CICatcher is beta ver10. A blue line is a **hit**, and a red line is a **miss**. The level is the method's **batting average**. An interval **captures the true value**.

| Where | Beta ver09 | Beta ver10 |
|---|---|---|
| First line of the screen | `caught 47 of 50 (94.0 %),` | `hits: 47 of 50 (94.0 %),` |
| Under the chart, a mean | `Promise: in the long run about 95 of 100 lines catch μ (blue).` | `Batting average: in the long run, about 95 hits (blue) in 100.` |
| Under the chart, Wald | `Promise: about 95 of 100 lines catch p; Wald often catches fewer.` | `Target batting average: 95 hits in 100, but Wald often falls short.` |
| Under the chart, Wilson | `Promise: about 95 of 100 lines catch p, on average over p.` | `Batting average: about 95 hits in 100, averaged over every p.` |
| Under the chart, Exact | `Promise: 95 of 100 lines catch p, or more (Exact).` | `Batting average: at least 95 hits (blue) in 100, whatever p is.` |
| Under the chart, a tolerance interval | `Promise: in the long run about 95 of 100 lines hold 90 % (blue).` | `Batting average: about 95 hits in 100. A hit holds 90 % or more.` |
| A line that was tapped | `mean 104.8, SD 13.0: 95.5 to 114.2, caught` | `mean 104.8, SD 13.0: 95.5 to 114.2, a hit` |
| The line that comes back to Home | `CICatcher: 47 of 50 caught the truth (94.0 %) at 95 %, ...` | `CICatcher: 47 of 50 lines were hits (94.0 %) at 95 %, ...` |
| Help, pages 1 to 6 | "the truth", "caught", "catches" | "the true value", "captured", "captures", and "batting average" on pages 1, 2, and 5 |
| CICatcher's line in the Prime Loader's list and in the index of programs | `Fifty confidence intervals: how many catch the truth?` | `Fifty confidence intervals: how many capture the true value?` |

`lines.json` has every changed text, as it was and as it is. **No calculation and no key was changed.** A tolerance interval's first line ("47 of 50 hold it") and its line that comes back to Home did not change, and neither did a tapped line that missed ("missed by 2.0").

The first page of Help now has fourteen rows, where it had thirteen, because the sentence about the batting average is longer. `build.py` measures every new text in the calculator's letter widths, with its widest numbers, and stops when one does not fit: the widest line under the chart ends at pixel 311 of 318, and the widest line of Help is 293 pixels of 296.

### The line that comes back to Home

When CICatcher is started from the Program Catalog, the calculator shows that line in a box of five rows. `build.py` counts 56 cases: from 50 lines to 12,345, at 95 % and at 99.9 %, with the example numbers and with longer ones. "47 of 50 captured the true value" would need more than five rows in all 56, so the line says "lines were hits". The first text of the day said "were hits", and its box had `CQ_COVER"` alone on the last row; with "lines were hits" the last row of a run with the example numbers is `see CQ_COVER"`. Of the 56 cases, 18 still need more than five rows (24 with the words of beta ver09), all of them with long runs or long numbers. That is no worse than before, and it is not mended here.

## The downloads

| | Before | Now |
|---|---|---|
| Starter pack | v60 | **v61**: CICatcher's file is new, and the other 70 programs' files and Sudoku's are v60's, byte for byte |
| Prime Loader | v4h | **v4i**: v4h's page built from pack v61, with CICatcher's new line in its list of programs |
| Data Loader | v20 | v20, not changed |
| Beta Bundle | 8 | **9**: three of its 119 files differ from Beta Bundle 8, namely CICatcher's, the Prime Loader's page, and `START_HERE.html` |

| | v4h | v4i |
|---|---|---|
| Characters of the 71 programs by the cable | 7,992,877 | 7,993,994 |
| Reports of a G1 | 253,843 | 253,878 |
| Reports of a G2 | 15,668 | 15,670 |
| Names, today's and the older ones | 728 | 729 |

Sample 2, Volume I (sampling, estimates, and tests for means), is 989,309 characters (988,192 before). The largest Sample is still Sample 1, 1,415,178 characters; the limit is 1,500,000. By the page's own waits no Sample can take less than 3 minutes 43 seconds, and the longest on a G1 no less than 4 minutes 38, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page's "three to five minutes" stays.

Starter pack v61 and the Prime Loader v4i were built on Windows, where Python's zip writer packs a little less tightly than the one that built v60: the zip is 3.30 MB, where v60 was 3.26 MB, and the Loader's page is 5.0 MB, where it was 4.96 MB. What is inside is the same, file for file (`compare_downloads.py`).

## The results

| Check | Result | Saved output |
|---|---|---|
| CICatcher's saved test (`verify/standard/tests/test_CICatcher.py`, with eleven of its lines changed by `update_tests.py`) | 108 checks, 0 failed | `all_tests_output.txt` |
| Every saved test | 132 tests, 12,263 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| Beta ver10 beside beta ver09 in the PC runner, with the same keys: 308 sessions, every kind of interval; the two differ in the new words and in nothing else, and no screen says "Promise", "caught", "catch", or "truth" (`same_keys.py`) | 11 checks, 0 failed | `same_keys_output.txt` |
| The gate, the case scan, and the screen-text check give beta ver10 what they gave beta ver09 (`static_checks.py`) | the same findings | `static_checks_output.txt` |
| Random use, 20 sessions of 120 keys and taps: both versions end every session the same way (`random_use.py`) | 20 of 20 | `random_use_output.txt` |
| The approved warning line on the first screen of all 71 programs (`opening_check.py`) | 71 of 71, 0 faults | `opening_check_output.txt` |
| Names across `programs/` and `candidates/` (`tools/fleet_names_v2.py`) | 0 collisions | `fleet_names_output.txt` |
| Clear instructions, the serial comma, and no exact number of our programs | 0; 0 new; 0 | `clear_words_output.txt`, `oxford_comma_output.txt`, `count_words_output.txt` |
| The Virtual Calculator, on a factory-clean calculator: Check | "No errors in the program" | `calculator_check.md`, `calculator/check.png` |
| The Virtual Calculator, a second clean calculator: 201 steps through every screen whose words changed, 49 photographs | each as it should be | `calculator_check.md`, `calculator/` |
| The photographs, measured: where each new line ends, no line of one word, and the box's five rows (`read_pictures.py`) | 7 checks, 0 failed | `read_pictures_output.txt` |
| The downloads against the repository's text, against pack v60, and against Beta Bundle 8 (`compare_downloads.py`) | 27 PASS, 0 FAIL | `compare_downloads_output.txt` |
| The Prime Loader's page in Chromium (`test_loader_v4i.js`, as five processes) | 203 PASS, 0 FAIL | `test_loader_v4i_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder and page | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v20_output.txt` |
| Both loader pages against WCAG 2.1 AA | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| Every page in Chromium: the icon, no error, Back and Home (`verify/round152/icons_check.js`) | 115 PASS, 0 FAIL | `icons_check_output.txt` |
| The disclaimer on every page (`tools/disclaimer_check_v1.py`) | 25 PASS, 0 FAIL | `disclaimer_check_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 9 (`tools/make_beta_bundle_v4.py --check`) | 119 files, 0 wrong | `beta_bundle_check_output.txt` |

`tools/disclaimer_check_v1.py` has one changed line: on Windows it took the four pages that only send the browser on for pages that need the disclaimer. It finds the same 25 places as before.

**Nothing was run on a G1, a G2, an iPhone, or an iPad, and the Prime Loader v4i was not tried on a real calculator's cable.**

## What this round did not do

- **Statisticles.com.** The pages "Grab Our Statisticles" and "Start Here" still give starter pack v60 and Beta Bundle 8 until they are made again, and the first of them still describes CICatcher with "how many catch the truth?". Nothing goes onto the website without Roger's yes.
- **The pictures of the old screen.** One slide of the CICatcher lesson and Figure 5.1 of Volume I show the screen with "Promise". They can be taken again from beta ver10 once it is merged.
- **`docs/cicatcher-guide.md`.** It now quotes the screens as they are, and its own sentences say "batting average" and "captures the true value". ChatGPT edits the project's prose and has not read these sentences yet.
- **Three older lines in two other programs.** `same_keys.py` also reads all 71 programs for the screen words "share" and "chance". It found none in CICatcher. It found "(agreement beyond chance)" in BayesTree and "chances" twice in GaltonBoard, which round 146 had left. They are listed as known in its output and were not changed, because the programs are held.
