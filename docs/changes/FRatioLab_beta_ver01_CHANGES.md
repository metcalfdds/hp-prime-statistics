# FRatioLab beta ver01: a new candidate (1 January 2027)

*Round 154. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; later that evening: "I saw in one of the programs that it used a pair chart to display sum of squares within and sum of squares between and I thought that was a great demo" and "Not PAIR chart but PIE chart"; and, asked whether to put the two drafts here as candidates: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

FRatioLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What it is

What makes F large? Four neighborhoods have a few people each, and every person has a made-up score for fear of crime. A student drags a whole group up or down with a finger or the mouse, and four things change at once:

- a **pie** of the variation of all the people: the blue slice is the variation between the groups, and the magenta slice is the variation within them, each with its percent beside it;
- **F**, written out as one mean square divided by the other one, such as 73.4 / 49.7;
- **p**, as a number, and as the pink area under the curve of F;
- a sentence that says what p means: "Equal true means give an F this large in 24.6% of studies."

| Page or button | What it does |
|---|---|
| **The plot** | Drag a group. Drag the slider for the spread inside the groups (an SD from 2 to 12), or the slider for the people in each group (3 to 20). The four arrow keys and the + and − keys do the same. |
| **New** | draws new people, and the true means stay |
| **Equal** | sets the four true means to 50. The groups still differ a little, which is random variation |
| **Many** | repeats the study 200 times and draws the p of every study as 20 bars, with the number of studies below 0.05 beside the exact probability. With equal true means that is the false alarms (5%), and with different ones it is the power |
| **Table** | the analysis of variance (ANOVA) table, with a column of percents that are the two slices |
| **Menu** | the pages, Type the numbers (each true mean from 30 to 70), Settings (a seed), and Help (six pages) |

`FQ_VALS` in Home holds F, p, the two mean squares, the people in each group, the spread, the four sample means, and the proportion of the blue slice. The program returns a line such as "FRatioLab: F(3, 16) = 1.48, p = 0.259; see FQ_VALS".

AnovaLab analyzes a student's own data. FRatioLab has no data: it shows what F is made of.

## The method

A dragged group keeps its people: person j of group g has the score m + s z, where m is the group's true mean, s is the spread, and z is a standard normal number that stays with this person until New. F is the mean square between divided by the mean square within, and p is taken as a lower tail of 1/F, so that a small p keeps its digits. The studies of Many are drawn from their four means and a chi-square number, so 200 of them need no list of people. The exact probability is the noncentral F distribution, as a Poisson sum. The header gives every formula.

## Sources and credits

- Lane, D. M. (1999). The Rice Virtual Lab in Statistics. *Behavior Research Methods, Instruments, & Computers, 31*(1), 24–33. **The pie is an idea from its one-way ANOVA simulation**, which draws the sums of squares between and within groups as two slices that change when a group is dragged. Its author put the simulations in the public domain.
- Newton, H. J., & Harvill, J. L. (1997). *StatConcepts: A visual tour of statistical ideas*. Duxbury Press. One of its labs, for the old program StataQuest, is on the variation between and within groups.
- Snedecor, G. W. (1934). *Calculation and interpretation of analysis of variance and covariance*. Collegiate Press. The name F.

The program was written new, with none of their code. Its help says the same.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend (`verify/round154/gate_output.txt`).
- **`verify/verify_FRatioLab_beta_ver01.py`**: 42 checks, 0 failed. F and p of 400 studies equal those of SciPy's `f_oneway` to 1 part in 10 billion or better. The exact probability equals SciPy's noncentral F in 600 designs, or is 1 where its true value is above 0.9999. In 20,000 studies with equal true means, 5.07% had a p below 0.05. The slice that is drawn has the area that its percent says. Every button, key, drag, menu item, Cancel, and refusal is driven.
- **The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_FRatioLab_beta_ver01_output.txt`).
- **Time**: one frame of a drag is about 390 statements, at least 66 milliseconds on a G1 by SpeedProbe's count. 200 studies take at least 2.5 seconds at the largest number of people.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The whole program was then toured, and each of the 46 pictures was read: a group dragged up and another one down, both sliders, Equal, New, 1,000 studies, the table, the typed numbers with a refusal, the settings, the six help pages, and the returned line (`verify/round154/FRatioLab_tour.png` has the main ones).

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver01".
2. Press any key. **Drag West up with a finger.** The blue slice, F, and p must follow the finger without a long wait. Does the group stay under the finger?
3. Drag the Spread slider to the right, and then the People slider.
4. Tap Equal, and then New a few times.
5. Tap Many, and then +200 four times. **How many seconds do 200 studies take?**
6. Tap Table. Do the columns line up?
7. Open Help from each page.
8. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
