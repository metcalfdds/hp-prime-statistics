# SampleLab_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

Every lab, the help pages and the opening page say "probability" where "chance" meant one (each unit's probability of being in the sample; the probability of a success), and "a random draw", "at random" and "the random re-runs" where they said that chance picks, decides or makes something.

## What changed

1. **the title line 4**: `// SAMPLELAB - beta ver01` became `// SAMPLELAB - beta ver02`.
2. **The header's history** (lines 92 to 98): a new entry, round 81's, which says what changed and why.
3. **Line 767**: `"Each unit's chance of being in it: " + smpI(smpNs) + "/" + smpI(smpN) + " = " + smpGs(smpNs / smpN) + ".");` became `"Each unit's probability of being in it: " + smpI(smpNs) + "/" + smpI(smpN) + " = " + smpGs(smpNs / smpN) + ".");`.
4. **Line 792**: `smpUnder("Every unit has the same chance, so the counts differ only",` became `smpUnder("Every unit is equally likely to be drawn, so the counts differ only",`.
5. **Line 793**: `"by chance, and less and less, for their size, as samples add up.");` became `"at random, and less and less, for their size, as samples add up.");`.
6. **Line 1,139**: `smpUnder("The real study's difference is one that chance alone makes,",` became `smpUnder("The real study's difference is like those of the random re-runs,",`.
7. **Line 1,175**: `smpUnder("Chance, not a person, chose who got aid, so the groups were",` became `smpUnder("A random draw, not a person, chose who got aid, so the groups",`.
8. **Line 1,176**: `"alike before the aid began, in age and in prior convictions.");` became `"were alike before the aid began, in age and in prior convictions.");`.
9. **Line 1,199**: `smpUnder("Chance decides who gets which treatment, so the groups",` became `smpUnder("A random draw decides who gets which treatment, so the groups",`.
10. **Line 1,200**: `"differ only by chance, in age, in health and in all else.");` became `"differ only at random, in age, in health and in all else.");`.
11. **Line 2,006**: `{"Trials: a whole number from 1 to 1,000", "The chance of a success: from 0 to 1"});` became `{"Trials: a whole number from 1 to 1,000", "The probability of a success: from 0 to 1"});`.
12. **Line 2,030**: `IF paB < 0 OR paB > 1 THEN paS := "p is a chance, from 0 to 1"; END;` became `IF paB < 0 OR paB > 1 THEN paS := "p is a probability, from 0 to 1"; END;`.
13. **Line 2,170**: `smpLn("whole.  SampleLab picks samples by chance, in four labs:", 56, smpBLK);` became `smpLn("whole.  SampleLab picks samples at random, in four labs:", 56, smpBLK);`.
14. **Line 2,174**: `smpLn("4. Synthetic data: numbers made by chance from a model.", 113, smpBLUE);` became `smpLn("4. Synthetic data: random numbers made from a model.", 113, smpBLUE);`.
15. **Line 2,185**: `smpLn("would by hand.  Then every unit has the same chance, n/N,", 69, smpBLK);` became `smpLn("would by hand.  Then every unit has the same probability, n/N,", 69, smpBLK);`.
16. **Line 2,191**: `smpLn("only by chance, and less and less for their size as the", 157, smpMAG);` became `smpLn("only at random, and less and less for their size as the", 157, smpMAG);`.
17. **Line 2,196**: `smpLn("In an experiment, chance decides which subjects get which", 30, smpBLK);` became `smpLn("In an experiment, a random draw decides which subjects get", 30, smpBLK);`.
18. **Line 2,197**: `smpLn("treatment.  Then the groups differ only by chance, in age,", 43, smpBLK);` became `smpLn("which treatment.  Then the groups differ only at random, in age,", 43, smpBLK);`.
19. **Line 2,200**: `smpLn("treatment, or to chance, which a statistical test weighs.", 82, smpBLK);` became `smpLn("treatment, or to the random draw, which a test weighs.", 82, smpBLK);`.
20. **Line 2,219**: `smpLn("study's difference is among those that chance alone makes.", 139, smpBLUE);` became `smpLn("study's difference is among those of the random re-runs.", 139, smpBLUE);`.
21. **Line 2,256**: `smpLn("Synthetic data are made up by chance from a model, as a", 30, smpBLK);` became `smpLn("Synthetic data are made up at random from a model, as a", 30, smpBLK);`.
22. **Line 2,276**: `smpLn("from a RANDOM number looked up in the model's chances.", 113, smpBLUE);` became `smpLn("from a RANDOM number and the model's probabilities.", 113, smpBLUE);`.
23. **Line 2,469**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, smpGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, smpGRAY, 64);`.
24. **Line 2,471**: `TEXTOUT_P("How chance picks a sample, why a sample that chance picks", G1, 14, 56, 1, smpBLK, 292);` became `TEXTOUT_P("How a random draw picks a sample, why a random sample", G1, 14, 56, 1, smpBLK, 292);`.

No other line changed. The file has 2,636 lines (SampleLab_beta_ver01 had 2,629).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For SampleLab: the file is `verify/round81/make_round81.py`'s build of SampleLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 21 new lines were measured at their widest, each inside the room of its place, with 4 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_SampleLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 08:02 under the name SampleLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/SampleLab_beta_ver02_checked.zip`).  It was then run there from the Program Catalog (the highlight on its name, then Run), and its opening page, the box of seed 7 and lab 1 were looked at: the numbers drawn with seed 7 are round 27's, and the page differs from round 27's capture only in the rows of the one sentence that changed (`verify/round81/vc_record.txt`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `SampleLab_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/SampleLab_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of SampleLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "Each unit's probability of being in it: 1,999/2,000 = 0.9995."; "Every unit is equally likely to be drawn, so the counts differ only"; "at random, and less and less, for their size, as samples add up.".

## Unresolved

- Not yet on a G1 or a G2.
- The runs of the same keys did not draw 2 of the changed texts, so they were compared as source only (T1) and measured (T3): "The probability of a success: from 0 to 1"; "p is a probability, from 0 to 1".
