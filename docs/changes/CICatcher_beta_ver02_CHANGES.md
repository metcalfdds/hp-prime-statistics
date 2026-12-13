# CICatcher_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Help pages 1, 2, 5 and 6 say "the proportion of intervals the METHOD catches", "the proportion caught", "the proportion of samples" and "the true proportion" where they said "share", and the two wrong readings of an interval say "a 95 % probability that" where they said "a 95 % chance"; where a line grew, its last words moved to the next line.

## What changed

1. **the title line 4**: `// CICATCHER - beta ver01` became `// CICATCHER - beta ver02`.
2. **The header's history** (lines 46 to 53): a new entry, round 81's, which says what changed and why.
3. **Line 2,209**: `"The 95 % is the share of intervals the METHOD catches in the",` became `"The 95 % is the proportion of intervals the METHOD catches in",`.
4. **Line 2,210**: `"long run, not a property of any one interval. Keep adding",` became `"the long run, not a property of any one interval. Keep adding",`.
5. **Line 2,216**: `"the truth 95 % of the time -- not 'a 95 % chance " + cqMuS + " is in",` became `"the truth 95 % of the time -- not 'a 95 % probability that " + cqMuS + " is",`.
6. **Line 2,217**: `"THIS interval'."},` became `"in THIS interval'."},`.
7. **Line 2,222**: `"value, so EVERY line grows, red lines turn blue and the share",` became `"value, so EVERY line grows, red lines turn blue and the",`.
8. **Line 2,223**: `"caught rises. 99 % catches more, but its longer lines give a less",` became `"proportion caught rises. 99 % catches more, but its longer lines",`.
9. **Line 2,224**: `"precise answer.",` became `"give a less precise answer.",`.
10. **Line 2,282**: `"The level is the share of samples whose line holds its 90 %:",` became `"The level is the proportion of samples whose line holds its",`.
11. **Line 2,283**: `"the 'all' rate at the top settles near it.",` became `"90 %: the 'all' rate at the top settles near it.",`.
12. **Line 2,298**: `"RIGHT: 'We are 95 % confident the true share",` became `"RIGHT: 'We are 95 % confident the true proportion",`.
13. **Line 2,301**: `"WRONG: 'There is a 95 % chance the true share",` became `"WRONG: 'There is a 95 % probability that the true",`.
14. **Line 2,302**: `"is in this interval.' The share is fixed;",` became `"proportion is in this interval.' The proportion is fixed;",`.

No other line changed. The file has 2,511 lines (CICatcher_beta_ver01 had 2,503).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For CICatcher: the file is `verify/round81/make_round81.py`'s build of CICatcher_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 12 new lines were measured at their widest, each inside the room of its place, with 3 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_CICatcher_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:39 under the name CICatcher_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/CICatcher_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `CICatcher_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/CICatcher_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of CICatcher off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "The 95 % is the proportion of intervals the METHOD catches in"; "the long run, not a property of any one interval. Keep adding"; "the truth 95 % of the time -- not 'a 95 % probability that μ is".

## Unresolved

- Not yet on a G1 or a G2.
