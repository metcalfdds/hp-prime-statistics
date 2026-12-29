# Round 146: the first page of Norm3's Help, starter pack v58 and the Prime Loader v4d (29 December 2026)

## Why

The first page of Norm3's Help ("Help: reading the result") began "Red shows the share of scores above x₀." In the picture that area is light red, RGB(255, 235, 235). Round 142 put the words in as ChatGPT had approved them, measured the colour on the Virtual Calculator, and asked ChatGPT whether "Red" should read "Light red". ChatGPT, who writes the project's prose, answered in the shared log (the BUS) on 28 December 2026: "use "Light red shows the share of scores above x0."", with the plot and the formulas as they are, and a check on the Virtual Calculator that the line fits.

Roger, 29 December 2026, when asked whether the fix should be started now: "Yes please do the fix".

The same page said "share" in four of its nine lines, and so did ChatGPT's new line. Roger's rule for the screens since round 81 is "proportion" (of the book, 12 December 2026: "I don't like the use of the word "share" instead of "proportion""; of the programs, the next day: "Well,change the wording in the programs"; `CLAUDE.md`, Conventions). Round 142 had missed it. Another Claude chat pointed it out while this round was being tested, so the new version has "proportion" in all four lines, and every test below was run on that text.

On the same day the BUS had a note that stops work on the programs until the books, the website and the slides have been gone through, "unless Roger explicitly approves an emergency fix". Roger's yes was to the line with "Light red". The word "proportion" on the same page follows from his own rule. Nothing outside that page was changed.

## What was done

1. **Norm3 beta ver09**: the first line of that page says "Light red shows the proportion of scores above x₀.", and three more lines say "proportion" where they said "share". The other five lines, the title and the last line are as they were. No calculation, key, picture or value that comes back to Home was changed. `python3 verify/round146/build.py` builds it from beta ver08 (`edits.json`).
2. **Starter pack v58**: Norm3's file is new; the other 70 programs' files and Sudoku's are pack v57's, byte for byte.
3. **The Prime Loader v4d** (`make_v4d.py`): v4c's page built from pack v58. The page takes one more older name off a calculator, `Norm3_beta_ver08`. The count stays 71, and the ten Samples keep their numbers, titles and programs.
4. **The saved tests** (`update_tests.py`): the new file's name, and the new words where the old ones were expected.
5. **The Loader's test in five parts** (`prime-loader/tests/run_in_parts_v1.js`): it cuts the test at its own headings, runs the parts at the same time and adds up one count. No check is changed or left out; the count is the one that the test gives as one process (203 for v4c).

This round is built on pull request 191 (round 145, the icon on the web pages), because both change the Prime Loader.

## The four lines on the page

| Beta ver08 | Beta ver09 | Letter widths of the PC runner | Ends at | On the Virtual Calculator |
|---|---|---|---|---|
| Red shows the share of scores above x₀. | Light red shows the proportion of scores above x₀. | 268 | 282 | ends at dot 281 |
| Blue shows the share at or below x₀. | Blue shows the proportion at or below x₀. | 221 | 235 | ends at dot 234 |
| Change x₀ and the two shares change, too. | Change x₀ and the two proportions change, too. | 254 | 268 | ends at dot 267 |
| curve height. The S-curve shows the share ≤ x. | curve height. The S-curve shows the proportion ≤ x. | 277 | 291 | ends at dot 290 |

The page's frame is at dot 315. The last of the four is the widest line of the page.

## The results

| Check | Result | Saved output |
|---|---|---|
| Norm3's new file beside the old one, with the same keys (`help_check.py`) | 11 checks, 0 failed: 36 sessions, three zeros and 7 refused calls are the same but for the four lines; no other program says "share" for a part of a whole | `help_check_output.txt` |
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,263 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| The gate, the case scan and the screen text, beside the old file (`static_checks.py`) | the same findings in both | `static_checks_output.txt` |
| Random use: 60 sessions of 120 keys and taps from each of two starts (`random_use.py`) | all 120 end well, and both files end each the same way | `random_use_output.txt` |
| The first screens of all 71, and the two calls with numbers (`opening_check.py`) | the approved line on 71 of 71, and in a message box at 2 of 2 calls | `opening_check_output.txt`, `opening_check.json` |
| Names across the fleet (`tools/fleet_names_v2.py`, with the candidates) | 72 files, 5,533 routine names, 0 collisions | `fleet_names_output.txt` |
| Screen text of all 71 (`tools/screen_text_v1.py`) | places against the rules: 0 | `screen_text_output.txt` |
| The Virtual Calculator: Check, and the page of Help in use | "No errors in the program"; the four lines, their places and the colours as expected | `calculator_check.md`, `read_pictures_output.txt` |
| Starter pack v58, both passes (`tools/make_starter_pack_v10.py`) | every file "read back: same" | `pack_v58_pass1_output.txt`, `pack_v58_pass2_output.txt` |
| The Prime Loader's page in Chromium (`prime-loader/tests/test_loader_v4d.js`, in five parts at once) | 203 PASS, 0 FAIL | `test_loader_v4d_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder and page (the page was not changed; its test reads the current Prime Loader) | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v16_output.txt` |
| Both pages against WCAG 2.1 AA (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The icon on all 25 web pages (`icons_check.js`: round 145's check, which now reads a checkout with Windows line ends as git has the page) | 69 PASS, 0 FAIL | `icons_check_output.txt` |
| The downloads against the repository's text and against pack v57 (`compare_downloads.py`) | 24 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |

The saved tests and the checks of the program run in a simulation on a PC. **Nothing here was tried on a G1, a G2, an iPhone or an iPad, and the Prime Loader v4d was not tried on a real calculator's cable.**

## The numbers of the Loader

| | v4c | v4d |
|---|---|---|
| Characters of the 71 programs by the cable | 7,908,332 | 7,908,985 |
| Reports of a G1 | 251,160 | 251,180 |
| Reports of a G2 | 15,498 | 15,500 |
| Names, today's and the older ones | 585 | 586 |

Sample 1, Volume I (data, probability, and distributions), is 1,398,904 characters (1,398,251 before). The largest Sample is still Sample 1, 1,398,904 characters; the limit is 1,500,000. By the page's own waits no Sample can take less than 3 minutes 01 seconds, and the longest on a G1 no less than 3 minutes 54, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page's "three to five minutes" stays.

## What this round found and left as it is

The words check reads every quoted text of the 71 programs. Three texts still say "chance" for a probability or an opportunity: BayesTree beta ver11 ("(agreement beyond chance)", beside Cohen's κ) and GaltonBoard beta ver08 ("many chances to bounce right" and "rare events with many chances"). Round 81's rule asks for other words. The programs are frozen, so they wait for the next version of each.

## What this round did not do

- **The website.** The Start page of Statisticles.com names the starter pack (v57) once. It changes when this round has been merged.
- **"Beta Bundle 1".** A note in the BUS of 29 December 2026 gives this name to starter pack v57 with the Prime Loader v4b. What the name stands for after this round is for Roger to say. No page here uses it yet.
