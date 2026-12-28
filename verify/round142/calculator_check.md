# Round 142 on the Virtual Calculator (28 December 2026)

HP Prime Virtual Calculator for Windows 2.4.2, software revision 15751. Three calculators side by side, each made factory-clean before each pass, each with one program alone. Keys and taps were sent by script, and every screen was photographed (`calculator/`, each picture the 320 x 240 screen at twice its size). `read_pictures.py` measures the pictures (`read_pictures_output.txt`: 9 checks, 0 failed). **Not tried on a G1 or a G2.**

## Pass 1: Check, and nothing run (the files of the downloads)

| Program | Check says | File built | File the calculator wrote back |
|---|---|---|---|
| Norm3_beta_ver08 | No errors in the program | 134,050 bytes | 136,234 bytes |
| EpiStats_beta_ver11 | No errors in the program | 648,250 bytes | 677,198 bytes |
| AnovaLab_beta_ver12 | No errors in the program | 451,900 bytes | 493,500 bytes |

The calculator was closed after Check, and the file it wrote back, which holds the compiled program, is the one in starter pack v55 and in the Prime Loader v3z (`checked_sha256.txt`). `calculator/check_three_programs.png` shows the three verdicts.

## Pass 2: the programs run (these files were thrown away)

Each program was Checked again on a clean calculator and then used.

### Norm3 beta ver08

| Step | What the screen showed | Picture |
|---|---|---|
| In Home, `Norm3(100,15,115)` typed | The line as typed | `norm3_1_typed.png` |
| Enter | A message box over Home: "Teaching aid only. Not validated" / "for clinical, forensic or legal use.", with OK | `norm3_2_box.png` |
| Enter | The picture: μ = 100.000, σ = 15.000, x₀ = 115.00, z = 1.00, P(X ≤ x₀) = 0.8413, P(X > x₀) = 0.1587 | `norm3_3_picture.png` |
| Enter | The menu: Help: touch and keys, Next view, Fit the window to the bell, Quit | `norm3_4_menu.png` |
| 1 | "Help: reading the result" with the nine new lines and "Any key or tap = Help pages" | `norm3_5_help_first_page.png` |
| Enter, Enter, Enter | Help 1/2, Help 2/2, and the picture again, unchanged | |
| + three times | x₀ = 124.00, z = 1.60, P(X ≤ x₀) = 0.9452, P(X > x₀) = 0.0548 | `norm3_6_x0_124.png` |
| Enter, 1 | The same first page of Help, dot for dot | `norm3_7_help_first_page_again.png` |
| Enter three times, Esc | Home, with the sentence that comes back: "Norm3: N(100.000, 15.000), P(X ≤ 124.00) = 0.9..." | `norm3_8_home_after.png` |

The box came once, before the first picture, and not again in the session.

**The page against its picture.** The page says "Red shows the share of scores above x₀. Blue shows the share at or below x₀." In the picture the area at or below x₀ is light blue (170, 205, 255) and the area above it is light red (255, 235, 235), with a red line at x₀; the two boxes at the top that hold P(X ≤ x₀) and P(X > x₀) are filled with the same two colours, the first in a blue frame and the second in a red one. Page 1/2 of Help says "Blue = P(X ≤ x₀), light red = P(X > x₀)." The page's third line, "In the opening example, x₀ is 115.", stays as it is when x₀ has been moved to 124: it speaks of the opening example.

**The widths of the page's lines**, measured on the picture (`read_pictures_output.txt`): the nine lines end between dot 193 and dot 260 of the 320; the frame of the page is at dot 315. Each ends within one dot of where the PC runner's letter widths put it.

### EpiStats beta ver11

| Step | What the screen showed | Picture |
|---|---|---|
| In Home, `EpiStats2x2(20,80,10,90)` typed | The line as typed | `epistats_1_typed.png` |
| Enter | The same message box, dot for dot, as Norm3's | `epistats_2_box.png` |
| Enter | Page 1 of 7, "THREE READINGS": a = 20, b = 80, c = 10, d = 90; RR = 2.000 (0.99-4.05); OR = 2.250 (0.99-5.09) | `epistats_3_page1.png` |
| Right, Right | Page 2, "2x2 TABLE ANALYSIS", and page 3, "STATISTICAL TESTS": Pearson chi-square 3.9216, p 0.04767; Fisher two-sided exact p 0.073428 | `epistats_4_page3.png` |
| Esc | Home, with the value that comes back: 7.34275898972E-2 | `epistats_5_home_after.png` |

Two earlier tries of this session went wrong at the typing, not in the program: the script's keys for "20," were lost once, and once each key was sent four times. Both times the calculator said "Error: Syntax Error" to the line it had been given (`EpiStats2x2(80,10,90)`, three numbers; and a line of repeated digits), and nothing of the program ran. The third try typed the line one key at a time with a pause after each, and the picture `epistats_1_typed.png` shows it whole before Enter was pressed.

### AnovaLab beta ver12

| Step | What the screen showed | Picture |
|---|---|---|
| Run from the Program Catalog | The first screen: "Which spray left the fewest insects per plot?", "Choose Load a preset, then Insect sprays (6).", "When the table opens, tap Dots to compare" / "the insect counts for the six sprays.", and the red box with the approved line | `anovalab_1_first_screen.png` |
| Enter | The main menu, with "Load a preset" as item 5 | `anovalab_2_menu.png` |
| 5 | "Load a preset", with "Insect sprays (6)" as item 4 | `anovalab_3_presets.png` |
| 4 | The table opens: "One-way ANOVA: N = 72, k = 6", "Insect counts by spray", F = 34.702, p < 0.0001; the soft keys are Table, Checks, Pairs, Dots, F, More | `anovalab_4_table.png` |
| Tap Dots | "Dots: Insect counts by spray": the counts of sprays A to F as dots, each with its mean and interval | `anovalab_5_dots.png` |

So the sentence says what happens: the preset opens at the table, and Dots is a soft key of that page. The two new lines end at dots 207 and 171 of the 320 (208 and 173 by the PC runner's letter widths), and the red box below them begins at row 124, 40 rows below their last row.

## Result

3 programs; 0 with a fault. Not tried on a G1 or a G2.
