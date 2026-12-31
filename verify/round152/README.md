# Round 152: bigger Back and Home buttons, and the words of three older notes (31 December 2026)

## Why

Roger, 31 December 2026, of the two buttons that float at the foot of every page: "change the color and size of the "Home" and "Back" buttons so they are easrier to see". The pages of Statisticles.com and bitemark.us got them that morning, and he said yes to the pages here.

The same day he asked for other words where our notes speak of recent books on calculators in which we found errors.

## The buttons

`tools/back_home_v2.html` takes the place of `tools/back_home_v1.html`. What the buttons do has not changed.

| | Before | Now |
|---|---|---|
| Height | 44 pixels | 58 pixels |
| Letters | 15 pixels | 20 pixels, heavier |
| Back | dark letters on cream | dark purple letters on yellow, a contrast of 10.8 to 1 |
| Home | dark letters on teal | white letters on magenta, a contrast of 5.4 to 1 |
| Around each | a dark shadow | a white ring and a soft shadow, so that it stands out on a light page and on a dark one |

| Where | How |
|---|---|
| The front page, the five pages of CipherLab, and the twelve of the Math Labs | The new code takes the place of the old code. |
| The program index and the list of the Math Labs | `tools/make_site_pages_v6.py` writes it. |
| The Prime Loader, now v4h, and the Data Loader, now v20 | The code is in their templates. A page that changes gets a new name. |
| The Beta Bundle, now number 8 | It holds the two new loader pages. |

**No program, no candidate, and no starter pack changed.**

## The words of the older notes

The notes of rounds 71 and 80 tell what the Virtual Calculator did with programs that were printed in two recent books. They keep every fact about the calculator, because a programmer can use it, and they no longer name the books. The note of round 80 now says: "We hesitate to recommend the manual, because we found a number of errors in it: the reader is advised to check its computations carefully, and to run Check on its programs to make sure that they really work, before trying to use them." The files are `CLAUDE.md` (with the rule for later notes), `docs/test-status.md`, `tools/prime_facts_v1.py` (a comment), `verify/README.md`, `verify/round71/`, `verify/round80/`, and Lessons Learned, which takes its next letter, v7zzzzd. The words were changed by exact replacements, each counted. `verify/round71/make_round71.py` has the new words too, so its text is not the one that ran on 8 December 2026.

## The front README

Roger changed the front README himself on 31 December 2026: it speaks of five volumes now. This round added three commas and took out one colon.

## The results

| Check | Result | Saved output |
|---|---|---|
| The new pages are the old ones but for the buttons and the names of files, and the Loader's 85 embedded files are the same, byte for byte (`compare_pages.py`) | 9 PASS, 0 FAIL | `compare_pages_output.txt` |
| Every page in Chromium: the icon, no error, Back and Home in the new size and colors and in sight at 1280 and at 390 pixels, where each of them leads, and the pages written by hand against the ones before (`icons_check.js`) | 115 PASS, 0 FAIL | `icons_check_output.txt` |
| The Prime Loader's page (`test_loader_v4h.js`) | 203 PASS, 0 FAIL | `test_loader_v4h_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder and page | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v20_output.txt` |
| Both loader pages against WCAG 2.1 AA | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The disclaimer on every page (`tools/disclaimer_check_v1.py`) | 25 PASS, 0 FAIL | `disclaimer_check_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 8 (`tools/make_beta_bundle_v4.py --check`) | 119 files, 0 wrong | `beta_bundle_check_output.txt` |
| The serial comma, and no exact number of our programs | 0 new; 0 found | `oxford_comma_output.txt`, `count_words_output.txt` |

The saved tests of the programs were not run again, because no program changed. Nine of the pages were looked at in Chromium at 1280 and at 390 pixels, at the top and at the foot. **None was opened on an iPhone, an iPad, or an Android phone, and the Prime Loader v4h was not tried on a real calculator's cable.**
