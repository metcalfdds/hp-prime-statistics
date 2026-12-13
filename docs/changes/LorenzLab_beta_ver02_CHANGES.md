# LorenzLab_beta_ver02: changes (13 December 2026)

Round 82 of 13 December 2026. Round 81, the same day, gave the book's words to the screens of the 48 programs of the main set that said "chance" or "share" (Roger, of the book, 12 December 2026: "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; of the programs, 13 December 2026, 07:40: "Well,change the wording in the programs"). Two showcase programs said the same two words, ChaosLab and LorenzLab, and this round changes them in the same way: "probability" for the chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header (its title line, the two lines that name the verify script, and a new entry): no number, no formula, no key and no layout.

The welcome page and help pages 1 and 3 say "a forecast is a probability" and "the proportion of the 20 points" where they said "a chance" and "the share", and the rules have "nothing random in them" where they had "no chance in them".

## What changed

1. **The title line 4**: `// LORENZLAB - beta ver01` became `// LORENZLAB - beta ver02`.
2. **Line 32**: `//   verify_LorenzLab_beta_ver01.py checks every step against Python.` became `//   verify_LorenzLab_beta_ver02.py checks every step against Python.`.
3. **Line 75**: `//   line of the plot); verify_LorenzLab_beta_ver01.py measures the` became `//   line of the plot); verify_LorenzLab_beta_ver02.py measures the`.
4. **The header's history** (lines 115 to 125): a new entry, round 82's, which says what changed and why.
5. **Line 580**: `zxLn("changes. There is no chance anywhere in the rules.", 56, zxBLK);` became `zxLn("changes. Nothing in the rules is random.", 56, zxBLK);`.
6. **Line 607**: `zxPage("LorenzLab help 3/5: A forecast is a chance", zxBLUE, zxWHT);` became `zxPage("LorenzLab help 3/5: A forecast is a probability", zxBLUE, zxWHT);`.
7. **Line 612**: `zxLn("From then on the only honest forecast is a chance: the share of", 87, zxMAG);` became `zxLn("From then on the only honest forecast is a probability: the", 87, zxMAG);`.
8. **Line 613**: `zxLn("the 20 points on each wing. Weather services run many", 100, zxMAG);` became `zxLn("proportion of the 20 points on each wing. Weather services run", 100, zxMAG);`.
9. **Line 614**: `zxLn("forecasts from starts that differ a little, and when 7 in 10 of the", 113, zxMAG);` became `zxLn("many forecasts from starts that differ a little, and when 7 in 10", 113, zxMAG);`.
10. **Line 615**: `zxLn("runs have rain, the forecast is a 70 percent chance of rain.", 126, zxMAG);` became `zxLn("of the runs have rain, the probability of rain is 70 percent.", 126, zxMAG);`.
11. **Line 616**: `zxLn("So chance can come from rules with no chance in them, when a", 144, zxBLUE);` became `zxLn("So probability can come from rules with nothing random in", 144, zxBLUE);`.
12. **Line 617**: `zxLn("small error at the start grows.", 157, zxBLUE);` became `zxLn("them, when a small error at the start grows.", 157, zxBLUE);`.
13. **Line 699**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, zxGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, zxGRAY, 64);`.
14. **Line 700**: `TEXTOUT_P("Three short rules move a point, with no chance in them, and", G1, 14, 38, 1, zxBLK, 292);` became `TEXTOUT_P("Three short rules with nothing random in them move a point,", G1, 14, 38, 1, zxBLK, 292);`.
15. **Line 701**: `TEXTOUT_P("the point draws two wings.", G1, 14, 51, 1, zxBLK, 292);` became `TEXTOUT_P("and the point draws two wings.", G1, 14, 51, 1, zxBLK, 292);`.
16. **Line 704**: `TEXTOUT_P("chance. Tap the picture to start the paths where you touch.", G1, 14, 97, 1, zxBLK, 292);` became `TEXTOUT_P("probability. Tap the picture to start the paths where you touch.", G1, 14, 97, 1, zxBLK, 292);`.

No other line changed. The file has 793 lines (LorenzLab_beta_ver01 had 782). Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place; no paragraph gained or lost a line.

## For the book

Help page 3 is titled "A forecast is a probability" (it was "A forecast is a chance"). No menu item, soft key or page moved, and no number on any page changed. A picture of a changed page needs a new capture.

## Checks

- `verify/verify_round82_v1.py`, which is round 81's check written again for the two showcase programs by `verify/round82/make_verify_round82.py` (its output is beside it: 21 checks, 0 failed). For LorenzLab: the file is `verify/round82/make_round82.py`'s build of LorenzLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); the gate passed, `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/fleet_names_v2.py` finds nothing in `programs/` and `extras/showcase/` together, `tools/screen_text_v1.py` passes, and no text on a screen of any showcase program says "chance" or "share" (T2); 11 new lines were measured at their widest, each inside the room of its place, with 5 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same menus and forms, showed the same soft keys, returned the same line and left the same Home variable, once the new words are read back as the old ones (T4).
- `verify/verify_LorenzLab_beta_ver02.py` (its output is beside it): 43 checks, 0 failed, the checked file included. It was written from beta ver01's script by `verify/round82/make_verify_ver02.py`, which changed the names and the words that the script expects on the screen, so it checks on beta ver02 what round 78 checked on beta ver01: the source, the arithmetic against a replica in Python, whole runs with every key, tap, menu item and refusal, the work of the longest jobs, and the layout.
- The monkey test (`verify/round82/monkey_LorenzLab_beta_ver02.txt`): 1,000 runs of random keys, 1,000 OK. That run allowed 60 seconds for one run of the keys. A first run, with the usual 20 seconds and with other jobs on the same two processors, ended 991 OK and 9 that did not end in time (`monkey_LorenzLab_beta_ver02_first_run.txt`); one of the nine, run again alone with its seed, ended OK in 17 seconds. LorenzLab's longest runs take 16 to 18 seconds on this computer when nothing else runs, so 20 seconds leave them no room.
- `tools/ppl_gate_v1e.py` (`verify/round82/gate_LorenzLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 11:12 under the name LorenzLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`extras/showcase/LorenzLab_beta_ver02_checked.zip`). It was then run there from the Program Catalog (the highlight on its name, then Run), and each changed place was looked at: the opening page, help page 1, help page 3 and the box with the returned line. Every text showed whole (`verify/round82/vc_record_r82.txt`, with the captures in `verify/round82/vc/`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `LorenzLab_beta_ver02.hpprgm` on the calculator (the file from `extras/showcase/LorenzLab_beta_ver02_checked.zip`, with the Connectivity Kit), and take LorenzLab_beta_ver01 off first if it is there, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look: the opening page says "beta ver02" and "Three short rules with nothing random in them move a point,".
4. Look: soft key Help: page 1 says "Nothing in the rules is random.".
5. Look: two pages on: "LorenzLab help 3/5: A forecast is a probability", with "the probability of rain is 70 percent.".

## Unresolved

- Not yet on a G1 or a G2.
- The comments of the file keep their wording, as in round 81, so the header's account of the program still says "chance" and "share" in places.
