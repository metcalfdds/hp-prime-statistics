# RRLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The first slider is "The true proportion" where it was "The true share", and every page and help page says "the proportion who said yes" and "the probability of the real question" where they said "share" and "chance"; help page 3 says that an estimate "can even fall below 0% at random".

## What changed

1. **the title line 4**: `// RRLAB - beta ver01` became `// RRLAB - beta ver02`.
2. **The header's history** (lines 73 to 82): a new entry, round 81's, which says what changed and why.
3. **Line 437**: `TEXTOUT_P("The true share: " + qyF(qyPi, 0) + "%", G1, 172, 94, 1, qyGRN, 144);` became `TEXTOUT_P("The true proportion: " + qyF(qyPi, 0) + "%", G1, 172, 94, 1, qyGRN, 144);`.
4. **Line 439**: `TEXTOUT_P("True share: " + qyF(qyPi, 0) + "%", G1, 6, 128, 1, qyBLK, 142);` became `TEXTOUT_P("True proportion: " + qyF(qyPi, 0) + "%", G1, 6, 128, 1, qyBLK, 142);`.
5. **Line 561**: `TEXTOUT_P("True share " + qyF(qyMPi, 0) + "%, real question to " + qyF(qyMP, 0) + "% of people.", G1, 6, 166, 1, qyBLK, 310);` became `TEXTOUT_P("True proportion " + qyF(qyMPi, 0) + "%, real question to " + qyF(qyMP, 0) + "% of people.", G1, 6, 166, 1, qyBLK, 310);`.
6. **Line 593**: `qyLn("the share of all the people who have the trait can still", 157, qyMAG);` became `qyLn("the proportion of all the people who have the trait can still", 157, qyMAG);`.
7. **Line 607**: `qyLn("The page does this for any chance of the real question:", 136, qyBLK);` became `qyLn("The page does this for any probability of the real question:", 136, qyBLK);`.
8. **Line 608**: `qyLn("the share who said yes, less the share who were told to", 149, qyBLK);` became `qyLn("the proportion who said yes, less the proportion who were told", 149, qyBLK);`.
9. **Line 609**: `qyLn("say yes, divided by the share who got the real question.", 162, qyBLK);` became `qyLn("to say yes, divided by the proportion who got the real question.", 162, qyBLK);`.
10. **Line 617**: `qyLn("With a true share of 20% and 200 people:", 61, qyMAG);` became `qyLn("With a true proportion of 20% and 200 people:", 61, qyMAG);`.
11. **Line 623**: `qyLn("fall below 0% by chance.", 144, qyGRN);` became `qyLn("fall below 0% at random.", 144, qyGRN);`.
12. **Line 625**: `qyLn("where their estimates fall.  Set the chance of the real", 175, qyBLUE);` became `qyLn("where their estimates fall.  Set the probability of the real", 175, qyBLUE);`.
13. **Line 634**: `qyLn("true share, the chance of the real question, the people who", 74, qyGRN);` became `qyLn("true proportion, the probability of the real question, the people", 74, qyGRN);`.
14. **Line 635**: `qyLn("said yes, the estimate, and its margin of error.", 87, qyGRN);` became `qyLn("who said yes, the estimate, and its margin of error.", 87, qyGRN);`.
15. **Line 737**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, qyGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, qyGRAY, 64);`.
16. **Line 741**: `TEXTOUT_P("can tell why a person said yes, and yet the share of", G1, 14, 82, 1, qyBLK, 292);` became `TEXTOUT_P("can tell why a person said yes, and yet the proportion of", G1, 14, 82, 1, qyBLK, 292);`.
17. **Line 744**: `TEXTOUT_P("Two sliders set the true share and the chance of the", G1, 14, 135, 1, qyMAG, 292);` became `TEXTOUT_P("Two sliders set the true proportion and the probability of the", G1, 14, 135, 1, qyMAG, 292);`.

No other line changed. The file has 819 lines (RRLab_beta_ver01 had 809).

## For the book

The first slider is labeled "The true proportion" (it was "The true share"). No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For RRLab: the file is `verify/round81/make_round81.py`'s build of RRLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 14 new lines were measured at their widest, each inside the room of its place, with 5 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_RRLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:57 under the name RRLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/RRLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the main page, with "True proportion", showed whole (`verify/round81/vc/rr_main.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `RRLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/RRLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of RRLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "the proportion of all the people who have the trait can still"; "The page does this for any probability of the real question:"; "the proportion who said yes, less the proportion who were told".

## Unresolved

- Not yet on a G1 or a G2.
