# Round 142 (28 December 2026): the warning on a call from Home, and two hand-overs of wording

## What was asked

Gemini, who arbitrates between the project's assistants, in the BUS (the shared hand-over document), 28 December 2026, under "Step 2 Decisions — Confirmed":

> Home-argument warnings (Norm3 & EpiStats2x2): Add the approved opening warning ("Teaching aid only. Not validated for clinical, forensic or legal use.") even when called directly from Home with arguments.

Round 141 had named this as open: its README says that the two calls "show no first screen, and so no warning", and that whether they should was "a question for ChatGPT and Roger".

ChatGPT, who writes the project's prose, in the BUS, 25 December 2026, in two hand-overs that waited for the end of round 141:

> For Claude after Round 141 — AnovaLab opening, final sentence of the first activity in ver10: “When the table opens, tap Dots to compare the insect counts for the six sprays.” Keep the first two sentences. Recheck the fit and confirm the preset opens at Table.

> Norm3_beta_ver06.txt at fe81516, n3_FrHelp, “Help: reading the result” — approved nine display lines below. Keep the existing title and navigation. Test the default, change the dividing value, reopen Help and check the colors and line widths on the Virtual Calculator.

The nine lines are in `words.json` and in the table below.

## What changed

| What | Before | Now |
|---|---|---|
| Norm3 | beta ver07 | **beta ver08**: a call with numbers opens with the warning in a message box; the first page of Help has ChatGPT's nine lines |
| EpiStats | beta ver10 | **beta ver11**: `EpiStats2x2` with counts opens with the warning in a message box |
| AnovaLab | beta ver11 | **beta ver12**: the third sentence of the first screen |
| Starter pack | v54 | **v55** (`docs/changes/StarterPack_v55_NOTES.md`) |
| Prime Loader | v3y | **v3z**: the same page with the three new files |

The other 62 programs, Sudoku and the Data Loader's page (v15) did not change. Each of the three programs has its change note in `docs/changes/`.

## The warning on a call from Home

`Norm3(100,15,115)` and `EpiStats2x2(20,80,10,90)` are the only two ways to start a program of `programs/` with its numbers in Home. Each goes straight to its picture or its results, so neither showed the page "try this first" that carries the warning.

**What they do now.** The numbers are looked at first, as before. If they are accepted, a message box says "Teaching aid only. Not validated for clinical, forensic or legal use.", one key closes it, and the picture or the first page of results follows as it always did.

**Why a message box.** A line drawn on the picture of Norm3 or on a page of EpiStats would change what the books' figures show. A box is the Prime's own way to say one thing and wait for a key, and it leaves every page as it was.

**Where it comes.** After the last check of the numbers, so that a call which is refused shows its refusal alone, as before: Norm3 gives its sentence back to Home, and EpiStats2x2 shows its refusal in a box and gives -1 back. A box with the warning before a refusal would be two boxes for a call that computes nothing.

**When it does not come.** `Norm3` started with three zeros (which is what Run in the Program Catalog sends when nothing is typed) and `EpiStats` itself open with the page "try this first", which carries the line. So no start shows the warning twice, and none shows it not at all.

**How often.** Once for each call. Nothing in the session brings it back (the menu, Help, a change of x₀, a change of page). It does come again at the next call. Showing it less often would need a value that the program keeps between calls; nobody asked for that, and it was not done.

**How it looks.** The Prime breaks the line into two rows, "Teaching aid only. Not validated" and "for clinical, forensic or legal use.", 203 and 210 pixels wide in the calculator's letter widths (a row of a box holds 225, and a box shows five rows). On the Virtual Calculator the box is 218 dots wide and 37 high, and the two programs' boxes are the same picture, dot for dot (`calculator/norm3_2_box.png`, `calculator/epistats_2_box.png`).

**One more key press.** A student who types either call now presses Enter twice: once for the call, once for the box. Volume I, Chapter 14, says "In Home, type Norm3(100, 15, 115) and press Enter." That sentence is ChatGPT's, and it is named in the hand-over in the BUS; no book was changed here. Google Drive's search of the Volume I chapters finds `Norm3(100` in Chapter 14 alone and `EpiStats2x2` in none; the manuscripts of Volumes II to V have neither call with numbers (Volume IV names `EpiStats2x2` once, among the routines that EpiStats exports).

## The first page of Norm3's Help

The page "Help: reading the result" is the first page a student sees after choosing Help. Its title and its last line, "Any key or tap = Help pages", are as they were. Its nine lines, measured in the calculator's letter widths (the page's frame is at pixel 315, and each line starts at 14):

| Line | Pixels | Ends at |
|---|---|---|
| Red shows the share of scores above x₀. | 211 | 225 |
| Blue shows the share at or below x₀. | 191 | 205 |
| In the opening example, x₀ is 115. | 180 | 194 |
| Change x₀ and the two shares change, too. | 224 | 238 |
| They describe the group, not your test grade. | 238 | 252 |
| μ is the mean. σ is the standard deviation. | 220 | 234 |
| x₀ is the score that divides the two areas. | 215 | 229 |
| The probability density function (pdf) gives | 227 | 241 |
| curve height. The S-curve shows the share ≤ x. | 247 | 261 |

On the Virtual Calculator each line ends within one dot of these numbers (the last at dot 260).

**ChatGPT's four tests, as they came out.** The default: `Norm3(100,15,115)`, the picture with x₀ = 115, and the page. The dividing value changed: three presses of + moved x₀ to 124 (z = 1.60, 0.9452 and 0.0548). Help opened again: the same page, dot for dot; its third line still says "In the opening example, x₀ is 115.", which is true of the opening example. The line widths: above. The colours: next paragraph.

**One thing for ChatGPT to look at.** The page says "Red shows the share of scores above x₀. Blue shows the share at or below x₀." In the picture the area at or below x₀ is light blue, (170, 205, 255). The area above it is a pale pink, (255, 235, 235), with a red line at x₀, and the box at the top that holds P(X > x₀) is filled with the same pale pink inside a red frame. Page 1/2 of Help says "Blue = P(X ≤ x₀), light red = P(X > x₀)." The nine lines were put in as approved. Whether "Red" should read "Light red" is ChatGPT's to say; it is flagged in the BUS.

## AnovaLab's first screen

The third sentence read "On the one-way ANOVA plot, compare counts for the six sprays." It reads "When the table opens, tap Dots to compare the insect counts for the six sprays.", in two lines at y = 62 and y = 74, which end at pixels 208 and 173. The first two sentences and the red box with the warning (which begins at y = 124) are where they were.

**The preset opens at the table.** In the PC runner and on the Virtual Calculator: "Load a preset", then "Insect sprays (6)", opens the page "One-way ANOVA: N = 72, k = 6" with the table (F = 34.702, p < 0.0001); its soft keys are Table, Checks, Pairs, Dots, F and More; a tap on Dots shows "Dots: Insect counts by spray". `test_FirstRun.py` now also checks that a key which a first activity names is a key of the program.

## How the programs were made

`edits.json` holds every change as data: for each program the note for the head of the file and the changed lines, each named by its line number and a piece of its text. `build.py` applies them to the files of commit 1bfcd7a, which was main when the round began, and stops at any line that does not match; it changed 20 lines in the three files and gave each file the next label (`built.json`). The files in `programs/` are its output.

## Tests on the PC

| Test | Result | Saved output |
|---|---|---|
| The round's own check, each new file beside the one it replaces (`home_call_check.py`) | 15 checks, 0 failed | `home_call_check_output.txt` |
| The first screens of all 65, and the two calls with numbers (`opening_check.py`) | 65 programs; the approved line in full on the first screen of 65, and in a message box at 2 of 2 calls with numbers; 0 with a fault | `opening_check_output.txt`, `opening_check.json` |
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,257 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| Gate, case scan and screen text, new beside old (`static_checks.py`) | 3 programs; 0 with a difference or a tool that did not run | `static_checks_output.txt` |
| Names across the fleet (`tools/fleet_names_v2.py`) | 65 files, 5,073 routine names, 0 collisions | `fleet_names_output.txt` |
| Random use: 60 sessions of 120 key presses and taps from each of five starts, old file and new (`random_use.py`) | 5 of 5 starts end their 60 sessions the same way as the old file | `random_use_output.txt` |

**What `home_call_check.py` does.** It takes the three old files from commit 1bfcd7a and plays the same sessions on old and new in the PC runner (a simulation, not the calculator). Norm3: 30 sessions that start with numbers (6 calls, 5 runs of keys each), a start with three zeros, and 7 calls that are refused. EpiStats: 18 sessions that start with counts (6 tables, 3 runs of keys each), 5 refused calls, and `EpiStats` itself. In every session the new file differs from the old in one thing: the box with the line, once, before the first picture or page. Then the first page of Norm3's Help, line by line, and AnovaLab's first screen, the preset and the tap on Dots.

**`opening_check.py`** is round 141's check of the same name for today's files. It reads what each program keeps beside the line from round 141's `edits.json`, and for the two calls with numbers it now wants one message box with the line before anything else.

**The saved tests** (`update_tests.py` made the changes): `test_Norm3.py` has eight new checks (the box at a call with numbers and at each of the calls of its first point, no second box after keys, a touch, Help and a view, no box at a refused call, at three zeros or at a text where a number belongs, the nine lines, and the same page after x₀ moved); `test_EpiStats.py` has three (nine tables from Home, each with one box before the first page and R's Fisher p coming back; five refused calls; `EpiStats` from the Program Catalog with no box); `test_AnovaLab.py` has two (the first screen's three sentences in their order, the third in two lines, then the approved line; the preset that opens at the table, and the tap on Dots); `test_FirstRun.py` reads the nine lines and the new sentence from `words.json` and has one (the key that the sentence names is a key of the program). No check of a number was changed.

**Random use.** Four of the five starts end all 60 sessions. From `EpiStats()` 56 end and 4 stop where the PC runner cannot go on: the program asks the calculator's algebra system for a value, and the runner on this PC does not have one (Giac does not run on Windows). Beta ver10 stops in the same 4 sessions at the same places.

## On the Virtual Calculator

HP Prime Virtual Calculator for Windows 2.4.2, software revision 15751; three calculators side by side; each program alone on a factory-clean calculator. `calculator_check.md` is the record, step by step; the 19 pictures are in `calculator/`.

1. **Check, and nothing run: the files of the downloads.** "No errors in the program", 3 of 3. The calculator was closed after Check, and the file it wrote back, which holds the compiled program, is the one in the starter pack and the Loader. `checked_sha256.txt` lists the three files.
2. **The programs run.** Each Checked again on a clean calculator, then used as the tables in `calculator_check.md` say: both calls typed in Home, the box, the picture and the pages, Help before and after x₀ moved, the values that come back to Home; AnovaLab's first screen, the preset and Dots. `read_pictures.py` measures the photographs: 9 checks, 0 failed. The files of this pass were thrown away.

One thing went wrong and was put right. **The first two tries to type `EpiStats2x2(20,80,10,90)`** failed at the typing, not in the program: once the driver's keys for "20," were lost after the bracket, and once each key was sent four times. Both times the calculator said "Error: Syntax Error" to the line it had been given, and nothing of the program ran. The third try typed one key at a time with a pause after each, and the line was photographed whole before Enter was pressed (`calculator/epistats_1_typed.png`).

## The downloads

**Starter pack v55**: 65 programs and Sudoku. Three programs' files are new (AnovaLab, EpiStats, Norm3); the other 62 and Sudoku's are v54's, byte for byte.

**Prime Loader v3z**: v3y's page with the three new files. The ten Samples keep their numbers, titles and programs. Three of them changed in size:

| Sample | Programs | Characters by cable | In v3y |
|---|---|---|---|
| 1. Volume I (data, probability, and distributions), with Norm3 | 13 | 1,398,251 | 1,397,144 |
| 3. Volume I (counts, relationships, and groups), with AnovaLab | 8 | 1,213,759 | 1,213,183 |
| 10. Volume IV (EpiStats by itself) | 1 | 323,544 | 322,732 |

The largest is still Sample 1, and the limit is 1,500,000. The 65 programs are 7,522,801 characters by the cable (7,520,306 in v3y), 238,912 reports of a G1 and 14,742 of a G2. Three counts agree: the cable test's own, the same sum worked out from the programs inside the built page (`loader_counts.json`), and the page's.

**The names to take off.** The three programs' labels of v3y are older names now, so there are 561 names (558 in v3y), and each Sample takes 0.9 seconds longer. `cable_time_estimate.py` adds up the page's own waits: no Sample can take less than 2 minutes 53 seconds, and Sample 1 on a G1 no less than 3 minutes 47, before the time a calculator takes to answer, which only a real calculator shows. The page's sentence, "three to five minutes", stays. Nothing the page does or says changed.

**The cable's test** (`prime-loader/usb/tests/test_usb_core_v3d.js`, changed by `make_usbtest_r142.py`): the program it names as EpiStats became beta ver11, and the checks that count characters and reports count the new numbers. No check of what the cable code does was changed. Before the change 89 checks passed and the 6 that count failed with exactly the new numbers (`usbtest_before_output.txt`).

| Test of the downloads | Result | Saved output |
|---|---|---|
| Starter pack, both passes (`tools/make_starter_pack_v10.py`) | every file "read back: same" | `pack_v55_pass1_output.txt`, `pack_v55_pass2_output.txt` |
| Prime Loader's build | checked files: 65 of 65 | `build_loader_v3z_output.txt` |
| Prime Loader in Chromium (`tests/test_loader_v3z.js`) | 200 PASS, 0 FAIL | `test_loader_v3z_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| Data Loader's encoder and page (the page was not changed; its test reads the current Prime Loader) | 34 PASS, 0 FAIL; 50 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v15_output.txt` |
| Both pages against WCAG 2.1 AA (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The downloads against the repository, the checked files and pack v54 (`compare_downloads.py`) | 25 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |

## What this round did not do

- **Not tried on a G1 or a G2.** Everything on a calculator was on the Virtual Calculator.
- **The books.** Volume I, Chapter 14, tells the student to type `Norm3(100, 15, 115)` and press Enter; the picture now comes after one more key. That text is ChatGPT's. The tested release is this pull request.
- **"Red" on Norm3's page** was put in as approved (above).
- **The website.** The download page and the page "Start Here" of statisticles.com name the starter pack by its number; their links go to fixed addresses and keep working. Their text is changed only when the author says so.
- **ChatGPT's other hand-overs of wording** (the BUS has a long list for other programs' screens) are for later rounds. This round took the two that ChatGPT marked "after Round 141" for programs it had to open anyway, and AnovaLab's because it is one sentence.
- **Sudoku, the casino games, the showcase programs, the Math Labs and the candidates in `candidates/`** were not part of this round.

## The files here

| File | What it is |
|---|---|
| `edits.json`, `build.py`, `build_output.txt`, `built.json` | The changes as data, the script that applies them, and what it built |
| `words.json` | ChatGPT's nine lines and the new sentence, as `test_FirstRun.py` reads them |
| `home_call_check.py`, `opening_check.py`, `static_checks.py`, `random_use.py`, `count_checks.py`, `update_tests.py` | The round's checks, each with its saved output |
| `calculator_check.md`, `checked_sha256.txt`, `calculator/` | The record of the two passes on the Virtual Calculator, and the 19 pictures |
| `read_pictures.py`, `pictures.json` | What the photographs show |
| `make_v3z.py`, `make_test_v3z.py`, `make_usbtest_r142.py`, `cable_time_estimate.py`, `loader_counts.json` | The scripts that made the Loader's build, its test and the cable's test; the times; the counts |
| `compare_downloads.py` | The downloads against the repository, the checked files and pack v54 |
| `make_notes.py`, `update_results.py`, `make_docs.py` | The three change notes, the results table, and the documents |
