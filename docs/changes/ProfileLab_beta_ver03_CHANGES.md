# ProfileLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page and help page says "probability" where it said "chance" (the probability that he is the father, the probability before and the probability after, the probability of at least one match).  The third soft key, which opens the page "The probability that he is the father", is "Father" where it was "Chance", because "Probability" is too wide for a soft key; the hint and the help follow ("Father key: other probabilities before").  The left axis of the database page is headed "prob.", in the 40 pixels that the place has.  ("People who share ancestors" has the verb and stays.)

## What changed

1. **the title line 4**: `// PROFILELAB - beta ver02` became `// PROFILELAB - beta ver03`.
2. **The header's history** (lines 139 to 152): a new entry, round 81's, which says what changed and why.
3. **Line 1,376**: `TEXTOUT_P("If the chance before", G1, 206, 86, 1, pfGRAY, 110);` became `TEXTOUT_P("If the probability before", G1, 206, 86, 1, pfGRAY, 110);`.
4. **Line 1,392**: `pfHint("Tap a bar to see its locus.", "Chance key: other chances before.");` became `pfHint("Tap a bar to see its locus.", "Father key: other probabilities before.");`.
5. **Line 1,394**: `DRAWMENU({"Trio", "Group", "Chance", "Profile", "Search", "Menu"});` became `DRAWMENU({"Trio", "Group", "Father", "Profile", "Search", "Menu"});`.
6. **Line 1,521**: `pfPage("The chance that he is the father", pfMAG, pfWHT);` became `pfPage("The probability that he is the father", pfMAG, pfWHT);`.
7. **Line 1,525**: `TEXTOUT_P("Chance before", G1, 20, 74, 1, pfGRAY, 90);` became `TEXTOUT_P("Probability before", G1, 20, 74, 1, pfGRAY, 90);`.
8. **Line 1,526**: `TEXTOUT_P("Chance after", G1, 116, 74, 1, pfGRAY, 90);` became `TEXTOUT_P("Probability after", G1, 116, 74, 1, pfGRAY, 90);`.
9. **Line 1,534**: `pfLn("A chance before of 1/2 says that he and one other man", 158, pfGRAY);` became `pfLn("A probability before of 1/2 says that he and one other man", 158, pfGRAY);`.
10. **Line 1,536**: `pfLn("chance before to the judge or jury, and one court asked", 184, pfGRAY);` became `pfLn("probability before to the judge or jury, and one court asked", 184, pfGRAY);`.
11. **Line 1,537**: `pfLn("for chances before from 0.1 to 0.9 (Aitken and Taroni).", 197, pfGRAY);` became `pfLn("for probabilities before from 0.1 to 0.9 (Aitken and Taroni).", 197, pfGRAY);`.
12. **Line 1,551**: `TEXTOUT_P("chance", G1, 2, 16, 1, pfGRAY, 40);` became `TEXTOUT_P("prob.", G1, 2, 16, 1, pfGRAY, 40);`.
13. **Line 1,597**: `TEXTOUT_P("1E10 people give a chance of", G1, pfXL + 5, pfYT + 18, 1, pfGRAY, 160);` became `TEXTOUT_P("1E10 people give a probability of", G1, pfXL + 5, pfYT + 18, 1, pfGRAY, 160);`.
14. **Line 1,800**: `pfLn("With a chance before of 1/2, the chance after is " + pfAfterS(0.5) + ".", 199, pfBLUE);` became `pfLn("At a probability before of 1/2, the probability after is " + pfAfterS(0.5) + ".", 199, pfBLUE);`.
15. **Line 1,807**: `IF pfDT == 1 THEN shS := "typed"; ELSE shS := "the profile's chance with θ"; END;` became `IF pfDT == 1 THEN shS := "typed"; ELSE shS := "the profile's probability with θ"; END;`.
16. **Line 1,811**: `pfLn("The chance of none, (1 " + pfMn + " p)^N: " + pfPr(pfDQ), 74, pfBLK);` became `pfLn("The probability of none, (1 " + pfMn + " p)^N: " + pfPr(pfDQ), 74, pfBLK);`.
17. **Line 1,812**: `pfLn("The chance of at least one: " + pfPr(pfDP), 87, pfBLUE);` became `pfLn("The probability of at least one: " + pfPr(pfDP), 87, pfBLUE);`.
18. **Line 1,984**: `pfLn("up at random (Hardy-Weinberg equilibrium), the chance of", 82, pfBLK);` became `pfLn("up at random (Hardy-Weinberg equilibrium), the probability of", 82, pfBLK);`.
19. **Line 1,988**: `pfLn("If the loci are independent, their chances multiply: the", 142, pfBLK);` became `pfLn("If the loci are independent, their probabilities multiply: the", 142, pfBLK);`.
20. **Line 2,000**: `pfLn("coefficient, is the chance that two alleles from two people", 69, pfBLK);` became `pfLn("coefficient, is the probability that two alleles from two people", 69, pfBLK);`.
21. **Line 2,003**: `pfLn("chance that a second person has the genotype when one", 108, pfBLK);` became `pfLn("probability that a second person has the genotype when one", 108, pfBLK);`.
22. **Line 2,005**: `pfLn("For most profiles a larger θ makes that chance larger and", 139, pfBLUE);` became `pfLn("For most profiles a larger θ makes that probability larger and", 139, pfBLUE);`.
23. **Line 2,014**: `pfLn("to match the suspect's: a chance of 1.  If someone else", 43, pfBLK);` became `pfLn("to match the suspect's: a probability of 1.  If someone else", 43, pfBLK);`.
24. **Line 2,015**: `pfLn("left it, the chance is how likely another person is to", 56, pfBLK);` became `pfLn("left it, the probability is how likely another person is to", 56, pfBLK);`.
25. **Line 2,017**: `pfLn("LR = 1 / (the chance of a match).", 85, pfBLUE);` became `pfLn("LR = 1 / (the probability of a match).", 85, pfBLUE);`.
26. **Line 2,020**: `pfLn("probability: the chance that a second person has the", 129, pfGRAY);` became `pfLn("probability: the probability that a second person has the", 129, pfGRAY);`.
27. **Line 2,022**: `pfLn("A chance of 1 in a billion is not a chance of 1 in a billion", 160, pfRED);` became `pfLn("A probability of 1 in a billion is not a probability of 1 in a", 160, pfRED);`.
28. **Line 2,023**: `pfLn("that the suspect is innocent.  To read it that way is the", 173, pfRED);` became `pfLn("billion that the suspect is innocent.  To read it that way is the", 173, pfRED);`.
29. **Line 2,032**: `pfLn("A parent passes on each of its two alleles with a chance of", 69, pfBLK);` became `pfLn("A parent passes on each of its two alleles with a probability of", 69, pfBLK);`.
30. **Line 2,033**: `pfLn("1/2, and an unrelated man passes allele j with the chance", 82, pfBLK);` became `pfLn("1/2, and an unrelated man passes allele j with the probability", 82, pfBLK);`.
31. **Line 2,047**: `pfLn("the odds before it.  With odds of 1 to 1 before (a chance", 43, pfBLK);` became `pfLn("the odds before it.  With odds of 1 to 1 before (a probability", 43, pfBLK);`.
32. **Line 2,048**: `pfLn("of 1/2), the chance after is PI / (1 + PI): in Lucy's case", 56, pfBLK);` became `pfLn("of 1/2), the probability after is PI / (1 + PI): in Lucy's case", 56, pfBLK);`.
33. **Line 2,050**: `pfLn("A chance before of 1/2 says that he and one other man are", 87, pfGRAY);` became `pfLn("A probability before of 1/2 says that he and one other man are", 87, pfGRAY);`.
34. **Line 2,052**: `pfLn("(2004) call unrealistic, and courts have left the chance", 113, pfGRAY);` became `pfLn("(2004) call unrealistic, and courts have left the probability", 113, pfGRAY);`.
35. **Line 2,054**: `pfLn("chances after for chances before from 0.1 to 0.9 (State of", 139, pfGRAY);` became `pfLn("probabilities after for probabilities before from 0.1 to 0.9 (State", 139, pfGRAY);`.
36. **Line 2,055**: `pfLn("New Jersey v. Spann).  The Chance key shows them.", 152, pfGRAY);` became `pfLn("of New Jersey v. Spann).  The Father key shows them.", 152, pfGRAY);`.
37. **Line 2,056**: `pfLn("The chance before is for the court to judge, and the", 170, pfBLUE);` became `pfLn("The probability before is for the court to judge, and the", 170, pfBLUE);`.
38. **Line 2,064**: `pfLn("profile's chance is p, then on average N × p of them match", 56, pfBLK);` became `pfLn("profile's probability is p, then on average N × p of them match", 56, pfBLK);`.
39. **Line 2,065**: `pfLn("by coincidence, and the chance that at least one does is", 69, pfBLK);` became `pfLn("by coincidence, and the probability that at least one does is", 69, pfBLK);`.
40. **Line 2,090**: `pfLn("(p. 331) prints about 0.1%, but the chance is about 0.01%.", 176, pfBLUE);` became `pfLn("(p. 331) prints about 0.1%, but the probability is about 0.01%.", 176, pfBLUE);`.
41. **Line 2,174**: `TEXTOUT_P("beta ver02", G1, 244, 14, 1, pfGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, pfGRAY, 64);`.
42. **Line 2,303**: `pfNote := "p is the profile's chance with θ again.";` became `pfNote := "p is the profile's probability with θ again.";`.

No other line changed. The file has 2,316 lines (ProfileLab_beta_ver02 had 2,302).

## For the book

The third soft key of the trio's page reads "Father" (it was "Chance"), in the same place, and the page that it opens is titled "The probability that he is the father". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For ProfileLab: the file is `verify/round81/make_round81.py`'s build of ProfileLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" but for the texts that stay (the verb "to share", or the name of the magazine *Chance*) (T2); 38 new lines were measured at their widest, each inside the room of its place, with 1 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_ProfileLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 10:00 under the name ProfileLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/ProfileLab_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the soft key "Father", the page "The probability that he is the father" and the page "Matches by coincidence in a database" showed whole (`verify/round81/vc/prof_*.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ProfileLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/ProfileLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of ProfileLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "If the probability before"; "Probability before"; "Probability after".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 1 of the changed texts, so they were compared as source only (T1) and measured (T3): "1E10 people give a probability of".
