# BenfordLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The help pages say "the law's proportion" and "the data's proportion" where they said "share" (Nigrini's AP and EP are the actual and the expected proportion), and the p-value is "the probability of a chi-square at least this large"; where a page said what chance alone gives, it says what happens "when the law holds" ("Orange: z above 1.96, seen 5% of the time when the law holds").  Where a line grew, its last words moved to the next line.

## What changed

1. **the title line 4**: `// BENFORDLAB - beta ver01` became `// BENFORDLAB - beta ver02`.
2. **The header's history** (lines 87 to 99): a new entry, round 81's, which says what changed and why.
3. **Line 935**: `bjLn("Orange: z above 1.96, which chance alone gives 5% of the time.", 199, bjORNG);` became `bjLn("Orange: z above 1.96, seen 5% of the time when the law holds.", 199, bjORNG);`.
4. **Line 965**: `bjLn("1938.  The law's share for a first digit d is log(1 + 1/d),", 95, bjBLK);` became `bjLn("1938.  The law's proportion for a first digit d is log(1 + 1/d),", 95, bjBLK);`.
5. **Line 996**: `bjLn("expects, which is the number of values times the law's share.", 56, bjBLK);` became `bjLn("expects: the number of values times the law's proportion.", 56, bjBLK);`.
6. **Line 997**: `bjLn("The p-value is the chance of a chi-square at least this large", 69, bjBLK);` became `bjLn("The p-value is the probability of a chi-square at least this large", 69, bjBLK);`.
7. **Line 1,013**: `bjLn("data's share and the law's share, which does not grow with", 69, bjBLK);` became `bjLn("data's proportion and the law's proportion, which does not", 69, bjBLK);`.
8. **Line 1,014**: `bjLn("the number of values.", 82, bjBLK);` became `bjLn("grow with the number of values.", 82, bjBLK);`.
9. **Line 1,028**: `bjLn("its share of the values, the law's share, and its z-statistic:", 43, bjBLK);` became `bjLn("its proportion, the law's proportion, and its z-statistic:", 43, bjBLK);`.
10. **Line 1,030**: `bjLn("data's share, EP the law's share, and N the number of values.", 69, bjBLK);` became `bjLn("data's proportion, EP the law's proportion, and N the number", 69, bjBLK);`.
11. **Line 1,031**: `bjLn("The 1/(2N) is a continuity correction, a small allowance for", 82, bjBLK);` became `bjLn("of values.  The 1/(2N) is a continuity correction, a small", 82, bjBLK);`.
12. **Line 1,032**: `bjLn("counts that are whole numbers; it is used only when it is", 95, bjBLK);` became `bjLn("allowance for counts that are whole numbers; it is used only", 95, bjBLK);`.
13. **Line 1,033**: `bjLn("smaller than |AP " + bjMn + " EP| (Nigrini, 2012).", 108, bjBLK);` became `bjLn("when it is smaller than |AP " + bjMn + " EP| (Nigrini, 2012).", 108, bjBLK);`.
14. **Line 1,037**: `bjLn("are tested at once, a few can pass 1.96 by chance alone, so", 165, bjBLUE);` became `bjLn("are tested at once, a few can pass 1.96 even when the law holds,", 165, bjBLUE);`.
15. **Line 1,038**: `bjLn("look first at the digits with the largest z.", 178, bjBLUE);` became `bjLn("so look first at the digits with the largest z.", 178, bjBLUE);`.
16. **Line 1,045**: `bjLn("and 8.5% for 9.  The share of b is the sum, over the first", 56, bjBLK);` became `bjLn("and 8.5% for 9.  The proportion of b is the sum, over the first", 56, bjBLK);`.
17. **Line 1,048**: `bjLn("with the share log(1 + 1/n).  With 90 bars this test needs many", 100, bjBLK);` became `bjLn("with proportion log(1 + 1/n).  With 90 bars this test needs many", 100, bjBLK);`.
18. **Line 1,156**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, bjGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, bjGRAY, 64);`.

No other line changed. The file has 1,250 lines (BenfordLab_beta_ver01 had 1,237).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For BenfordLab: the file is `verify/round81/make_round81.py`'s build of BenfordLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 15 new lines were measured at their widest, each inside the room of its place, with 2 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_BenfordLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:47 under the name BenfordLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/BenfordLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and the help line "From 0 to 9,999; 0 gives new amounts every time", which is 318 pixels wide at font 3, showed whole (`verify/round81/vc/benford_seed_form.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `BenfordLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/BenfordLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of BenfordLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Orange: z above 1.96, seen 5% of the time when the law holds."; "1938.  The law's proportion for a first digit d is log(1 + 1/d),"; "expects: the number of values times the law's proportion.".

## Unresolved

- Not yet on a G1 or a G2.
