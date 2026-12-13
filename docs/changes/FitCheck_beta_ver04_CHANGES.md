# FitCheck_beta_ver04: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

A goodness-of-fit test's expected "shares" are "proportions": the menus read "My counts D1, proportions D2" and "D1 counts, D2 proportions", the fit's title "My counts (D1), proportions (D2)", and the two message boxes, the note and the help say "proportion"; equal shares are "equally likely" ("My counts D1, equally likely"), the words that the source line already had ("every cell equally likely").  "Chance" is "probability" (the Castaneda page: "It put the probability of so large a gap at"; the outlier help: "THE P is the probability"), and "chance selection alone" is "random selection alone", the opinion's own words two lines above.

## What changed

1. **the title line 17**: `// FITCHECK - beta ver03  (1 Dec 2026)` became `// FITCHECK - beta ver04  (13 Dec 2026)`.
2. **Line 18**: `` became `// beta ver04 (13 Dec 2026): Round 81: "PROBABILITY" AND "PROPORTION" ON THE SCREEN.  Roger, 12 and 13 Dec`.
3. **Line 19**: `` became `//   2026, of the book and then of the programs: "I don't like the use of the word "share" instead of`.
4. **Line 20**: `` became `//   "proportion"", "I don't like the reference to "chances" instead of probability", "change the wording in the`.
5. **Line 21**: `` became `//   programs".  A goodness-of-fit test's expected "shares" are "proportions": the menus read "My counts D1,`.
6. **Line 22**: `` became `//   proportions D2" and "D1 counts, D2 proportions", the fit's title "My counts (D1), proportions (D2)", and the`.
7. **Line 23**: `` became `//   two message boxes, the note and the help say "proportion"; equal shares are "equally likely" ("My counts D1,`.
8. **Line 24**: `` became `//   equally likely"), the words that the source line already had ("every cell equally likely").  "Chance" is`.
9. **Line 25**: `` became `//   "probability" (the Castaneda page: "It put the probability of so large a gap at"; the outlier help: "THE P`.
10. **Line 26**: `` became `//   is the probability"), and "chance selection alone" is "random selection alone", the opinion's own words two`.
11. **Line 27**: `` became `//   lines above.  No number, no formula and no key changed; only words on the screen did.`.
12. **Line 2,145**: `fc_TL("Why not a goodness-of-fit test with shares 182 : 184?  It treats the 183 low numbers as 183 independent draws and gives " + fcX2S + " = " + fc_Cm(fc_F(fcGx2, 2)) + ", " + fc_PStr(fcGp) + ".  But " +` became `fc_TL("Why not a goodness-of-fit test with proportions 182 : 184?  It treats the 183 low numbers as 183 independent draws and gives " + fcX2S + " = " + fc_Cm(fc_F(fcGx2, 2)) + ", " + fc_PStr(fcGp) + ".  But " +`.
13. **Line 3,591**: `fc_TL("Its rule of thumb for large samples: a gap of more than two or three standard deviations would make random selection suspect to a social scientist.  It put the chance of so large a gap at " +` became `fc_TL("Its rule of thumb for large samples: a gap of more than two or three standard deviations would make random selection suspect to a social scientist.  It put the probability of so large a gap at " +`.
14. **Line 3,599**: `fc_TL("At " + fcAl + " = 0.05: reject " + fcH0 + ".  A count this far from E would almost never come from chance selection alone.", fcRED);` became `fc_TL("At " + fcAl + " = 0.05: reject " + fcH0 + ".  A count this far from E would almost never come from random selection alone.", fcRED);`.
15. **Line 4,000**: `IF SIZE(mdQ) <> SIZE(mdL) THEN MSGBOX("D2 must hold one expected share for each count in D1 (D1 has " + fc_Cm(fc_I(SIZE(mdL))) + ", D2 has " + fc_Cm(fc_I(SIZE(mdQ))) + ")."); RETURN; END;` became `IF SIZE(mdQ) <> SIZE(mdL) THEN MSGBOX("D2 must hold one expected proportion for each count in D1 (D1 has " + fc_Cm(fc_I(SIZE(mdL))) + ", D2 has " + fc_Cm(fc_I(SIZE(mdQ))) + ")."); RETURN; END;`.
16. **Line 4,006**: `IF mdOK == 0 THEN MSGBOX("Every share in D2 must be above 0 (a cell with share 0 would be impossible)."); RETURN; END;` became `IF mdOK == 0 THEN MSGBOX("Every proportion in D2 must be above 0 (a cell with proportion 0 would be impossible)."); RETURN; END;`.
17. **Line 4,008**: `fc_SetFit(mdL, mdPr, mdLab, 0, 1, "My counts (D1), shares (D2)", "your counts, list D1; expected shares, list D2");` became `fc_SetFit(mdL, mdPr, mdLab, 0, 1, "My counts (D1), proportions (D2)", "your counts, list D1; expected proportions, list D2");`.
18. **Line 4,009**: `IF ABS(mdC - 1) > 0.000001 THEN fcNote := "The shares in D2 added up to " + fc_Num(mdC, 6) + "; each was divided by that, so they add to 1."; END;` became `IF ABS(mdC - 1) > 0.000001 THEN fcNote := "The proportions in D2 added up to " + fc_Num(mdC, 6) + "; each was divided by that, so they add to 1."; END;`.
19. **Line 4,011**: `fc_SetFit(mdL, mdPr, mdLab, 0, 1, "My counts (D1), equal shares", "your counts, list D1; every cell equally likely");` became `fc_SetFit(mdL, mdPr, mdLab, 0, 1, "My counts (D1), equally likely", "your counts, list D1; every cell equally likely");`.
20. **Line 4,055**: `tbH := "The share under " + fcH0 + ": 0 < p" + CHAR(8320) + " < 1";` became `tbH := "The proportion under " + fcH0 + ": 0 < p" + CHAR(8320) + " < 1";`.
21. **Line 4,102**: `fc_TL("Counts with equal shares: D1 = the observed count of each category.", fcBLUE);` became `fc_TL("Counts, each category equally likely: D1 = the observed count of each category.", fcBLUE);`.
22. **Line 4,103**: `fc_TL("Counts with your shares: D1 = the counts, D2 = each category's expected share, in the same order (any positive numbers: FitCheck divides by their sum, and says so).", fcBLUE);` became `fc_TL("Counts with your proportions: D1 = the counts, D2 = each category's expected proportion, in the same order (any positive numbers: FitCheck divides by their sum, and says so).", fcBLUE);`.
23. **Line 4,147**: `"x(n) the highest.  The ratio is a gap over a range: how far the value stands from its neighbor, as a share of the spread.  0 = no gap; 1 = it stands alone.", fcBLUE);` became `"x(n) the highest.  The ratio is a gap over a range: how far the value stands from its neighbor, as a proportion of the spread.  0 = no gap; 1 = it stands alone.", fcBLUE);`.
24. **Line 4,157**: `fc_TL("THE P is the chance, in a normal sample of this size, of a ratio this big or bigger at that end.  FitCheck computes it; a printed table of critical values can differ from it in the third " +` became `fc_TL("THE P is the probability, in a normal sample of this size, of a ratio this big or bigger at that end.  FitCheck computes it; a printed table of critical values can differ from it in the third " +`.
25. **Line 4,198**: `fc_Frame("FitCheck - beta ver03");` became `fc_Frame("FitCheck - beta ver04");`.
26. **Line 4,230**: `CHOOSE(mgI, fcX2S + " goodness of fit", {"The last fit again", "My counts D1, equal shares", "My counts D1, shares in D2", "Preset: draft lottery 1970", "Preset: Castaneda, 2 cells"});` became `CHOOSE(mgI, fcX2S + " goodness of fit", {"The last fit again", "My counts D1, equally likely", "My counts D1, proportions D2", "Preset: draft lottery 1970", "Preset: Castaneda, 2 cells"});`.
27. **Line 4,232**: `CHOOSE(mgI, fcX2S + " goodness of fit", {"My counts D1, equal shares", "My counts D1, shares in D2", "Preset: draft lottery 1970", "Preset: Castaneda, 2 cells"});` became `CHOOSE(mgI, fcX2S + " goodness of fit", {"My counts D1, equally likely", "My counts D1, proportions D2", "Preset: draft lottery 1970", "Preset: Castaneda, 2 cells"});`.
28. **Line 4,332**: `"D1 counts, equal shares",` became `"D1 counts, equally likely",`.
29. **Line 4,333**: `"D1 counts, D2 shares",` became `"D1 counts, D2 proportions",`.

No other line changed. The file has 4,422 lines (FitCheck_beta_ver03 had 4,412).

## For the book

The items of two menus read "My counts D1, equally likely" and "My counts D1, proportions D2" (the goodness-of-fit menu) and "D1 counts, equally likely" and "D1 counts, D2 proportions" (the menu of your own data), in the same places; they were "equal shares" and "shares in D2" or "D2 shares". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For FitCheck: the file is `verify/round81/make_round81.py`'s build of FitCheck_beta_ver03 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 3 new lines were measured at their widest, each inside the room of its place, with 106 pixels left at the least; its changed message boxes take five lines or fewer (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (10 of them word for word, on lines that the program breaks itself) (T4).
- `verify/round81/reflow_check.py` (output beside it): the paragraphs that FitCheck breaks into lines itself take as many lines and pages in the new file as in the old one.
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_FitCheck_beta_ver04.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:49 under the name FitCheck_beta_ver04: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/FitCheck_beta_ver04_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the four changed items of its two menus ("My counts D1, proportions D2" and "D1 counts, D2 proportions" among them) showed whole (`verify/round81/vc/fit_gof_menu.png`, `fit_mydata_menu.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `FitCheck_beta_ver04.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/FitCheck_beta_ver04_checked.zip` with the Connectivity Kit), and take any older copy of FitCheck off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "My counts (D1), proportions (D2): cells"; "My counts (D1), proportions (D2): test"; "My counts (D1), equally likely: cells".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 14 of the changed texts, so they were compared as source only (T1) and measured (T3): "Counts with your proportions: D1 = the counts, D2 = each category's ex"; "Every proportion in D2 must be above 0 (a cell with proportion 0 would"; "Counts, each category equally likely: D1 = the observed count of each "; "D2 must hold one expected proportion for each count in D1 (D1 has"; "your counts, list D1; expected proportions, list D2"; "goodness-of-fit test with proportions 182 : 184?"; "It put the probability of so large a gap at"; "The proportions in D2 added up to"; "My counts (D1), proportions (D2)"; "My counts (D1), equally likely"; "as a proportion of the spread."; "from random selection alone."; "D1 counts, D2 proportions"; "The proportion under".
