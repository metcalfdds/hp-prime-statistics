# ChiTable_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The page of the exact test says "the probability of top-left count a", and help page 6 says "p adds the probabilities of all tables no more likely than yours", where they said "the chance" and "the chances".

## What changed

1. **the title line 4**: `// CHITABLE - beta ver01` became `// CHITABLE - beta ver02`.
2. **The header's history** (lines 42 to 47): a new entry, round 81's, which says what changed and why.
3. **Line 2,373**: `TEXTOUT_P("the chance of top-left count a, totals fixed.", G1, 12, 152, 1, #000000h, 296);` became `TEXTOUT_P("the probability of top-left count a, totals fixed.", G1, 12, 152, 1, #000000h, 296);`.
4. **Line 3,773**: `TEXTOUT_P("p adds up the chances of every table no more likely than yours.", G1, 12, 112, 1, csMAG, 296);` became `TEXTOUT_P("p adds the probabilities of all tables no more likely than yours.", G1, 12, 112, 1, csMAG, 296);`.

No other line changed. The file has 3,883 lines (ChiTable_beta_ver01 had 3,877).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For ChiTable: the file is `verify/round81/make_round81.py`'s build of ChiTable_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 2 new lines were measured at their widest, each inside the room of its place, with 7 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_ChiTable_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:23 under the name ChiTable_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/ChiTable_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ChiTable_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/ChiTable_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of ChiTable off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "the probability of top-left count a, totals fixed."; "p adds the probabilities of all tables no more likely than yours.".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 1 of the changed texts, so they were compared as source only (T1) and measured (T3): "the probability of top-left count a, totals fixed.".
