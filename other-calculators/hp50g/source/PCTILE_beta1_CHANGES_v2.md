# PCTILE beta 1: a new program (24 December 2026; version 2 of this note)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Version 2 of this note (24 December 2026) adds where the files are in the GitHub repository. Nothing about the program or its tests has changed.

DISCLAIMER: a teaching and demonstration aid. Not validated for forensic, clinical or legal use; do not rely on its results for legal purposes.

## What the program is

PCTILE works out a percentile of a list of numbers in nine different ways and shows the nine answers side by side.

A percentile is the value below which a given percent of the data falls. Percentile 75 is the value with about 75 percent of the data below it. The word "about" is the difficulty. When the percent that was asked for falls between two of the sorted values, there is more than one sensible way to pick the answer, and statistics programs do not all pick the same way. Hyndman and Fan (1996) listed the nine definitions that statistics programs use. That is why R, Excel and Minitab can give three different answers for the same data. The program lets a student see this on their own numbers.

The program was written for the HP 50g (and the 49g+ and 48gII, which use the same commands). It is written so that it should also run on the HP 48G, 48GX and 48G+, in the same way as our other 50g programs, but it has not been run on a 48.

Nobody else's program was used. The program was written from the published method (the paper named below) and from Hewlett-Packard's own published example, with credit.

## What it shows

1. A menu, "Where are the numbers?": HP's example, a list that you type, or a column of the calculator's statistics data (the variable ΣDAT). If a list of numbers is on level 1 of the stack when the program starts, the menu offers that list first.
2. A form with two boxes: the data, and the percentile wanted (0 to 100).
3. A table of the nine answers.
4. A picture: one row for each definition, a block at that definition's answer, and dotted lines at the data values on either side of the answers.
5. The first quartile (percentile 25), the median (percentile 50) and the third quartile (percentile 75) by all nine definitions.
6. Three screens of plain words that say what the answers mean and which software uses which definition.
7. A menu, "What next?": New percentile, New data, See the table, Exit.

When the program ends, it puts back every setting that it changed, and it leaves the nine answers on the stack as a list with a label, for example `P75: { 5. 5.5 5. 5. 5.5 5.75 5.25 5.58333333333 5.5625 }`.

## The nine definitions

Here n is how many values there are, p is the percent divided by 100, and x(1) to x(n) are the values sorted from smallest to largest.

| No. | Name in the program | What it does |
|---|---|---|
| 1 | Inverse CDF | The value at position n p, rounded up to a whole position. (CDF means cumulative distribution function: the share of the data at or below a value.) |
| 2 | Averaged steps | As definition 1, but when n p is a whole number, the average of that value and the next one. |
| 3 | Nearest even | The value at the whole position nearest to n p. A tie goes to the even position. |
| 4 | Linear, n p | A straight line between two neighbouring values, aimed at position n p. |
| 5 | Hazen | The same, aimed at position n p + 1/2. |
| 6 | Weibull | The same, aimed at position (n + 1) p. |
| 7 | R default | The same, aimed at position (n - 1) p + 1. |
| 8 | Median-unbiased | The same, aimed at position (n + 1/3) p + 1/3. |
| 9 | Normal-unbiased | The same, aimed at position (n + 1/4) p + 3/8. |

The statistics language R and Excel's PERCENTILE.INC use definition 7. Excel's PERCENTILE.EXC and Minitab use definition 6. Hyndman and Fan recommend definition 8.

Sources:

- R. J. Hyndman and Y. Fan, "Sample Quantiles in Statistical Packages", *The American Statistician* 50 (4), 1996, pages 361-365. The definitions come from this paper.
- The R documentation of the function `quantile` (read 24 December 2026): definition 7 is R's default, definition 6 is "used by Minitab and by SPSS", and Hyndman and Fan recommended definition 8.
- The table of the nine types in the Wikipedia article "Quantile" (read 24 December 2026): Excel's PERCENTILE.INC is the same as definition 7 and Excel's PERCENTILE.EXC is the same as definition 6.

## HP's example

The list offered as "HP's example" is Hewlett-Packard's own: *HP 50g graphing calculator user's guide*, Edition 1, April 2006, HP part number F2229AA-90006, pages 18-14 and 18-15. HP asks for percentile 27 of { 2 1 0 1 3 5 1 2 3 6 7 9 } and prints the answer 1. All nine definitions give 1 for percentile 27 of that list. The program starts at percentile 75 of the same list, where the nine answers are different: 5, 5.5, 5, 5, 5.5, 5.75, 5.25, 5.5833 and 5.5625.

## Limits

The program is a teaching aid, so it accepts only what a lesson needs:

- from 2 to 500 numbers;
- each number from -999,999 to 999,999;
- a percentile from 0 to 100.

Anything else gets a message in plain words (for example "Please give at least 2 numbers."). The form then comes back with what was typed still in its boxes, so one wrong key does not mean typing the whole list again.

## How it was checked

**In Python** (`verify_PCTILE_beta1_v1.py`; its output is in `verify_PCTILE_beta1_v1_output.txt`):

- HP's example: percentile 27 of HP's list is 1 by all nine definitions, as HP prints.
- Small cases worked by hand (the median of 1 2 3 4; definitions 6 and 7 on 1 2 3 4 5; the two ends, percentile 0 and percentile 100; definition 3 with an even and with an odd position).
- The exact answers (worked out with fractions from the paper's formulas) agree with the nine methods of NumPy 2.5.3, a widely used Python library, in all 6,600 cases tried.
- A model of the calculator's own steps in 12-digit arithmetic (the calculator keeps 12 digits) agrees with the exact answers in 10,800 cases for each of the nine definitions, and for every list length from 2 to 120 and from 150 to 500. The largest difference was 4 parts in a million million of the largest data value.

**On the HP 50g emulator** (Emu48 with HP's ROM 2.10, driven by `verify_PCTILE_beta1_emu_v1.py`; its output is in `verify_PCTILE_beta1_emu_v1_output.txt`). The program compiled (step A), and all 23 checks of steps B to H passed:

- A. The program text compiles on the calculator (10,418 bytes, checksum # AB0Dh).
- B. The program's own number-making steps, run on the calculator for 32 cases, agree with the exact answers. The largest difference was 3.2 parts in a million million of the largest data value.
- C. The whole program was run with key presses: every page, the menu, a second percentile, and EXIT.
- D. Started from exact mode, with the number format set to 3 FIX and a list of whole numbers on the stack: the answers were right, every setting was the same after the program as before it, and the list was still on the stack, unchanged.
- E. Wrong input: one number, a text in the list, a name in the list, a number that is too large, an empty form, percentile 150, and 501 numbers. Each gave the right message, and cancelling left the stack as it was before the program started. A typed list that was refused was still in the form afterwards.
- F. The statistics data: none (a message), two columns (a menu to pick the column), one column.
- G. Long numbers, very small numbers, thirty values, and 500 values followed by a second percentile on the same data.
- H. A list typed into the form with the calculator's keys, the way a student would type it.

Pictures of the screens are in `screens/PCTILE_beta1_50g_walk.png` and `screens/PCTILE_beta1_50g_messages_and_other_data.png`.

**Two things were found by this testing and put right before this version.**

- The first draft put the calculator's settings back and only then built the label of its result, and building the label set the number format to four decimals. The stack was left showing four decimals after the program ended. The program now builds the label first and puts the settings back last. Check D above is the test for it.
- When the form refused what was typed, it came back showing the earlier data, so a student who made one mistake in a long list had to type the whole list again. The form now comes back with what was typed. Part E has the test for it: a list of one number is typed and refused, OK is pressed again without typing anything, and the same message must come again.

**The file for the SD card** (`programs/PCTILE` in the GitHub repository, `50g_files/PCTILE` in the work folder) is the compiled program read back from the emulator. The way of making the file was confirmed first on a program whose file already existed: CHITAB, compiled again from its text and read back in the same way, was equal byte for byte to the CHITAB file that is already in the repository. Then PCTILE was removed from the emulator's calculator and the file alone was sent in. The program from the file had the same size and checksum, and it gave the right nine answers for HP's example.

## How long each page takes

Measured on the emulator set to the real calculator's speed ("Authentic Calculator Speed"), by `time_PCTILE_beta1_emu_v1.py`. Each time is from the key press to the last change of the screen, in seconds. Pictures of every step are in `screens/PCTILE_beta1_50g_timing.png`.

| Step | 12 numbers | 100 numbers | 500 numbers |
|---|---|---|---|
| First menu to the form | 0.7 | 1.1 | 2.4 |
| Form to the table of nine answers | 2.2 | 4.1 | 16.7 |
| Table to the picture | 1.5 | 1.6 | 2.2 |
| Picture to the quartiles | 3.8 | 4.3 | 6.0 |
| Quartiles to the first screen of words | 1.6 | 1.7 | 1.9 |
| Each further screen of words | 0.5 | 0.5 | 0.9 |

Sorting the numbers is the slow step, so the program sorts once and keeps the sorted list. A second percentile on the same 500 numbers took 5.5 seconds, not 16.7. The program shows "Working..." while it sorts the numbers and works out the table, while it builds the quartile page, and while it builds the pages of words.

A real HP 50g may be slower than these times. Our earlier measurement (RPL Lessons Learned, rule 22) found that the HP 48GX emulator at the same setting ran about 1.5 times faster than a real 48GX.

## What has NOT been tested

- **A real HP 50g.** Everything above was done on the emulator.
- **Any HP 48** (48G, 48GX, 48G+), and the 49g+ and 48gII. On a 48 the screen is 64 dots high, not 80, so the program uses lines 7 dots high and leaves the two number labels off the top of the picture. That part of the program has not been run at all.
- **Loading the file from a real SD card.** The file was only sent into the emulator.

## Checklist for the first run on a real HP 50g

1. Copy the file PCTILE (`programs/PCTILE` in the GitHub repository) to the SD card and load it as the SD-card guide describes (`loading-with-an-sd-card.md` in the repository).
2. Run it and choose "HP's example", then OK. The table should read 5, 5.5, 5, 5, 5.5, 5.75, 5.25, 5.5833, 5.5625, with "P75, n = 12" in the bottom row.
3. Press NEXT (the F1 key). The picture should appear, with the block of definition 6 furthest to the right.
4. Press NEXT again. "Working..." should show in the bottom row at once, and then the quartile page (1, 2 or 2.5, and the same nine numbers as in step 2).
5. Press NEXT, then MORE twice, then MENU, and choose Exit. The stack should show `P75: { 5. 5.5 5. 5. 5.5 5.75 5.25 5.58333333333 5.5625 }`.
6. Check that the number format and the clock display are as they were before the program.
7. Note how long step 2 takes from OK to the table (2.2 seconds on the emulator).
8. Change the percentile to 27 (New percentile). All nine answers should be 1, which is the answer HP prints.

## Files

In the GitHub repository, in the folder `other-calculators/hp50g`:

- `source/PCTILE_beta1.txt`: the program text.
- `programs/PCTILE`: the compiled program for the SD card (10,426 bytes).
- `source/PCTILE_beta1_CHANGES_v2.md`: this note.

In the work folder on Roger's PC (`RPL_Statisticles`), where the same two program files are named `PCTILE_beta1.txt` and `50g_files/PCTILE`:

- `verify_PCTILE_beta1_v1.py`, `verify_PCTILE_beta1_v1_output.txt`, `verify_PCTILE_beta1_v1_cases.json`: the check in Python, its output, and the 32 cases it hands to the emulator test.
- `verify_PCTILE_beta1_emu_v1.py`, `verify_PCTILE_beta1_emu_v1_output.txt`: the test on the emulator and its output.
- `time_PCTILE_beta1_emu_v1.py`, `time_PCTILE_beta1_emu_v1_output.txt`: the timing run and its output.
- `tools/emu50_win_v1.py`: the routines that drive the emulator on Windows (new with this program).
- `screens/PCTILE_beta1_50g_walk.png`, `screens/PCTILE_beta1_50g_messages_and_other_data.png`, `screens/PCTILE_beta1_50g_timing.png`: pictures of the screens.
- `RPL_Lessons_Learned_v8.md`: the lessons from this program are in its new section 11.

The checking scripts, their outputs and the pictures are in the work folder only. They are not in the GitHub repository.
