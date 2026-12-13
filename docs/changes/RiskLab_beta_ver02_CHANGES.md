# RiskLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page and help page says "proportion" where it said "share" (the bins, the base rate, TPR and FPR, PPV, McFadden's R squared), and the ROC page and help page 3 say that the dotted line and an AUC of 0.5 are "random guessing" where they said "chance".

## What changed

1. **the title line 17**: `// RISKLAB - beta ver01  (28 Nov 2026)` became `// RISKLAB - beta ver02  (13 Dec 2026)`.
2. **The header's history** (lines 45 to 51): a new entry, round 81's, which says what changed and why.
3. **Line 1,768**: `rlInfo := "dots = people (Y=1 top); green = bin share";` became `rlInfo := "dots = people (Y=1 top); green = bin proportion";`.
4. **Line 1,770**: `rlInfo := "green = share with Y = 1 at each score";` became `rlInfo := "green = proportion with Y = 1 at each score";`.
5. **Line 1,973**: `TEXTOUT_P("AUC = shaded area; dotted = chance (0.5)", G1, 4, 192, 1, rlGRAY, 314);` became `TEXTOUT_P("AUC = shaded area; dotted = random guessing (0.5)", G1, 4, 192, 1, rlGRAY, 314);`.
6. **Line 2,014**: `IF rtX >= 170 AND rtY >= 158 AND rtY < 172 THEN rlInfo := "share of everyone flagged high risk"; END;` became `IF rtX >= 170 AND rtY >= 158 AND rtY < 172 THEN rlInfo := "proportion of everyone flagged high risk"; END;`.
7. **Line 2,387**: `rl_FairTop("share with Y = 1 by score");` became `rl_FairTop("proportion with Y = 1 by score");`.
8. **Line 2,588**: `IF fvI == 2 THEN rlInfo := "base rate = share with Y = 1 in the group"; END;` became `IF fvI == 2 THEN rlInfo := "base rate = proportion with Y = 1 in the group"; END;`.
9. **Line 2,967**: `"not a share of variance explained."},` became `"not a proportion of variance explained."},`.
10. **Line 2,986**: `"TPR (sensitivity) = flagged share of Y = 1;",` became `"TPR (sensitivity) = flagged proportion of Y = 1;",`.
11. **Line 2,987**: `"FPR = 1 - specificity = flagged share of Y=0.",` became `"FPR = 1 - specificity = flagged proportion of Y=0.",`.
12. **Line 2,993**: `"0.5 = chance, 1 = perfect.  SE: DeLong et al.",` became `"0.5 = random guessing, 1 = perfect.  SE: DeLong et al.",`.
13. **Line 3,003**: `"PPV = TP/(TP + FP): of those flagged, the share with Y = 1.  It",` became `"PPV = TP/(TP + FP): of those flagged, the proportion with Y = 1.",`.
14. **Line 3,004**: `"depends on the base rate: the same sensitivity and specificity",` became `"It depends on the base rate: the same sensitivity and specificity",`.
15. **Line 3,098**: `TEXTOUT_P("beta ver01, 28 Nov 2026.  Help is in the menu.", G1, 6, 184, 1, rlGRAY, 310);` became `TEXTOUT_P("beta ver02, 13 Dec 2026.  Help is in the menu.", G1, 6, 184, 1, rlGRAY, 310);`.

No other line changed. The file has 3,190 lines (RiskLab_beta_ver01 had 3,183).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For RiskLab: the file is `verify/round81/make_round81.py`'s build of RiskLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 12 new lines were measured at their widest, each inside the room of its place, with 13 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_RiskLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 08:01 under the name RiskLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/RiskLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the ROC page of COMPAS was looked at: it differs from the old capture of that page only in the rows of the one line that changed (`verify/round81/vc_record.txt`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `RiskLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/RiskLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of RiskLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "dots = people (Y=1 top); green = bin proportion"; "green = proportion with Y = 1 at each score"; "AUC = shaded area; dotted = random guessing (0.5)".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): "dots = people (Y=1 top); green = bin proportion"; "proportion of everyone flagged high risk".
