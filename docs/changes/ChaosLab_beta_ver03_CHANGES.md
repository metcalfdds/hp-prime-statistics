# ChaosLab_beta_ver03: changes (13 December 2026)

Round 83 of 13 December 2026. On ChaosLab's page of bars, a bar's percent now keeps clear of the black line at its corner's probability.

## Why

The page of bars shows, for each corner, a bar as tall as the proportion of the moves that went toward that corner, with the percent written above the bar, and a black line at the corner's probability. Round 82's tour on the Virtual Calculator, which looked at the new words of beta ver02, showed a fault that has nothing to do with words: the third bar stood at 31.5%, a little under its black line at 33.3%, and the line ran through "31.5%" (`verify/round82/vc/chaos_bars.png`).

The page drew each percent 13 pixels above the top of its bar and drew the black line afterwards, 2 pixels thick. On that capture a percent drawn at y has its ink in the 8 rows from y to y + 7. So the line met the percent whenever a bar ended 6 to 14 pixels under its line, and that happens often in the first few thousand moves: at 1,000 moves on the triangle, to about one bar in seven. The code of the page was beta ver01's, line for line, so beta ver01 and beta ver02 both did this. Roger's standing rule for a fault that is found: "FIX IT".

## What changed

1. **The title line 4**: `// CHAOSLAB - beta ver02` became `// CHAOSLAB - beta ver03`, and the header's two lines that name the verify script name `verify_ChaosLab_beta_ver03.py`.
2. **The header's history**: a new entry, which says what changed and why.
3. **The second LOCAL line of `kgShares`**: `LOCAL shY, shV;` became `LOCAL shY, shV, shP, shL;`.
4. **Lines 688 to 690 of `kgShares`**, before the statement that draws a bar's percent: `shP := 190 - ROUND(150 * kgPr(shK) / shT, 0);` (the row of the black line), `shL := shY;` (the top of the bar), and `IF shY > shP + 2 AND shY < shP + 17 THEN shL := shP + 2; END;`. The percent is then drawn at `shL - 13` where it was drawn at `shY - 13`. So when a bar ends 3 to 16 pixels under its black line, the percent is drawn 11 pixels above the line, and its ink ends 3 rows above the line. In every other case the percent stands where it stood, 13 pixels above the top of its bar.
5. **The opening page**: "beta ver03".

No other line changed: no word, no number and no key. The file has 1,103 lines (ChaosLab_beta_ver02 had 1,088).

## Checks

- `verify/verify_ChaosLab_beta_ver03.py` (its output is beside it): 52 checks, 0 failed, the checked file included. It was written from beta ver02's script by `verify/round83/make_verify_ver03.py`, with a part L new:
  - L1: read back, beta ver03 is beta ver02, and outside the comments three places differ, the ones listed above.
  - L2: the page of bars was drawn in the PC harness for every proportion of the first bar from 0 to 100% in 600 steps, on the triangle, the triangle with corner A loaded, the square, the carpet's 8 corners and the fern's 4 moves, 13,222 bars in all. The ink of every percent keeps at least 2 rows clear of its black line and ends above the top of its own bar.
  - L3: 4,049 of those bars end 3 to 16 pixels under their line and have the percent above the line; the other 9,173 have it where beta ver02 drew it; and but for the lifted percents, the two versions put every percent, line and bar at the same place.
  - L4: beta ver02, run through the same sweep, has the black line through the percent in 2,601 of its bars, each of which ends 6 to 14 pixels under its line.
- The monkey test (`verify/round83/monkey_ChaosLab_beta_ver03.txt`): 1,000 runs of random keys, 1,000 OK.
- `tools/ppl_gate_v1e.py` (`verify/round83/gate_ChaosLab_beta_ver03.txt`): PASS, the kit's lint 0 errors; `tools/case_scan_v3.py --strict` finds nothing, and `tools/fleet_names_v2.py` finds nothing in `programs/` and `extras/showcase/` together.
- The five other showcase scripts were run again, because each reads the other programs' names: LorenzLab 43, FieldLab 53, TrussLab 41, MandelLab 48 and SpatterLab 55 checks, 0 failed.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 13 December 2026: Program Catalog, Edit, Check at 12:05 under the name ChaosLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`extras/showcase/ChaosLab_beta_ver03_checked.zip`). The program was then run from the Program Catalog (the highlight on its name, then Run), and the page of bars was captured 7 times: the triangle at 1,000, 2,000 and 3,000 points, the square at 1,000 and 2,000, the fern at 1,000, and the triangle with corner A loaded at 1,000. `verify/round83/read_bars.py` read the 24 bars of those captures pixel by pixel (`read_bars_output.txt`): 6 of them end 3 to 16 pixels under their line and have the percent above the line, and no black line comes within 2 rows of a percent. The same reading of round 82's capture of beta ver02 finds the line against the percent of its third bar.

## For the book

No word and no key changed. A picture of the page of bars taken from beta ver01 or beta ver02 may show a black line through a percent; a new capture from beta ver03 does not.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute or two:

1. Put `ChaosLab_beta_ver03.hpprgm` on the calculator (the file from `extras/showcase/ChaosLab_beta_ver03_checked.zip`, with the Connectivity Kit), and take any older copy of ChaosLab off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run. The opening page says "beta ver03".
3. Press a key, then soft key +1,000, then soft key Bars. Look at the three percents: none has a black line through it. A bar that ends a little under its line has its percent above the line.
4. Soft key +1,000 a few more times; look again each time.

## Unresolved

- Not yet on a G1 or a G2.
- With 8 corners (the carpet) the percents of neighboring bars stand close together, as they did before: a percent is about 30 pixels wide and the bars are about 34 pixels apart.
