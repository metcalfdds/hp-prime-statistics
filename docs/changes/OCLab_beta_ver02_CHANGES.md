# OCLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The help pages, the form of the sampling plans and the line that OCLab returns say "probability" where they said "chance" (alpha and beta are probabilities; the OC curve shows the probability of accepting the lot; "Probability of rejecting a good lot").

## What changed

1. **the title line 4**: `// OCLAB - beta ver01` became `// OCLAB - beta ver02`.
2. **The header's history** (lines 66 to 75): a new entry, round 81's, which says what changed and why.
3. **Line 1,574**: `{"A good lot's fraction defective, such as 0.01", "Chance of rejecting a good lot: 0.001 to 0.2",` became `{"A good lot's fraction defective, such as 0.01", "Probability of rejecting a good lot: 0.001 to 0.2",`.
4. **Line 1,575**: `"A bad lot's fraction defective, such as 0.06", "Chance of accepting a bad lot: 0.001 to 0.5"});` became `"A bad lot's fraction defective, such as 0.06", "Probability of accepting a bad lot: 0.001 to 0.5"});`.
5. **Line 1,713**: `ocLn("It can reject H₀ when H₀ is true, and that chance is α.", 43, ocBLK);` became `ocLn("It can reject H₀ when H₀ is true, and that probability is α.", 43, ocBLK);`.
6. **Line 1,715**: `ocLn("chance is β.", 69, ocBLK);` became `ocLn("probability is β.", 69, ocBLK);`.
7. **Line 1,717**: `ocLn("the chance of NOT rejecting H₀ for every true mean.", 102, ocBLUE);` became `ocLn("the probability of NOT rejecting H₀ for every true mean.", 102, ocBLUE);`.
8. **Line 1,721**: `ocLn("Power is the chance of rejecting H₀, so power = (1 − β),", 168, ocMAG);` became `ocLn("Power is the probability of rejecting H₀, so power = (1 − β),", 168, ocMAG);`.
9. **Line 1,762**: `ocLn("The OC curve shows the chance of accepting the lot for", 63, ocBLUE);` became `ocLn("The OC curve shows the probability of accepting the lot for", 63, ocBLUE);`.
10. **Line 1,795**: `ocLn("chance of accepting under one sampling plan, and it", 102, ocBLUE);` became `ocLn("probability of accepting under one sampling plan, and it", 102, ocBLUE);`.
11. **Line 1,800**: `ocLn("The list OC_PA keeps the chance of not rejecting (or", 181, ocGRAY);` became `ocLn("The list OC_PA keeps the probability of not rejecting (or", 181, ocGRAY);`.
12. **Line 1,872**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, ocGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, ocGRAY, 64);`.
13. **Line 1,961**: `RETURN mnS + "; the chance of each at the marker is in OC_PA";` became `RETURN mnS + "; the probability of each at the marker is in OC_PA";`.

No other line changed. The file has 1,962 lines (OCLab_beta_ver01 had 1,952).

## For the book

The line that OCLab returns says "the probability of each at the marker is in OC_PA" (it said "the chance"). No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For OCLab: the file is `verify/round81/make_round81.py`'s build of OCLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 7 new lines were measured at their widest, each inside the room of its place, with 27 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_OCLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:55 under the name OCLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/OCLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the two changed help lines of the form of a sampling plan showed whole, and so did the returned line, in four lines of the box (`verify/round81/vc/oc_form1.png`, `oc_form4.png`, `oclab_returned.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `OCLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/OCLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of OCLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "It can reject H₀ when H₀ is true, and that probability is α."; "probability is β."; "the probability of NOT rejecting H₀ for every true mean.".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 3 of the changed texts, so they were compared as source only (T1) and measured (T3): "; the probability of each at the marker is in OC_PA"; "Probability of rejecting a good lot: 0.001 to 0.2"; "Probability of accepting a bad lot: 0.001 to 0.5".
