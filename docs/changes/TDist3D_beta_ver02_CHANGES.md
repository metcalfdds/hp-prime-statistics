# TDist3D_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The opening page and help page 3 say "the probability beyond +/-2" and "the probability of a value past 2 in either direction" where they said "the chance".

## What changed

1. **the title line 4**: `// TDIST3D - beta ver01` became `// TDIST3D - beta ver02`.
2. **The header's history** (lines 32 to 37): a new entry, round 81's, which says what changed and why.
3. **Line 1,003**: `tdLn("beyond " + tdPM + "2: P(|t| > 2), the chance of a value past 2 in either", 114, tdRED);` became `tdLn("beyond " + tdPM + "2: P(|t| > 2), the probability of a value past 2 in either", 114, tdRED);`.
4. **Line 1,120**: `TEXTOUT_P("its t crit (2.5 %) and the chance beyond " + tdPM + "2.", G1, 14, 147, 1, tdMAG, 292);` became `TEXTOUT_P("its t crit (2.5 %) and the probability beyond " + tdPM + "2.", G1, 14, 147, 1, tdMAG, 292);`.

No other line changed. The file has 1,192 lines (TDist3D_beta_ver01 had 1,186).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For TDist3D: the file is `verify/round81/make_round81.py`'s build of TDist3D_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 2 new lines were measured at their widest, each inside the room of its place, with 4 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_TDist3D_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:35 under the name TDist3D_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/TDist3D_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `TDist3D_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/TDist3D_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of TDist3D off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "beyond ±2: P(|t| > 2), the probability of a value past 2 in either"; "its t crit (2.5 %) and the probability beyond ±2.".

## Unresolved

- Not yet on a G1 or a G2.
