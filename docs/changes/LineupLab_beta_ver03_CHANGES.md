# LineupLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page, form and help page says "proportion" where it said "share" (the proportion who chose the culprit, the proportion right, the proportion of guilty suspects); the menu's item is "Type a percent, from 1 to 99%"; and help page 6 says that a point that rests on few witnesses "can move far at random" where it said "by chance".

## What changed

1. **the title line 4**: `// LINEUPLAB - beta ver02` became `// LINEUPLAB - beta ver03`.
2. **The header's history** (lines 114 to 124): a new entry, round 81's, which says what changed and why.
3. **Line 853**: `TEXTOUT_P("Up: the share who chose the culprit", G2, 6, 27, 1, luGRAY, 196);` became `TEXTOUT_P("Up: the proportion who chose the culprit", G2, 6, 27, 1, luGRAY, 196);`.
4. **Line 914**: `luHint("On the dotted line, the share right equals the confidence.",` became `luHint("On the dotted line, the proportion right equals the confidence.",`.
5. **Line 978**: `CHOOSE(gyI, "How often are suspects guilty?", {"As in the study, about half", "Type a share, from 1 to 99%"});` became `CHOOSE(gyI, "How often are suspects guilty?", {"As in the study, about half", "Type a percent, from 1 to 99%"});`.
6. **Line 982**: `luNote := "As in the study: each kind of lineup has its own share"; luNot2 := "of lineups that held the culprit.";` became `luNote := "As in the study: each kind of lineup has its own proportion"; luNot2 := "of lineups that held the culprit.";`.
7. **Line 987**: `gyOK := INPUT({{gyV,[0]}}, "Suspects who are guilty", {"Guilty (%):"}, {"A share of the suspects, from 1 to 99 (%)"});` became `gyOK := INPUT({{gyV,[0]}}, "Suspects who are guilty", {"Guilty (%):"}, {"A proportion of the suspects, from 1 to 99 (%)"});`.
8. **Line 991**: `luMsg("The share of guilty suspects must be from 1 to 99 (%), so nothing was changed.");` became `luMsg("The proportion of guilty suspects must be from 1 to 99 (%), so nothing was changed.");`.
9. **Line 1,333**: `luLn("is the share of the lineups with the culprit that gave one.", 139, luBLUE);` became `luLn("is the proportion of the lineups with the culprit that gave one.", 139, luBLUE);`.
10. **Line 1,335**: `luLn("ID rate is the share of the lineups without the culprit that", 170, luMAG);` became `luLn("ID rate is the proportion of the lineups without the culprit that", 170, luMAG);`.
11. **Line 1,393**: `luLn("suspect, the share who chose the culprit, in the 2016", 43, luBLK);` became `luLn("suspect, the proportion who chose the culprit, in the 2016", 43, luBLK);`.
12. **Line 1,397**: `luLn("On the dotted line the share right equals the confidence: of", 100, luBLUE);` became `luLn("On the dotted line the proportion right equals the confidence: of", 100, luBLUE);`.
13. **Line 1,402**: `luLn("A point that rests on few witnesses can move far by chance,", 175, luGRAY);` became `luLn("A point that rests on few witnesses can move far at random,", 175, luGRAY);`.
14. **Line 1,411**: `luLn("Guilty (soft key 4), or Up and Down, sets that share, p.  Then", 74, luBLUE);` became `luLn("Guilty (soft key 4), or Up and Down, sets that proportion, p.", 74, luBLUE);`.
15. **Line 1,412**: `luLn("the share right is p h / (p h + (1 " + luMn + " p) f), where h is the", 87, luBLUE);` became `luLn("Then the proportion right is p h / (p h + (1 " + luMn + " p) f), where h is", 87, luBLUE);`.
16. **Line 1,413**: `luLn("group's correct ID rate and f its false ID rate: Bayes'", 100, luBLUE);` became `luLn("the group's correct ID rate and f its false ID rate: Bayes'", 100, luBLUE);`.
17. **Line 1,502**: `TEXTOUT_P("beta ver02", G1, 244, 14, 1, luGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, luGRAY, 64);`.

No other line changed. The file has 1,606 lines (LineupLab_beta_ver02 had 1,595).

## For the book

The second item of the menu "How often are suspects guilty?" reads "Type a percent, from 1 to 99%" (it was "Type a share, from 1 to 99%"), in the same place. No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For LineupLab: the file is `verify/round81/make_round81.py`'s build of LineupLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 11 new lines were measured at their widest, each inside the room of its place, with 2 pixels left at the least; its changed message boxes take five lines or fewer (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_LineupLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:53 under the name LineupLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/LineupLab_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the menu's item "Type a percent, from 1 to 99%", the hint of page 2 and the form's help line showed whole (`verify/round81/vc/lineup_*.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `LineupLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/LineupLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of LineupLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Up: the proportion who chose the culprit"; "is the proportion of the lineups with the culprit that gave one."; "ID rate is the proportion of the lineups without the culprit that".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 1 of the changed texts, so they were compared as source only (T1) and measured (T3): "A proportion of the suspects, from 1 to 99 (%)".
