# AlarmLab beta ver02: a new candidate (2 January 2027)

*Round 155. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old  stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; and later that evening: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

AlarmLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What changed since beta ver01

Beta ver01 was in the first form of pull request 202 on 2 January 2027, and it was sent to Roger that night. It never was on `main`. The automatic review of the pull request (Codex) found the first fault below, and the rest came from reading the whole program again.

- **Two months in a row with no burglaries.** The headline of the second month was "BURGLARS ARE BACK!", although it had none. It is "STILL NO BURGLARIES!" now.
- **A picked month without a bar.** A month that follows a month with no burglaries has no bar, because no percent can be worked out from 0, and beta ver01 did not mark such a month when it was picked. The pink stripe stands at every picked month now, and Help (page 4) says why some bars are missing.
- **The first sentence of the chart** gives the count of false alarms as soon as anything was moved. Beta ver01 did so after a finger, and not after the left and right arrow keys or the + and − keys.

## What it is

Is this month's crime count unusual? A town has about 12 burglaries in a month, and the count goes up and down by itself. When should the chief of police worry? A student drags a red alarm line up and down on a chart of 36 months. In the first 24 months nothing changes, so every alarm is false, and in month 25 a real rise begins. Two sentences under the chart give the exact trade: how many months pass between two false alarms, and how many months it takes to find the rise.

| Page or button | What it does |
|---|---|
| **The chart** | Drag the alarm line, the slider for the average month (2 to 40), or the slider for the real rise (0% to 100%). The arrow keys and the + and − keys do the same. |
| **New** | 36 other months |
| **3 SDs** | puts the line three standard deviations above the average, which is Shewhart's rule. For an average of 12 that is 23 or more: a false alarm every 328 months |
| **News** | the change of every month from the month before, in percent, with a headline for the month that is picked. Small counts make large percents |
| **Month** | one month by itself: 19 burglaries at an average of 12 come in 3.7% of all months, about one month in 27. Type takes the average and the count of the student's own town |
| **Menu** | the pages, Settings (a seed), and Help (six pages) |

`AW_VALS` in Home holds the average, the rise, the alarm line, the two probabilities of an alarm in a month, and the numbers of the page Month. The program returns a line such as "AlarmLab: average 12, alarm at 23: a false alarm every 328 months (27.3 years); see AW_VALS".

SeriesLab judges a change that began at a known time, and RateLab compares towns of different size. AlarmLab watches one count month after month.

## The method

The count of a month is a Poisson number, and each month keeps one random number between 0 and 1, so the same 36 months change smoothly while a slider is dragged. The time until an alarm is 1 divided by the probability of an alarm in a month, added up from the line upward, so that a small probability keeps its digits. The help says what the model leaves out: seasons, several burglaries by one burglar, and changes in the way crimes are counted.

## Sources and credits

- Shewhart, W. A. (1931). *Economic control of quality of manufactured product*. Van Nostrand.
- Wheeler, A. P. (2016). Tables and graphs for monitoring temporal crime trends: Translating theory into practical crime analysis advice. *International Journal of Police Science & Management, 18*(3), 159–172.

Every large statistics program has a control chart; StatGraphics, NCSS, and JMP IN gave the idea for this demonstration. It was written new, with none of their code. The town is made up.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, no name is declared twice, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend.
- **`verify/verify_AlarmLab_beta_ver02.py`**: 42 checks, 0 failed. Every probability equals SciPy's Poisson distribution, also far out in the tail, and the counts of 200 charts are its quantiles. The headline of every month of 60 small towns says what its two counts say. Every button, key, drag, menu item, Cancel, and refusal is driven.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The first file did not pass: one name was declared twice ("Syntax Error"), which the PC harness and the gate had not seen; the name was changed, and a check looks for this now. The whole program was then toured, and each picture was read. The word Headline did not fit its button, so the button is called News.

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver02".
2. Press any key, and **drag the red line up and down by its handle at the right edge.** Do the two sentences follow the finger?
3. Drag the slider for the average month to the left, and then to the right.
4. Tap 3 SDs, and then New a few times.
5. Tap News, and tap a few bars.
6. Tap Month, and drag the red line. Then tap Type, and type the numbers of a real town.
7. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
