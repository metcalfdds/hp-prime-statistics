# STATDIST for the NumWorks, beta 1: notes (5 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

STATDIST for the NumWorks is the first *Statisticles* program for the NumWorks calculator. It is written in Python, the programming language that the NumWorks runs. **It has not been run on a real NumWorks yet.** It was run on NumWorks's own simulator (a copy of the calculator that runs on a computer), built from NumWorks's published program code, version 26.1.0.

## What it does

The NumWorks has a built-in Distributions app with 10 probability distributions: Binomial, Chi-squared, Exponential, Fisher (F), Geometric, Hypergeometric, Normal, Poisson, Student (t), and Uniform. (This list was read from NumWorks's program code, version 26.1.0.) STATDIST adds the 17 distributions of the HP Prime's StatDist that the app does not have:

Weibull, Lognormal, Laplace, Burr XII, Gumbel (max), Pareto, Rayleigh, Logistic, Triangular, Cauchy, Frechet, Gompertz, Maxwell, Erlang, Gamma, Beta, and Negative binomial.

For each distribution the program:

1. asks what to find: P(X <= x), P(X > x), P(a <= X <= b), or the x for a chosen probability (a percentile);
2. shows a screen where the numbers are typed, with the Prime's starting example already filled in, a "Used for" line, and a help line for each box;
3. shows the answer, the opposite probability, the mean, and the SD (standard deviation), or "none" where a mean or an SD does not exist (the Cauchy, for example);
4. draws the curve in blue with the area shaded in light blue and the values asked about marked in red. The Negative binomial, which is a count, is drawn as bars;
5. offers a menu: New numbers, Another question, Another distribution, Quit.

Wrong numbers get a red message that says what is wrong ("shape k must be more than 0", "a must not be more than b", "b is not a number").

## The three files

The program is in three files, and all three must be on the calculator:

| File on the calculator | What it holds | Size |
|---|---|---|
| `statdist.py` | the answer screen and the picture. **This is the file to start.** | 5,246 characters |
| `sdui.py` | the list of distributions, the menus, and the typing screen | 6,901 characters |
| `sdmath.py` | the formulas | 7,493 characters |

Together they take 19,640 characters of the 42 KB (about 43,000 characters) that the NumWorks has for all Python programs.

**Why three files:** the NumWorks gives a Python program a working memory of 64 KB. Before the calculator can run a file, it must read the whole file, and that reading takes about four times as much memory as the file is long. In one file, STATDIST stopped with "MemoryError" on the simulator. In three files it loads, because the calculator reads one file at a time.

**Two copies of each file:**
- `statdist_nw_beta1.py`, `sdui_nw_beta1.py`, `sdmath_nw_beta1.py` are the masters, with heavy comments for students to read.
- `scripts/statdist.py`, `sdui.py`, `sdmath.py` (one folder up, in `numworks/scripts/`) are the same programs with the comments taken out to save space. These are the files to put on the calculator. `tools/build.sh` makes them from the masters.

## Putting it on a calculator (not done yet)

NumWorks's support page (https://numworks.com/support/connect/script) gives these steps: connect the calculator to the computer with a USB cable, log into a NumWorks account on NumWorks's website, go to the "My scripts" section, and click "Send to my calculator". So each of the three files in `numworks/scripts` must first be made into a script in the NumWorks account, with exactly the names `statdist`, `sdui`, and `sdmath`.

To start the program on the calculator: open the Python app, highlight `statdist.py`, press the right arrow to reach the three dots, press OK, and choose "Execute script".

Seen on the simulator: opening the "Python shell" also starts STATDIST, because the shell loads every script that has "Auto import in shell" turned on. To get the plain shell, press Back.

## Keys

- Arrow keys: move the highlight.
- OK or EXE: choose, or go to the next box.
- Number keys, the decimal point, the minus key, and the "x10^x" key: type a number.
- Backspace: rub out the last character typed.
- Back: stops the program. This is how the NumWorks stops every Python program. STATDIST ends quietly, with no error lines.

## How it was checked

1. **The formulas, against SciPy** (the Python statistics library): 1,752 comparisons, all in agreement. For each of the 17 distributions, with its starting numbers and with one to four other sets of parameters, the check compares P(X <= x) and the height of the curve at 9 to 12 values of x, the mean, the SD, and 9 percentiles (from the 0.1st to the 99.9th). The largest difference was 0.00000000735 (in the SD of the Gompertz, which the program adds up in 200 strips). The script is `verify_statdist_nw_beta1.py` and its output is `verify_statdist_nw_beta1_output.txt`.
2. **On NumWorks's own simulator**, version 26.1.0, built on a Linux computer from the program code that NumWorks publishes, with the three files loaded as scripts and the keys pressed by a script:
   - all 17 distributions, question P(X <= x), 17 pictures in one run (`screens/simulator_17_distributions.png`);
   - all 17 distributions, "between" and then percentile, 34 pictures in one run (`screens/simulator_between_and_percentile.png`);
   - typing numbers, the three kinds of error message, New numbers, Quit (`screens/simulator_menus_and_typing.png`, `screens/simulator_error_messages.png`);
   - the Back key during the typing screen and during the picture.
   No run gave an error. Every answer on the simulator's screens matches the answers checked against SciPy.
3. **Memory.** The simulator on a PC stores many things in twice the room that the calculator needs, and STATDIST still fits in its 64 KB. As a second check, the three files were run on MicroPython 1.17 (the same version of Python as on the NumWorks) built as a 32-bit program, as on the calculator. The smallest working memory at which five test runs finished was 38 to 39 KB. The calculator has 64 KB, so about 25 KB is to spare.

## Not tested, and limits

- **No real calculator.** Speed, the feel of the keys, and memory on a real NumWorks are not tested.
- **Other software versions.** Only version 26.1.0 was read and run. An older version may have less memory for Python.
- **The picture is a sketch**: 150 columns, each 2 dots wide. When a curve shoots up without limit at one end (a Weibull with shape below 1, for example), the top of the picture is cut off at 4 times the height of the curve at the median.
- **Answers are shown with 4 decimals.** P(X > x) is worked out as 1 - P(X <= x), so a probability far out in the upper tail, smaller than about 0.000000000000001, shows as 0.
- **The Negative binomial counts failures** before the r-th success, as the Prime's StatDist does. A value of x with decimals is rounded down to a whole number.

## Files

- `statdist_nw_beta1.py`, `sdui_nw_beta1.py`, `sdmath_nw_beta1.py`: the masters with comments.
- `numworks/scripts/`: the three files for the calculator.
- `verify_statdist_nw_beta1.py` and its output: the check against SciPy.
- `tools/`: the script that makes the calculator copies, the PC stand-ins for the calculator's drawing and key modules, and the scripts that drive the simulator.
- `screens/`: pictures of the simulator's screen.
- `NumWorks_Lessons_Learned` (the file with the highest version number): the rules learned.
