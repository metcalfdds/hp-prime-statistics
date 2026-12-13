# DiceLab_beta_ver03: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Two help pages say "the p-value is the probability that a fair die would give" and "the proportion of loaded dice caught" where they said "the chance" and "the share".  (The magazine Chance, in the reference to Labby, 2009, keeps its name.)

## What changed

1. **the title line 4**: `// DICELAB - beta ver02` became `// DICELAB - beta ver03`.
2. **The header's history** (lines 92 to 101): a new entry, round 81's, which says what changed and why.
3. **Line 641**: `dzLn("The p-value is the chance that a fair die would give a", 87, dzMAG);` became `dzLn("The p-value is the probability that a fair die would give a", 87, dzMAG);`.
4. **Line 674**: `dzLn("The share of loaded dice caught is the rule's power.  It", 118, dzGRN);` became `dzLn("The proportion of loaded dice caught is the rule's power.  It", 118, dzGRN);`.
5. **Line 944**: `TEXTOUT_P("beta ver02", G1, 244, 14, 1, dzGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, dzGRAY, 64);`.

No other line changed. The file has 1,021 lines (DiceLab_beta_ver02 had 1,011).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For DiceLab: the file is `verify/round81/make_round81.py`'s build of DiceLab_beta_ver02 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" but for the texts that stay (the verb "to share", or the name of the magazine *Chance*) (T2); 2 new lines were measured at their widest, each inside the room of its place, with 23 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_DiceLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:26 under the name DiceLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/DiceLab_beta_ver03_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `DiceLab_beta_ver03.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/DiceLab_beta_ver03_checked.zip` with the Connectivity Kit), and take any older copy of DiceLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "The p-value is the probability that a fair die would give a"; "The proportion of loaded dice caught is the rule's power.  It".

## Unresolved

- Not yet on a G1 or a G2.
