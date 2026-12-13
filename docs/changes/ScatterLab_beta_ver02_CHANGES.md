# ScatterLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Help page 2 is titled "r squared, the proportion explained" and says "the proportion of the variation in y" and "as a proportion of SST" where it said "share"; two words moved to the next line so that each line stays inside the page.

## What changed

1. **the title line 4**: `// SCATTERLAB - beta ver01` became `// SCATTERLAB - beta ver02`.
2. **The header's history** (lines 33 to 38): a new entry, round 81's, which says what changed and why.
3. **Line 2,363**: `TEXTOUT_P("ScatterLab help 2/7: " + "r" + slSQ + ", the share explained", G1, 12, 8, 2, slBLUE, 296);` became `TEXTOUT_P("ScatterLab help 2/7: " + "r" + slSQ + ", the proportion explained", G1, 12, 8, 2, slBLUE, 296);`.
4. **Line 2,367**: `slHT("r" + slSQ + " = 1 - SSE / SST: the share of the variation in y that the line", 72, slMAG);` became `slHT("r" + slSQ + " = 1 - SSE / SST: the proportion of the variation in y that the", 72, slMAG);`.
5. **Line 2,368**: `slHT("accounts for.  r" + slSQ + " = 0.64 means 64% explained and 36% left over", 85, slMAG);` became `slHT("line accounts for.  r" + slSQ + " = 0.64 means 64% explained and 36% left", 85, slMAG);`.
6. **Line 2,369**: `slHT("in the residuals.  (It is also r times r.)", 98, slMAG);` became `slHT("over in the residuals.  (It is also r times r.)", 98, slMAG);`.
7. **Line 2,371**: `slHT("line brings it down to SSE; the drop, as a share of SST, is r" + slSQ + ".", 127, slRED);` became `slHT("line brings it down to SSE; the drop, as a proportion of SST, is r" + slSQ + ".", 127, slRED);`.

No other line changed. The file has 2,755 lines (ScatterLab_beta_ver01 had 2,749).

## For the book

Help page 2 is titled "r squared, the proportion explained". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For ScatterLab: the file is `verify/round81/make_round81.py`'s build of ScatterLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 5 new lines were measured at their widest, each inside the room of its place, with 1 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_ScatterLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:30 under the name ScatterLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/ScatterLab_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ScatterLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/ScatterLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of ScatterLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "ScatterLab help 2/7: r², the proportion explained"; "r² = 1 - SSE / SST: the proportion of the variation in y that the"; "line accounts for.  r² = 0.64 means 64% explained and 36% left".

## Unresolved

- Not yet on a G1 or a G2.
