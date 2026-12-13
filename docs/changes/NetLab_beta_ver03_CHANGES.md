# NetLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page, form, message box and help page says "probability" where it said "chance": the page and the menu's item are "The tables of probabilities", help page 6 is "The probability before", and the column of the page Every is headed "prob." (the line above it says "Each row's probability"), because the whole word would have met the name of the last box.  Where a line grew, its last words moved to the next line; in three paragraphs that were already full the words were turned so that the paragraph keeps its number of lines (a box with an arrow into it "has such a set for each state of the box that the arrow comes from"; the witness's own probabilities "are the same in every city").

## What changed

1. **the title line 4**: `// NETLAB - beta ver02` became `// NETLAB - beta ver03`.
2. **The header's history** (lines 83 to 98): a new entry, round 81's, which says what changed and why.
3. **Line 557**: `nwMsg("With these tables, that cannot happen together with what is already known, because its chance is 0, so nothing was changed.");` became `nwMsg("With these tables, that cannot happen together with what is already known, because its probability is 0, so nothing was changed.");`.
4. **Line 643**: `nwHa := {"The chance that the fleet is WHITE, 0 to 1", "white if the fleet is WHITE, from 0 to 1", "says white if the cab is white, 0 to 1", "white if the cab is white, from 0 to 1"};` became `nwHa := {"Probability that the fleet is WHITE, 0 to 1", "white if the fleet is WHITE, from 0 to 1", "says white if the cab is white, 0 to 1", "white if the cab is white, from 0 to 1"};`.
5. **Line 658**: `nwHa := {"The chance that it is the suspect, 0 to 1", "yes if the source is the suspect, 0 to 1", "yes if the profiles match, from 0 to 1"};` became `nwHa := {"Probability that it is the suspect, 0 to 1", "yes if the source is the suspect, 0 to 1", "yes if the profiles match, from 0 to 1"};`.
6. **Line 796**: `TEXTOUT_P("Each bar is a chance now, and its", G1, 6, 34, 1, nwGRAY, 214);` became `TEXTOUT_P("Each bar is a probability now, and its", G1, 6, 34, 1, nwGRAY, 214);`.
7. **Line 797**: `TEXTOUT_P("short dark line the chance before", G1, 6, 46, 1, nwGRAY, 214);` became `TEXTOUT_P("short dark line the probability before", G1, 6, 46, 1, nwGRAY, 214);`.
8. **Line 809**: `TEXTOUT_P("Each bar's short dark line: the chance before.", G1, 6, 158, 1, nwGRAY, 308);` became `TEXTOUT_P("Each bar's short dark line: the probability before.", G1, 6, 158, 1, nwGRAY, 308);`.
9. **Line 881**: `nwLn("The question's own box is known, so its chance is set.", 50, nwBLK);` became `nwLn("The question's own box is known, so its probability is set.", 50, nwBLK);`.
10. **Line 955**: `nwMsg("A chance must be from 0 to 1, so nothing was changed.");` became `nwMsg("A probability must be from 0 to 1, so nothing was changed.");`.
11. **Line 959**: `nwMsg("A chance above 0 must be at least 1E" + nwMn + "40, because a product of four smaller chances could be too small for the calculator, so nothing was changed.");` became `nwMsg("A probability above 0 must be at least 1E" + nwMn + "40, because a product of four smaller probabilities could be too small for the calculator, so nothing was changed.");`.
12. **Line 968**: `nwMsg("With these numbers, what is known now could not happen, because its chance would be 0, so nothing was changed.");` became `nwMsg("With these numbers, what is known now could not happen, because its probability would be 0, so nothing was changed.");`.
13. **Line 983**: `nwPage("The tables of chances", nwORNG, nwWHT);` became `nwPage("The tables of probabilities", nwORNG, nwWHT);`.
14. **Line 1,005**: `nwLn("Each line adds up to 1: a state's chance and the other's.", 188, nwGRAY);` became `nwLn("Each line adds up to 1: a state's probability and the other's.", 188, nwGRAY);`.
15. **Line 1,049**: `nwLn("Each row's chance multiplies one number from each table:", 30, nwBLK);` became `nwLn("Each row's probability multiplies one number from each table:", 30, nwBLK);`.
16. **Line 1,052**: `nwCell("chance", 250, 60, nwBLUE);` became `nwCell("prob.", 250, 60, nwBLUE);`.
17. **Line 1,070**: `nwLn("The chances are rounded to 4 digits here.", 188, nwGRAY);` became `nwLn("The probabilities are rounded to 4 digits here.", 188, nwGRAY);`.
18. **Line 1,078**: `nwLn("The " + nwPl(evC, "row") + " marked in add up to " + nwSix(nwPe, 5) + ", the chance", 30, nwBLK);` became `nwLn("The " + nwPl(evC, "row") + " marked in add up to " + nwSix(nwPe, 5) + ", the probability", 30, nwBLK);`.
19. **Line 1,079**: `nwLn("of what is known; each state's chance is its rows' sum over it:", 43, nwBLK);` became `nwLn("of what is known; a state's probability is its rows' sum over it:", 43, nwBLK);`.
20. **Line 1,111**: `nwLn("Each box holds a table of chances.  A box with no arrow into it", 113, nwBLUE);` became `nwLn("Each box holds a table of probabilities.  A box with no arrow", 113, nwBLUE);`.
21. **Line 1,112**: `nwLn("has a chance for each of its states.  A box with an arrow into it", 126, nwBLUE);` became `nwLn("into it has one probability for each of its states.  A box with an", 126, nwBLUE);`.
22. **Line 1,113**: `nwLn("has a chance for each of its states for each state of the box that", 139, nwBLUE);` became `nwLn("arrow into it has such a set for each state of the box that the", 139, nwBLUE);`.
23. **Line 1,114**: `nwLn("the arrow comes from, which is what " + nwQt + "given" + nwQt + " means on the", 152, nwBLUE);` became `nwLn("arrow comes from, which is what " + nwQt + "given" + nwQt + " means on the", 152, nwBLUE);`.
24. **Line 1,141**: `nwLn("shows its new chances.  Tap the same state again to forget it.", 56, nwBLK);` became `nwLn("shows its new probabilities.  Tap the same state again to forget", 56, nwBLK);`.
25. **Line 1,142**: `nwLn("Forget, the first soft key, forgets everything.", 69, nwBLK);` became `nwLn("it.  Forget, the first soft key, forgets everything.", 69, nwBLK);`.
26. **Line 1,146**: `nwLn("Each bar shows a chance now.  Its short dark line shows the", 131, nwMAG);` became `nwLn("Each bar shows a probability now.  Its short dark line shows the", 131, nwMAG);`.
27. **Line 1,147**: `nwLn("chance before anything was known, so that you can see how far", 144, nwMAG);` became `nwLn("probability before anything was known, so that you can see how", 144, nwMAG);`.
28. **Line 1,148**: `nwLn("the chance has moved.", 157, nwMAG);` became `nwLn("far the probability has moved.", 157, nwMAG);`.
29. **Line 1,150**: `nwLn("chance before and now, its odds now, and the likelihood ratio", 188, nwGRN);` became `nwLn("probability before and now, its odds now, and the likelihood", 188, nwGRN);`.
30. **Line 1,151**: `nwLn("(LR) of all that is known.  Page 4 explains odds and the LR.", 201, nwGRN);` became `nwLn("ratio (LR) of all that is known.  Page 4 explains odds and the LR.", 201, nwGRN);`.
31. **Line 1,156**: `nwLn("Odds compare the chances of two states: 75% and 25% are odds", 30, nwBLK);` became `nwLn("Odds compare the probabilities of two states: 75% and 25% are", 30, nwBLK);`.
32. **Line 1,157**: `nwLn("of 3 to 1.  The likelihood ratio (LR) of a piece of evidence is its", 43, nwBLK);` became `nwLn("odds of 3 to 1.  The likelihood ratio (LR) of a piece of evidence", 43, nwBLK);`.
33. **Line 1,158**: `nwLn("chance if the cab was blue divided by its chance if the cab was", 56, nwBLK);` became `nwLn("is its probability if the cab was blue divided by its probability if", 56, nwBLK);`.
34. **Line 1,159**: `nwLn("white; for the witness who says blue, the LR is 0.7 / 0.2 = 3.5", 69, nwBLK);` became `nwLn("the cab was white; for the witness who says blue, the LR is", 69, nwBLK);`.
35. **Line 1,160**: `nwLn("(Handbook, p. 171).", 82, nwBLK);` became `nwLn("0.7 / 0.2 = 3.5 (Handbook, p. 171).", 82, nwBLK);`.
36. **Line 1,165**: `nwLn("times 3.5 they are 2.1452 to 1, a chance of", 152, nwBLUE);` became `nwLn("times 3.5 they are 2.1452 to 1, a probability of", 152, nwBLUE);`.
37. **Line 1,176**: `nwLn("chance that the cab was blue rises to 95.08%, as in the", 69, nwBLK);` became `nwLn("probability that the cab was blue rises to 95.08%, as in the", 69, nwBLK);`.
38. **Line 1,181**: `nwLn("chance of 64.50% (Figure 8.8, p. 175; the text on p. 174 rounds", 139, nwBLUE);` became `nwLn("probability of 64.50% (Figure 8.8, p. 175; the text on p. 174", 139, nwBLUE);`.
39. **Line 1,182**: `nwLn("that chance to 65%).", 152, nwBLUE);` became `nwLn("rounds that probability to 65%).", 152, nwBLUE);`.
40. **Line 1,183**: `nwLn("Steps shows the question's chance after each piece, in the order", 170, nwMAG);` became `nwLn("Steps shows the question's probability after each piece, in the", 170, nwMAG);`.
41. **Line 1,184**: `nwLn("in which you made them known, with each piece's LR; in this", 183, nwMAG);` became `nwLn("order in which you made them known, with each piece's LR; in", 183, nwMAG);`.
42. **Line 1,185**: `nwLn("network a piece has the same LR in any order.", 196, nwMAG);` became `nwLn("this network a piece has the same LR in any order.", 196, nwMAG);`.
43. **Line 1,189**: `nwPage("NetLab help 6/10: The chance before", nwBLUE, nwWHT);` became `nwPage("NetLab help 6/10: The probability before", nwBLUE, nwWHT);`.
44. **Line 1,191**: `nwLn("chances, which stay the same from one city to another, while the", 43, nwBLK);` became `nwLn("probabilities, which are the same in every city, while the", 43, nwBLK);`.
45. **Line 1,192**: `nwLn("chance after the evidence depends on the chance before the", 56, nwBLK);` became `nwLn("probability after the evidence depends on the probability before", 56, nwBLK);`.
46. **Line 1,193**: `nwLn("evidence as well (Handbook, p. 171).  Set the fleet WHITE to 0.5", 69, nwBLK);` became `nwLn("the evidence as well (Handbook, p. 171).  Set the fleet WHITE to", 69, nwBLK);`.
47. **Line 1,194**: `nwLn("with Tables: each color then has a chance of 0.5, as in the", 82, nwBLK);` became `nwLn("0.5 with Tables: each color then has a probability of 0.5, as in", 82, nwBLK);`.
48. **Line 1,195**: `nwLn("Handbook's Table 8.3, and the witness's blue gives 77.8% (the", 95, nwBLK);` became `nwLn("the Handbook's Table 8.3, and the witness's blue gives 77.8%", 95, nwBLK);`.
49. **Line 1,196**: `nwLn("Handbook's 0.78) instead of 68.2%.", 108, nwBLK);` became `nwLn("(the Handbook's 0.78) instead of 68.2%.", 108, nwBLK);`.
50. **Line 1,237**: `nwLn("NetLab works the chances out by adding up rows.  Each row is", 30, nwBLK);` became `nwLn("NetLab works the probabilities out by adding up rows.  Each", 30, nwBLK);`.
51. **Line 1,238**: `nwLn("one combination of states, one state for each box, and its", 43, nwBLK);` became `nwLn("row is one combination of states, one state for each box, and its", 43, nwBLK);`.
52. **Line 1,239**: `nwLn("chance is the product of one number from each box's table", 56, nwBLK);` became `nwLn("probability is the product of one number from each box's table", 56, nwBLK);`.
53. **Line 1,241**: `nwLn("disagree with what is known drop out, and each state's chance is", 82, nwBLK);` became `nwLn("disagree with what is known drop out, and each state's", 82, nwBLK);`.
54. **Line 1,242**: `nwLn("the sum of its rows divided by the sum of all the rows that are", 95, nwBLK);` became `nwLn("probability is the sum of its rows divided by the sum of all the", 95, nwBLK);`.
55. **Line 1,243**: `nwLn("left.", 108, nwBLK);` became `nwLn("rows that are left.", 108, nwBLK);`.
56. **Line 1,244**: `nwLn("Steps: the question's chance after each piece of evidence.", 126, nwBLUE);` became `nwLn("Steps: the question's probability after each piece of evidence.", 126, nwBLUE);`.
57. **Line 1,245**: `nwLn("Tables: the table of chances of each box; tap a table to type its", 139, nwBLUE);` became `nwLn("Tables: the table of probabilities of each box; tap a table to type", 139, nwBLUE);`.
58. **Line 1,246**: `nwLn("numbers.  Every: each row and each sum.  Menu: the other", 152, nwBLUE);` became `nwLn("its numbers.  Every: each row and each sum.  Menu: the other", 152, nwBLUE);`.
59. **Line 1,310**: `CHOOSE(muI, "NetLab", {"Another network", "A row of Table 13.8 (DNA)", "Step by step", "The tables of chances",` became `CHOOSE(muI, "NetLab", {"Another network", "A row of Table 13.8 (DNA)", "Step by step", "The tables of probabilities",`.
60. **Line 1,320**: `nwNote := "Nothing is known now, so every box shows its chances"; nwNot2 := "before any evidence.";` became `nwNote := "Nothing is known now, so every box shows its probabilities"; nwNot2 := "before any evidence.";`.
61. **Line 1,367**: `TEXTOUT_P("beta ver02", G1, 244, 14, 1, nwGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, nwGRAY, 64);`.
62. **Line 1,372**: `TEXTOUT_P("chances again.", G1, 14, 95, 1, nwBLK, 292);` became `TEXTOUT_P("probabilities again.", G1, 14, 95, 1, nwBLK, 292);`.
63. **Line 1,438**: `nwNote := "Nothing is known now, so every box shows its chances"; nwNot2 := "before any evidence.";` became `nwNote := "Nothing is known now, so every box shows its probabilities"; nwNot2 := "before any evidence.";`.

No other line changed. The file has 1,466 lines (NetLab_beta_ver02 had 1,450).

## For the book

The menu's fourth item and the page that it opens read "The tables of probabilities" (they were "The tables of chances"), in the same place. Help page 6 is titled "The probability before". The column of the page Every is headed "prob.". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For NetLab: the file is `verify/round81/make_round81.py`'s build of NetLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 52 new lines were measured at their widest, each inside the room of its place, with 2 pixels left at the least; its changed message boxes take five lines or fewer (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_NetLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:59 under the name NetLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/NetLab_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and Every number (page 1 of 3, with the column "prob."), the menu's item "The tables of probabilities", the page that it opens and the help line of a table's form showed whole (`verify/round81/vc/net_*.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `NetLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/NetLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of NetLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Each bar is a probability now, and its"; "short dark line the probability before"; "Each bar's short dark line: the probability before.".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 5 of the changed texts, so they were compared as source only (T1) and measured (T3): "40, because a product of four smaller probabilities could be too small"; "because its probability would be 0, so nothing was changed."; "Probability that the fleet is WHITE, 0 to 1"; "Probability that it is the suspect, 0 to 1"; "A probability above 0 must be at least 1E".
