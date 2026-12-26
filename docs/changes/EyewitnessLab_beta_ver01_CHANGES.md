# EyewitnessLab beta ver01: "I am sure." How much does that count? (25 December 2026)

*From one line in the plan for Volume III's court statistics programs (the shared log, 25 December 2026): "Complements LineupLab by focusing on courtroom weight of testimony (high vs. low confidence under varying base rates)." Roger, 25 December 2026: "Start the other four".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the idea is from the plan written with Gemini (Google); the design, the program, the reading of the sources and the checks were done with Claude (Anthropic).*

EyewitnessLab is a candidate for Volume III (`candidates/README.md`). It is not one of the *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **It has run in simulation on a PC only.** It has not been Checked or run on the Virtual Calculator, a G1, a G2 or an iPhone or iPad.

## What it teaches

A witness chose the suspect in a lineup. Is the suspect the person whom the witness saw? That depends on three things: how sure the witness was right after choosing, how probable it was before the lineup that the police had the right person, and whether the lineup was fair. And a witness who says "I am sure" in court, months later, tells much less than one who said it at the lineup.

| Page | What the student does and sees |
|---|---|
| **First page** | Up and Down change the percent before the lineup, Left and Right how sure the witness was. 100 small figures show in how many such cases the suspect is the right person (blue) or someone else (magenta). |
| **Chart** | The percent after against the percent before, with a curve for each of the three groups of witnesses and a red line that a finger drags. A mark stands at 35%, the estimate for Houston. |
| **Court** | "I am sure," said right after choosing, above "I am sure," said in court. The student sets how many of the less sure witnesses now say so, too. Below stands an experiment of 2003 in which it happened. |
| **Study** | Three studies side by side, each with its conditions and whether the lineup was fair. |
| **Why** (menu: Where the number comes from) | The counts, the likelihood ratio, the odds before and after, and a 95% interval. |
| **Quiz** | Six quotes to sort: fair, too much weight, too little. Two of each, in a new order each time. |
| **Help** | 12 pages, with what Texas law and three Supreme Court cases say, what the lab leaves out, and the sources. |

`EY_VALS` in Home keeps the percent before, how sure (1 to 3), the study, the likelihood ratio, the percent after, the what-if for court with its percent, and the quiz score.

## The three studies

Each is a study in which the researchers knew who was in the video. The likelihood ratio says how many times as often witnesses made this choice when the right person was in the lineup as when an innocent suspect was.

| Study, as the screen names it | Conditions | Sure (90 to 100) | Fairly sure (70 to 80) | Not sure (0 to 60) | "I am sure" in court, if everyone says so |
|---|---|---|---|---|---|
| Fair lineup, 2025 | six photos at once, 2,773 volunteers, a video as if from 10 to 210 feet | 47.5 | 10.9 | 4.03 | 9.54 |
| Fair lineup, 2016 | six photos at once, 1,148 college students | 9.46 | 4.93 | 3.22 | 4.23 |
| Look-alike suspect, 2012 | eight photos at once, 276 volunteers, an innocent suspect made to look like the culprit | 2.87 | 1.83 | 1.04 | 1.89 |

The three groups are the articles' own. In the two fair lineups nobody was named as the innocent suspect, so the choices of anyone are divided by the six people in a lineup, as both articles do. The two fair studies differ a lot (47.5 and 9.46). The program shows both, and does not say why they differ, because no source that we read does.

## Decisions, for Roger to change if he likes

1. **"The right person" is the person whom the witness saw.** No page speaks of a probability of guilt. The articles say "guilty suspect"; we don't.
2. **It opens on the 2025 study and 50%.** That study is the largest, and about half of the lineups in the studies hold the right person.
3. **The words sure, fairly sure and not sure are ours**, for the articles' 90 to 100, 70 to 80 and 0 to 60.
4. **The court page is a what-if of ours**, and it says so. It uses the study's own counts and lets right and wrong witnesses get surer equally often. No study that we read followed the same witnesses from the lineup to a trial.
5. **Houston is a mark on the chart and not a fourth study.** Its numbers (35%, and 97%, 87% and 64% right) are a model's estimates, and nobody could check who was right. Only the 35% is on the screen.
6. **Blue is the right person and magenta is someone else**, the house colors for the two sides of a likelihood ratio.

## Is it true that only the first statement of confidence tells much?

The brief asked for this to be checked. Wixted and Wells (2017) say that juries should use only the confidence stated at the first test, and that confidence at a hearing or a trial is not a clean measure. In the experiment of Wells, Olson and Charman (2003) all 253 witnesses had chosen a wrong person; 23% of those who were told "Good, you identified the actual suspect" said they had been 90% sure or more, and 2% of those who were told nothing. The limits stand in Help: the lineup must be fair, the numbers describe many witnesses and not one, and how often sure witnesses are right after a very poor view is not settled.

## What was there already

LineupLab compares two kinds of lineup (ROC curves) and shows how often the witnesses of a study were right at each level of confidence. EyewitnessLab takes one witness and asks what the choice is worth in a case. It uses LineupLab's counts for two of its three studies and gives the same percents (within 0.2 points, because this program keeps three digits of the likelihood ratio). It does not repeat the ROC curve, the comparison of lineups, or the story of Jennifer Thompson, and Help sends the student there. The odds, the likelihood ratio, the wrapped pages and the quiz follow MatchLab.

## The sources, and how much of each was read

What was taken from each is in `verify/eyewitnesslab_ver01/source_facts.json`. **Please have somebody hold the ones read in passages, and Neil v. Biggers, against the program before a class relies on them.**

| Source | Read |
|---|---|
| Wixted and Mickes (2025), *Cognitive Research: Principles and Implications* 10, 60: Table 3 has the counts of Ayala, Smith and Wells (2025) | full text |
| Seale-Carlisle and Mickes (2016), *Royal Society Open Science* 3, 160300 | full text; Table 1 typed again |
| Ayala, Smith and Wells (2025), *Journal of Experimental Psychology: Applied* 31(3), 204–227 | the abstract only |
| Mickes, Flowe and Wixted (2012), *Journal of Experimental Psychology: Applied* 18, 361–376 | not again; LineupLab's counts |
| Wixted and Wells (2017), *Psychological Science in the Public Interest* 18(1), 10–65 | passages |
| Wixted, Mickes, Dunn, Clark and Wells (2016), *PNAS* 113(2), 304–309 | passages |
| Wells, Olson and Charman (2003), *Journal of Experimental Psychology: Applied* 9(1), 42–52 | passages |
| Texas Code of Criminal Procedure, art. 38.20, sections 3(d) and 5(c) | FindLaw's text |
| *Manson v. Brathwaite*, 432 U.S. 98 (1977); *Perry v. New Hampshire*, 565 U.S. 228 (2012) | passages |
| *Neil v. Biggers*, 409 U.S. 188 (1972) | **not opened**; its five factors as *Manson* lists them |
| ENFSI (2015), page 17 | not again; MatchLab's record |

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_EyewitnessLab.py`: 63 checks, 0 failed. The counts typed again from the articles; all 189 combinations of study, group and percent of the arrow keys against exact fractions, page by page, and every other whole percent from 1 to 99; the same with 12-digit numbers; every point of the nine curves; 6 million lineups played out; unusual entries; 24 quizzes.
- **`verify/verify_EyewitnessLab_beta_ver01.py`**: 24 checks, 0 failed. Names, layout at the calculator's measured letter widths, the message box, contrast on the tinted boxes, and 60 random students with 24,060 taps, keys and typed numbers.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test of 1,000 runs. They need hp-prime-kit, which was not on the computer.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The steps are in [`verify/eyewitnesslab_ver01/calculator_check.md`](../../verify/eyewitnesslab_ver01/calculator_check.md). So there is no checked file yet.

## Faults that the checks found, mended before this version

1. The first page said that each witness chose the suspect and that some "chose someone else". It says now that the suspect is the right person, or someone else.
2. A help title ran out of its page, and a study's name on the chart was 1 pixel too wide.
3. The curve for witnesses who were not sure was magenta, the color for "someone else". It is gray now.

## For ChatGPT, who copyedits the wording

All of the words are new. Help and the quiz are in `verify/eyewitnesslab_ver01/words.py`, the studies' names and conditions in `studies.json`, and the other screens in `EyewitnessLab_template.txt`, in the lines with `eyWr`, `eySay`, `TEXTOUT_P`, `eyCard` and `eyMsg`. These carry the most weight:

- The opening page (`eyWelcome`) and the first page (`eyDraw`).
- The court page (`eyCrtDr`), above all "The words are the same, but they count for less."
- The counts and the interval (`eyWhere`).
- Help 5 (Texas law) and Help 9 (the Supreme Court): plain words for a law and a holding.
- The six quotes and their reasons.

A line on a page holds about 58 letters, and a quote takes at most three lines. After a change, `python3 verify/eyewitnesslab_ver01/make_eyewitnesslab.py` writes the program again and wraps the text.

## Left alone, because round 141 has them locked

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard. They need a line for EyewitnessLab later.
