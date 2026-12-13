# MontyLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The record, the page Many and two help pages say "the exact probabilities" and "the proportion of games won" where they said "the exact chances" and "the share of the games won".

## What changed

1. **the title line 4**: `// MONTYLAB - beta ver01` became `// MONTYLAB - beta ver02`.
2. **The header's history** (lines 86 to 91): a new entry, round 81's, which says what changed and why.
3. **Line 614**: `mhLn("The red marks stand at the exact chances: staying " + reE(1) + ",", 156, mhGRAY);` became `mhLn("The red marks stand at the exact probabilities: staying " + reE(1) + ",", 156, mhGRAY);`.
4. **Line 647**: `mhLn("is behind each door with the same chance.", 43, mhBLK);` became `mhLn("is behind each door with the same probability.", 43, mhBLK);`.
5. **Line 676**: `mhLn("The chart follows the share of the games won so far: blue", 61, mhBLUE);` became `mhLn("The chart follows the proportion of the games won so far: blue", 61, mhBLUE);`.
6. **Line 678**: `mhLn("the exact chances.  After a few games the two lines wander;", 87, mhBLUE);` became `mhLn("the exact probabilities.  After a few games the two lines wander;", 87, mhBLUE);`.
7. **Line 680**: `mhLn("That settling is called the law of large numbers: the share", 118, mhGRN);` became `mhLn("That settling is called the law of large numbers: the proportion", 118, mhGRN);`.
8. **Line 681**: `mhLn("in many tries comes close to the chance of one try.", 131, mhGRN);` became `mhLn("in many tries comes close to the probability of one try.", 131, mhGRN);`.
9. **Line 779**: `TEXTOUT_P("The share of the games won: blue switching, magenta staying.", G1, 6, 19, 1, mhGRAY, 308);` became `TEXTOUT_P("The proportion of games won: blue switching, magenta staying.", G1, 6, 19, 1, mhGRAY, 308);`.
10. **Line 815**: `TEXTOUT_P("The exact chances: switching " + mdE(2) + ", staying " + mdE(1) + ".", G1, 6, 177, 1, mhRED, 308);` became `TEXTOUT_P("The exact probabilities: switching " + mdE(2) + ", staying " + mdE(1) + ".", G1, 6, 177, 1, mhRED, 308);`.
11. **Line 976**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, mhGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, mhGRAY, 64);`.

No other line changed. The file has 1,057 lines (MontyLab_beta_ver01 had 1,051).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For MontyLab: the file is `verify/round81/make_round81.py`'s build of MontyLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 8 new lines were measured at their widest, each inside the room of its place, with 7 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_MontyLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 08:00 under the name MontyLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/MontyLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and its opening page and the page of many games were looked at; every line showed whole (`verify/round81/vc_record.txt`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `MontyLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/MontyLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of MontyLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "The red marks stand at the exact probabilities: staying 1/10,"; "is behind each door with the same probability."; "The chart follows the proportion of the games won so far: blue".

## Unresolved

- Not yet on a G1 or a G2.
