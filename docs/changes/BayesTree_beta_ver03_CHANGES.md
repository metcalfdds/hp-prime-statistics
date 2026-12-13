# BayesTree_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Four of the boxes that a tap on the tree opens, and help page 2, say "proportion" where they said "share"; and the page of the 2 by 2 table says that Youden's J is the "ROC height above the diagonal" where it said "above chance" (the diagonal of the ROC square is where a test that guesses at random lies).

## What changed

1. **the title line 4**: `// BAYESTREE - beta ver02` became `// BAYESTREE - beta ver03`.
2. **The header's history** (lines 26 to 32): a new entry, round 81's, which says what changed and why.
3. **Line 1,373**: `"The share of them who have it, " + bt_Cm(bt_fmtp(niPr,3)) + " (test 1's",` became `"The proportion of them who have it, " + bt_Cm(bt_fmtp(niPr,3)) + " (test 1's",`.
4. **Line 1,498**: `niTx := {"Of the N people, the share who really have",` became `niTx := {"Of the N people, the proportion who really have",`.
5. **Line 1,515**: `niTx := {"The share who do not have it.  Every false",` became `niTx := {"The proportion who do not have it.  Every false",`.
6. **Line 1,530**: `"the column: of the D+ people, the share who",` became `"the column: of the D+ people, the proportion who",`.
7. **Line 1,745**: `TEXTOUT_P("Youden J" + bt_Eq(bt_Cm(bt_fmtp(jj,3))) + "   (se+sp−1; ROC height above chance)", G1, 14, yy, 1, RGB(0,140,60)); yy := yy+16;` became `TEXTOUT_P("Youden J" + bt_Eq(bt_Cm(bt_fmtp(jj,3))) + "   (se+sp−1; ROC height above the diagonal)", G1, 14, yy, 1, RGB(0,140,60)); yy := yy+16;`.
8. **Line 2,688**: `"Leaf bars: each leaf's share of N (a share below 1 % gets a short",` became `"Leaf bars: each leaf's proportion of N (a proportion below 1 %",`.
9. **Line 2,689**: `"bar on a log scale).",` became `"gets a short bar on a log scale).",`.

No other line changed. The file has 3,494 lines (BayesTree_beta_ver02 had 3,487).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For BayesTree: the file is `verify/round81/make_round81.py`'s build of BayesTree_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 7 new lines were measured at their widest, each inside the room of its place, with 16 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_BayesTree_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:38 under the name BayesTree_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/BayesTree_beta_ver03_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `BayesTree_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/BayesTree_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of BayesTree off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "The proportion of them who have it, < 0.001 (test 1's"; "Of the N people, the proportion who really have"; "The proportion who do not have it.  Every false".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): "the column: of the D+ people, the proportion who"; "The proportion of them who have it,".
