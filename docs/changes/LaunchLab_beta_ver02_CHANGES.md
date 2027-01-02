# LaunchLab beta ver02: a new candidate (2 January 2027)

*Round 155. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old  stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; and later that evening: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

LaunchLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What changed since beta ver01

Beta ver01 was in the first form of pull request 202 on 2 January 2027, and it was sent to Roger that night. It never was on `main`. The automatic review of the pull request (Codex) found the first fault below, and the rest came from reading the whole program again.

- **A step with flights of both kinds on it.** A student can leave out flights until flights with damage and flights without damage meet only at one temperature. Beta ver01 took this for a clean step: it said "At 70 degrees, the curve says 50%", whatever the flights were, and that "the two kinds do not overlap". The curve there is now the proportion with damage (33% for 1 of 3 flights), which is the limit of the steeper and steeper curves, and the sentence says "Now a step fits best: the two kinds overlap only at 70 degrees."
- **Flights at one temperature only.** With nothing but flights at 70 degrees, beta ver01 drew a step, too. No slope can be found from one temperature, so the curve is flat now at the proportion with damage, and the page says why.
- **A picked flight that is not on the page.** The first page described the last picked flight even when it was left out and had no dot there. It asks for a tap on a dot now.

## What it is

Does cold weather matter, and what did the left-out flights show? On January 28, 1986, the space shuttle *Challenger* was lost after a launch on a cold morning. Seven earlier flights had come back with damaged rubber rings, and the people who discussed the cold on the evening before looked at those seven flights only. Each dot of the program is one of the 23 earlier flights. A student drags a red line along the temperatures, and two bars compare the colder flights with the warmer ones. With the seven damaged flights alone, every bar says 100%, wherever the line is. The Add button puts in the 16 flights without damage, and the pattern appears: of the flights below 65 °F, 4 of 4 had damage, and of the warmer ones, 3 of 19.

| Page or button | What it does |
|---|---|
| **The flights** | Drag the red line. Tap a dot to read which flight it was. The left and right arrow keys move the line, and the up and down arrow keys go from flight to flight. |
| **Add / Hide** | puts in the 16 flights without damage, and takes them out again |
| **Curve** | the probability of damage at each temperature, by logistic regression, with its 95% band. A tap on a dot leaves that flight out or brings it back, and the curve is fitted again. The button 31°F goes to the temperature of the launch: over 99.9%, with an interval from 48.2% to over 99.9% |
| **Shuffle** | gives the damage to 7 of the 23 flights at random, 200 times, and draws how much colder the 7 flights were: a permutation test. Of all 245,157 ways, 1 in 223 has a difference as large as the real one |
| **Story** | what happened |
| **Menu** | the pages, Settings (a seed), and Help (six pages, one of them on the same mistake in the study of crime) |

`LH_VALS` in Home holds the red line, the four counts of the two bars, how many flights are in, the constant and the slope of the curve, the probability at the second red line, and the two counts of the shuffles. The program returns a line such as "LaunchLab: colder than 65: 4 of 4 had damage; warmer: 3 of 19; see LH_VALS".

ResampLab does a permutation test with a student's own numbers. LaunchLab has one set of data, and its subject is the cases that are left out (selecting on the outcome).

## The method

The curve is fitted by Newton's method, and the band is the 95% interval of its logit. Some sets of flights have no best slope: every flight that is in had damage (flat at 100%), none had (flat at 0%), all were at the same temperature (flat at the proportion with damage), or the two groups do not overlap, or only at one temperature (a step). Each has a page of its own and a sentence that says why. The count of 1,101 in 245,157 ways was made on a PC, over all of them.

## Sources and credits

- Dalal, S. R., Fowlkes, E. B., & Hoadley, B. (1989). Risk analysis of the space shuttle: Pre-*Challenger* prediction of failure. *Journal of the American Statistical Association, 84*(408), 945–957. Table 1 has the 23 flights.
- Presidential Commission on the Space Shuttle *Challenger* Accident. (1986). *Report to the President* (Vol. 1).

The data are a classic example, and JMP IN, ViSta, and many textbooks have them. The program was written new, with none of their code.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, no name is declared twice, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend.
- **`verify/verify_LaunchLab_beta_ver02.py`**: 45 checks, 0 failed. The curve of 1,500 sets of flights, with its limits, equals the one that Newton's method finds in numpy to 1 part in 10 million or better; the sets with no best slope are found from the definition, by fitting slopes of 40 and of 80 a degree, in 1,003 sets, and the curve there is compared at all 56 temperatures; with all 23 flights its constant is 15.0429 and its slope −0.23216, the published fit. Every button, key, drag, menu item, Cancel, and refusal is driven.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The whole program was then toured, and each picture was read. At 1,000 shuffles the sentence on the page of shuffles lost its last letter at the right edge, so it was made shorter, and a check draws that page after 99,800 shuffles. "1 of the 23 flights are left out" was mended, too.

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver02".
2. Press any key, and drag the red line with a finger. Every bar must say 100%.
3. Tap Add, and drag the line again. Do the two bars follow the finger without a long wait?
4. Tap Curve, and tap a dot. **How long does the new curve take?**
5. Tap the button 31°F.
6. Tap Back and then Shuffle. **How many seconds do 200 shuffles take?**
7. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
