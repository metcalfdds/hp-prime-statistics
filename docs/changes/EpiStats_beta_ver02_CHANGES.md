# EpiStats_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

As in AgreeLab, kappa's pe is the "Expected agreement" where it was the "Agreement by chance", and kappa "measures agreement beyond coincidence" (help page 7); the dotted line of the ROC square is "random guessing" where it was "chance" (the ROC page and help page 11); and help page 10 says "row proportion of N" where it said "row share".

## What changed

1. **the title line 3**: `// EPISTATS - beta ver01` became `// EPISTATS - beta ver02`.
2. **The header's history** (lines 31 to 38): a new entry, round 81's, which says what changed and why.
3. **Line 782**: `CHOOSE(choice, "EpiStats beta ver01 ═════",` became `CHOOSE(choice, "EpiStats beta ver02 ═════",`.
4. **Line 2,560**: `rpY := es_ALine("Agreement by chance pe = " + es_Cm(es_FmtPct(rpPe)), rpY, #000000h);` became `rpY := es_ALine("Expected agreement pe = " + es_Cm(es_FmtPct(rpPe)), rpY, #000000h);`.
5. **Line 4,114**: `TEXTOUT_P("Dotted line = chance: LR+ = LR- = 1.", G1, 6, 172, 1, esGRAY, 308);` became `TEXTOUT_P("Dotted line = random guessing: LR+ = LR- = 1.", G1, 6, 172, 1, esGRAY, 308);`.
6. **Line 5,982**: `{"EpiStats beta ver01",` became `{"EpiStats beta ver02",`.
7. **Line 6,076**: `"Measures agreement beyond chance.",` became `"Measures agreement beyond coincidence.",`.
8. **Line 6,136**: `"Page 6, the mosaic: bar width = row share of",` became `"Page 6, the mosaic: bar width = row proportion",`.
9. **Line 6,137**: `"N, tile height = row %.  Blue = more than",` became `"of N, tile height = row %.  Blue = more than",`.
10. **Line 6,156**: `"(1,1); dotted = chance."});` became `"(1,1); dotted = random guessing."});`.

No other line changed. The file has 6,327 lines (EpiStats_beta_ver01 had 6,319).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For EpiStats: the file is `verify/round81/make_round81.py`'s build of EpiStats_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 6 new lines were measured at their widest, each inside the room of its place, with 91 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_EpiStats_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:40 under the name EpiStats_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/EpiStats_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `EpiStats_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/EpiStats_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of EpiStats off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Expected agreement pe = 100.0%"; "Dotted line = random guessing: LR+ = LR- = 1."; "Measures agreement beyond coincidence.".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): "Dotted line = random guessing: LR+ = LR- = 1."; "(1,1); dotted = random guessing.".
