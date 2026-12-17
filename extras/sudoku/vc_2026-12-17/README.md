# Sudoku beta ver01 on the Virtual Calculator, 17 December 2026: six games for My games

Roger, 17 December 2026, 07:43: "Ok please do that", of a fuller My games screen for Figure D.3 of the book's Volume I (Draft 201 v20, Appendix D, "Just for Fun: Sudoku") and for the website's Sudoku page. HP's Virtual Calculator 2.4.2 (build 2026-09-09) under Wine in a cloud workspace (`tools/vc_cloud_v2/`), driven by `play_sudoku_vc.py` (beside this file) with `tools/vc_cloud_v2/vcdrive.py`. The program was `Bonus (optional)/Sudoku_beta_ver01.hpprgm` of starter pack v42, the checked file, copied into the calculator's folder of a calculator set up that morning. The captures are the calculator's 320 × 240 screen, enlarged three times.

The script ran Sudoku from the Program Catalog, began each puzzle with item 1 to 4 of the first menu or with New, and tapped Hint (soft key 3) until Sudoku's "Solved!" box stood on the screen: two taps for each empty square, the first to show the reason and the second to fill in the digit. Sudoku's own clock timed each game while the board was on the screen, and the "Solved!" box kept each one in My games.

| Game | Level | Clues | Taps of Hint | Sudoku's time | Capture |
|---|---|---:|---:|---:|---|
| 1 | Easy | 38 | 86 | 2:14 | `g1_solved.png` |
| 2 | Medium | 30 | 102 | 2:39 | `g2_solved.png` |
| 3 | Hard | 28 | 106 | 2:45 | `g3_solved.png` |
| 4 | Expert | 26 | 110 | 2:52 | `g4_solved.png` |
| 5 | Medium | 30 | 102 | 2:39 | `g5_solved.png` |
| 6 | Easy | 38 | 86 | 2:14 | `g6_solved.png` |

Each "Solved!" box says "Hints" with half the taps (43, 51, 53, 55, 51, 43) and "Checks 0", and "Kept as game 1 of My games" to "game 6". Every empty square took 3.1 seconds in every game, so each game's time depended only on how many squares it had to fill, and games 5 and 6, which had as many clues as games 2 and 1, took the same times.

`my_games_6.png` is My games after the six games: "n = 6", "r = −1.00", the four dots (the two Easy games make one dot, and so do the two Medium games), the line, the counts by level (Easy 2, Medium 2, Hard 1, Expert 1, Typed 0) and the medians (Easy 2.2, Medium 2.7, Hard 2.8, Expert 2.9). Worked out again from the six times (2.23, 2.65, 2.75, 2.87, 2.65 and 2.23 minutes, as Sudoku keeps them, against 38, 30, 28, 26, 30 and 38 clues), r is −0.99985, and the line is minutes = 4.235 − 0.0528 × clues. It is Figure D.3 of the book's Volume I from Draft 201 v20, and Figure 3 of the website's Sudoku page.

The run took two tries: the first stopped in the Program Catalog, where `vcdrive.run_program` read the highlight of a list of two rows (Function (App) and Sudoku_beta_ver01) at the wrong row and moved it back and forth, so `play_sudoku_vc.py` puts the highlight on Sudoku's row by its color and then taps Run. The calculator was left by Calculator > Exit (its own Sudoku file now holds these six games, so it is not the checked file). `play_log.txt` is the script's log.
