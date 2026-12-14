# CentralLimit_beta_ver03: changes (14 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 and Claude Opus 5.5 (Anthropic) in December 2026.*

Round 85. Roger put the app on a calculator by hand on the afternoon of 14 December 2026, with the Connectivity Kit, and reported three things. His words, tested by Roger:

- 15:07: "that first line pragma needs to go!!!!!"
- 15:10: "CentralLimit is an app, and it kept going to Symb view when started, I took out that first line and now it starts on the right Splash screen"
- 15:14 and 15:18: "In Central Limit I notice on the plots there's not a way to go back...we need a soft key to exit the plot or go back"; "No, no I mean the plots the app does from its own menu--can't get out of them"

The file is `programs/CentralLimit_beta_ver03.txt`, built from beta ver02 by `verify/round85/make_centrallimit_ver03.py`. Every change is an exact replacement that the script counts, 13 in all.

## What changed (line numbers are beta ver03's)

1. **No pragma line.** Beta ver02's line 1, `#pragma mode( separator(.,;) integer(h32) )`, is gone, so the file begins with the empty line that followed it. Every other program of the book keeps the line, because each one is an ordinary program and starts correctly with it.
2. **The two plots of the dashboard's own menu have a way back.** Items 6 and 7 of the menu that Enter or the Menu button opens, "Plot population (built-in)" and "Plot sample means (built-in)", used to leave the dashboard for the Prime's own Plot view. In that view Esc went to Home, and nothing led back to the dashboard. Now each item calls `cltPlotPg` (lines 2044 to 2078), which has the Prime draw its own histogram, as before (`cltBuiltin`, which ends with `STARTVIEW(1, 1)`), and then draws three buttons over the bottom row of that picture (`cltPgBtns`, lines 2020 to 2040):
   - **Pop** (slot 1, blue): the population's histogram.
   - **Means** (slot 2, magenta): the histogram of the sample means. It is grey, and does nothing, until samples have been drawn.
   - **Back** (slot 6, orange): back to the dashboard.
   - "Esc = back" stands between the buttons. The tinted button is the histogram on show.
   The Left and Right arrow keys do what Pop and Means do, and Esc does what Back does. Both histograms use the same x-axis, as they did, so switching between them shows how much narrower the pile of means is than the population. While the buttons wait, the Prime's own Menu, Trace and Zoom do nothing. The menu's two items keep their names and their places (6 and 7), so the book's text is not affected.
3. **Leaving the dashboard after such a plot draws the Numeric view** (line 2793, with the file-level variable `cltPlSn` at line 438). After `STARTVIEW(1, 1)`, the Plot view stays the app's view. On the Virtual Calculator, when the dashboard was left after a plot, the calculator stood in the Plot view with a picture of the dashboard still on the screen. Now the dashboard ends with `STARTVIEW(2, 1)` when a plot was shown, so the student sees the columns D1 and D2. When no plot was shown, the dashboard ends as before.
4. **The six forms take numbers only.** Each number field is written `{name,[0]}` (lines 1876, 1884, 1892, 1900, 1908 and 1951), the fleet's rule since round 4 (1 November 2026). This app missed that round, because the PC harness could not run it then. The directed monkey runs of this round typed a list into "Samples:", and the program cannot use a list there. On the Virtual Calculator, a list typed into such a field gives "Error: Invalid input", and the field keeps its value (Lessons Learned, §4).
5. **The header**: the title line says beta ver03 (line 3); the entry for this version (line 40); the steps for installing the app now ask the reader to check that the Save box says "Base App: Statistics 1Var", name the copy `CentralLimit_beta_ver03`, and say what a copy of another app gives at Check (line 299); a note says why there is no pragma line (line 311); and the list of the dashboard's controls names the two plots and their buttons.

Nothing else changed: no number, no formula, no other text on the screen, and no other key.

## Verification

- **Its verify script**, `verify/verify_CentralLimit_beta_ver03.py`, with its output beside it:
  - B: the build script, run on beta ver02 from git, gives the file byte for byte.
  - T: no pragma line here, and each of the other 63 programs still begins with one; the code lines that left and came are exactly the ones listed above; no new text says "chance" or "share".
  - H: the harness's paths through the new page. These cover: the population, then the means, with the buttons drawn and tinted; a tap on the grey Means doing nothing; Pop, Means, Left and Right switching; Back, Esc and the menu's Leave; `STARTVIEW(2, 1)` once after a plot and never without one; and, with no population, beta ver02's box "Choose a population first (View menu)." and nothing more.
  - P: `START()` and `Plot()` give beta ver02's pages, boxes and STARTVIEW calls.
  - M: 300 monkey runs from `cltVDash()`, and two sets of directed runs that start on each plot of the menu. Each run gets 120 seconds, because one run that ended OK in 29.3 seconds had been called FREEZE at the old limit of 30. The directed runs ended OK, 60 of 60 on each plot, and every one of them stood on the new page. The 300 random runs did not all end OK: 295 ended OK, 1 stopped with an error, and the harness could not finish 4 (below, "Found by the random-use test").
  - K: the checked file holds the source and a compiled block.
  - The script ends 23 PASS, 1 FAIL, and the one that failed is M1, the 300 random runs.
- **The gate** (`tools/ppl_gate_v1e.py`, `verify/round85/gate_CentralLimit_beta_ver03.txt`): PASS. Its results:
  - the kit linter: 0 errors;
  - `ppl_check_v5`: no hard errors, and the same tally as beta ver02;
  - `lint_ppl`: the same four notes as beta ver02, all about the app's exported name;
  - the full parse stops at a `#RRGGBB:24h` color, the kit's limit, as it does for beta ver02;
  - `fleet_names_v2`: 64 files, 0 collisions.
- **`tools/case_scan_v3.py --strict`**: two pairs of names that differ only in case, `cpOK` and `cpOk`, and `exPv` and `expv`. Each pair is in two different routines, and both pairs are in beta ver02 as they are here. This round did not touch them.
- **`tools/screen_text_v1.py`**: 0 places against the rules.
- **The HP Prime Virtual Calculator 2.4.2** (build 2026-09-09) in the cloud workspace, 14 December 2026 (`verify/round85/vc/`):
  - Check of the app's program: "No errors in the program". The checked file was collected before anything was run (`verify/round85/checked/`).
  - A tour of the program as the starter pack installs it:
    - the app starts on its opening page;
    - the View menu, a uniform population and 200 samples;
    - Plot population, with the three buttons;
    - a tap on Means, a tap on Pop, Right, and a tap on Back, which returned to the dashboard;
    - the form for the number of samples;
    - leaving the dashboard, which drew the Numeric view;
    - the Plot key, which opened the Prime's own plot with its Menu, as before.
- **Earlier on the same day, the pragma line on the Virtual Calculator.** The text of beta ver02 was written into a copy of Statistics 1Var as a file, once with its pragma line and once without it. Each time the app opened on its Numeric view until it was Checked, Check found no errors, and Start then showed the opening page. So the line's harm was seen only on the route that Roger took, pasting the text into the Connectivity Kit's app editor. Why that route differs is not known.

## Found by the random-use test, after the file was sent to Roger

The 300 random runs of the verify script finished after `CentralLimit_beta_ver03.txt` and its app zip had been sent to Roger, at about 15:30 on 14 December 2026, so this version stays as it was sent, and beta ver04 (round 86) mends what the runs found:

- **One run stopped with an error.** The monkey chose the exponential population and typed a mean of 1E-300. The dashboard then works out how many decimals its axis labels need from the step between them, which was about 1E-300, and asked `STRING` for 300 decimals; the Prime takes at most 12, so the calculator stops with "Invalid input" (`--replay 1000249`).
- **The harness could not finish four runs.** Each typed a mean of 1E300, and the square of such a number is beyond the harness's numbers (`--replay 1000040`). On the Prime it is beyond the calculator's range too.
- **Beta ver02, the version on `main`, does the same:** the same two seeds, replayed on beta ver02 from git, stop in the same places. So these faults are not new. The app's forms never had the fleet's limits on what a student types, which round 10 gave every other program on 5 November 2026, because the PC harness could not run an app then.

A second run of the monkey with odd lists in D1 and D2 (200 runs, `--lists`) ended OK in 179 runs; the other 21 each had numbers near ±1E300 in D1, whose squares the harness cannot hold. That is round 86's record too.

## Device checklist (for Roger)

1. Put the app on the G2 or the G1 with the Connectivity Kit, using the README's steps: save Statistics 1Var as `CentralLimit_beta_ver03`, paste the whole of `CentralLimit_beta_ver03.txt` into its Program tab, then Check it on the calculator.
2. Apps, move the highlight to CentralLimit_beta_ver03 with the arrow keys, and tap Start: the opening page.
3. View, CLT dashboard; choose a population; Enter, Draw new samples.
4. Enter, item 6, Plot population: the histogram with Pop, Means and Back along the bottom. Tap Means, tap Pop, press Right and Left. Then tap Back: the dashboard.
5. Enter, item 7, Plot sample means, then Esc: the dashboard. Then Esc again: the Numeric view (D1 and D2).
6. On the forms, type a list such as {1,2} into "Size N:" or "Samples:": the calculator should refuse it.

## Not resolved

- Why the pragma line made the app start on the Symbolic view on Roger's route, the Connectivity Kit's app editor, and made no difference when the program was written into the app's folder as a file.
- Nothing of this version has run on a G1 or a G2 yet.
- A very small or very large number typed into a population's form stops the app or takes it beyond the calculator's range, as it does in beta ver02 (above). Mended in beta ver04.
- Roger, 14 December 2026, 16:25: "we need a very simple way to load this app, students won't do anything too hard". The simplest way on a real calculator is to drag the app's folder onto the calculator in the Connectivity Kit, which the Prime Loader page already describes; it has not been tried on a real calculator yet, and Roger was asked to try it once on the G2.
- The book (Claude_11, Chapter 4) names the app `CentralLimit_beta_ver02` in one sentence that tells the reader how to open it; the next draft names beta ver03.
