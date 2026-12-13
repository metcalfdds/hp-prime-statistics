# RateLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The soft key that opens the page of the 40 towns is "Towns" where it was "Chance" (the key that goes back is "Cities"), and the menu's second item is "40 towns, one true rate", the title of that page, where it was "Chance and small towns" (the same place in the menu).  Help page 3 is titled "Random variation and small towns", and it and the opening page say "random variation" where they said "chance".

## What changed

1. **the title line 4**: `// RATELAB - beta ver01` became `// RATELAB - beta ver02`.
2. **The header's history** (lines 83 to 94): a new entry, round 81's, which says what changed and why.
3. **Line 477**: `DRAWMENU({"Reset", "", "Chance", "", "Help", "Menu"});` became `DRAWMENU({"Reset", "", "Towns", "", "Help", "Menu"});`.
4. **Line 654**: `qjLn("Chance opens the page of the 40 towns.", 162, qjBLUE);` became `qjLn("Towns opens the page of the 40 towns.", 162, qjBLUE);`.
5. **Line 658**: `qjPage("RateLab help 3/4: Chance and small towns", qjBLUE, qjWHT);` became `qjPage("RateLab help 3/4: Random variation and small towns", qjBLUE, qjWHT);`.
6. **Line 664**: `qjLn("Between the orange curves is where chance alone leaves", 100, qjORNG);` became `qjLn("Between the orange curves is where random variation alone", 100, qjORNG);`.
7. **Line 665**: `qjLn("most towns.  The curves are wide on the left and narrow on", 113, qjORNG);` became `qjLn("leaves most towns.  The curves are wide on the left and narrow", 113, qjORNG);`.
8. **Line 666**: `qjLn("the right.", 126, qjORNG);` became `qjLn("on the right.", 126, qjORNG);`.
9. **Line 731**: `CHOOSE(muI, "RateLab", {"The five cities", "Chance and small towns", "Reset the cities", "Settings", "Help", "Quit"});` became `CHOOSE(muI, "RateLab", {"The five cities", "40 towns, one true rate", "Reset the cities", "Settings", "Help", "Quit"});`.
10. **Line 771**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, qjGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, qjGRAY, 64);`.
11. **Line 780**: `TEXTOUT_P("A second page shows what chance does to the rates of", G1, 14, 161, 1, qjMAG, 292);` became `TEXTOUT_P("A second page shows what random variation does to the", G1, 14, 161, 1, qjMAG, 292);`.
12. **Line 781**: `TEXTOUT_P("small towns.", G1, 14, 174, 1, qjMAG, 292);` became `TEXTOUT_P("rates of small towns.", G1, 14, 174, 1, qjMAG, 292);`.

No other line changed. The file has 858 lines (RateLab_beta_ver01 had 846).

## For the book

The third soft key of the cities' page reads "Towns" (it was "Chance"), and the menu's second item reads "40 towns, one true rate" (it was "Chance and small towns"), in the same places. Help page 3 is titled "Random variation and small towns". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For RateLab: the file is `verify/round81/make_round81.py`'s build of RateLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 7 new lines were measured at their widest, each inside the room of its place, with 9 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_RateLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:45 under the name RateLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/RateLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the soft keys "Towns" and "Cities", the page "40 towns, one true rate", item 2 of the menu and help page 3 of 4 showed whole (`verify/round81/vc/rate_*.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `RateLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/RateLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of RateLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Towns opens the page of the 40 towns."; "RateLab help 3/4: Random variation and small towns"; "Between the orange curves is where random variation alone".

## Unresolved

- Not yet on a G1 or a G2.
