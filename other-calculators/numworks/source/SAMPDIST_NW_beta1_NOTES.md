# SAMPDIST for the NumWorks, beta 1: notes (5 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

SAMPDIST is the fourth small *Statisticle* for the NumWorks, written to Roger's rule of 5 December 2026 (one idea, one picture, one small file). Roger chose SampDist over CentralLimit on 5 December 2026. **It has not been run on a real NumWorks yet.** It was run on NumWorks's own simulator, version 26.1.0.

## The one idea

The mean of a sample varies less than single values do. The bigger the sample, the less its mean varies. The standard deviation (SD) of the sample means is called the standard error. The standard error is the SD of the population divided by the square root of n, the number of values in each sample.

## What is on the screen

- **The sample size n** at the top, between two small arrows: "< 25 >".
- **A gray curve:** single values from the population, which is normal with a mean of 100 and an SD of 15.
- **A blue curve:** the means of samples of n values. Its middle 95% is shaded light blue, with a red mark at each end of that middle 95%.
- **Two answer lines**, for example "SD of sample means = 15/5 = 3" and "95% of means: 94.1 to 105.9".

Each curve is drawn as tall as the picture, so that the two widths are easy to compare. (Drawn to the same scale, the blue curve would be root n times as tall as the gray curve.)

With n = 1 the two curves are the same curve, because a sample of one value is a single value. Each step to the right makes the blue curve narrower.

## Keys

- Left and Right: a smaller or a larger n. The steps are 1, 4, 9, 16, 25, 36, 49, 64, and 100. Each has a whole-number square root, so the arithmetic on the screen is easy to follow.
- OK or EXE: a page of notes. Its last two lines say what the HP Prime's SampDist adds (40 real sample means drop onto the axis as the student watches).
- Back: stops the program.

## One file

On the calculator the file is `sampdist.py` (3,238 characters). `sampdist_nw_beta1.py` is the same program with comments for students to read. The program uses no random numbers.

## How it was checked

1. **Against SciPy** (`verify_sampdist_nw_beta1.py`): for each of the nine sample sizes, the standard error and the two ends of the middle 95% agree with SciPy to 2 decimals. The program uses 1.96 standard errors on each side, which holds 95.0004% of the sample means.
2. **On NumWorks's own simulator**, version 26.1.0: the starting picture, n from 1 to 100, the notes page, and the Back key (`screens/simulator_sampdist.png`). No error.
3. **Memory:** on 32-bit MicroPython 1.17, the program needed 13 KB of working memory. The calculator has 64 KB.

Two mistakes were found and fixed by the PC run before the simulator run: a percent sign in an answer line that the program took for a format mark, and three letters of the notes page's bottom line left on the screen after the notes page closed.

## Not tested

- No real calculator yet: the speed of redrawing after each key is not known. Each redraw works out 300 curve heights.
- Only software version 26.1.0 was read and run.
