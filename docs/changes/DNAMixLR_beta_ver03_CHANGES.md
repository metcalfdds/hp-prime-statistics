# DNAMixLR_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Help page 1 says "P(E|H): the probability that" where it said "the chance that".  ("People in the same subpopulation share ancestry", on help page 2, has the verb and stays.)  Two help lines of the forms are shorter, because each was wider than the screen: "DIFFERENT alleles in the mixed profile: 2 to 8" (it began "How many" and said "the mixed profile shows"), and "0 = product rule; 0.01 usual; 0.03 conservative" (it said "typical" and ended "(NRC II)"; help page 2 names the NRC II report and has the same words, "0.01 is usual, 0.03 conservative").

## What changed

1. **the title line 4**: `// DNAMIXLR - beta ver02` became `// DNAMIXLR - beta ver03`.
2. **The header's history** (lines 38 to 47): a new entry, round 81's, which says what changed and why.
3. **Line 1,664**: `{"0 = product rule; 0.01 typical; 0.03 conservative (NRC II)"}) == 1 THEN` became `{"0 = product rule; 0.01 usual; 0.03 conservative"}) == 1 THEN`.
4. **Line 3,224**: `TEXTOUT_P("P(E|H): the chance that the x unknowns' 2x alleles (two each,", G1, 12, 76, 1, dmMAG);` became `TEXTOUT_P("P(E|H): the probability that the x unknowns' 2x alleles (two each,", G1, 12, 76, 1, dmMAG);`.
5. **Line 3,390**: `{"How many DIFFERENT alleles the mixed profile shows: 2 to 8"}) == 0 THEN RETURN; END;` became `{"DIFFERENT alleles in the mixed profile: 2 to 8"}) == 0 THEN RETURN; END;`.

No other line changed. The file has 3,506 lines (DNAMixLR_beta_ver02 had 3,496).

## For the book

The help line at the foot of the form "Locus N" reads "DIFFERENT alleles in the mixed profile: 2 to 8", and the help line of the form "Coancestry coefficient" reads "0 = product rule; 0.01 usual; 0.03 conservative". Each of the two was 58 characters long and wider than the screen (387 and 359 pixels at the font of a form's help line, on a screen of 320), which the round found when it measured the forms' help lines. No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For DNAMixLR: the file is `verify/round81/make_round81.py`'s build of DNAMixLR_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" but for the texts that stay (the verb "to share", or the name of the magazine *Chance*) (T2); 1 new lines were measured at their widest, each inside the room of its place, with 12 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_DNAMixLR_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 10:29 under the name DNAMixLR_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/DNAMixLR_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the two new help lines, "DIFFERENT alleles in the mixed profile: 2 to 8" and "0 = product rule; 0.01 usual; 0.03 conservative", showed whole (`verify/round81/vc/dna_locus_form.png`, `dna_theta_form.png`). The label of the form for a locus, "Alleles in the mixture:", which is beta ver02's own, is shown as "Alleles in the ..." by the form and was left as it is.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `DNAMixLR_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/DNAMixLR_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of DNAMixLR off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "P(E|H): the probability that the x unknowns' 2x alleles (two each,".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): "0 = product rule; 0.01 usual; 0.03 conservative"; "DIFFERENT alleles in the mixed profile: 2 to 8".
