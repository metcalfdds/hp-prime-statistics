# GlassLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The page of every number on the errors and help pages 5, 6, 7 and 9 say "probability" where they said "chance" and "proportion" where they said "share" (help page 5 now says which proportion: "the proportion called the same can even rise"); the form of the bumps' width says "as a multiple of s", because the width may be up to 10 times s.

## What changed

1. **the title line 4**: `// GLASSLAB - beta ver02` became `// GLASSLAB - beta ver03`.
2. **The header's history** (lines 116 to 126): a new entry, round 81's, which says what changed and why.
3. **Line 1,669**: `glLn("The chance that the SD of the window's measurements is", 72, glGRAY);` became `glLn("The probability that the SD of the window's measurements is", 72, glGRAY);`.
4. **Line 1,686**: `glLn("Shares of comparisons that the rule calls the same.", 205, glGRAY);` became `glLn("Proportions of comparisons that the rule calls the same.", 205, glGRAY);`.
5. **Line 1,908**: `{"Bumps' SD as a share of s: 0.001 to 10"});` became `{"Bumps' SD as a multiple of s: 0.001 to 10"});`.
6. **Line 2,272**: `glLn("not make it narrower, and the share can even rise (the", 190, glGRAY);` became `glLn("not make it narrower, and the proportion called the same can", 190, glGRAY);`.
7. **Line 2,273**: `glLn("Handbook of Forensic Statistics, Section 18.4).", 203, glGRAY);` became `glLn("even rise (the Handbook of Forensic Statistics, Section 18.4).", 203, glGRAY);`.
8. **Line 2,287**: `glLn("coincidence probability: the chance that glass from a window", 149, glGRN);` became `glLn("coincidence probability: the probability that glass from a", 149, glGRN);`.
9. **Line 2,288**: `glLn("chosen at random would be called similar too (Aitken and", 162, glGRN);` became `glLn("window chosen at random would be called similar too (Aitken", 162, glGRN);`.
10. **Line 2,289**: `glLn("Taroni, 2004, Section 4.7).", 175, glGRN);` became `glLn("and Taroni, 2004, Section 4.7).", 175, glGRN);`.
11. **Line 2,296**: `glLn("LR = P(E | Hp) / P(E | Hd): P(E | Hp) is the chance of the", 30, glBLK);` became `glLn("LR = P(E | Hp) / P(E | Hd): P(E | Hp) is the probability of the", 30, glBLK);`.
12. **Line 2,340**: `glLn("elements outside, smallest k, share at the red line} in", 139, glGRAY);` became `glLn("elements outside, smallest k, proportion at the red line} in", 139, glGRAY);`.
13. **Line 2,430**: `TEXTOUT_P("beta ver02", G1, 244, 14, 1, glGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, glGRAY, 64);`.

No other line changed. The file has 2,567 lines (GlassLab_beta_ver02 had 2,556).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For GlassLab: the file is `verify/round81/make_round81.py`'s build of GlassLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 9 new lines were measured at their widest, each inside the room of its place, with 13 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_GlassLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:42 under the name GlassLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/GlassLab_beta_ver03_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the help line of the form "The width of the bumps", "Bumps' SD as a multiple of s: 0.001 to 10", showed whole (`verify/round81/vc/glass_form.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `GlassLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/GlassLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of GlassLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "The probability that the SD of the window's measurements is"; "Proportions of comparisons that the rule calls the same."; "not make it narrower, and the proportion called the same can".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 1 of the changed texts, so they were compared as source only (T1) and measured (T3): "Bumps' SD as a multiple of s: 0.001 to 10".
