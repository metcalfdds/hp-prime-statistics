# Norm3 beta ver09 on the Virtual Calculator (29 December 2026)

HP Prime Virtual Calculator 2.4.2 (revision 15751) on Windows, driven by a script that presses the keys and photographs the screen. Two calculators, each cleared to a factory-clean one before the file went on, with no other program of the book.

## Pass 1: Check, and nothing else

| File | Check says | Built | Written back |
|---|---|---|---|
| Norm3_beta_ver09 | No errors in the program | 135,356 bytes | 137,540 bytes |

The calculator was closed after Check, and the file it wrote back is the one in starter pack v58 (`checked_sha256.txt`). Its source is the repository's text, character for character, and it holds the calculator's compiled block.

## Pass 2: the page in use

| Step | What the screen showed | Picture in `calculator/` |
|---|---|---|
| Check | No errors in the program | `check_norm3.png` (from pass 1) |
| `Norm3(100,15,115)` typed in Home | the call as typed | `norm3_1_typed.png` |
| Enter | the warning in a message box, in two rows | `norm3_2_box.png` |
| Enter | the picture: P(X ≤ x₀) = 0.8413, P(X > x₀) = 0.1587, light blue up to x₀ and light red above it | `norm3_3_picture.png` |
| Enter | the menu | `norm3_4_menu.png` |
| 1 | the first page of Help: "Light red shows the proportion of scores above x₀." is the first of its nine lines, and the lines 2, 4 and 9 say "proportion" | `norm3_5_help_first_page.png` |
| Enter, three times | Help 1/2, Help 2/2, the picture again | |
| the + key, three times | x₀ goes to 118, 121 and 124; P(X ≤ x₀) = 0.9452 | `norm3_6_x0_124.png` |
| Enter, 1 | the first page of Help again, the same dot for dot | `norm3_7_help_first_page_again.png` |
| back to the picture, Esc | Home, with "Norm3: N(100.000, 15.000), P(X ≤ 124.00) = 0.94..." | `norm3_8_home_after.png` |

`read_pictures.py` measures the photographs (`read_pictures_output.txt`: 6 checks, 0 failed). The four new lines end at dots 281, 234, 267 and 290, each one dot from where the PC runner's letter widths put it, and the page's frame is at 315. Beside round 142's photograph of beta ver08 the page differs in the rows of those four lines and nowhere else. The area above x₀ is RGB(255, 235, 235) and the area at or below it RGB(170, 205, 255).

## An earlier run, and presses that did not arrive

The same steps were run twice earlier that day, and the pages of Help a third time, on a first text of beta ver09, which had "Light red" but still "share"; no file or picture of it is kept here. In those runs the calculator did not take some of the script's presses. Three quick presses of + (0.3 seconds apart) moved x₀ two steps, and on the last page of Help one Enter and one Esc were not taken in one run, and one Enter in another. Each time the next press worked and the program went on as it should. In the run described above, with a pause after each press, all of them arrived. The script's keys are messages sent to the calculator's window, and such a key has been lost now and then with other programs too. The lines of Norm3 that wait for a key are the same in beta ver08 and beta ver09. Whether a finger on a real key can be missed in the same way was not tested.

The file of pass 2 was thrown away. **Nothing was run on a G1, a G2, an iPhone or an iPad.**
