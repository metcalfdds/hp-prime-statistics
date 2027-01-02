# SkewLab beta ver02: a new candidate (2 January 2027)

*Round 155. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old  stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; and later that evening: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

SkewLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What changed since beta ver01

Beta ver01 was in the first form of pull request 202 on 2 January 2027, and it was sent to Roger that night. It never was on `main`. The automatic review of the pull request (Codex) found the first fault below, and the rest came from reading the whole program again.

- **The median of an even number of numbers** is halfway between the two middle ones. Beta ver01 took the middle of the two as they are, and then looked for its place on the changed scale. Five 1s and five 100s are symmetric after the logarithm, and the mean and the median are both 10 then, but the green triangle stood far to the right, at 50.5. The program takes the middle on the changed scale now and turns it back, as it does with the mean. For the five sets of the program nothing changes that a student can see, because their two middle numbers are nearly the same.
- **The sentence about the best power** said that no other power has a skewness closer to 0. A power beyond the ends of the slider may have one, so the sentence is "No other power on the slider has a skewness closer to 0." now.

## What it is

Make a skewed histogram symmetric. Most of the people in the first set were identified in a few weeks, but some took more than a year, and the histogram has a long tail. A student drags a slider from 1/x² to the cube, the program raises every number to that power (or takes its logarithm) and draws the histogram again. The marks on the scale keep the old units, so the student sees how the slider stretches the small numbers and squeezes the large ones. A red triangle marks the mean, a green one marks the median, and when the histogram is symmetric, the two meet.

| Page or button | What it does |
|---|---|
| **The histogram** | Drag the slider. The left and right arrow keys move it by 0.1, and the up and down arrow keys change the numbers. |
| **Data** | five made-up sets of 120 numbers, each with a reason for its best power (days until a person is identified: the logarithm; areas of bloodstains: the square root; minutes to drive 10 miles: 1 divided by the number; exam scores with a tail at the left: the power 2.5; heights: as they are), and the student's own list D1 |
| **Best** | the power with the skewness nearest to 0. When even this skewness is 0.1 or more, the page says that no other power is better |
| **Dots / Bars** | the normal plot of the same numbers, with the same slider |
| **Table** | the mean, the mean minus and plus one SD, and the percent within one SD, as the numbers are and after the change, turned back into the old units. For the days as they are, the mean minus one SD is below 0 days |
| **Menu** | the pages, and Help (six pages) |

`SK_VALS` in Home holds the set, how many numbers, the power, the two values of the skewness, the mean and the median turned back, and the percent within one SD. The program returns a line such as "SkewLab: days until identified: the power 0 gives a skewness of 0.03; see SK_VALS".

FitCheck tests whether numbers look like a normal curve. SkewLab shows what can be done when they do not.

## The method

The family of Box and Cox, scaled so that the smallest number is always at the left edge and the largest one at the right edge; a negative power turns the order around, and the formula turns it back. With an even number of numbers, the median is the middle of the two middle ones on the changed scale. A larger power always makes the skewness larger, so Best finds the smallest skewness by cutting the slider in half again and again.

## Sources and credits

- Young, F. W. (1996). *ViSta: The Visual Statistics System*. University of North Carolina. **The slider for the power is an idea from ViSta**, whose plots change while the power is dragged.
- Box, G. E. P., & Cox, D. R. (1964). An analysis of transformations. *Journal of the Royal Statistical Society, Series B, 26*(2), 211–252.
- Tukey, J. W. (1977). *Exploratory data analysis*. Addison-Wesley.
- Metcalf, R. D. (2025). Benchmarks for time to identify unidentified human remains. *Journal of Forensic Identification, 75*(2), 187–198. The help names it for real times; the program's own numbers are made up.

The program was written new, with none of ViSta's code.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, no name is declared twice, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend.
- **`verify/verify_SkewLab_beta_ver02.py`**: 42 checks, 0 failed. The mean, the SD, the skewness, and the bars at all 51 places of the slider equal numpy's and SciPy's, for the five sets and for 120 lists in D1. A list that cannot be used is refused with its reason, in eight ways, and D1 is never changed. The median of 240 lists at all 51 powers equals numpy's median of the changed numbers, turned back, and both triangles are at their places on more than 3,000 pages.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The whole program was then toured, also with 30 numbers and with five 1s and five 100s in D1, and each picture was read.

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver02".
2. Press any key, and drag the slider slowly to the left. **Does the histogram follow the finger without a long wait?**
3. Stop where the two triangles meet, and tap Best. Were you close?
4. Tap Dots, and drag the slider there.
5. Tap Table.
6. Tap Data, and choose another set.
7. Put 10 or more numbers above 0 into D1, tap Data, and choose My numbers in D1.
8. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
