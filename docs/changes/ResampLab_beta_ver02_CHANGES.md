# ResampLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Help page 1 asks "how often would random shuffling alone give a difference as big as the one we saw?" where it said "chance alone", and the page on BCa says "proportion = (below + ties/2)/B" and "the normal quantile of the proportion" where it said "share" (ties/2 is half the ties; each paragraph takes as many lines as before).

## What changed

1. **the title line 17**: `// RESAMPLAB - beta ver01  (28 Nov 2026)` became `// RESAMPLAB - beta ver02  (13 Dec 2026)`.
2. **The header's history** (lines 47 to 53): a new entry, round 81's, which says what changed and why.
3. **Line 2,466**: `bpY := rs_Para("share = (below + half the ties)/B = " + rs_Cm(rs_Fmt(rsP0, 4)), bpY, #000000h);` became `bpY := rs_Para("proportion = (below + ties/2)/B = " + rs_Cm(rs_Fmt(rsP0, 4)), bpY, #000000h);`.
4. **Line 2,468**: `bpY := rs_Para("z" + CHAR(8320) + " = the normal quantile of the share = " + rs_Cm(rs_FmtS(rsZ0, 4)) + " (0 = no bias)", bpY, #000000h);` became `bpY := rs_Para("z" + CHAR(8320) + " = the normal quantile of the proportion = " + rs_Cm(rs_FmtS(rsZ0, 4)) + " (0 = no bias)", bpY, #000000h);`.
5. **Line 2,494**: `hpY := rs_Para("A permutation test asks: if the group labels did not matter (" + rsH0 + "), how often would chance alone give a difference as big as the one we saw?", 28, #000000h);` became `hpY := rs_Para("A permutation test asks: if the group labels did not matter (" + rsH0 + "), how often would random shuffling alone give a difference as big as the one we saw?", 28, #000000h);`.
6. **Line 3,001**: `rs_Ln("(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026", 205, rsGRAY);` became `rs_Ln("(C) 2026 Roger D. Metcalf; beta ver02 13 Dec 2026", 205, rsGRAY);`.

No other line changed. The file has 3,081 lines (ResampLab_beta_ver01 had 3,074).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For ResampLab: the file is `verify/round81/make_round81.py`'s build of ResampLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 6 new lines were measured at their widest, each inside the room of its place, with 63 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `verify/round81/reflow_check.py` (output beside it): the paragraphs that ResampLab breaks into lines itself take as many lines and pages in the new file as in the old one.
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_ResampLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:29 under the name ResampLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/ResampLab_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ResampLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/ResampLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of ResampLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "(C) 2026 Roger D. Metcalf; beta ver02 13 Dec 2026"; "did not matter (H₀), how often would random"; "shuffling alone give a difference as big as".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 4 of the changed texts, so they were compared as source only (T1) and measured (T3): "how often would random shuffling alone give a difference as big as the"; "= the normal quantile of the proportion ="; "= the normal quantile of the proportion ="; "proportion = (below + ties/2)/B =".
