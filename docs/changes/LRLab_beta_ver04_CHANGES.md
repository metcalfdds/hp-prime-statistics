# LRLab_beta_ver04: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page and help page says "the probability" where it said "the chance" (P(E | Hd) is the probability of the type if Hd is true, not the probability that Hd is true; odds compare two probabilities), and the two forms are titled "If Hp: the probability of the type" and "If Hd: the probability of the type".  ("1% of 10,000 people share the type" has the verb and stays.)

## What changed

1. **the title line 4**: `// LRLAB - beta ver03` became `// LRLAB - beta ver04`.
2. **The header's history** (lines 140 to 150): a new entry, round 81's, which says what changed and why.
3. **Line 1,185**: `TEXTOUT_P("P(E | Hd) is the chance of the type if", G1, 6, 193, 1, lrGRAY, 196);` became `TEXTOUT_P("P(E | Hd) is the probability of the type if", G1, 6, 193, 1, lrGRAY, 196);`.
4. **Line 1,186**: `TEXTOUT_P("Hd is true, not the chance that Hd is.", G1, 6, 205, 1, lrGRAY, 196);` became `TEXTOUT_P("Hd is true, not the probability that Hd is.", G1, 6, 205, 1, lrGRAY, 196);`.
5. **Line 1,598**: `lrLn("P(E | Hd) is not the chance that Hd is true.  To read", 189, lrORNG);` became `lrLn("P(E | Hd) is not the probability that Hd is true.  To read", 189, lrORNG);`.
6. **Line 1,664**: `fkOK := INPUT({{fkK,[0]},{fkN,[0]}}, "If Hp: the chance of the type",` became `fkOK := INPUT({{fkK,[0]},{fkN,[0]}}, "If Hp: the probability of the type",`.
7. **Line 1,688**: `fdOK := INPUT({{fdK,[0]},{fdN,[0]},{fdK2,[0]},{fdN2,[0]}}, "If Hd: the chance of the type",` became `fdOK := INPUT({{fdK,[0]},{fdN,[0]},{fdK2,[0]},{fdN2,[0]}}, "If Hd: the probability of the type",`.
8. **Line 1,875**: `lrLn("would be if Hd were true, and divides the first chance", 95, lrBLK);` became `lrLn("would be if Hd were true, and divides the first probability", 95, lrBLK);`.
9. **Line 1,905**: `lrLn("If Hp is true, the chance of seeing the type is often 1,", 61, lrBLUE);` became `lrLn("If Hp is true, the probability of seeing the type is often 1,", 61, lrBLUE);`.
10. **Line 1,908**: `lrLn("that left a mark, so the chance is 2 of 6.", 100, lrBLUE);` became `lrLn("that left a mark, so the probability is 2 of 6.", 100, lrBLUE);`.
11. **Line 1,909**: `lrLn("If Hd is true, the chance is how common the type is among", 118, lrMAG);` became `lrLn("If Hd is true, the probability is how common the type is among", 118, lrMAG);`.
12. **Line 1,913**: `lrLn("and a caliber.  Its chance is then the first part's chance", 175, lrBLK);` became `lrLn("and a caliber.  Its probability is then the first part's probability", 175, lrBLK);`.
13. **Line 1,914**: `lrLn("times the chance of the second part among those with the", 188, lrBLK);` became `lrLn("times the probability of the second part among those with the", 188, lrBLK);`.
14. **Line 1,920**: `lrLn("Odds compare two chances: odds of 1 to 100 for Hp mean", 30, lrBLK);` became `lrLn("Odds compare two probabilities: odds of 1 to 100 for Hp mean", 30, lrBLK);`.
15. **Line 1,977**: `lrLn("P(E | Hd) is the chance of the evidence if Hd is true.  It", 30, lrBLK);` became `lrLn("P(E | Hd) is the probability of the evidence if Hd is true.  It", 30, lrBLK);`.
16. **Line 1,978**: `lrLn("is not the chance that Hd is true, P(Hd | E).  To swap the", 43, lrBLK);` became `lrLn("is not the probability that Hd is true, P(Hd | E).  To swap the", 43, lrBLK);`.
17. **Line 1,981**: `lrLn("and that is not a 68.3% chance that a suspect with type O", 82, lrBLK);` became `lrLn("and that is not a 68.3% probability that a suspect with type O", 82, lrBLK);`.
18. **Line 2,093**: `TEXTOUT_P("beta ver03", G1, 244, 14, 1, lrGRAY, 64);` became `TEXTOUT_P("beta ver04", G1, 244, 14, 1, lrGRAY, 64);`.

No other line changed. The file has 2,213 lines (LRLab_beta_ver03 had 2,202).

## For the book

The two forms are titled "If Hp: the probability of the type" and "If Hd: the probability of the type". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For LRLab: the file is `verify/round81/make_round81.py`'s build of LRLab_beta_ver03 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" but for the texts that stay (the verb "to share", or the name of the magazine *Chance*) (T2); 13 new lines were measured at their widest, each inside the room of its place, with 6 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_LRLab_beta_ver04.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:52 under the name LRLab_beta_ver04: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/LRLab_beta_ver04_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the page of counted evidence and the titles of its two forms showed whole (`verify/round81/vc/lr_*.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `LRLab_beta_ver04.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/LRLab_beta_ver04_checked.zip` with the Connectivity Kit), and take any older copy of LRLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "P(E | Hd) is the probability of the type if"; "Hd is true, not the probability that Hd is."; "P(E | Hd) is not the probability that Hd is true.  To read".

## Unresolved

- Not yet on a G1 or a G2.
