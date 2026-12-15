# POWERVIZ for the NumWorks, beta 1: notes (5 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

POWERVIZ is the third small *Statisticle* for the NumWorks, written to Roger's rule of 5 December 2026 (one idea, one picture, one small file). **It has not been run on a real NumWorks yet.** It was run on NumWorks's own simulator, version 26.1.0.

## The one idea

The power of a test is the chance that the test catches a change that is really there. Power grows when the change is bigger, when the sample is bigger, and when more false alarms are allowed.

## The test in the picture

A claim says that the mean of a population is 100. (Statisticians call the claim being tested the null hypothesis, H0.) The standard deviation of the population is 10. A sample of n values is taken, and the test asks whether the sample mean is so far above 100 that the claim should be rejected. This is a one-sided z-test: a test of one mean when the population's standard deviation is known.

## What is on the screen

- **Three numbers at the top:** the true mean (100 to 112), the sample size n (4, 9, 16, 25, 36, 49, 64, or 100), and alpha (10%, 5%, 1%, or 0.1%). Alpha is the chance of a false alarm: rejecting the claim when the claim is true.
- **Two curves.** The gray curve shows where sample means fall when the claim is true. The blue curve shows where sample means fall for the true mean that the student set.
- **A black line:** the cut-off. A sample mean to the right of the black line rejects the claim.
- **Three colored areas.** Red is alpha. Green is the power. Orange is beta, the chance of missing the real change. Power and beta always add up to 100%.
- **Two answer lines**, for example "Power = 80.4% (green)" and "Beta = 19.6% (orange): a miss".

The starting example: the true mean is 105, n is 25, and alpha is 5%. The power is 80.4%.

Two details:
- When the true mean is set to 100, the claim is true and there is no change to catch. The screen then says "The claim is true: no change." and "False alarms (red) = 5.0%", and no orange is drawn.
- A power that would round to 100.0% is shown as "> 99.9%", and a beta that would round to 0.0% is shown as "< 0.1%", because neither value is ever exactly reached.

## Keys

- Up and Down: choose one of the three numbers.
- Left and Right: make the chosen number smaller or larger. A bigger n makes both curves narrower.
- OK or EXE: a page of notes in the picture's own colors. Its last line says what the HP Prime's PowerViz adds (the curve itself is dragged with a finger).
- Back: stops the program.

## One file

On the calculator the file is `powerviz.py` (4,173 characters). `powerviz_nw_beta1.py` is the same program with comments for students to read.

## How it was checked

1. **The four cut-off multipliers** agree with SciPy's standard normal values to 4 decimals (`verify_powerviz_nw_beta1.py`).
2. **The power:** for all 416 combinations of the three settings, the standard error, the cut-off, and the power agree with SciPy. The largest difference in power was 0.000019, with power measured from 0 to 1. The difference comes from the multipliers being written to 4 decimals.
3. **When the true mean is 100,** the worked-out share of false alarms equals alpha to within 0.001 of a percentage point.
4. **On NumWorks's own simulator**, version 26.1.0: the starting picture, each of the three numbers changed both ways, the true mean of 100, the notes page, and the Back key (`screens/simulator_powerviz.png`). No error.
5. **Memory:** on 32-bit MicroPython 1.17, the program needed 17 KB of working memory. The calculator has 64 KB.

## Not tested, and limits

- No real calculator yet: the speed of redrawing after each key is not known. Each redraw works out 300 curve heights.
- The test is one-sided and uses z. Two-sided tests and t-tests are left to the HP Prime's PowerViz.
- Only software version 26.1.0 was read and run.
