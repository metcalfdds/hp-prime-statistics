# BayesLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The page of two proportions, the page of every number, the opening page and four help pages say "probability" where they said "chance" ("Probability that p1 < p2", "the probability below the marker and the probability above").

## What changed

1. **the title line 4**: `// BAYESLAB - beta ver01` became `// BAYESLAB - beta ver02`.
2. **The header's history** (lines 83 to 91): a new entry, round 81's, which says what changed and why.
3. **Line 1,016**: `TEXTOUT_P("Chance that", G2, 206, 170, 1, byGRAY, 112);` became `TEXTOUT_P("Probability that", G2, 206, 170, 1, byGRAY, 112);`.
4. **Line 1,246**: `byLn("interval and these two chances.", 201, byGRAY);` became `byLn("interval and these two probabilities.", 201, byGRAY);`.
5. **Line 1,599**: `byLn("the chance below the marker and the chance above.", 69, byBLK);` became `byLn("the probability below the marker and the probability above.", 69, byBLK);`.
6. **Line 1,630**: `byLn("posterior.  Given the prior and the data, the chance is", 43, byBLUE);` became `byLn("posterior.  Given the prior and the data, the probability is", 43, byBLUE);`.
7. **Line 1,649**: `byLn("own.  BayesLab gives the chance that p₁ < p₂ beside", 102, byMAG);` became `byLn("own.  BayesLab gives the probability that p₁ < p₂ beside", 102, byMAG);`.
8. **Line 1,650**: `byLn("the chance that p₁ > p₂, and the bar under the chart", 115, byMAG);` became `byLn("the probability that p₁ > p₂, and the bar under the chart", 115, byMAG);`.
9. **Line 1,664**: `byLn("the other tail, so a very small chance stays exact.", 102, byBLUE);` became `byLn("the other tail, so a very small probability stays exact.", 102, byBLUE);`.
10. **Line 1,744**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, byGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, byGRAY, 64);`.
11. **Line 1,750**: `TEXTOUT_P("Drag the red marker to read the chance on each side.", G1, 14, 115, 1, byGRN, 292);` became `TEXTOUT_P("Drag the red marker to read the probability on each side.", G1, 14, 115, 1, byGRN, 292);`.

No other line changed. The file has 1,843 lines (BayesLab_beta_ver01 had 1,834).

## For the book

On the page of two proportions the label reads "Probability that" (it was "Chance that"). No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For BayesLab: the file is `verify/round81/make_round81.py`'s build of BayesLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 8 new lines were measured at their widest, each inside the room of its place, with 24 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_BayesLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:37 under the name BayesLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/BayesLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the page of two hypotheses, with "Probability that", showed whole (`verify/round81/vc/bayes_two.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `BayesLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/BayesLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of BayesLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Probability that"; "interval and these two probabilities."; "the probability below the marker and the probability above.".

## Unresolved

- Not yet on a G1 or a G2.
