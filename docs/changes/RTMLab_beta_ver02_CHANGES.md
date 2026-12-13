# RTMLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The first slider is "Proportion that is luck" where it was "Share that is chance": luck is the word that help page 2 already gives to the part of a count that changes every year ("Every count is part level and part luck").  The opening page and help pages 2 and 4 follow, and help page 3 says "let a random draw decide which half gets the program" where it said "let chance decide".

## What changed

1. **the title line 4**: `// RTMLAB - beta ver01` became `// RTMLAB - beta ver02`.
2. **The header's history** (lines 67 to 78): a new entry, round 81's, which says what changed and why.
3. **Line 513**: `TEXTOUT_P("Share that is chance: " + qkF(qkC, 0) + "%", G1, 142, 34, 1, qkBLK, 172);` became `TEXTOUT_P("Proportion that is luck: " + qkF(qkC, 0) + "%", G1, 142, 34, 1, qkBLK, 172);`.
4. **Line 611**: `qkLn("Share that is chance sets how much of the spread among the", 118, qkGRN);` became `qkLn("Proportion that is luck sets how much of the spread among the", 118, qkGRN);`.
5. **Line 615**: `qkLn("In the long run a group keeps the share that is not chance", 175, qkBLUE);` became `qkLn("In the long run a group keeps the proportion that is not luck", 175, qkBLUE);`.
6. **Line 624**: `qkLn("then let chance decide which half gets the program.  Both", 74, qkGRN);` became `qkLn("then let a random draw decide which half gets the program.", 74, qkGRN);`.
7. **Line 625**: `qkLn("halves come back toward the average, and the program", 87, qkGRN);` became `qkLn("Both halves come back toward the average, and the program", 87, qkGRN);`.
8. **Line 641**: `qkLn("share that is chance, the places picked, their average in", 87, qkGRN);` became `qkLn("proportion that is luck, the places picked, their average in", 87, qkGRN);`.
9. **Line 732**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, qkGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, qkGRAY, 64);`.
10. **Line 739**: `TEXTOUT_P("Two sliders set how much of every count is chance, and", G1, 14, 128, 1, qkGRN, 292);` became `TEXTOUT_P("Two sliders set how much of every count is luck, and", G1, 14, 128, 1, qkGRN, 292);`.

No other line changed. The file has 808 lines (RTMLab_beta_ver01 had 796).

## For the book

The first slider is labeled "Proportion that is luck" (it was "Share that is chance"). No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For RTMLab: the file is `verify/round81/make_round81.py`'s build of RTMLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 7 new lines were measured at their widest, each inside the room of its place, with 7 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_RTMLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:43 under the name RTMLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/RTMLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the main page, with "Proportion that is luck: 50%", showed whole (`verify/round81/vc/rtm_main.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `RTMLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/RTMLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of RTMLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Proportion that is luck: 100%"; "Proportion that is luck sets how much of the spread among the"; "In the long run a group keeps the proportion that is not luck".

## Unresolved

- Not yet on a G1 or a G2.
