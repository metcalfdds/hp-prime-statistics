# Round 85 (14 December 2026): CentralLimit beta ver03, starter pack v39 and the Prime Loader v3f

Roger put CentralLimit, the book's one app, on a calculator by hand with the Connectivity Kit on the afternoon of 14 December 2026 (round 84 is the record of the installing). Then he reported three things, which are test results of his:

- 15:07: "that first line pragma needs to go!!!!!"
- 15:10: "CentralLimit is an app, and it kept going to Symb view when started, I took out that first line and now it starts on the right Splash screen"
- 15:14 and 15:18: "In Central Limit I notice on the plots there's not a way to go back...we need a soft key to exit the plot or go back"; "No, no I mean the plots the app does from its own menu--can't get out of them"

So CentralLimit beta ver03 has no pragma line, and the two plots of the dashboard's own menu show the Prime's own histogram with **Pop**, **Means** and **Back** buttons. Its six forms also take numbers only, which the monkey test of this round found missing. `docs/changes/CentralLimit_beta_ver03_CHANGES.md` has the changes line by line, the verification, and the device checklist.

## The files

| File | What it is |
|---|---|
| `make_centrallimit_ver03.py` | builds beta ver03 from beta ver02 by 13 exact, counted replacements |
| `../verify_CentralLimit_beta_ver03.py`, `../verify_CentralLimit_beta_ver03_output.txt` | the program's verify script and its output: 23 PASS, 1 FAIL (M1, the 300 random runs; below) |
| `gate_CentralLimit_beta_ver03.txt` | the gate: PASS |
| `mk/` | the monkey's report (`monkey_cltVDash.txt`), the directed runs (one JSON line a run), the 200 runs with odd lists in D1 and D2 (`monkey_cltVDash_lists.*`), and the two broken runs replayed (`replay_*.txt`) |
| `checked/CentralLimit_beta_ver03_checked.zip`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the app's program as the Virtual Calculator wrote it back after one Check, collected before anything was run |
| `pack_v39_pass1_output.txt`, `pack_v39_pass2_output.txt`, `pack_compare.py`, `pack_compare_output.txt` | starter pack v39, in two passes (in the second, all 64 programs and the bonus are "checked"), and v39 beside v38: the app's three files and the instructions changed, and the other 65 files are v38's, byte for byte |
| `make_v3f.py`, `build_loader_v3f_output.txt`, `../../prime-loader/tests/test_loader_v3f_output.txt` | the Prime Loader v3f, v3e's page built from pack v39, and its test: 190 PASS, 0 FAIL |
| `current_check_output.txt`, `pages_a11y_output.txt` | the pack, the pages and the programs agree (0 failed); the two pages against WCAG 2.1 AA (32 PASS, 0 FAIL) |
| `vc/` | the captures of the pragma test, of beta ver02's plot, of the Check and of the tour on the Virtual Calculator, and `vc_record.txt`, which says what each one shows |
| `make_docs_r85.py` | the documents: Lessons Learned v7zzzs, the READMEs, CLAUDE.md |

## What was found while making it

- **The pragma line, on the Virtual Calculator.** The text of beta ver02 was written into a copy of Statistics 1Var as a file, once with the pragma line and once without it (captures `vc/pragma_*.png`). Both times the app opened on its Numeric view until its program was Checked, Check said "No errors in the program", and Start then showed the opening page. So on that route the line made no difference. Roger's route, pasting the text into the Connectivity Kit's app editor, is the one on which the line made the app start on the Symbolic view. Why the two routes differ is not known.
- **Where the menu's plots left a student.** With beta ver02, the menu's "Plot population (built-in)" opened the Prime's own Plot view, and Esc there went to Home (captures `vc/ver02_*.png`). From the dashboard, the menu's other pages (the square-root law, the exact curve) went back to the dashboard at a key.
- **STARTVIEW(1, 1) in a running program draws the Plot view and the program goes on.** A test copy drew its buttons over the Prime's bottom row and waited, and the buttons worked. But when the dashboard was left afterwards, the calculator stood in the Plot view with a picture of the dashboard on the screen, and a tap at the bottom brought the Plot view's own soft keys over that picture. So beta ver03 ends the dashboard with STARTVIEW(2, 1) after a plot, and the student sees the Numeric view.
- **The forms.** The first directed runs ended once with "IP given a list is not covered": the monkey had typed a list into "Samples:". Round 4 typed the number fields of 14 programs `{name,[0]}`, and CentralLimit, then out of the harness's reach, kept plain fields. Beta ver03 types all six forms.
- **A monkey run of CentralLimit needs more than 30 seconds in the harness.** One directed run was called FREEZE at 30 seconds, and the same run ended OK in 29.3 seconds when it was given 200. Every run of this round gets 120 seconds.

## What the random use found after the file was sent

The verify script's 300 random runs finished after beta ver03 had been sent to Roger (about 15:30), so beta ver03 stays as it was sent and beta ver04 (round 86) mends what they found. 295 runs ended OK. One stopped with "Invalid input": an exponential population with a mean of 1E-300 made the dashboard ask `STRING` for 300 decimals, and the Prime takes at most 12. The harness could not finish four, each with a mean of 1E300, whose square is beyond its numbers and beyond the Prime's. Beta ver02, replayed from git with the same seeds, stops in the same places, so the faults are older than this round: the app's forms never got round 10's limits on what a student types, because the harness could not run an app when the other programs got them (5 November 2026). The directed runs on the two plots ended OK, 60 of 60 each.

Then 200 runs with odd lists in D1 and D2: 179 OK, and the other 21 each had numbers near ±1E300 in D1 (the monkey's "huge" lists), whose squares the harness cannot hold. Beta ver04 refuses such a D1 with a sentence.

## Roger's next request

Roger, 16:25: "And we need a very simple way to load this app, students won't do anything too hard". The Prime Loader page already tells a student with a real calculator to drag the app's folder onto the calculator in the Connectivity Kit, which needs no copy of Statistics 1Var, no paste and no Check; hp-prime-kit's notes, measured on its own G2, call a drag from the file manager onto the calculator in the Kit "the way" for a file, and give the same drag for an app folder. Nobody has tried it with CentralLimit on a real calculator, so Roger was asked to try it once on his G2 with the app zip of beta ver03.

## For the book's next draft

The book's Chapter 4 (Claude_11) tells the reader to "press Apps, highlight CentralLimit_beta_ver02, and tap Start". The next draft should name beta ver03. The menu's items keep their names and their numbers.
