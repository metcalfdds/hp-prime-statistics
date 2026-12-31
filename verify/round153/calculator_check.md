# CICatcher beta ver10 on the Virtual Calculator (31 December 2026)

HP Prime Virtual Calculator 2.4.2 on Windows, driven by a script that presses the keys, taps the screen, and photographs it. Two calculators, each cleared to a factory-clean one before the file went on, with no other program of the book.

## Pass 1: Check, and nothing else

| File | Check says | Built | Written back |
|---|---|---|---|
| CICatcher_beta_ver10 | No errors in the program | 225,004 bytes | 241,164 bytes |

The calculator was closed after Check, and the file that it wrote back is the one in starter pack v61 (`checked_sha256.txt`). Its source is the repository's text, character for character, and it holds the calculator's compiled block. The photograph is `calculator/check.png`.

## Pass 2: every screen whose words changed

The program was started from the Program Catalog on the second calculator and taken through 201 steps, with 49 photographs. The 22 that show a changed text are in `calculator/`.

| Step | What the screen showed | Picture in `calculator/` |
|---|---|---|
| Run | the first screen: "beta ver10", the question, and the line "Teaching aid only. Not validated for clinical, forensic, or legal use." | `01_first_screen.png` |
| A mean with t, the example numbers | "No intervals yet. Tap +1, +10, or +50 to draw samples.", and under the chart "Batting average: in the long run, about 95 hits (blue) in 100." | `02_t_no_line_yet.png` |
| +50 | the header "hits: 47 of 50 (94.0 %)," and "all 50: 94.0 %"; 47 blue lines and 3 red ones | `03_t_50_lines.png` |
| A tap on a blue line | "mean 104.8, SD 13.0: 95.5 to 114.2, a hit" | `04_t_picked_line_a_hit.png` |
| A tap on a red line | "mean 87.0, SD 15.4: 76.0 to 98.0, missed by 2.0" | `05_t_picked_line_a_miss.png` |
| The level dragged to 99.9 % | "Batting average: in the long run, about 999 hits (blue) in 1,000." | `06_t_level_999.png` |
| Menu, Help, and Enter from page to page | the pages 1/8 to 6/8 with their new lines: "batting average", "captured the true value", "a hit or a miss" | `07_help_1.png` to `12_help_6.png` |
| A tolerance interval, +50 | the header "47 of 50 hold it (94.0 %),", which did not change, and "Batting average: about 95 hits in 100. A hit holds 90 % or more." | `13_tolerance_50_lines.png` |
| A tap on a line | "mean 98.2, SD 15.8: 53.1 to 143.3, holds 99.7 %", which did not change | `14_tolerance_picked_line.png` |
| The level at 99.9 % | "Batting average: about 999 hits in 1,000. A hit holds 90 % or more." | `15_tolerance_level_999.png` |
| Wald, at 95 % and at 99.9 % | "Target batting average: 95 hits in 100, but Wald often falls short.", and the same with "999 hits in 1,000" | `16_wald_50_lines.png`, `17_wald_level_999.png` |
| Wilson, at 95 % and at 99.9 % | "Batting average: about 95 hits in 100, averaged over every p.", and the same with "999 hits in 1,000" | `18_wilson_50_lines.png`, `19_wilson_level_999.png` |
| Exact, at 95 % and at 99.9 % | "Batting average: at least 95 hits (blue) in 100, whatever p is.", and the same with "999 hits in 1,000" | `20_exact_50_lines.png`, `21_exact_level_999.png` |
| A new run with t, +50, and then Quit from the menu | the Program Catalog's box, in five rows: the program's name, then "CICatcher: 47 of 50 lines / were hits (94.0 %) at 95 %, / t, μ = 100, σ = 15, n = 10; / see CQ_COVER" | `22_returned_to_the_catalog.png` |

`read_pictures.py` measures the photographs (`read_pictures_output.txt`: 7 checks, 0 failed). Each of the eleven lines under the chart ends one dot left of where the PC runner's letter widths put it, and the longest ends at dot 309 of a room that ends at dot 317. The 76 lines of the six pages of Help end within one dot of the PC runner's places, none past dot 307, and the page's frame is at dot 315. No line of those pages is one word alone, and the last row of the box has two words.

None of the 49 photographs has the word "Promise", "caught", or "catch". In the PC runner, 308 sessions with the same keys in beta ver09 and in beta ver10 show none of the three, and not "truth", on any of the 2,664 screens of beta ver10 (`same_keys_output.txt`).

## An earlier text of the same day

The first text of beta ver10 gave back "47 of 50 were hits". It was Checked and taken through the same steps, and its box in the Program Catalog had `CQ_COVER"` alone on its last row. The sentence became "47 of 50 lines were hits", and both passes were run again on the file that is here. No file and no picture of the first text is kept.

## Presses that were sent twice

The script sends a key as a message to the calculator's window, and it sends a key again when the screen has not changed four seconds after the press. In pass 2 it did that three times. It does not record at which steps. Every photograph shows the screen that its step should give, so the photographs show no press that arrived twice. Whether a finger on a real key can be missed in the same way was not tested.

The file of pass 2 was thrown away. **Nothing was run on a G1, a G2, an iPhone, or an iPad.**
