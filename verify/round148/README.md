# Round 148: clear instructions on every screen (29 December 2026)

## Why

Roger looked at the chart of TippettLab on 29 December 2026 and wrote at 1:20 PM: "On the Tippett plot I see something that drives me crazy--"Drag the red line or press Left and Right. Tap LR= to type an LR" this is too cryptic--"Press Left or Right" WHAT? hands? buttons? arrows? and "Tap LR = " needs more explanaition--is there a "LR = " button? Does the student enter a number? What? This is the exact thing that I spend so much time correcting---you need to fix ALL the ... screens so it is CLEAR what to do---".

The programs had been held since 28 December, until the books, the website and the slides have been gone through, but for fixes that Roger approves. This is one, and it covers the words that tell a student what to do.

## The rule

An instruction on a screen is a whole sentence. It begins with what to do (Press, Tap, Drag, Type), it names the thing as a student sees it, and it says what happens. It is in `CLAUDE.md` (Conventions) and in Lessons Learned (section 13, and rule 194 of section 14).

| Not this | This |
|---|---|
| `Drag the red line, or press Left and Right.  Tap LR = to type an LR.` | `Drag the red line, or press the left or right arrow key, to move it.`, and a button that says `Type an LR` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |
| `Ent = menu, Esc = back` | `Press Enter for the menu, or press Esc to go back.` |
| `3/8, right or tap = next page, left = the one before, Esc = back` | `Page 3 of 8.  Arrow keys turn the page.  Press Esc to go back.` |
| `soft key` | `button` |
| `Menu, Settings: a seed.` | `Choose Settings in the menu, and type a seed above 0, ...` |
| `Error: 0 < p < 1` | `p must be between 0 and 1.` |
| `TP: Disease+ & Test+` (a form's help line) | `People with the disease who test positive` |

## What was done

1. **1,721 texts in 100 programs**: the 71 *Statisticles*, the candidate DisparityLab, the six showcase programs, the three games, Sudoku, RetroRPN, the twelve Math Labs and the five parts of CipherLab. `lines.json` has each text as it was and as it is, `docs/changes/` a note for each program, and `words_*.py` and `rules.py` are the changes as data. No calculation and no key was changed.
2. **TippettLab has a button, Type an LR**, under the numbers of both charts (`extra_a.py`). A tap on the red number still opens the same form.
3. **Six screens said nothing about what to do, and say it now** (`extra_b.py`): BiNorm3D and TDist3D ("Drag the picture to turn it."), IDLab and MetaLab ("Tap a row to read it."), ErrorRate and SampDist. In NormExplorer, SampleLab, HotSpotLab and a few others a line was moved or cut in two to make room.
4. **The first activity on 64 opening pages says how to do it** (`first.py`). "Change the correlation" became "Tap the ρ- or the ρ+ button to change the correlation." Each names the button to tap or the line of the menu to choose, in the program's own words, and `test_FirstRun.py` looks for each of those names in the program (`words.json`).
5. **The line at the bottom of a form says what to type, and a refusal says what to type instead** (`forms` in `build.py`, `words_k.py`): "-10,000 to 10,000" became "From -10,000 to 10,000", and the 43 texts of StatDist and EpiStats that began with "Error:" are sentences.
6. **Help pages name a line of the menu in a sentence** (`words_k.py`). "Menu, Settings: a seed." became "Choose Settings in the menu, and type a seed above 0, to get the same dots every time."
7. **Two routines of TippettLab have new names**, because the Math Lab TwinPrimeLab_Claude has routines of the same names, and all programs on a calculator share one pool of names.
8. **`tools/clear_words_v1.py`** is new. It finds the short forms in a program's texts, so that a new program does not bring them back. It finds 1,136 in the 100 files as they were and none now.
9. **The downloads**: starter pack v59, the Prime Loader v4e, the Data Loader v17, the zips of the Math Labs and CipherLab, a checked zip for each bonus program, showcase program and the candidate, and Beta Bundle 4.
10. **Lessons Learned v7zzzzc**, with the rule for instructions, forms, refusals and first activities, and three more that the round's own slips taught.

## The files

| File | What it is |
|---|---|
| `build.py`, `rules.py`, `words_*.py`, `first.py`, `extra_*.py` | the changes as data, and the script that puts them into the programs. It measures every new line in the calculator's letter widths and stops when one does not fit. |
| `record.py`, `lines.json`, `built.json` | every text as it was and as it is, and the version of each program |
| `pages.py` | measures the texts that run over several lines of code |
| `update_tests.py` | the saved tests: the new file names, versions and words. Tests that look for part of a sentence were changed by hand: AgreeLab, Blackjack, CICatcher, CipherLab5, DrugSampLab, EpiStats, FirstRun, FitCheck, LorenzLab, NetLab, NormExplorer, RegressLab, SampDist, StatDist, StudRange, Sudoku and TankLab. |
| `static_checks.py`, `random_use.py`, `opening_check.py`, `compare_downloads.py`, `icons_check.js` | the checks below |
| `TBL2X2_v4.txt` | the example program of `docs/ppl-rules-for-any-assistant.md` as it is now: one line says "Press any key or tap the screen to quit.", and nothing else changed. The gate passes. |
| `make_words.py`, `words.json` | the first activities, and the names of buttons and menu lines in them that `test_FirstRun.py` looks for |
| `make_notes.py`, `make_docs.py`, `make_ll_v7zzzzc.py`, `make_dl_v17.py`, `make_v4e.py`, `make_zips.py` | the documents, the pages and the zips |
| `calculator_check.md`, `calculator/` | what was seen on the Virtual Calculator |

## The results

| Check | Result | Saved output |
|---|---|---|
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,263 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| Every new line in the calculator's letter widths (`build.py`, `pages.py`) | each fits its place | `build_output.txt` |
| No instruction in the short form (`tools/clear_words_v1.py`) | 100 files, 0 | `clear_words_output.txt` |
| The gate, the case scan and the screen text, each file beside the one it replaces (`static_checks.py`) | the same findings in 100 of 100 | `static_checks_output.txt` |
| Random use, 20 sessions of 120 keys and taps, each file beside the one it replaces (`random_use.py`) | the same in 100 of 100 | `random_use_output.txt` |
| The first screens of all 71, and the two calls with numbers (`opening_check.py`) | the approved warning on 71 of 71, and in a message box at 2 of 2 calls | `opening_check_output.txt`, `opening_check.json` |
| Names across all folders (`tools/fleet_names_v2.py`) | 0 collisions | `fleet_names_output.txt` |
| The Virtual Calculator: Check, and the first screens | "No errors in the program", 100 of 100; the first three screens after Run | `calculator_check.md` |
| Starter pack v59, both passes | every file "read back: same" | `pack_v59_pass1_output.txt`, `pack_v59_pass2_output.txt` |
| The Prime Loader's page in Chromium (`test_loader_v4e.js`) | 203 PASS, 0 FAIL | `test_loader_v4e_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder and page | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v17_output.txt` |
| Both pages against WCAG 2.1 AA | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The icon on all web pages | 71 PASS, 0 FAIL | `icons_check_output.txt` |
| The downloads against the repository's text and against pack v58 (`compare_downloads.py`) | 26 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 4 (`tools/make_beta_bundle_v1.py --check`) | every file is today's | `beta_bundle_check_output.txt` |

Random use ran before one comment in the note at the head of each file was made shorter. No other line changed after it, and every other check in the table ran on the files as they are.

The saved tests and the checks of the programs run in a simulation on a PC. **Nothing here was tried on a G1, a G2, an iPhone or an iPad, and the Prime Loader v4e was not tried on a real calculator's cable.**

## The numbers of the Loader

| | v4d | v4e |
|---|---|---|
| Characters of the 71 programs by the cable | 7,908,985 | 7,967,128 |
| Reports of a G1 | 251,180 | 253,025 |
| Reports of a G2 | 15,500 | 15,616 |
| Names, today's and the older ones | 586 | 657 |

The largest Sample is Sample 1, 1,410,479 characters; the limit is 1,500,000. By the page's own waits no Sample can take less than 3 minutes 22 seconds, and the longest on a G1 no less than 4 minutes 16, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page's "three to five minutes" stays.

## Left for later

- The pictures of program screens in the books, on the website and on the slides show the old short lines. They need new pictures, and the books quote some of the old lines; `lines.json` has every pair.
- The web pages of the Math Labs and CipherLab, and the PDF of their notes, hold the versions before these.
- The two parts of `docs/programmer-notes/` that a script writes (each program's history and its tests, `verify/round137/facts_sections.py`) were not written again, so their lines "Now:" name the versions of 23 December. The file name at the top of each page is today's.
- ChatGPT's `extras/number-theory-chatgpt/EuclidLab_ChatGPT.txt` has one line in the short form ("Left/Right: pages    Esc: return"). It is ChatGPT's program and was left as it is.
