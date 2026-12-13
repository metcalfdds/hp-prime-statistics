# AnovaLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The one-way table says eta squared is the "proportion of SS between groups" where it said "share"; help pages 3 and 5 say "the probability of at least one false alarm" and "the probability that the LARGEST |t|" where they said "the chance"; and help page 1 and the note under the interaction plot say "random variation" where they said "chance" ("cannot rule out random variation").

## What changed

1. **the title line 17**: `// ANOVALAB - beta ver01  (28 Nov 2026)` became `// ANOVALAB - beta ver02  (13 Dec 2026)`.
2. **The header's history** (lines 54 to 61): a new entry, round 81's, which says what changed and why.
3. **Line 2,625**: `av_Tx("eta" + avSq + " = " + av_Cm(av_Fx(avEta, 3)) + "  (share of SS between groups)", 4, 102, avMAG);` became `av_Tx("eta" + avSq + " = " + av_Cm(av_Fx(avEta, 3)) + "  (proportion of SS between groups)", 4, 102, avMAG);`.
4. **Line 3,296**: `av_Tx("subtracts the part chance alone would give.", 10, 175, avGRAY);` became `av_Tx("subtracts the part that random variation alone would give.", 10, 175, avGRAY);`.
5. **Line 3,316**: `av_Tx("Many t-tests raise the chance of at least one false alarm; these", 10, 30, #000000h);` became `av_Tx("Many t-tests raise the probability of at least one false alarm;", 10, 30, #000000h);`.
6. **Line 3,317**: `av_Tx("keep that chance at " + avAl + " for the whole set (the family):", 10, 43, #000000h);` became `av_Tx("these keep that probability at " + avAl + " for the whole set (the family):", 10, 43, #000000h);`.
7. **Line 3,345**: `av_Tx("keeps the chance of ANY false alarm in the family at " + avAl + ".", 10, 111, avBLUE);` became `av_Tx("keeps the probability of ANY false alarm in the family at " + avAl + ".", 10, 111, avBLUE);`.
8. **Line 3,346**: `av_Tx("Adjusted p: the chance that the LARGEST |t| of the", 10, 127, avMAG);` became `av_Tx("Adjusted p: the probability that the LARGEST |t| of the", 10, 127, avMAG);`.
9. **Line 3,954**: `av_Tx("but p = " + av_Cm(av_Fx(avTP(3), 3)) + " (" + av_TNs() + ") cannot rule out chance.", 4, 195, avGRAY);` became `av_Tx("but p = " + av_Cm(av_Fx(avTP(3), 3)) + " (" + av_TNs() + ") cannot rule out random variation.", 4, 195, avGRAY);`.
10. **Line 3,957**: `av_Tx("Here p = " + av_Cm(av_Fx(avTP(3), 3)) + " (" + av_TNs() + "): chance not ruled out.", 4, 195, avGRAY);` became `av_Tx("Here p = " + av_Cm(av_Fx(avTP(3), 3)) + " (" + av_TNs() + "): random variation not ruled out.", 4, 195, avGRAY);`.
11. **Line 4,712**: `av_Band("AnovaLab - beta ver01");` became `av_Band("AnovaLab - beta ver02");`.

No other line changed. The file has 4,771 lines (AnovaLab_beta_ver01 had 4,763).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For AnovaLab: the file is `verify/round81/make_round81.py`'s build of AnovaLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 8 new lines were measured at their widest, each inside the room of its place, with 13 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_AnovaLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:36 under the name AnovaLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/AnovaLab_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `AnovaLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/AnovaLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of AnovaLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "eta² = 1.000  (proportion of SS between groups)"; "subtracts the part that random variation alone would give."; "Many t-tests raise the probability of at least one false alarm;".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 1 of the changed texts, so they were compared as source only (T1) and measured (T3): "): random variation not ruled out.".
