# Round 84 (14 December 2026): CentralLimit by hand, and a copy of the wrong app

No program changed. Roger put CentralLimit beta ver02, the book's one app, on a calculator by hand with the Connectivity Kit, and the steps he was given went wrong in two places. This folder is the record, and `make_docs_r84.py` wrote the documents that changed.

## What Roger reported (his words, 14 December 2026)

- 14:21: "I can't figure out how to transfer just the CentralLimit app by itself to a G2".
- 14:37, of a step that told him to reset the calculator after the text was pasted: "Why click reset? THat removes the Central Limit app--and on the Virtual Prime when I load it this way, I start on SYmbolic VIew". Which reset, and on which calculator, he did not say.
- 14:42, after Check: "I get Syntax Error:  line 1963,   Blinking Cursor at start of line Hwidth := cltMW;".
- 14:57: "You know what, I think I saved it from Solve".

## The test on the cloud Virtual Calculator (2.4.2, build 2026-09-09)

Four apps were made as a reader makes them: Apps, the highlight on an app, **Save**, a name, OK twice. The Save box showed the base on its second line each time ("Base App: Statistics 1Var", "Base App: Solve", and so on). With the calculator closed, the text of `programs/CentralLimit_beta_ver02.txt`, unchanged, was written into each app's folder as its program (`hpprime write`, read back correctly). Each app was then started from the Application Library, and its program was Checked from the Program Catalog, where it is the first row, "<name> (App)".

| The copy was saved from | Start opened on | Check said | Where the editor stood |
|---|---|---|---|
| Statistics 1Var | its Numeric view | "No errors in the program" | |
| Solve | its Symbolic view (E1: SIN(A)=W/L) | "Error: Syntax Error" | the cursor at the start of `Hwidth`, line 1963 |
| Statistics 2Var | its Numeric view | "Error: Syntax Error" | the cursor at the start of `Hwidth`, line 1963 |
| Inference | its Symbolic view | "Error: Syntax Error" | the last line shown was 1960, `UNCHECK(1); CHECK(2);`; the cursor was not read |

The copy of Solve gives both things that Roger saw. The cursor's place was read from two captures a moment apart (the cursor blinks): a mark one pixel wide at x = 58, on the row of line 1963, where the word `Hwidth` begins. The captures are in `captures/`.

The whole fleet and the starter pack's own CentralLimit_beta_ver02 app were on the calculator during the test, so neither of them is the cause. The calculator's folder was copied before the test and put back after it, with the calculator closed.

One more thing was seen in the Application Library: its second soft key read **Reset** with the current app highlighted (the saved app CentralLimit_beta_ver02) and with one of HP's own apps highlighted, and **Delete** with a saved app highlighted while another app was current.

## The name box: digits that came out as letters (15:02)

Roger: "Do you have an issue of sometimes when you "Enter new app name" that numbers don't enter correctly?  like for version 02 it would enter "Z" instead...a RESET clears it, but I don;t know why that happens".

On the cloud Virtual Calculator, on the line of the Save box (Statistics 1Var highlighted, Save, then keys; nothing was saved, and each line was cancelled):

| Keys | The line showed |
|---|---|
| Alpha, Alpha (uppercase lock), 7, 2 | QZ |
| then Alpha once, 2 | QZ2 |
| then the PC keyboard's 2 | QZ22 |
| Alpha, Alpha, Shift, Alpha (lowercase lock), 7, 2 | qz |
| then Alpha once, 2 | qz2 |
| then Alpha once, 2 | qz2Z (with no lock, one Alpha makes the next key a letter) |
| then 2 | qz2Z2 |
| from the PC keyboard: ver02 | ver02 |
| from the PC keyboard, capitals and _ typed with Shift: CentralLimit_beta_ver02 | CentralLimit_beta_ver02 |
| from the PC keyboard with Caps Lock on: ab02 | ab02 |

So a 2 that comes out as Z is alpha lock, one press of Alpha ends it, and a reset ends it too. The PC keyboard did not turn the lock on today, although on 17 October 2026 it did (`docs/dev/emulator-round1-2026-10-17.md`). The captures are `captures/name_box_*.png`.

## What was not tried

- What the Application Library's Reset does to a saved app's program.
- Which reset removed Roger's app. The README now puts the one reset that the steps need (after an ordinary program called CentralLimit is deleted) before the app is made.
- Delete was read on the soft key and not tapped.
- A G1 or a G2. Everything here is the Virtual Calculator, the keys of the name box included.
- Whether the app, once Checked in the copy of Statistics 1Var, opens on its welcome page: that was seen on 28 November 2026 (Lessons Learned, "A name with a label") and was not looked at again today.

## What changed

- `README.md`: the five steps of "CentralLimit: read this before installing it" are written again: the reset first and only for its one case; "Base App: Statistics 1Var" read in the Save box; the app's name with its label; the Check, and what "Syntax Error" at line 1963 means; the highlight moved with the arrow keys.
- `docs/lessons-learned_v7zzzr.md` (was v7zzzq): a "What changed" block and rule 159.
- `CLAUDE.md`, `START_HERE.md`, `docs/README.md`: the newest letter and the newest round.

## For the program's next version

The header of `CentralLimit_beta_ver02.txt` still says "name the copy CentralLimit_beta_ver01" in its own installation steps, and those steps do not say to read "Base App:". A header is part of the program, so it changes with the program's next version and not in this round.
