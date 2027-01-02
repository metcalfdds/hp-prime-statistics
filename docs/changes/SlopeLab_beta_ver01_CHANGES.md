# SlopeLab beta ver01: a new candidate (2 January 2027)

*Round 155. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old  stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; and later that evening: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

SlopeLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What it is

How much does a slope change from sample to sample? Neighborhoods have vacant houses and burglaries, and a straight line says how the two go together. The green line is the truth, which a real study never sees. Each tap on Draw takes another sample of neighborhoods and draws its line, and after 30 samples the lines make a bundle. A student drags the end of the true line, the slider for the scatter, or the slider for the number of neighborhoods (5, 10, 20, or 40), and the whole bundle changes at once.

| Page or button | What it does |
|---|---|
| **The lines** | Drag the two red arrows at the end of the true line (slope from −1.5 to 1.5), the two sliders, or the red line, which shows how far apart the lines are at that place. The arrow keys and the + and − keys do the same. |
| **Draw, +30, Clear** | one more sample, 30 at once, and back to one |
| **Slopes** | the slopes of 200 samples as 24 bars, and +200 for more: how many lines go the wrong way, how many have a p below 0.05, and the SD of the slopes, which is called the standard error |
| **Menu** | the pages, the number of neighborhoods, Start again, Settings (a seed), and Help (five pages) |

`SP_VALS` in Home holds the true slope, the scatter, the neighborhoods in a sample, the lines on the first page, the slope of the last sample, and five numbers of the page of slopes. The program returns a line such as "SlopeLab: the true slope is 0.8, and the last sample's slope is 0.97; see SP_VALS".

RegressLab fits a line to a student's own data, and CorrLab is a game about r. SlopeLab shows what neither of them does: the line of a study is one of many that could have been.

## The method

Each of the 30 samples keeps its 40 neighborhoods, and a sample of 5, 10, or 20 is the first ones of them, so the lines change smoothly while a finger drags. The pale green band holds 95% of all lines at each place; its width was found from a million samples of each size on a PC, and the verify script finds it again. The slopes of the second page are drawn from the exact distribution of a slope and of its standard error.

## Sources and credits

- Newton, H. J., & Harvill, J. L. (1997). *StatConcepts: A visual tour of statistical ideas*. Duxbury Press. **The idea comes from its lab Least Squares**, for the old program StataQuest, which draws the lines of 20 or 100 samples.

The program was written new, with none of its code. Its help says the same. The neighborhoods are made up.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, no name is declared twice, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend.
- **`verify/verify_SlopeLab_beta_ver01.py`**: 43 checks, 0 failed. The lines of 300 samples equal numpy's. In eight designs of 4,000 samples each, the mean slope, the wrong signs, and the power agree with exact numbers. Every button, key, drag, menu item, Cancel, and refusal is driven.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The whole program was then toured, and each picture was read.

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver01".
2. Press any key, and tap Draw three times, and then +30.
3. Drag the slider for the neighborhoods to 40, and back to 5. **Does the bundle follow the finger, or does it wait?**
4. Drag the two red arrows down.
5. Put a finger on the plot, and drag the red line.
6. Tap Slopes, and then +200. **How many seconds do 200 samples take?** (By SpeedProbe's count, at least 6 on a G1.)
7. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
- With the steepest falling line (−1.5), the largest scatter (12), samples of 5 neighborhoods, and only two lines on the page, the red sentence can end with a number below 0, such as "the lines go from below 0 to −0.6 burglaries" (6 of 300 tries on a PC). The number is right, but it reads oddly. The next version should say that both lines are below 0.
