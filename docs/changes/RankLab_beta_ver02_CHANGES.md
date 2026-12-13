# RankLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The runs test's results say "as many runs as a random order gives" where they said "as chance gives", and its help page 7 says that with too many runs "the two kinds alternate too often to be random"; help page 3 says "with probability 1/2"; and help page 8 says that a p-value is "not the probability that H0 is true" where it said "not the chance".  ("Tied values share the average of the ranks" has the verb and stays.)

## What changed

1. **the title line 17**: `// RANKLAB - beta ver01  (28 Nov 2026)` became `// RANKLAB - beta ver02  (13 Dec 2026)`.
2. **The header's history** (lines 68 to 75): a new entry, round 81's, which says what changed and why.
3. **Line 3,334**: `IF psT == 1 THEN rk_Ln(7, "Runs / mean = 1.00 (as many runs as chance gives)", #000000h); END;` became `IF psT == 1 THEN rk_Ln(7, "Runs / mean = 1.00 (as many runs as a random order gives)", #000000h); END;`.
4. **Line 4,908**: `"sign is + or - with chance 1/2, 2^n patterns;",` became `"sign is + or - with probability 1/2, 2^n patterns;",`.
5. **Line 4,974**: `"*TOO MANY runs: the two kinds alternate more than chance does.",` became `"*TOO MANY runs: the two kinds alternate too often to be random.",`.
6. **Line 4,988**: `"*A p-value is P(a statistic this extreme | " + rkH0 + "), not the chance that",` became `"*A p-value is P(a statistic this extreme | " + rkH0 + "), not the probability",`.
7. **Line 4,989**: `"*" + rkH0 + " is true.  p " + rkGE + " 0.05 means no evidence of a difference; it is not",` became `"*that " + rkH0 + " is true.  p " + rkGE + " 0.05 means no evidence of a difference; it is",`.
8. **Line 4,990**: `"*proof that there is none.",` became `"*not proof that there is none.",`.
9. **Line 5,038**: `TEXTOUT_P("RankLab - rank tests, beta ver01", G1, 8, 4, 3, #FFFFFFh, 304);` became `TEXTOUT_P("RankLab - rank tests, beta ver02", G1, 8, 4, 3, #FFFFFFh, 304);`.

No other line changed. The file has 5,122 lines (RankLab_beta_ver01 had 5,114).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For RankLab: the file is `verify/round81/make_round81.py`'s build of RankLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" but for the texts that stay (the verb "to share", or the name of the magazine *Chance*) (T2); 6 new lines were measured at their widest, each inside the room of its place, with 6 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_RankLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:44 under the name RankLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/RankLab_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `RankLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/RankLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of RankLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Runs / mean = 1.00 (as many runs as a random order gives)"; "sign is + or - with probability 1/2, 2^n patterns;"; "TOO MANY runs: the two kinds alternate too often to be random.".

## Unresolved

- Not yet on a G1 or a G2.
