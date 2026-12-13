# ChaosLab_beta_ver02: changes (13 December 2026)

Round 82 of 13 December 2026. Round 81, the same day, gave the book's words to the screens of the 48 programs of the main set that said "chance" or "share" (Roger, of the book, 12 December 2026: "I don't like the use of the word "share" instead of "proportion"" and "I don't like the reference to "chances" instead of probability"; of the programs, 13 December 2026, 07:40: "Well,change the wording in the programs"). Two showcase programs said the same two words, ChaosLab and LorenzLab, and this round changes them in the same way: "probability" for the chance of something, a plain statement of what is random where chance did something, and "proportion" for a share. Only text inside quotation marks changed, and the header (its title line, the two lines that name the verify script, and a new entry): no number, no formula, no key and no layout.

The band, the soft key of the page of bars ("Bars" where it was "Shares"), the menu's second item, the welcome page and help pages 1, 3, 4 and 5 say "probability" and "proportion" where they said "chance" and "share", and a corner is "drawn at random" or "chosen at random" where chance picked it.

## What changed

1. **The title line 4**: `// CHAOSLAB - beta ver01` became `// CHAOSLAB - beta ver02`.
2. **Line 32**: `//   verify_ChaosLab_beta_ver01.py checks every move against Python.` became `//   verify_ChaosLab_beta_ver02.py checks every move against Python.`.
3. **Line 105**: `//   verify_ChaosLab_beta_ver01.py checks each of them by counting.` became `//   verify_ChaosLab_beta_ver02.py checks each of them by counting.`.
4. **The header's history** (lines 120 to 131): a new entry, round 82's, which says what changed and why.
5. **Line 582**: `kgBand("No points yet.  Each black line marks a chance.", kgGRAY);` became `kgBand("No points yet.  Each black line marks a probability.", kgGRAY);`.
6. **Line 584**: `kgBand(btP + ".  Bars are shares, and black lines are chances.", kgMAG);` became `kgBand(btP + ".  Bars show proportions; black lines, probabilities.", kgMAG);`.
7. **Line 590**: `kgBand("Move " + kgF(kgN, 0) + ": rule " + kgLt(kgLast) + " of the fern came up.  Its chance was " + kgChT() + ".", kgMAG);` became `kgBand("Move " + kgF(kgN, 0) + ": rule " + kgLt(kgLast) + " of the fern came up.  Its probability was " + kgChT() + ".", kgMAG);`.
8. **Line 592**: `kgBand("Move " + kgF(kgN, 0) + ": corner " + kgLt(kgLast) + " came up.  Its chance was " + kgChT() + ".", kgMAG);` became `kgBand("Move " + kgF(kgN, 0) + ": corner " + kgLt(kgLast) + " came up.  Its probability was " + kgChT() + ".", kgMAG);`.
9. **Line 605**: `kgBand(kgNm() + ": " + btP + ".  Corner A's chance is 1/2.", kgGRAY);` became `kgBand(kgNm() + ": " + btP + ".  Corner A has the probability 1/2.", kgGRAY);`.
10. **Line 615**: `DRAWMENU({"Step", "+1,000", "Rule", IFTE(kgView == 2, "Game", "Shares"), "Help", "Menu"});` became `DRAWMENU({"Step", "+1,000", "Rule", IFTE(kgView == 2, "Game", "Bars"), "Help", "Menu"});`.
11. **Line 873**: `kgNote := "The fern's four moves keep their own chances, so nothing changed.";` became `kgNote := "The fern's moves keep their own probabilities, so nothing changed.";`.
12. **Line 877**: `kgNote := "With no corner twice the chances stay equal, so nothing changed.";` became `kgNote := "With no corner twice, probabilities stay equal, so nothing changed.";`.
13. **Line 900**: `kgLn("Chance alone chooses every corner, and still a pattern appears.", 144, kgBLUE);` became `kgLn("Every corner is chosen at random, and still a pattern appears.", 144, kgBLUE);`.
14. **Line 921**: `kgPage("ChaosLab help 3/5: Chance and the long run", kgBLUE, kgWHT);` became `kgPage("ChaosLab help 3/5: Probability and the long run", kgBLUE, kgWHT);`.
15. **Line 922**: `kgLn("Each corner of the triangle has the chance 1/3. After a few", 30, kgBLK);` became `kgLn("Each corner of the triangle has the probability 1/3. After a few", 30, kgBLK);`.
16. **Line 923**: `kgLn("moves the shares of the three corners are uneven, and after", 43, kgBLK);` became `kgLn("moves the proportions of the three corners are uneven, and", 43, kgBLK);`.
17. **Line 924**: `kgLn("thousands of moves each share is close to 1/3. Soft key Shares", 56, kgBLK);` became `kgLn("after thousands of moves each is close to 1/3. Soft key Bars", 56, kgBLK);`.
18. **Line 925**: `kgLn("shows the shares as bars, with a black line at each chance.", 69, kgBLK);` became `kgLn("shows the proportions as bars, with a line at each probability.", 69, kgBLK);`.
19. **Line 926**: `kgLn("Menu, Chances: load corner A gives corner A the chance 1/2.", 87, kgMAG);` became `kgLn("Menu, Probabilities: load corner A gives A the probability 1/2.", 87, kgMAG);`.
20. **Line 928**: `kgLn("the points. Chance decides how often a place is visited, and the", 113, kgMAG);` became `kgLn("the points. A random draw decides how often a place is visited,", 113, kgMAG);`.
21. **Line 929**: `kgLn("rule decides which places can be visited.", 126, kgMAG);` became `kgLn("and the rule decides which places can be visited.", 126, kgMAG);`.
22. **Line 941**: `kgLn("The chances are 0.01, 0.85, 0.07 and 0.07. The move with the", 87, kgGRN);` became `kgLn("The probabilities are 0.01, 0.85, 0.07 and 0.07. The move with", 87, kgGRN);`.
23. **Line 942**: `kgLn("chance 0.85 covers most of the fern, so it gets most of the", 100, kgGRN);` became `kgLn("probability 0.85 covers most of the fern, so it gets most of the", 100, kgGRN);`.
24. **Line 943**: `kgLn("points. With equal chances, a quarter of the points would land", 113, kgGRN);` became `kgLn("points. With equal probabilities, a quarter of the points would", 113, kgGRN);`.
25. **Line 944**: `kgLn("on the stem, and the rest of the fern would be thin.", 126, kgGRN);` became `kgLn("land on the stem, and the rest of the fern would be thin.", 126, kgGRN);`.
26. **Line 954**: `kgLn("A corner is drawn with RANDINT when the chances are equal,", 74, kgMAG);` became `kgLn("A corner is drawn with RANDINT when the probabilities are", 74, kgMAG);`.
27. **Line 955**: `kgLn("and with RANDOM and the summed chances when they are not.", 87, kgMAG);` became `kgLn("equal, and with RANDOM and their running sums when not.", 87, kgMAG);`.
28. **Line 972**: `CHOOSE(muI, "ChaosLab", {"Clear the points", IFTE(kgLoad == 1, "Chances: make them equal", "Chances: load corner A"),` became `CHOOSE(muI, "ChaosLab", {"Clear the points", IFTE(kgLoad == 1, "Probabilities: make equal", "Probabilities: load corner A"),`.
29. **Line 1,019**: `TEXTOUT_P("beta ver01", G1, 244, 14, 1, kgGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, kgGRAY, 64);`.
30. **Line 1,020**: `TEXTOUT_P("A point jumps toward a corner that chance picks, again and", G1, 14, 38, 1, kgBLK, 292);` became `TEXTOUT_P("A point jumps toward a corner drawn at random, again and", G1, 14, 38, 1, kgBLK, 292);`.
31. **Line 1,022**: `TEXTOUT_P("Chance alone chooses each corner, and still a pattern appears.", G1, 14, 71, 1, kgBLK, 292);` became `TEXTOUT_P("Each corner is chosen at random, and still a pattern appears.", G1, 14, 71, 1, kgBLK, 292);`.

No other line changed. The file has 1,088 lines (ChaosLab_beta_ver01 had 1,076). Where a line grew, the words at its end moved to the next line, so that every line stays inside the room of its place; no paragraph gained or lost a line.

## For the book

The fourth soft key of the game's page reads "Bars" (it was "Shares"); on the page of bars it reads "Game", as before. The menu's second item reads "Probabilities: load corner A", and "Probabilities: make equal" once corner A is loaded (they were "Chances: load corner A" and "Chances: make them equal"), in the same place. Help page 3 is titled "Probability and the long run". No menu item, soft key or page moved, and no number on any page changed. A picture of a changed page needs a new capture.

## Checks

- `verify/verify_round82_v1.py`, which is round 81's check written again for the two showcase programs by `verify/round82/make_verify_round82.py` (its output is beside it: 21 checks, 0 failed). For ChaosLab: the file is `verify/round82/make_round82.py`'s build of ChaosLab_beta_ver01 as main had it, read back it is that file, and every line that differs has the same code once the text inside its quotation marks is blanked or is a comment of the header (T1); the gate passed, `tools/case_scan_v3.py` says of the new file what it says of the old one, `tools/fleet_names_v2.py` finds nothing in `programs/` and `extras/showcase/` together, `tools/screen_text_v1.py` passes, and no text on a screen of any showcase program says "chance" or "share" (T2); 24 new lines were measured at their widest, each inside the room of its place, with 4 pixels left at the least (T3); and 40 runs of the same random keys on the old file and on the new one drew the same texts at the same places, opened the same menus and forms, showed the same soft keys, returned the same line and left the same Home variable, once the new words are read back as the old ones (T4).
- `verify/verify_ChaosLab_beta_ver02.py` (its output is beside it): 48 checks, 0 failed, the checked file included. It was written from beta ver01's script by `verify/round82/make_verify_ver02.py`, which changed the names and the words that the script expects on the screen, so it checks on beta ver02 what round 77 checked on beta ver01: the source, the arithmetic against a replica in Python, whole runs with every key, tap, menu item and refusal, the work of the longest jobs, and the layout.
- The monkey test (`verify/round82/monkey_ChaosLab_beta_ver02.txt`): 1,000 runs of random keys, 1,000 OK.
- `tools/ppl_gate_v1e.py` (`verify/round82/gate_ChaosLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 11:11 under the name ChaosLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`extras/showcase/ChaosLab_beta_ver02_checked.zip`). It was then run there from the Program Catalog (the highlight on its name, then Run), and each changed place was looked at: the opening page; the band after Step ("Move 1: corner A came up.  Its probability was 1/3."); the soft key "Bars" and the page of bars ("1,001 points.  Bars show proportions; black lines, probabilities."); the menu with "Probabilities: load corner A" and, after loading, "Probabilities: make equal"; the band with corner A loaded ("Triangle: 1,000 points.  Corner A has the probability 1/2."); a step of the fern ("Its probability was 0.85."); the two refusals of the loading, by the fern and by the square with no corner twice; help pages 1, 3, 4 and 5; and the box with the returned line. Every text showed whole (`verify/round82/vc_record_r82.txt`, with the captures in `verify/round82/vc/`).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ChaosLab_beta_ver02.hpprgm` on the calculator (the file from `extras/showcase/ChaosLab_beta_ver02_checked.zip`, with the Connectivity Kit), and take ChaosLab_beta_ver01 off first if it is there, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Look: the opening page says "beta ver02" and "A point jumps toward a corner drawn at random, again and".
4. Look: soft key Step: the band says "Move 1: corner ... came up.  Its probability was 1/3.".
5. Look: soft key +1,000, then soft key Bars: the band says "1,001 points.  Bars show proportions; black lines, probabilities.", and the fourth soft key reads "Game".
6. Look: soft key Menu: the second item reads "Probabilities: load corner A".
7. Look: soft key Help, to page 3: "ChaosLab help 3/5: Probability and the long run".

## Unresolved

- Not yet on a G1 or a G2.
- The comments of the file keep their wording, as in round 81, so the header's account of the program still says "chance" and "share" in places.
- **Seen on the page of bars, and not a matter of words:** a bar's percent stands 13 pixels above the top of its bar, and the black line at the corner's probability is drawn after it, so when a bar ends a little under its black line the line runs through the percent. On the tour the third bar stood at 31.5%, under its line at 33.3%, and the line cut through "31.5%" (`verify/round82/vc/chaos_bars.png`). The code of that page is beta ver01's, line for line, so beta ver01 does the same. Mending it moves a label, which is a change of layout and not of words, so it is left for the next version, with its own checks.
