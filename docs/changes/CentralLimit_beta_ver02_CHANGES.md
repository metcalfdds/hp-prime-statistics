# CentralLimit_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The box that a held bar opens says "proportion = " where it said "share = ", help page 2 says "its range, count and proportion of the total", and the form of the geometric population says "Probability of success per try" where it said "Chance of success on each try".

## What changed

1. **the title line 4**: `// CENTRALLIMIT - beta ver01` became `// CENTRALLIMIT - beta ver02`.
2. **The header's history** (lines 41 to 47): a new entry, round 81's, which says what changed and why.
3. **Line 1,376**: `tdS3 := "share = " + cltCm(cltF(100*tdC/tdTot, 1)) + "% of " + cltCm(STRING(tdTot, 2, 0));` became `tdS3 := "proportion = " + cltCm(cltF(100*tdC/tdTot, 1)) + "% of " + cltCm(STRING(tdTot, 2, 0));`.
4. **Line 1,875**: `{"Chance of success on each try, between 0 and 1", "How many members, 20 to 3,000"}) == 1 THEN` became `{"Probability of success per try, between 0 and 1", "How many members, 20 to 3,000"}) == 1 THEN`.
5. **Line 2,491**: `TEXTOUT_P("  share of the total.", G1, 8, 180, 1, #000000h);` became `TEXTOUT_P("  proportion of the total.", G1, 8, 180, 1, #000000h);`.

No other line changed. The file has 2,810 lines (CentralLimit_beta_ver01 had 2,803).

## For the book

The form of the geometric population reads "Probability of success per try, between 0 and 1". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For CentralLimit: the file is `verify/round81/make_round81.py`'s build of CentralLimit_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" but for the texts that stay (the verb "to share", or the name of the magazine *Chance*) (T2); 2 new lines were measured at their widest, each inside the room of its place, with 6 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_CentralLimit_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:23 under the name CentralLimit_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/CentralLimit_beta_ver02_checked.zip`).  The app was then opened there with the View key, and the form's help line "Probability of success per try, between 0 and 1" and the box at a bar of the dashboard, "proportion = 13.2% of 500", showed whole (`verify/round81/vc/clt_form.png`, `clt_tip.png`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put the app `CentralLimit_beta_ver02` on the calculator (the Prime Loader, or the Connectivity Kit), and take any older copy of CentralLimit off first.
2. Start it from the Application Library.
3. Look at the changed pages (the list above has their lines). For one: "proportion = 100.0% of 3,000"; "  proportion of the total.".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 3 of the changed texts, so they were compared as source only (T1) and measured (T3): "Probability of success per try, between 0 and 1"; "proportion of the total."; "proportion =".
