# OutbreakLab beta ver01: a new candidate (1 January 2027)

*Round 154. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; and, asked whether to put the two drafts here as candidates: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

OutbreakLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What it is

Which food made them sick? After a church supper in Oswego County, New York, on April 18, 1940, 46 of the 75 people who were asked had become sick. The student slides a finger or the mouse down the list of 14 foods, and two bars change: the percent who got sick among the people who had some of the food, and the percent among the people who had none. The list keeps the difference of every food that was looked at.

| Page or button | What it does |
|---|---|
| **The foods** | the two bars, a green line at the percent for all 75 people, the difference in points, and the risk ratio |
| **Split** | the same comparison inside two groups, the people with and the people without a second food. This shows confounding: the cakes look bad (13.2 points), and among the 54 people who had the vanilla ice cream they made almost no difference |
| **Times** | a square for each of the 46 sick people above the hour when the person got sick (an epidemic curve). A tap on a square tells who it was. The food that is picked colors the squares |
| **Answer** | two questions: which food is the cause, and did a second food make people sick, too, or did it only come along? |
| **New** | another supper, made up, with 75 people and the same 14 foods. In half of them two foods made people sick |
| **Menu** | the pages, The supper of 1940, Settings (a seed), and Help (six pages) |

`OB_VALS` in Home holds the supper, the food, its four counts, the second food, and the score. The program returns a line such as "OutbreakLab: cakes: 27 of 40 with, 19 of 35 without got sick; see OB_VALS".

Help page 1 ties it to criminology: what do the houses that were broken into have in common that the other houses do not have? RiskLab and EpiStats work out a risk ratio from four counts that a student types. ConfoundLab shows confounding with two towns. OutbreakLab starts one step earlier, with the records of people, and lets the student find the cause.

## The records

The 75 records are the file `OSWEGO.REC` of Epi Info 6, a program of the Centers for Disease Control and Prevention that is in the public domain. `verify/round154/make_outbreaklab.py` reads the file and writes the lists into the program, so no record was typed by hand. One person gave no answer about the mashed potatoes, and one about the chocolate ice cream. They are left out of that food's numbers, and the program says so.

## Sources and credits

- Gross, M. (1976). Oswego County revisited. *Public Health Reports, 91*(2), 168–170.
- Centers for Disease Control and Prevention. (2003). *Oswego: An outbreak of gastrointestinal illness following a church supper* (Case Studies in Applied Epidemiology No. 401-303).
- Dean, A. G., and others. (1996). *Epi Info, Version 6*. Centers for Disease Control and Prevention.

Every statement of the help pages was read in these sources again on 1 January 2027 (`verify/round154/source_facts.json`). The example comes from Epi Info 6. The program was written new, with none of its code.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend (`verify/round154/gate_output.txt`).
- **`verify/verify_OutbreakLab_beta_ver01.py`**: 43 checks, 0 failed. The program's lists hold the 75 records. The counts of all 14 foods, and the eight numbers of all 182 pairs of foods, equal Python's own counts of the file, and four foods are compared with the table in Gross (1976). 240 made-up suppers keep every rule that the header gives. Every button, key, slide of the finger, menu item, Cancel, and refusal is driven, and the two questions are answered in 28 ways.
- **The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_OutbreakLab_beta_ver01_output.txt`).
- **Time**: a slide costs about 575 statements for each food, at least a tenth of a second on a G1 by SpeedProbe's count.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The whole program was then toured, and each of the 59 pictures was read: every page, a slide down the list, Split with and without Swap, the squares, both questions with right and wrong answers, a made-up supper, the refusals, and the six help pages (`verify/round154/OutbreakLab_tour.png` has the main ones).

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver01".
2. Press any key. **Slide a finger slowly down the list of foods.** The red frame and the two bars must follow the finger.
3. Tap Cakes, tap Split, and choose Vanilla ice cream. Then tap Swap.
4. Tap Back, tap Times, and **tap the square that stands alone at the left**. Is a square large enough for a finger?
5. Tap Back, pick the food with the largest difference, and tap Answer. Answer the second question, too.
6. Tap New. **How many seconds does a made-up supper take?**
7. Open Help from each page.
8. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
