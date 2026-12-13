# FishLab_beta_ver04: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The page of many ponds and help pages 2 to 5 say "the exact probabilities", "the proportion of tagged fish" and "every fish is equally likely to be caught" where they said "the exact chances", "the share of tagged fish" and "every fish has the same chance of being caught".

## What changed

1. **the title line 4**: `// FISHLAB - beta ver03` became `// FISHLAB - beta ver04`.
2. **The header's history** (lines 103 to 112): a new entry, round 81's, which says what changed and why.
3. **Line 618**: `fjLn("sample of the pond.  So the share of tagged fish in the net", 43, fjBLK);` became `fjLn("sample of the pond.  So the proportion of tagged fish in the", 43, fjBLK);`.
4. **Line 619**: `fjLn("is about the share of tagged fish in the whole pond.", 56, fjBLK);` became `fjLn("net is about the proportion of tagged fish in the whole pond.", 56, fjBLK);`.
5. **Line 637**: `fjLn("every fish has the same chance of being caught; tags do not", 113, fjRED);` became `fjLn("every fish is equally likely to be caught; tags do not", 113, fjRED);`.
6. **Line 648**: `fjLn("The black dots show how many ponds the exact chances", 74, fjBLUE);` became `fjLn("The black dots show how many ponds the exact probabilities", 74, fjBLUE);`.
7. **Line 664**: `fjLn("back the bands of the banded ducks they shot, and the share", 69, fjBLK);` became `fjLn("back the bands of the banded ducks they shot, and the", 69, fjBLK);`.
8. **Line 665**: `fjLn("of bands returned told how many ducks there were.", 82, fjBLK);` became `fjLn("proportion of bands returned told how many ducks there were.", 82, fjBLK);`.
9. **Line 775**: `TEXTOUT_P("The rule's guesses: blue bars; the exact chances: dots.", G1, 6, 19, 1, fjGRAY, 308);` became `TEXTOUT_P("The rule's guesses: blue bars; the exact probabilities: dots.", G1, 6, 19, 1, fjGRAY, 308);`.
10. **Line 815**: `TEXTOUT_P("The exact chance of a guess within 20%: " + fjF(100 * mdW, 1) + "%.", G1, 6, 177, 1, fjGRN, 308);` became `TEXTOUT_P("The exact probability of a guess within 20%: " + fjF(100 * mdW, 1) + "%.", G1, 6, 177, 1, fjGRN, 308);`.
11. **Line 990**: `TEXTOUT_P("beta ver03", G1, 244, 14, 1, fjGRAY, 64);` became `TEXTOUT_P("beta ver04", G1, 244, 14, 1, fjGRAY, 64);`.

No other line changed. The file has 1,061 lines (FishLab_beta_ver03 had 1,051).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For FishLab: the file is `verify/round81/make_round81.py`'s build of FishLab_beta_ver03 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 8 new lines were measured at their widest, each inside the room of its place, with 7 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_FishLab_beta_ver04.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:41 under the name FishLab_beta_ver04: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/FishLab_beta_ver04_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `FishLab_beta_ver04.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/FishLab_beta_ver04_checked.zip` with the Connectivity Kit), and take any older copy of FishLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "sample of the pond.  So the proportion of tagged fish in the"; "net is about the proportion of tagged fish in the whole pond."; "every fish is equally likely to be caught; tags do not".

## Unresolved

- Not yet on a G1 or a G2.
