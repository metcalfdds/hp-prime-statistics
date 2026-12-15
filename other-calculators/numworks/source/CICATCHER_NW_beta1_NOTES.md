# CICATCHER for the NumWorks, beta 1: notes (5 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

CICATCHER is the second small *Statisticle* for the NumWorks, written to Roger's rule of 5 December 2026 (one idea, one picture, one small file). **It has not been run on a real NumWorks yet.** It was run on NumWorks's own simulator, version 26.1.0.

## The one idea

"95% confident": 95% of what? A confidence interval is a range of values worked out from one sample. A 95% confidence level means that, of all the intervals made this way from sample after sample, 95 in 100 catch the true mean. Any one interval either catches the true mean or misses the true mean.

## What is on the screen

- **The confidence level** at the top, between two small arrows: "< 95% >".
- **Fifty upright lines.** The program draws 50 samples of 10 values each from a normal population whose true mean is 100 and whose standard deviation is 10. Each sample gives one confidence interval, drawn as one line. A blue line catches the true mean. A red line misses the true mean. The small white mark on each line is the mean of that sample.
- **A green line across the screen:** the true mean, 100.
- **Two lines of counts**, for example "These 50: 47 caught the mean" and "All so far: 279 of 300 = 93.0%". The second line adds up every set of 50 drawn at the level now showing, so the student can watch the share settle near the confidence level.

## Keys

- Left and Right: a lower or a higher confidence level (50, 60, 70, 80, 90, 95, 98, 99, and 99.9 percent). The same 50 samples are kept, so the lines only get shorter or longer, and some lines change color. The "All so far" count starts again.
- Down: 50 new samples.
- OK or EXE: a page of notes. Its last two lines say what the HP Prime's CICatcher adds (a finger drags the level).
- Back: stops the program.

## How each interval is worked out

Each interval is the sample's mean, plus and minus a multiplier times the sample's standard error (the sample's own standard deviation divided by the square root of 10). The multiplier is the critical value of Student's t for 9 degrees of freedom (10 values, and 10 - 1 = 9). The nine multipliers are written in the program as a short table. Because each sample has its own standard deviation, the lines have different lengths, as real intervals do.

## One file

On the calculator the file is `cicatcher.py` (3,706 characters). `cicatcher_nw_beta1.py` is the same program with comments for students to read.

## How it was checked

1. **The nine multipliers** agree with SciPy's Student's t values to 4 decimals (`verify_cicatcher_nw_beta1.py`).
2. **The samples:** over 200,000 samples drawn by the program's own routine on a PC, the mean of the sample means was 99.999, the standard deviation of the sample means was 3.162 (it should be 10 divided by the square root of 10, which is 3.162), and the mean sample variance was 99.99 (it should be 100).
3. **The share caught:** over the same 200,000 intervals, the share that caught the true mean was within about 0.1 of a percentage point of the confidence level at all nine levels (94.99% at the 95% level, for example).
4. **On NumWorks's own simulator**, version 26.1.0, with the calculator's own random numbers: the first picture, Left and Right, five sets of new samples, the notes page, and the Back key (`screens/simulator_cicatcher.png`). No error.
5. **Memory:** on 32-bit MicroPython 1.17, the program needed 17 KB of working memory. The calculator has 64 KB.

## Not tested

- **No real calculator yet.** Each press of Down needs 500 random values. How long that takes on a real NumWorks is not known. The message "Drawing 50 samples..." shows while the calculator works.
- The PC check used the PC's random numbers with the program's own formulas. The calculator's random numbers were used only in the simulator run.
- Only software version 26.1.0 was read and run.
