# TippettLab_beta_ver04: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page and help page says "proportion" where it said "share" (the proportion of the same-source LRs that are larger, both proportions at the right, the proportion above the red line), and the plot's title is "Tippett plot: the proportion of LRs larger".

## What changed

1. **the title line 4**: `// TIPPETTLAB - beta ver03` became `// TIPPETTLAB - beta ver04`.
2. **The header's history** (lines 117 to 126): a new entry, round 81's, which says what changed and why.
3. **Line 1,029**: `IF tpSty == 1 THEN b1S := "Tippett plot: the share of LRs larger"; ELSE b1S := "Tippett plot in Morrison's style"; END;` became `IF tpSty == 1 THEN b1S := "Tippett plot: the proportion of LRs larger"; ELSE b1S := "Tippett plot in Morrison's style"; END;`.
4. **Line 1,089**: `tpHint("Each bar: the share of one kind of LR", "in it.  Drag the red line, or Left, Right.");` became `tpHint("Each bar: the proportion of one kind of LR", "in it.  Drag the red line, or Left, Right.");`.
5. **Line 1,519**: `tpLn("At each place across, the blue curve shows the share of the", 74, tpBLUE);` became `tpLn("At each place across, the blue curve shows the proportion of", 74, tpBLUE);`.
6. **Line 1,520**: `tpLn("same-source LRs that are larger, and the magenta curve the", 87, tpBLUE);` became `tpLn("the same-source LRs that are larger, and the magenta curve the", 87, tpBLUE);`.
7. **Line 1,521**: `tpLn("share of the different-source LRs that are larger (Aitken", 100, tpBLUE);` became `tpLn("proportion of the different-source LRs that are larger (Aitken", 100, tpBLUE);`.
8. **Line 1,526**: `tpLn("Down (1), and read both shares at the right.  A tap on", 170, tpRED);` became `tpLn("Down (1), and read both proportions at the right.  A tap on", 170, tpRED);`.
9. **Line 1,533**: `tpLn("same-source curve the other way up: the share of the", 43, tpBLK);` became `tpLn("same-source curve the other way up: the proportion of the", 43, tpBLK);`.
10. **Line 1,538**: `tpLn("(histograms): each bar shows the share of each kind whose", 113, tpBLUE);` became `tpLn("(histograms): a bar shows the proportion of each kind whose", 113, tpBLUE);`.
11. **Line 1,541**: `tpLn("the share above the red line is all the bars to its right, added up.", 152, tpBLUE);` became `tpLn("the proportion above the red line adds up the bars to its right.", 152, tpBLUE);`.
12. **Line 1,551**: `tpLn("Aitken and Taroni (Handbook, p. 23) call the share of each", 56, tpBLK);` became `tpLn("Aitken and Taroni (Handbook, p. 23) call the proportion of each", 56, tpBLK);`.
13. **Line 1,626**: `tpLn("rates, the LR at the red line, the two shares larger than", 170, tpGRAY);` became `tpLn("rates, the LR at the red line, the two proportions larger than", 170, tpGRAY);`.
14. **Line 1,698**: `TEXTOUT_P("beta ver03", G1, 244, 14, 1, tpGRAY, 64);` became `TEXTOUT_P("beta ver04", G1, 244, 14, 1, tpGRAY, 64);`.
15. **Line 1,775**: `tpNote := "Aitken and Taroni's style: both curves"; tpNot2 := "show the share of LRs larger.";` became `tpNote := "Aitken and Taroni's style: both curves"; tpNot2 := "show the proportion of LRs larger.";`.

No other line changed. The file has 1,793 lines (TippettLab_beta_ver03 had 1,783).

## For the book

The plot's title reads "Tippett plot: the proportion of LRs larger". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For TippettLab: the file is `verify/round81/make_round81.py`'s build of TippettLab_beta_ver03 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 12 new lines were measured at their widest, each inside the room of its place, with 3 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_TippettLab_beta_ver04.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:58 under the name TippettLab_beta_ver04: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/TippettLab_beta_ver04_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the title "Tippett plot: the proportion of LRs larger" showed whole (`verify/round81/vc/tippett_main.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `TippettLab_beta_ver04.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/TippettLab_beta_ver04_checked.zip` with the Connectivity Kit), and take any older copy of TippettLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "At each place across, the blue curve shows the proportion of"; "the same-source LRs that are larger, and the magenta curve the"; "proportion of the different-source LRs that are larger (Aitken".

## Unresolved

- Not yet on a G1 or a G2.
