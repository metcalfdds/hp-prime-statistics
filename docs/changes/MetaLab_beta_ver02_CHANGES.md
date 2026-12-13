# MetaLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every page and help page says "proportion" where it said "share" (the proportion with the event in each group, the proportion of the variance, the proportion of the variation); the p-value of Q is "the probability of a Q at least this large"; and the help pages say that the studies "differ only at random", and that I squared is the part that "comes from real differences, not random ones", where they said "by chance" and "rather than chance".

## What changed

1. **the title line 4**: `// METALAB - beta ver01` became `// METALAB - beta ver02`.
2. **The header's history** (lines 114 to 126): a new entry, round 81's, which says what changed and why.
3. **Line 1,622**: `TEXTOUT_P("Bars: the share in each group", G1, 124, 98, 1, mqGRAY, 184);` became `TEXTOUT_P("Bars: the proportion in each group", G1, 124, 98, 1, mqGRAY, 184);`.
4. **Line 1,694**: `mqLn("r" + CHAR(178) + " = " + mqS(rpR ^ 2, 3) + ": the share of the variance of one variable", 158, mqMAG);` became `mqLn("r" + CHAR(178) + " = " + mqS(rpR ^ 2, 3) + ": the proportion of the variance of one variable", 158, mqMAG);`.
5. **Line 1,870**: `mqLn("RR, the risk ratio, is the share with the event in group 1", 69, mqBLK);` became `mqLn("RR, the risk ratio, is the proportion with the event in group 1", 69, mqBLK);`.
6. **Line 1,871**: `mqLn("divided by the share in group 2; OR, the odds ratio, is the", 82, mqBLK);` became `mqLn("divided by the proportion in group 2; OR, the odds ratio, is the", 82, mqBLK);`.
7. **Line 1,873**: `mqLn("the risk difference, is the share in group 1 minus the share in", 108, mqBLK);` became `mqLn("the risk difference, is the proportion in group 1 minus the", 108, mqBLK);`.
8. **Line 1,874**: `mqLn("group 2.  An RR or OR below 1, or an RD below 0, means fewer", 121, mqBLK);` became `mqLn("proportion in group 2.  An RR or OR below 1, or an RD below 0,", 121, mqBLK);`.
9. **Line 1,875**: `mqLn("events in group 1.  RR and OR are combined as logarithms, so", 134, mqBLK);` became `mqLn("means fewer events in group 1.  RR and OR are combined as", 134, mqBLK);`.
10. **Line 1,876**: `mqLn("their axis is a log scale, on which 0.5 and 2 are the same", 147, mqBLK);` became `mqLn("logarithms, so their axis is a log scale, on which 0.5 and 2 are", 147, mqBLK);`.
11. **Line 1,877**: `mqLn("distance from 1.", 160, mqBLK);` became `mqLn("the same distance from 1.", 160, mqBLK);`.
12. **Line 1,895**: `mqLn("with the same SD; One study shows this share for any g.", 178, mqMAG);` became `mqLn("with the same SD; One study shows this proportion for any g.", 178, mqMAG);`.
13. **Line 1,901**: `mqLn("same true effect, and that the studies differ only by chance.", 43, mqBLK);` became `mqLn("same true effect, and that the studies differ only at random.", 43, mqBLK);`.
14. **Line 1,937**: `mqLn("chance of a Q at least this large.", 82, mqBLK);` became `mqLn("probability of a Q at least this large.", 82, mqBLK);`.
15. **Line 1,939**: `mqLn("is the share of the variation among the studies' effects that", 113, mqMAG);` became `mqLn("is the proportion of the variation among the studies' effects that", 113, mqMAG);`.
16. **Line 1,940**: `mqLn("comes from real differences rather than chance.  Higgins et al.", 126, mqMAG);` became `mqLn("comes from real differences, not random ones.  Higgins et al.", 126, mqMAG);`.
17. **Line 1,950**: `mqLn("studies differ only by chance, they spread out evenly on both", 56, mqBLK);` became `mqLn("studies differ only at random, they spread out evenly on both", 56, mqBLK);`.
18. **Line 2,106**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, mqGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, mqGRAY, 64);`.

No other line changed. The file has 2,198 lines (MetaLab_beta_ver01 had 2,185).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For MetaLab: the file is `verify/round81/make_round81.py`'s build of MetaLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 15 new lines were measured at their widest, each inside the room of its place, with 3 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_MetaLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:54 under the name MetaLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/MetaLab_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `MetaLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/MetaLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of MetaLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Bars: the proportion in each group"; "RR, the risk ratio, is the proportion with the event in group 1"; "divided by the proportion in group 2; OR, the odds ratio, is the".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): ": the proportion of the variance of one variable"; "Bars: the proportion in each group".
