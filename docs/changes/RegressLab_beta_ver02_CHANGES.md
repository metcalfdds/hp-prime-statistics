# RegressLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The page of the degrees and help pages 2, 3, 4 and 6 say "the probability above F" and "a very small probability" where they said "the chance", and help pages 1 and 5 say "the proportion of y's variation" and "its proportion of single parents" where they said "share".

## What changed

1. **the title line 4**: `// REGRESSLAB - beta ver01` became `// REGRESSLAB - beta ver02`.
2. **The header's history** (lines 90 to 99): a new entry, round 81's, which says what changed and why.
3. **Line 1,222**: `rgLn("A degree earns its place when the chance above F is small.", 196, rgGRAY);` became `rgLn("A degree earns its place when the probability above F is small.", 196, rgGRAY);`.
4. **Line 1,872**: `rgLn(rgR2T + " is the share of y's variation that the model explains.", 109, rgGRN);` became `rgLn(rgR2T + " is the proportion of y's variation that the model explains.", 109, rgGRN);`.
5. **Line 1,889**: `rgLn("Tails = every test, the chance below and the chance above", 113, rgBLUE);` became `rgLn("Tails = every test, with the probability below and above it", 113, rgBLUE);`.
6. **Line 1,902**: `rgLn("top term.  When the chance above F is large, the new", 74, rgBLUE);` became `rgLn("top term.  When the probability above F is large, the new", 74, rgBLUE);`.
7. **Line 1,921**: `rgLn("anything, and its p-value is the chance above F.", 122, rgMAG);` became `rgLn("anything, and its p-value is the probability above F.", 122, rgMAG);`.
8. **Line 1,939**: `rgLn("because its share of single parents is far above any state's.", 194, rgGRN);` became `rgLn("because its proportion of single parents is far above any state's.", 194, rgGRN);`.
9. **Line 1,948**: `rgLn("other tail, so a very small chance keeps its digits.", 87, rgBLUE);` became `rgLn("other tail, so a very small probability keeps its digits.", 87, rgBLUE);`.
10. **Line 2,013**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, rgGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, rgGRAY, 64);`.

No other line changed. The file has 2,094 lines (RegressLab_beta_ver01 had 2,084).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For RegressLab: the file is `verify/round81/make_round81.py`'s build of RegressLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 7 new lines were measured at their widest, each inside the room of its place, with 3 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_RegressLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:46 under the name RegressLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/RegressLab_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `RegressLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/RegressLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of RegressLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "A degree earns its place when the probability above F is small."; "R² is the proportion of y's variation that the model explains."; "Tails = every test, with the probability below and above it".

## Unresolved

- Not yet on a G1 or a G2.
