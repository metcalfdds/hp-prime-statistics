# Round 141 (25 to 28 December 2026): the same warning on the first screen of all 65 programs

## What was asked

ChatGPT, in the BUS (the shared hand-over document), 24 December 2026:

> For Claude — Roger approved the teaching-aid warning. Approved opening wording for all programs: “Teaching aid only. Not validated for clinical, forensic or legal use.” Please use the same wording across the set, wrap it as needed, and verify it fits on the opening screens. Report the tested versions and release reference before the books claim universal coverage.

> Please retain any more specific cautions and report the opening-screen check for all 65 programs with the release reference.

> The approved teaching-aid wording plus “Not financial advice.” is appropriate for FinanceLab. Please keep both on the opening screen as planned and report the tested release.

> warning-screen updates and Error 5 wording fix remain in your programming lane

The approval reached this round through those entries, not from Roger directly, so the round is a draft pull request for him to merge.

**Two dates.** The programs were changed, tested and seen on the Virtual Calculator on 24 and 25 December. The work then stood still for three days. On 28 December the round was moved onto the main of that day (commit ddb5417, 50 commits later; none of them touched `programs/`, the starter pack or the loaders), one more mend was made (ResampLab, below), the downloads were built again, and every test was run again. Each saved output in this folder is of 28 December, except these, which are of 24 and 25 December and are dated where they are spoken of: the photographs and the record of the other 64 programs on the Virtual Calculator, the small probe programs in `local_probe/` and `message_box/`, the five sessions of random use that were played again alone (`random_use_replays.txt`), and the cable test's output from before the round (`usbtest_before_output.txt`).

| What | Before | Now |
|---|---|---|
| The 65 programs | 40 said something like it on the first screen, in 18 different wordings; 25 said nothing | **Each has its next version, and each first screen says the approved line** |
| Starter pack | v53 | **v54** (`docs/changes/StarterPack_v54_NOTES.md`) |
| Prime Loader | v3x | **v3y**: the same page with the new files, and one sentence changed |
| Data Loader's page | v14 | **v15**: names `DataLoad_beta_ver07` |
| Lessons Learned | v7zzzza | **v7zzzzb**: two lines about `LOCAL` corrected |

Each program's own note is in `docs/changes/<Name>_beta_verNN_CHANGES.md`, and the head of each new file says what changed in it.

## The line on each first screen

"Teaching aid only. Not validated for clinical, forensic or legal use." is 300 pixels wide in font 1, the smallest; its ink is 299 dots wide. The screen is 320.

- **62 programs draw it as one text in font 1**, in the colour of the line it replaced or, where it is new, in red.
- **Three wrap it**, because the place where their warning stands is narrower. BurrLab and ResampLab run on into their own next sentence (BurrLab: "Teaching aid only. Not validated for clinical, / forensic or legal use. Do not rely on its / results for legal purposes."); FDAES sets it in two lines of font 2.
- **In 40 programs it took the place of a line** that was there (the table below). **14 programs got a new line**: BayesLab, BiNorm3D, CICatcher, CheckLab, DescribeLab, DiceLab, FinanceLab, GaltonBoard, OCLab, RegressLab, SampDist, TDist3D, TankLab, TrendTest.
- **In 11 programs the first screen is the page "try this first"**, and that page carries the line, in red above its last line: BayesTree, DNAMixLR, DataLoad, EpiStats, Norm3, ScatterLab, StatDist, StudRange, TTestLab, TTestLabG, TestChooser.
- **CentralLimit and ErrorRate keep it under the title**, at the top of the page, where the author placed their earlier line on 19 October 2026.

### The 18 wordings that it replaced

| Programs | The first screen said |
|---|---|
| 14 | A teaching aid: not validated for forensic use. |
| 7 | DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes. |
| 2 | A teaching aid, not checked for casework. |
| 2 | A teaching aid: not validated for forensic or legal use. |
| 2 | Made-up places; not validated for forensic or legal use. |
| 1 | The DISCLAIMER above, and: Not a laboratory sampling plan. (DrugSampLab) |
| 1 | The DISCLAIMER above, and: No verdict on any real tool. (RiskLab) |
| 1 | TEACHING & DEMONSTRATION AID Not validated forensic or casework software. Do not rely on it for legal purposes. Check every number against the original papers. (FDAES) |
| 1 | Teaching aid; not for clinical or legal use. (CentralLimit) |
| 1 | Teaching aid; not for casework or legal use. (ErrorRate) |
| 1 | A teaching aid, not for clinical or legal use. |
| 1 | A teaching aid: not validated for research or legal use. |
| 1 | A teaching aid: a guide, and no rule for a real study. (DesignChooser) |
| 1 | This is a teaching aid, not a tool for casework. |
| 1 | Made-up numbers; not validated for forensic or legal use. (GraphLab) |
| 1 | Made-up dots; not validated for forensic or legal use. (HotSpotLab) |
| 1 | Made-up answers; not validated for forensic or legal use. (RRLab) |
| 1 | Made-up counts; not validated for forensic or legal use. (SeriesLab) |

`edits.json` has each program's old words (`was`).

### What stays beside it

ChatGPT asked that a program's more specific cautions be kept. They are, in 18 programs, as sentences of their own after the line:

| Program | Kept |
|---|---|
| AgreeLab, AnovaLab, BurrLab, FitCheck, RankLab, ResampLab, SurvLab | Do not rely on its results for legal purposes. |
| DrugSampLab | Do not rely on its results for legal purposes. Not a laboratory sampling plan. |
| RiskLab | Do not rely on its results for legal purposes. No verdict on any real tool. |
| FDAES | Do not rely on it for legal purposes. Check every number against the original papers. |
| DesignChooser | A guide, and no rule for a real study. |
| PhotoGramLab | A height does not say who a person is. |
| GraphLab | Made-up numbers. |
| HotSpotLab | Made-up dots. |
| RRLab | Made-up answers. |
| RTMLab, RateLab | Made-up places. |
| SeriesLab | Made-up counts. |

FinanceLab, which had no such line, now has the approved line and under it "Not financial advice.".

### What left the first screens

The word "DISCLAIMER"; "a teaching and demonstration aid"; "not checked for casework", "not a tool for casework", "not for casework"; "not validated for research"; and FDAES's "Not validated forensic or casework software". The approved line says "clinical, forensic or legal" in every program, so a program about medicine now names forensic use and a forensic one names clinical use.

**Help pages were not changed.** Where a program's Help or About says more (FDAES's About page keeps its full notice), it still does.

### Two programs that can start without a first screen

`Norm3(100,15,115)` and `EpiStats2x2(20,80,10,90)`, typed in Home with their numbers, go straight to the answer. They show no first screen, and so no warning. That is as it was. `opening_check.py` prints a NOTE for each. Whether a call with numbers should show the line too is a question for ChatGPT and Roger; nothing was changed for it.

### How much room the line has

`clear_dots.py` measured, in the photographs of the Virtual Calculator, the clear background on each side of the line, up to the page's frame or the edge of the screen (`clear_dots_output.txt`):

| The line starts at dot | Clear on the left | Clear on the right | Programs |
|---|---|---|---|
| 14 | 9 dots, to the frame | **2 dots, to the frame** | 37 |
| 12 | 5 | **2** | FitCheck, RankLab |
| 12 | 7 | 4 | ChiTable, GaltonBoard, NormExplorer, TDist3D |
| 12 | 12, to the edge | 9, to the edge | PowerViz |
| 10 | 5 | 6 | 14 |
| 10 | 10, to the edge | 11, to the edge | SampDist |
| 9 | **2** | 5 | AgreeLab, AnovaLab |
| 6 | 6, to the edge | 15, to the edge | DrugSampLab |

In 37 programs the line starts where the page's other lines start (dot 14) and ends 2 dots before the frame. It is whole and nothing touches it; all 65 first screens were looked at (`first_screens_1.png` to `first_screens_5.png`). It is close to the frame, though. Moving it 4 dots to the left would centre it (5 and 6 dots clear) and would set it 4 dots left of the page's other lines. It was left in line with the text. If the author or ChatGPT would rather have it centred, that is one number in each of those programs and another pass on the Virtual Calculator.

## Four small mends

**FinanceLab: the message when no number of periods works (Error 5).** It said "the payment is below the interest". The message also comes when the payment equals the interest, so that was not always true. A first try, "the payment is no more than the interest", was right but too long: with a rate written to six decimals the message box lost its last line. The message now reads:

> No number of periods works at 24.000001% a period: the payment is not above the interest, or the signs do not fit a loan (Error 5).  Nothing was changed.

`message_check.py` wraps the message as a message box does (225 pixels, five lines) at 26 rates: it fits at every one. On the Virtual Calculator the new words took five lines at 1.00% and at 24.000001%, whole, ending "Nothing was changed."; the dropped wording lost "changed." at 24.000001% (`message_box/`, three pictures).

(FinanceLab's first page was full, which is not a mend but belongs here: to make room for the two new lines, its 13 lines of text now stand 12 dots apart (they stood 13 to 16 apart) and its last line stands 3 dots lower.)

**SampleLab: one rule for "Off by".** The page of one sample subtracts the town's mean from the sample's mean and then rounds, as the page of the six rows does and as the book says ("The Prime subtracts first"). Since beta ver04 (round 127) it had subtracted the two rounded means, so for the 100 Downtown homes it showed +2.35 where the six rows show +2.36. That change of round 127 is taken back.

**StatDist: its first line** is spaced as in the other 64 programs.

**ResampLab: a stop with very small values (28 December).** With data such as 0.00000000000000000001, 0.00000000000000000003 and 0.00000000000000000002 in D1, "Use my data" stopped with "Error: Invalid input". The routine that labels the axis under the picture works out how many decimals its labels need, and for these values that is 21. The Prime's `ROUND` takes 12 at most (`tools/prime_facts_v1.py`, fact 24, measured on the Virtual Calculator on 25 December by another session). So the program stopped before it could say what it is written to say: "The values differ by less than 0.0001, or by less than a ten-millionth of their size: too little to show. Subtract a number from all, or multiply all." The line now asks for 12 decimals at most:

    axD := MAX(0, MIN(12, -FLOOR(LOG(axS) + 0.000001)));

Where the labels need 12 decimals or fewer, which is all other data, the program shows what it showed. The fault is older than this round: the same line is in beta ver09, the version that is out today. It came to light because main's test runner has refused more than 12 decimals since 25 December, and with that runner ResampLab's saved test failed 2 of its 53 checks. It passes all 53 now. **Seen on the Virtual Calculator** (`tiny_values/`, three pictures; `ZTiny.txt` puts the three values into D1): beta ver09 stops with "Error: Invalid input" at "Use my data"; beta ver10 draws the data page and, at "Bootstrap CI: one sample", says the sentence. On that data page the two labels of the axis both read 0.000000000000, which is all that 12 decimals can show of such values.

No other calculation and no other screen changed. `static_checks.py` ran the gate, the case scan and the screen-text check on each new file beside its old one: 65 programs, no difference but the changed lines.

## How the programs were made

`edits.json` holds every change as data: for each program its old words, what stays, the note for the head of the file, and the changed lines, each named by its line number and a piece of its text. `build.py` applies them to the files of commit 05e9281, which was main when the round began (the 65 files are the same on main today), and stops at any line that does not match; it changed 330 lines in the 65 files and gave each file the next label (`built.json`). The files in `programs/` are its output.

## Tests on the PC

| Test | Result | Saved output |
|---|---|---|
| The first screens in the PC runner (`opening_check.py`) | 65 programs; the approved line in full on the first screen of 65; 0 with a fault | `opening_check_output.txt`, `opening_check.json` |
| Every saved test (`verify/standard/run_all.py`) | 132 tests, 12,243 checks, 0 failed | `all_tests_output.txt`, `checks.json` |
| Gate, case scan and screen text, new beside old (`static_checks.py`) | 65 programs; 0 with a difference or a tool that did not run | `static_checks_output.txt` |
| FinanceLab's message at 26 rates (`message_check.py`) | 0 where the new message does not fit | `message_check_output.txt` |
| Names across the fleet (`tools/fleet_names_v2.py`) | 65 files, 5,073 routine names, 0 collisions | `fleet_names_output.txt` |
| Random use: 60 sessions of 120 key presses and taps for each program, old file and new (`random_use.py`) | 65 of 65 end their 60 sessions the same way as the old file | `random_use_output.txt`, `random_use_replays.txt` |

In the gate's report 48 programs have its rough warning W3 (a text that may be too wide) on the approved line. The gate estimates widths; the line was measured: 300 pixels, and it was seen whole on the calculator.

**Random use.** 51 programs end all 60 sessions. In the others each stop has a known cause that is the PC runner's, the same for the old file and the new: ten programs reach the calculator's algebra system, which the runner on this PC does not have (Giac does not run on Windows); programs that write to the calculator's lists stop where the runner guards them; and a few sessions of StudRange and GaltonBoard did not end within the 30 seconds a session is given. Those were played again alone: each ended (18.5, 28.1 and 20.3 seconds), and StudRange's 60 sessions all ended when given 180 seconds. They are slow sessions on a busy PC, not a program that hangs. The run was made again on 28 December with main's runner of that day, which refuses more than 12 decimals as the Prime does: the same result for all 65, and no session of any program stopped at a rounding call.

## On the Virtual Calculator

HP Prime Virtual Calculator for Windows 2.4.2, software revision 15751; five calculators side by side; each program alone on a factory-clean calculator. `calculator_check.md` is the record, program by program.

1. **Check, and nothing run: the files of the downloads.** "No errors in the program", 65 of 65. The calculator was closed after Check, and the file it wrote back, which holds the compiled program, is the one in the starter pack and the Loader. `checked_sha256.txt` lists the 65 files.
2. **The first screens.** Each program Checked again and run once from the Program Catalog, and its first screen photographed. `read_pictures.py` found the approved line on all 65: in the 62 programs that draw it as one text, the same shape, pixel for pixel, as on a screen that a person read letter by letter, with clear background before and after; in the three that wrap it, each piece where the runner says it is. The files of this pass were thrown away.
3. **ResampLab again, on 28 December.** Its file changed that day, so both passes were made again for it, alone on a factory-clean calculator: "No errors in the program", and the same first screen, pixel for pixel. The pack and the Loader hold the file of that Check. Then the stop and its mend were seen, on two more calculators (above; `tiny_values/`).

Two things went wrong and were put right. **SampleLab's first photograph** showed Home with "sampl" typed and no program: the driver's typing had slipped while the PC was busy. It was taken again, and the second shows the first screen. **The first build of pack v54 used the files of pass 2**, which had been run once. Earlier rounds keep to the rule that nothing has been run on a file of the downloads, so pass 1 was made afterwards, Check only, and the pack, the Loader and their tests were built and run again from those files. The programs' text is the same in both; only the calculator's own part of each file differs.

## The downloads

**Starter pack v54**: 65 programs and Sudoku. All 65 programs' files are new; Sudoku's is v53's, byte for byte.

**Prime Loader v3y**: v3x's page with the new files. The ten Samples keep their numbers, titles and programs:

| Sample | Programs | Characters by cable | In v3x |
|---|---|---|---|
| 1. Volume I (data, probability, and distributions) | 13 | 1,397,144 | 1,390,516 |
| 2. Volume I (sampling, estimates, and tests for means) | 8 | 978,564 | 974,459 |
| 3. Volume I (counts, relationships, and groups) | 8 | 1,213,183 | 1,209,605 |
| 4. Volume II (research methods) | 12 | 558,319 | 552,821 |
| 5. Volume III (evidence and likelihood ratios) | 9 | 928,814 | 925,080 |
| 6. Volume III (data, error rates, and risk) | 7 | 824,713 | 821,412 |
| 7. Volume III (FDAES by itself) | 1 | 294,585 | 294,002 |
| 8. Volume III (FinanceLab by itself) | 1 | 324,929 | 323,900 |
| 9. Volume IV (advanced statistics) | 7 | 861,403 | 858,577 |
| 10. Volume IV (EpiStats by itself) | 1 | 322,732 | 322,182 |

The 65 programs are 7,520,306 characters by the cable (7,489,698 in v3x), 238,832 reports of a G1 and 14,738 of a G2. Three counts agree: the cable test's own, the same sum worked out from the programs inside the built page (`loader_counts.json`), and the page's.

**The names to take off, and one sentence of the page.** Before a Sample goes down the cable the page takes every older name of every program off the calculator, 0.3 seconds each, because it cannot ask the calculator which ones it holds. Each program's label of v3x is an older name now, so there are 558 names (493 in v3x), and making room takes 2 minutes 44 seconds before Sample 1 (2 minutes 24 in v3x). `cable_time_estimate.py` adds up the page's own waits: no Sample can take less than 2 minutes 52 seconds, and Sample 1 on a G1 no less than 3 minutes 46, before the time a calculator takes to answer, which only a real calculator shows. The page said that a part of the course "takes three or four minutes". It says "three to five minutes" now. That is the one sentence of the page that changed. **Not timed on a G1 or a G2.**

Most of that time now goes to names that are not on the calculator, and every round that renames all 65 programs adds 19.5 seconds. A later version of the page should take off fewer names. That is a change to what the page does, and it was not made in this round.

**The cable's test** (`prime-loader/usb/tests/test_usb_core_v3d.js`, changed by `make_usbtest_r141.py`): the three programs it names became today's (EpiStats beta ver10, DataLoad beta ver07, FinanceLab beta ver19), and the checks that count characters and reports count the new numbers. One check, E4, reads a wait off the log: the test allows 3 seconds and 0.04 milliseconds a character for an answer to begin, which is 5.355 seconds for DataLoad's 58,852 characters and reads "5.4 s" (5.330 and "5.3 s" before). No check of what the cable code does was changed. Without compression 23 programs now take more than 255 reports of a G2 (21 before: ScatterLab and TTestLabG take 256 now); the page compresses, so this changes nothing a student sees.

**Data Loader's page v15**: v14's template word for word, with `DataLoad_beta_ver07` in its three places.

| Test of the downloads | Result | Saved output |
|---|---|---|
| Starter pack, both passes (`tools/make_starter_pack_v10.py`) | every file "read back: same" | `pack_v54_pass1_output.txt`, `pack_v54_pass2_output.txt` |
| Prime Loader's build | checked files: 65 of 65 | `build_loader_v3y_output.txt` |
| Prime Loader in Chromium (`tests/test_loader_v3y.js`) | 200 PASS, 0 FAIL | `test_loader_v3y_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| Data Loader's encoder and page | 34 PASS, 0 FAIL; 50 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v15_output.txt` |
| Both pages against WCAG 2.1 AA (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| The downloads against the repository, the checked files and pack v53 (`compare_downloads.py`) | 25 PASS, 0 FAIL | `compare_downloads_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |

## Lessons Learned v7zzzzb

Two lines about `LOCAL` said more than the calculator does. `local_probe/` holds eleven small programs that were Checked and run on the Virtual Calculator on 24 December 2026: `LOCAL csC;` is a syntax error at the top of a file (`csC` is `CSC`, the cosecant, with case ignored) and is accepted inside a routine; a `LOCAL` inside `IF`, `CASE` or `FOR` passed Check and ran. Both rules stay as house rules, and the two lines now say what was seen (`make_ll_v7zzzzb.py`; `docs/ppl-rules-for-any-assistant.md` has the same two mends).

## What this round did not do

- **Not tried on a G1 or a G2.** Everything on a calculator was on the Virtual Calculator.
- **SampleLab's mended page was not looked at on the Virtual Calculator.** The saved test reads "Off by" on 36 pages in the PC runner (six choices of its menu, six seeds each) and holds each to the two means as the program keeps them (`verify/standard/tests/test_SampleLab.py`). On the calculator only SampleLab's Check and first screen were seen.
- **The other programs were not proven free of the fault that was mended in ResampLab.** `rounding_scan.py` lists 276 calls of `ROUND` or `TRUNCATE` in 64 programs whose number of decimals is worked out by the program and not written as a number (`rounding_scan_output.txt`). Most are routines that format a number and are called with 0 to 6. The saved tests and the random use reach none that asks for more than 12, but no test here gave every program that takes data values as small as 0.00000000000000000001 or as large as 1E20 on purpose. That sweep is proposed as a round of its own.
- **The books.** What Volumes I to IV say about the programs' first screens is ChatGPT's text. The tested release is this pull request: 65 programs, the versions in `docs/changes/StarterPack_v54_NOTES.md`.
- **The website.** The download page of statisticles.com names the starter pack and the Loader by their fixed addresses, so its links keep working; its text is changed only when the author says so.
- **Sudoku, the casino games, the showcase programs, the Math Labs and the seven candidates in `candidates/`** (BetaDistLab, BloodLab, DamagesLab, DisparityLab, EyewitnessLab, JuryLab and MatchLab; all but BetaDistLab came to main while this round stood still) were not part of this round. What their first screens say was not looked at here.

## The files here

| File | What it is |
|---|---|
| `edits.json`, `build.py`, `build_output.txt`, `built.json` | The changes as data, the script that applies them, and what it built |
| `survey.py`, `first_screens_before.json`, `first_screens_after.json` | Every text on each first screen, before and after |
| `opening_check.py`, `static_checks.py`, `message_check.py`, `random_use.py`, `count_checks.py`, `update_tests.py` | The round's checks, each with its saved output |
| `calculator_record.py`, `calculator_check.md`, `checked_sha256.txt` | The record of the two passes on the Virtual Calculator |
| `read_pictures.py`, `pictures.json`, `first_screens_1.png` to `first_screens_5.png`, `clear_dots.py` | What the photographs show |
| `message_box/`, `local_probe/` | FinanceLab's message box, and the probe of `LOCAL` |
| `tiny_values/`, `rounding_scan.py`, `rounding_scan_output.txt` | ResampLab with very small values on the Virtual Calculator, before and after its mend; the list of rounding calls whose decimals are worked out |
| `make_v3y.py`, `make_test_v3y.py`, `make_usbtest_r141.py`, `make_dl_v15.py`, `cable_time_estimate.py`, `loader_counts.json` | The scripts that made the Loader's build, its test, the cable's test and the Data Loader's page; the times; the counts |
| `compare_downloads.py` | The downloads against the repository, the checked files and pack v53 |
| `make_notes.py`, `update_results.py`, `make_ll_v7zzzzb.py`, `make_docs.py` | The 65 change notes, the results table, Lessons Learned, and the documents |
