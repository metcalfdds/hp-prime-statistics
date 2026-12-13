# AgreeLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Agreement "by chance" is agreement "by coincidence" on every page, help page and message box; kappa's pe and Fleiss's Pe are the "expected agreement" (the agreement expected if each rater chose at random at their own rates) where they were the "chance agreement"; a p-value "is not the probability that H0 is true"; and "share" is "proportion".

## What changed

1. **the title line 17**: `// AGREELAB - beta ver02  (29 Nov 2026)` became `// AGREELAB - beta ver03  (13 Dec 2026)`.
2. **The header's history** (lines 52 to 59): a new entry, round 81's, which says what changed and why.
3. **Line 1,322**: `TEXTOUT_P("AgreeLab help 1/9: Agreement beyond chance", G1, 10, 7, 2, agBLUE, 300);` became `TEXTOUT_P("AgreeLab help 1/9: Agreement beyond coincidence", G1, 10, 7, 2, agBLUE, 300);`.
4. **Line 1,325**: `ag_Tx("share on the diagonal of the table.", 10, 56, hpB);` became `ag_Tx("proportion on the diagonal of the table.", 10, 56, hpB);`.
5. **Line 1,326**: `ag_Tx("Some agreement happens by chance: if the", 10, 72, agMAG);` became `ag_Tx("Some agreement happens by coincidence: if the", 10, 72, agMAG);`.
6. **Line 1,328**: `ag_Tx("rates, pe = sum of (row share " + agTm + " column share).", 10, 98, agMAG);` became `ag_Tx("rates, pe = sum of (row proportion " + agTm + " column proportion).", 10, 98, agMAG);`.
7. **Line 1,330**: `ag_Tx("the share of the possible agreement beyond", 10, 127, agRED);` became `ag_Tx("the proportion of the possible agreement beyond", 10, 127, agRED);`.
8. **Line 1,331**: `ag_Tx("chance that was reached.  1 = perfect,", 10, 140, agRED);` became `ag_Tx("coincidence that was reached.  1 = perfect,", 10, 140, agRED);`.
9. **Line 1,332**: `ag_Tx("0 = chance level, below 0 = worse than chance.", 10, 153, agRED);` became `ag_Tx("0 = coincidence alone, below 0 = worse than that.", 10, 153, agRED);`.
10. **Line 1,345**: `ag_Tx("It is not the chance that " + agH0 + " is true, and 'better than chance' is", 10, 124, hpB);` became `ag_Tx("It is not the probability that " + agH0 + " is true.  'Better than coincidence'", 10, 124, hpB);`.
11. **Line 1,346**: `ag_Tx("easy to reach: raters who agree on only 1 item in 3 can reach it.", 10, 137, hpB);` became `ag_Tx("is easy to reach: raters who agree on only 1 item in 3 can reach it.", 10, 137, hpB);`.
12. **Line 1,389**: `ag_Tx("P_i = share of subject i's m(m-1)/2 rater", 10, 85, agGRN);` became `ag_Tx("P_i = proportion of subject i's m(m-1)/2 rater", 10, 85, agGRN);`.
13. **Line 1,391**: `ag_Tx("Pe = sum of p_j" + agSq + ", p_j = category j's share.", 10, 111, agMAG);` became `ag_Tx("Pe = sum of p_j" + agSq + ", p_j = category j's proportion.", 10, 111, agMAG);`.
14. **Line 1,624**: `ag_Tx("chance pe = " + ag_K3(agPe), dtX, 46, agMAG);` became `ag_Tx("expected pe = " + ag_K3(agPe), dtX, 46, agMAG);`.
15. **Line 1,675**: `ag_Tx("chance agreement pe = " + ag_K3(agPe) + " (rows " + agTm + " columns)", 4, 70, agMAG);` became `ag_Tx("expected agreement pe = " + ag_K3(agPe) + " (rows " + agTm + " columns)", 4, 70, agMAG);`.
16. **Line 1,807**: `ag_Band("Null curve: kappa if only chance");` became `ag_Band("Null curve: kappa if only coincidence");`.
17. **Line 2,016**: `IF agTapY >= 32 AND agTapY < 46 THEN ttS := "Observed agreement po: the share of the N items on the diagonal, where both raters chose the same category."; END;` became `IF agTapY >= 32 AND agTapY < 46 THEN ttS := "Observed agreement po: the proportion of the N items on the diagonal, where both raters chose the same category."; END;`.
18. **Line 2,017**: `IF agTapY >= 46 AND agTapY < 58 THEN ttS := "Chance agreement pe: the agreement expected if each rater chose at random at their own rates: sum of row share " + agTm + " column share."; END;` became `IF agTapY >= 46 AND agTapY < 58 THEN ttS := "Expected agreement pe: the agreement expected if each rater chose at random at their own rates: sum of row proportion " + agTm + " column proportion."; END;`.
19. **Line 2,018**: `IF agTapY >= 58 AND agTapY < 78 THEN ttS := "kappa = (po - pe)/(1 - pe): the share of the possible agreement beyond chance that was reached. 1 perfect, 0 chance level."; END;` became `IF agTapY >= 58 AND agTapY < 78 THEN ttS := "kappa = (po - pe)/(1 - pe): the proportion of the possible agreement beyond coincidence that was reached. 1 perfect, 0 coincidence alone."; END;`.
20. **Line 2,022**: `IF agTapY >= 128 AND agTapY < 154 THEN ttS := "z = kappa/SE" + agS0 + ", SE" + agS0 + " being the SE if kappa were 0. p = P(z this big | kappa = 0): better than chance is a low bar."; END;` became `IF agTapY >= 128 AND agTapY < 154 THEN ttS := "z = kappa/SE" + agS0 + ", SE" + agS0 + " being the SE if kappa were 0. p = P(z this big | kappa = 0): better than coincidence is a low bar."; END;`.
21. **Line 2,027**: `ag_Msg("The bar runs from 0 to 1. Magenta: chance agreement pe. Green: agreement beyond it, up to po. kappa = green length / (1 - pe).");` became `ag_Msg("The bar runs from 0 to 1. Magenta: expected agreement pe. Green: agreement beyond it, up to po. kappa = green length / (1 - pe).");`.
22. **Line 2,110**: `ag_Msg("Blue: kappa's spread if the raters agreed only by chance. Red: the observed kappa; shaded: the one-sided p. Green: 95% CI; gray: kappa max.");` became `ag_Msg("Blue: kappa's spread if the raters agreed only by coincidence. Red: the observed kappa; shaded: the one-sided p. Green: 95% CI; gray: kappa max.");`.
23. **Line 2,173**: `ag_Tx("Every rating is in one category: chance", 4, 58, agRED);` became `ag_Tx("Every rating is in one category: expected", 4, 58, agRED);`.
24. **Line 2,177**: `ag_Tx("chance Pe = sum of p" + agSq + " = " + ag_K3(agFPe) + " (magenta)", 4, 58, agMAG);` became `ag_Tx("expected Pe = sum of p" + agSq + " = " + ag_K3(agFPe) + " (magenta)", 4, 58, agMAG);`.
25. **Line 2,250**: `ag_Tx(ag_I(fcJ) + " " + agFCN(fcJ) + ": share p = " + ag_K3(agFPj(fcJ)), 4, 170, agGCol(fcJ));` became `ag_Tx(ag_I(fcJ) + " " + agFCN(fcJ) + ": proportion p = " + ag_K3(agFPj(fcJ)), 4, 170, agGCol(fcJ));`.
26. **Line 2,311**: `ag_Tx("green = P" + ", the share of its rater pairs that agree", 4, 186, agGRN);` became `ag_Tx("green = P" + ", the proportion of its rater pairs that agree", 4, 186, agGRN);`.
27. **Line 2,358**: `IF agTapY >= 44 AND agTapY < 58 THEN ag_Msg("Subject agreement P: of the m(m-1)/2 pairs of raters who rated a subject, the share that agree; averaged over the subjects."); END;` became `IF agTapY >= 44 AND agTapY < 58 THEN ag_Msg("Subject agreement P: of the m(m-1)/2 pairs of raters who rated a subject, the proportion that agree; averaged over the subjects."); END;`.
28. **Line 2,359**: `IF agTapY >= 58 AND agTapY < 70 THEN ag_Msg("Chance Pe: the agreement expected if every rating fell in category j at its overall rate p, independently: the sum of p" + agSq + "."); END;` became `IF agTapY >= 58 AND agTapY < 70 THEN ag_Msg("Expected Pe: the agreement expected if every rating fell in category j at its overall rate p, independently: the sum of p" + agSq + "."); END;`.
29. **Line 2,360**: `IF agTapY >= 70 AND agTapY < 102 THEN ag_Msg("Fleiss' kappa (1971) = (P - Pe)/(1 - Pe): agreement beyond chance as a share of what is possible. The raters need not be the same people for every subject."); END;` became `IF agTapY >= 70 AND agTapY < 102 THEN ag_Msg("Fleiss' kappa (1971) = (P - Pe)/(1 - Pe): agreement beyond coincidence, as a proportion of what is possible. The raters may differ from subject to subject."); END;`.
30. **Line 2,361**: `IF agTapY >= 102 AND agTapY < 140 THEN ag_Msg("The SE of Fleiss, Nee & Landis (1979) is right only when kappa = 0, so it gives a test of 'no better than chance' but no CI."); END;` became `IF agTapY >= 102 AND agTapY < 140 THEN ag_Msg("The SE of Fleiss, Nee & Landis (1979) is right only when kappa = 0, so it gives a test of 'no better than coincidence' but no CI."); END;`.
31. **Line 2,362**: `IF agTapY >= 166 AND agTapY < 190 THEN ag_Msg("The bar runs from 0 to 1. Magenta: chance agreement Pe. Green: mean agreement P beyond it. kappa = green length / (1 - Pe)."); END;` became `IF agTapY >= 166 AND agTapY < 190 THEN ag_Msg("The bar runs from 0 to 1. Magenta: expected agreement Pe. Green: mean agreement P beyond it. kappa = green length / (1 - Pe)."); END;`.
32. **Line 3,060**: `ag_Band("AgreeLab - beta ver02");` became `ag_Band("AgreeLab - beta ver03");`.
33. **Line 3,061**: `ag_Tx("Do raters agree beyond chance? How well?", 10, 26, #000000h);` became `ag_Tx("Do raters agree beyond coincidence? How well?", 10, 26, #000000h);`.

No other line changed. The file has 3,113 lines (AgreeLab_beta_ver02 had 3,105).

## For the book

Help page 1 is titled "Agreement beyond coincidence", and the page of the null curve "Null curve: kappa if only coincidence". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For AgreeLab: the file is `verify/round81/make_round81.py`'s build of AgreeLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 19 new lines were measured at their widest, each inside the room of its place, with 4 pixels left at the least; its changed message boxes take five lines or fewer (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_AgreeLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 08:02 under the name AgreeLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/AgreeLab_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and its opening page and the tiles of the 149 Winnipeg patients were looked at: the page differs from the old capture only in the rows of the one line that changed (`verify/round81/vc_record.txt`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `AgreeLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/AgreeLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of AgreeLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "AgreeLab help 1/9: Agreement beyond coincidence"; "proportion on the diagonal of the table."; "Some agreement happens by coincidence: if the".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): "who rated a subject, the proportion that agree;"; "Every rating is in one category: expected".
