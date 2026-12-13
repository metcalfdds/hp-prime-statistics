# GaltonBoard_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The menu's seventh item is "Right-bounce probability p" where it was "Chance of a right bounce p" (the same place in the menu), its form is titled "Probability of a right bounce", and the line under a single ball says "(right, probability p)".

## What changed

1. **the title line 4**: `// GALTONBOARD - beta ver01` became `// GALTONBOARD - beta ver02`.
2. **The header's history** (lines 41 to 47): a new entry, round 81's, which says what changed and why.
3. **Line 1,531**: `gbMsg := "one ball: at every peg R (right, chance p) or L";` became `gbMsg := "one ball: at every peg R (right, probability p) or L";`.
4. **Line 1,837**: `IF INPUT({{spP,[0]}}, "Chance of a right bounce", {"p:"},` became `IF INPUT({{spP,[0]}}, "Probability of a right bounce", {"p:"},`.
5. **Line 2,320**: `"Chance of a right bounce p",` became `"Right-bounce probability p",`.

No other line changed. The file has 2,554 lines (GaltonBoard_beta_ver01 had 2,547).

## For the book

The menu's seventh item reads "Right-bounce probability p" (it was "Chance of a right bounce p"), in the same place, and its form is titled "Probability of a right bounce". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For GaltonBoard: the file is `verify/round81/make_round81.py`'s build of GaltonBoard_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 1 new lines were measured at their widest, each inside the room of its place, with 94 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_GaltonBoard_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:26 under the name GaltonBoard_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/GaltonBoard_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and item 7 of the menu and the title of the form that it opens showed whole (`verify/round81/vc/galton_menu.png`, `galton_form.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `GaltonBoard_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/GaltonBoard_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of GaltonBoard off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "one ball: at every peg R (right, probability p) or L".

## Unresolved

- Not yet on a G1 or a G2.
