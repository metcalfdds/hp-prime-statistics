# DesignChooser_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Where a question, an answer, a design's page or a help page said that chance decides, puts, picks or forms something, it says that "a random draw" does ("Can a random draw decide who gets the treatment?"); the groups of a true experiment "differ only at random", and "a test weighs the draw"; the key to the diagrams reads "R = at random"; the words for that answer in the line "So far" are "at random"; and an example asks "What proportion of residents fear crime at night?" where it said "What share".

## What changed

1. **the title line 4**: `// DESIGNCHOOSER - beta ver01` became `// DESIGNCHOOSER - beta ver02`.
2. **The header's history** (lines 81 to 93): a new entry, round 81's, which says what changed and why.
3. **Line 351**: `IF qsN == 3 THEN RETURN {"Can chance decide who gets the", "treatment: a coin flip, a random number?"}; END;` became `IF qsN == 3 THEN RETURN {"Can a random draw decide who gets the", "treatment: a coin flip, a random number?"}; END;`.
4. **Line 365**: `{"How common something is, or what people think.", "What share of residents fear crime at night?", 4, "how common"},` became `{"How common something is, or what people think.", "What proportion of residents fear crime at night?", 4, "how common"},`.
5. **Line 374**: `RETURN {{"Yes.  Chance can put each person into a group.", "", 11, "by chance"},` became `RETURN {{"Yes.  A random draw can put each person into a group.", "", 11, "at random"},`.
6. **Line 624**: `TEXTOUT_P("R = by chance,  O = a measurement,  X = the treatment", G1, 12, 89, 1, vqGRAY, 300);` became `TEXTOUT_P("R = at random,  O = a measurement,  X = the treatment", G1, 12, 89, 1, vqGRAY, 300);`.
7. **Line 633**: `vqDl("Chance puts each person into the treatment group or the", 1, vqBLK);` became `vqDl("A random draw puts each person into the treatment group or", 1, vqBLK);`.
8. **Line 634**: `vqDl("comparison group, so the two groups differ only by chance", 2, vqBLK);` became `vqDl("the comparison group, so the two groups differ only at random", 2, vqBLK);`.
9. **Line 637**: `vqDl("doing or chance, and a test weighs chance.  No design is", 5, vqGRN);` became `vqDl("doing or the draw's, and a test weighs the draw.  No design is", 5, vqGRN);`.
10. **Line 643**: `vqDl("A treatment group and a comparison group that chance did", 1, vqBLK);` became `vqDl("A treatment group and a comparison group that a random draw", 1, vqBLK);`.
11. **Line 644**: `vqDl("not form: two cities, two prisons, this year's cases and", 2, vqBLK);` became `vqDl("did not form: two cities, two prisons, this year's cases and", 2, vqBLK);`.
12. **Line 681**: `vqDl("Ask the same questions of a sample of people.  When chance", 1, vqBLK);` became `vqDl("Ask the same questions of a sample of people.  When a random", 1, vqBLK);`.
13. **Line 682**: `vqDl("picks the sample, the sample stands for the whole", 2, vqBLK);` became `vqDl("draw picks the sample, the sample stands for the whole", 2, vqBLK);`.
14. **Line 778**: `TEXTOUT_P("means that chance put each person into a group.", G1, 42, 85, 1, vqBLK, 266);` became `TEXTOUT_P("means that a random draw put each person into a group.", G1, 42, 85, 1, vqBLK, 266);`.
15. **Line 780**: `vqLn("people.  A dashed line between two rows means that chance", 118, vqGRN);` became `vqLn("people.  A dashed line between two rows means that a random", 118, vqGRN);`.
16. **Line 781**: `vqLn("did not form the two groups.", 131, vqGRN);` became `vqLn("draw did not form the two groups.", 131, vqGRN);`.
17. **Line 841**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, vqGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, vqGRAY, 64);`.

No other line changed. The file has 923 lines (DesignChooser_beta_ver01 had 910).

## For the book

The third question reads "Can a random draw decide who gets the treatment: a coin flip, a random number?", its first answer "Yes.  A random draw can put each person into a group.", and that answer's words in the line "So far" are "at random". No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For DesignChooser: the file is `verify/round81/make_round81.py`'s build of DesignChooser_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 14 new lines were measured at their widest, each inside the room of its place, with 4 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_DesignChooser_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:48 under the name DesignChooser_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/DesignChooser_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `DesignChooser_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/DesignChooser_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of DesignChooser off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "R = at random,  O = a measurement,  X = the treatment"; "A random draw puts each person into the treatment group or"; "the comparison group, so the two groups differ only at random".

## Unresolved

- Not yet on a G1 or a G2.
