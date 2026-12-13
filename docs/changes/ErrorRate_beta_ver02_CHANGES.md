# ErrorRate_beta_ver02: changes (13 December 2026)

Round 81 of 13 December 2026. Roger, of the book (12 December 2026, 23:10): "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; and of the programs, whose screens the book's figures show (13 December 2026, 07:40): "Well,change the wording in the programs" and "...and screenshots". So the words that this program puts on the screen are the book's now: "probability" for a chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header: no number, no formula, no key and no layout. Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place.

The page of the sample size says "exact probability" where it said "exact chance", and help pages 2 and 3 say "the probability of a record this good"; on the page of the database trawl, its worked page and help page 7, a "chance match" is a "random match", the word that RMP, the random match probability, already has ("P(at least one random match)", "each profile is a random match with probability RMP").

## What changed

1. **the title line 4**: `// ERRORRATE LAB - beta ver01` became `// ERRORRATE LAB - beta ver02`.
2. **The header's history** (lines 46 to 53): a new entry, round 81's, which says what changed and why.
3. **Line 2,077**: `TEXTOUT_P("exact chance (1 - p)^" + erlCm(erlIStr(erlSmN)) + erlEq(erlCm(erlPctS(erlTail(erlSmN, erlSmP, 0)))), G1, 2, 189, 1, erlMAG, 316);` became `TEXTOUT_P("exact probability (1 - p)^" + erlCm(erlIStr(erlSmN)) + erlEq(erlCm(erlPctS(erlTail(erlSmN, erlSmP, 0)))), G1, 2, 189, 1, erlMAG, 316);`.
4. **Line 2,082**: `TEXTOUT_P("exact chance (BINOMIAL_CDF)" + erlEq(erlCm(erlPctS(erlTail(erlSmN, erlSmP, erlSmK)))), G1, 2, 189, 1, erlMAG, 316);` became `TEXTOUT_P("exact probability (BINOMIAL_CDF)" + erlEq(erlCm(erlPctS(erlTail(erlSmN, erlSmP, erlSmK)))), G1, 2, 189, 1, erlMAG, 316);`.
5. **Line 2,224**: `TEXTOUT_P("P(at least one chance match)" + erlEq(erlCm(erlPctS(twP))), G1, 2, 193, 1, erlBLUE, 316);` became `TEXTOUT_P("P(at least one random match)" + erlEq(erlCm(erlPctS(twP))), G1, 2, 193, 1, erlBLUE, 316);`.
6. **Line 2,225**: `TEXTOUT_P("expected chance matches N " + erlTms + " RMP = " + erlCm(erlFix(erlTN * 10^(-erlTm), 3)), G1, 2, 205, 1, erlMAG, 316);` became `TEXTOUT_P("expected random matches N " + erlTms + " RMP = " + erlCm(erlFix(erlTN * 10^(-erlTm), 3)), G1, 2, 205, 1, erlMAG, 316);`.
7. **Line 2,284**: `erlAdd("in the database, each one matches by chance", erlBLK);` became `erlAdd("in the database, each one is a random match", erlBLK);`.
8. **Line 2,494**: `erlPage("ErrorRate help 2/10: Reading the main plot", {"Blue: the chance of a record this good (k or fewer errors in n) at",` became `erlPage("ErrorRate help 2/10: Reading the main plot", {"Blue: the probability of a record this good (k or fewer errors",`.
9. **Line 2,495**: `"each true rate.",` became `"in n) at each true rate.",`.
10. **Line 2,505**: `erlPage("ErrorRate help 3/10: Reading the main plot (continued)", {"Magenta: the rate under your finger, and the chance of the",` became `erlPage("ErrorRate help 3/10: Reading the main plot (continued)", {"Magenta: the rate under your finger, and the probability of the",`.
11. **Line 2,573**: `"not in the database, each profile matches by chance with",` became `"not in the database, each profile is a random match with",`.
12. **Line 2,575**: `"P(at least one chance match) = 1-(1-RMP)^N.",` became `"P(at least one random match) = 1-(1-RMP)^N.",`.
13. **Line 2,576**: `"Expected chance matches: N " + erlTms + " RMP.  When that is 1, P is 63.2",` became `"Expected random matches: N " + erlTms + " RMP.  When that is 1, P is 63.2",`.

No other line changed. The file has 2,879 lines (ErrorRate_beta_ver01 had 2,871).

## For the book

No menu item, soft key or page moved, and no number on any page changed. A figure of the book that shows one of the changed lines needs a new capture.

## Checks

- `verify/verify_round81_v1.py` (one script for the round's 48 programs; its output is beside it). For ErrorRate: the file is `verify/round81/make_round81.py`'s build of ErrorRate_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/screen_text_v1.py` passes, and no text on a screen says "chance" or "share" (T2); 11 new lines were measured at their widest, each inside the room of its place, with 8 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same boxes, menus and forms, returned the same line and left the same Home variables, once the new words are read back as the old ones (T4).
- `tools/ppl_gate_v1e.py` (`verify/round81/gates/gate_ErrorRate_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 09:49 under the name ErrorRate_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`verify/round81/checked/ErrorRate_beta_ver02_checked.zip`). No page of it was looked at on the Virtual Calculator in this round: its new lines were measured, not seen.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ErrorRate_beta_ver02.hpprgm` on the calculator (the Prime Loader, or the file from `verify/round81/checked/ErrorRate_beta_ver02_checked.zip` with the Connectivity Kit), and take any older copy of ErrorRate off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look at the changed pages (the list above has their lines). For one: "exact probability (1 - p)^100,000 = 99.9999 %"; "exact probability (BINOMIAL_CDF) > 99.9999 %"; "P(at least one random match) > 99.9999 %".

## Unresolved

- Not yet on a G1 or a G2.
