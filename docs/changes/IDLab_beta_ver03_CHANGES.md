# IDLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page and help page says "the probability" where it said "the chance" (the probability that it is him, the probability of the evidence, the probability of male), the page of the fractures says "its probability is the proportion with one" where it said "its chance is the share with one", and the line that IDLab returns says "it is him with probability" where it said "the chance that it is him is", which keeps the line in five lines of the Program Catalog's box.

## What changed

1. **the title line 4**: `// IDLAB - beta ver02` became `// IDLAB - beta ver03`.
2. **The header's history** (lines 85 to 97): a new entry, round 81's, which says what changed and why.
3. **Line 708**: `TEXTOUT_P("If he is 1 of " + idF(idNp, 0) + ", the chance that it is him: " + idPct(idPost(idNp)), G1, 6, 202, 1, idGRN, 308);` became `TEXTOUT_P("If he is 1 of " + idF(idNp, 0) + ", the probability that it is him: " + idPct(idPost(idNp)), G1, 6, 202, 1, idGRN, 308);`.
4. **Line 764**: `idLn("If it is him, the chance of male is 427/432 = " + STRING(ROUND(sxA, 4), 2, 4) + ".", 100, idBLK);` became `idLn("If it is him, the probability of male is 427/432 = " + STRING(ROUND(sxA, 4), 2, 4) + ".", 100, idBLK);`.
5. **Line 779**: `idLn("The chance of stage 2:", 30, idGRAY);` became `idLn("The probability of stage 2:", 30, idGRAY);`.
6. **Line 957**: `idLn("A healed fracture is certain if it is him; if it is someone", 148, idBLK);` became `idLn("A healed fracture is certain if it is him; if it is someone else, its", 148, idBLK);`.
7. **Line 958**: `idLn("else, its chance is the share with one, so LR = number/with one.", 161, idBLK);` became `idLn("probability is the proportion with one: LR = number/with one.", 161, idBLK);`.
8. **Line 1,093**: `TEXTOUT_P("The chance that it is him: " + idPct(prP), G1, 6, 188, 1, idMAG, 308);` became `TEXTOUT_P("The probability that it is him: " + idPct(prP), G1, 6, 188, 1, idMAG, 308);`.
9. **Line 1,159**: `idLn("strength, the likelihood ratio (LR): the chance of the evidence", 69, idBLK);` became `idLn("strength, the likelihood ratio (LR): the probability of the", 69, idBLK);`.
10. **Line 1,160**: `idLn("if the skeleton is the missing person, divided by its chance if", 82, idBLK);` became `idLn("evidence if the skeleton is the missing person, divided by its", 82, idBLK);`.
11. **Line 1,161**: `idLn("it is someone else.  An LR of 100 means that the evidence is", 95, idBLK);` became `idLn("probability if it is someone else.  An LR of 100 means that the", 95, idBLK);`.
12. **Line 1,162**: `idLn("100 times more likely if it is the missing person.", 108, idBLK);` became `idLn("evidence is 100 times more likely if it is the missing person.", 108, idBLK);`.
13. **Line 1,165**: `idLn("and shows what the product means for the chance that the", 152, idBLUE);` became `idLn("and shows what the product means for the probability that the", 152, idBLUE);`.
14. **Line 1,203**: `idLn("(Konigsberg et al., 2002).  If it is Mr. Johnson, the chance of", 69, idBLK);` became `idLn("(Konigsberg et al., 2002).  If it is Mr. Johnson, the probability of", 69, idBLK);`.
15. **Line 1,217**: `idLn("with a chance of 0.0381.  Over the ages of the 32,628 people of", 69, idBLK);` became `idLn("with a probability of 0.0381.  Over the ages of the 32,628", 69, idBLK);`.
16. **Line 1,218**: `idLn("20 or more reported missing in October 1999, the chance is", 82, idBLK);` became `idLn("people of 20 or more reported missing in October 1999, the", 82, idBLK);`.
17. **Line 1,219**: `idLn("0.0237.  The LR is 0.0381/0.0237 = 1.61.", 95, idBLK);` became `idLn("probability is 0.0237.  The LR is 0.0381/0.0237 = 1.61.", 95, idBLK);`.
18. **Line 1,262**: `idLn("fracture is certain; if it is someone else, its chance is how", 56, idBLK);` became `idLn("fracture is certain; if it is someone else, its probability is how", 56, idBLK);`.
19. **Line 1,285**: `idLn("The LR is not the chance that it is him.  That chance also", 30, idBLK);` became `idLn("The LR is not the probability that it is him.  That probability also", 30, idBLK);`.
20. **Line 1,289**: `idLn("the prior odds.  Prior draws the chance against N.", 82, idBLK);` became `idLn("the prior odds.  Prior draws the probability against N.", 82, idBLK);`.
21. **Line 1,292**: `idLn("of 78.0 to 1, a chance of 98.7%.", 126, idBLUE);` became `idLn("of 78.0 to 1, a probability of 98.7%.", 126, idBLUE);`.
22. **Line 1,308**: `idLn("how many LRs are in use, N, the chance that it is him, and", 144, idGRAY);` became `idLn("how many LRs are in use, N, the probability that it is him, and", 144, idGRAY);`.
23. **Line 1,357**: `TEXTOUT_P("beta ver02", G1, 244, 14, 1, idGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, idGRAY, 64);`.
24. **Line 1,362**: `TEXTOUT_P("product into the chance that it is him.", G1, 14, 88, 1, idBLK, 292);` became `TEXTOUT_P("product into the probability that it is him.", G1, 14, 88, 1, idBLK, 292);`.
25. **Line 1,436**: `mnS := mnS + "; with N = " + idF(idNp, 0) + ", the chance that it is him is " + idPct(idPost(idNp));` became `mnS := mnS + "; with N = " + idF(idNp, 0) + ", it is him with probability " + idPct(idPost(idNp));`.

No other line changed. The file has 1,438 lines (IDLab_beta_ver02 had 1,425).

## For the book

The line that IDLab returns ends "...; with N = 40,479, it is him with probability 98.7%; see ID_VALS" (it said "the chance that it is him is 98.7%"). No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For IDLab: the file is `verify/round81/make_round81.py`'s build of IDLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 21 new lines were measured at their widest, each inside the room of its place, with 2 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_IDLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:51 under the name IDLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/IDLab_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the main page, with "the probability that it is him 98.7%", showed whole, and so did the returned line, in five lines of the box (`verify/round81/vc/id_main.png`, `idlab_returned.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `IDLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/IDLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of IDLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "The probability of stage 2:"; "probability is the proportion with one: LR = number/with one."; "strength, the likelihood ratio (LR): the probability of the".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 1 of the changed texts, so they were compared as source only (T1) and measured (T3): ", it is him with probability".
