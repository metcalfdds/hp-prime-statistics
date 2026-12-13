# HotSpotLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The program asked "hot spots, or chance?"; it now asks "hot spots, or random scatter?".  Where a page said that dots fell "by chance alone", it says that they fell "at random", and where chance alone did something (reached a number, made a square busy), "random scatter alone" does it.  The page of 200 maps says "As high at random" where it said "As high by chance".

## What changed

1. **the title line 4**: `// HOTSPOTLAB - beta ver01` became `// HOTSPOTLAB - beta ver02`.
2. **The header's history** (lines 80 to 90): a new entry, round 81's, which says what changed and why.
3. **Line 492**: `TEXTOUT_P("chance alone can do.", G1, 158, 169, 1, jzBLUE, 158);` became `TEXTOUT_P("random scatter can do.", G1, 158, 169, 1, jzBLUE, 158);`.
4. **Line 495**: `TEXTOUT_P("Every dot fell by chance alone: there is no hot spot.", G1, 6, 184, 1, jzGRN, 308);` became `TEXTOUT_P("Every dot fell at random: there is no hot spot.", G1, 6, 184, 1, jzGRN, 308);`.
5. **Line 565**: `TEXTOUT_P("How many dots are in the busiest square, by chance alone?", G1, 6, 19, 1, jzGRAY, 310);` became `TEXTOUT_P("How many dots does random scatter put in the busiest square?", G1, 6, 19, 1, jzGRAY, 310);`.
6. **Line 597**: `TEXTOUT_P("Chance alone reached " + jzF(jzMxC, 0) + " or more in " + jzF(mdN, 0) + " of 200 maps.", G1, 6, 179, 1, jzBLK, 310);` became `TEXTOUT_P("Random scatter alone reached " + jzF(jzMxC, 0) + " or more in " + jzF(mdN, 0) + " of 200 maps.", G1, 6, 179, 1, jzBLK, 310);`.
7. **Line 599**: `TEXTOUT_P("Variance / mean: yours " + jzF(jzSS / 70, 2) + ".  As high by chance: " + jzF(mdN, 0) + " of 200.", G1, 6, 192, 1, jzMAG, 310);` became `TEXTOUT_P("Variance / mean: yours " + jzF(jzSS / 70, 2) + ".  As high at random: " + jzF(mdN, 0) + " of 200.", G1, 6, 192, 1, jzMAG, 310);`.
8. **Line 619**: `jzPage("HotSpotLab help 1/4: Hot spots, or chance?", jzBLUE, jzLBLU);` became `jzPage("HotSpotLab help 1/4: Hot spots, or random scatter?", jzBLUE, jzLBLU);`.
9. **Line 624**: `jzLn("At the start every dot fell by chance alone: each place in", 87, jzGRN);` became `jzLn("At the start every dot fell at random: each place in", 87, jzGRN);`.
10. **Line 627**: `jzLn("By chance alone the busiest square has 6 dots or more,", 131, jzMAG);` became `jzLn("By random scatter alone the busiest square has 6 dots or more,", 131, jzMAG);`.
11. **Line 630**: `jzLn("is whether it is busier than chance alone would make it.", 170, jzMAG);` became `jzLn("is whether it is busier than random scatter alone would make it.", 170, jzMAG);`.
12. **Line 638**: `jzLn("counts are.  When dots fall by chance, the variance is", 74, jzMAG);` became `jzLn("counts are.  When dots fall at random, the variance is", 74, jzMAG);`.
13. **Line 644**: `jzLn("where chance put them.  With 10 dots in hot spots, can", 157, jzGRN);` became `jzLn("where they fell at random.  With 10 dots in hot spots, can", 157, jzGRN);`.
14. **Line 655**: `jzLn("If chance alone seldom reaches your map's number, hot", 87, jzGRN);` became `jzLn("If random scatter alone seldom reaches your map's number,", 87, jzGRN);`.
15. **Line 656**: `jzLn("spots explain your map better than chance does.  Many", 100, jzGRN);` became `jzLn("hot spots explain your map better than random scatter does.", 100, jzGRN);`.
16. **Line 657**: `jzLn("researchers draw the line at 5%, which is 10 of 200 maps.", 113, jzGRN);` became `jzLn("Many researchers draw the line at 5%, which is 10 of 200 maps.", 113, jzGRN);`.
17. **Line 774**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, jzGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, jzGRAY, 64);`.
18. **Line 775**: `TEXTOUT_P("Is that a crime hot spot, or is it chance?", G1, 14, 36, 1, jzBLK, 292);` became `TEXTOUT_P("Is that a crime hot spot, or is it random scatter?", G1, 14, 36, 1, jzBLK, 292);`.
19. **Line 779**: `TEXTOUT_P("by chance alone.", G1, 14, 95, 1, jzBLK, 292);` became `TEXTOUT_P("at random.", G1, 14, 95, 1, jzBLK, 292);`.
20. **Line 782**: `TEXTOUT_P("how busy a square can be by chance alone.", G1, 14, 148, 1, jzMAG, 292);` became `TEXTOUT_P("how busy a square can be when dots fall at random.", G1, 14, 148, 1, jzMAG, 292);`.

No other line changed. The file has 850 lines (HotSpotLab_beta_ver01 had 839).

## For the book

Help page 1 is titled "Hot spots, or random scatter?" (it was "Hot spots, or chance?"). No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For HotSpotLab: the file is `verify/round81/make_round81.py`'s build of HotSpotLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 17 new lines were measured at their widest, each inside the room of its place, with 2 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_HotSpotLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:50 under the name HotSpotLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/HotSpotLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the main page and the page of 200 maps showed whole (`verify/round81/vc/hot_main.png`, `hot_many.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `HotSpotLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/HotSpotLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of HotSpotLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "random scatter can do."; "Every dot fell at random: there is no hot spot."; "How many dots does random scatter put in the busiest square?".

## Unresolved

- Not yet on a G1 or a G2.
