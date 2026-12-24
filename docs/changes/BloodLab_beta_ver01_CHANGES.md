# BloodLab beta ver01: at what angle did this drop of blood land? (24 December 2026)

*From the design suggestion of 23 December 2026 in the shared log: "Proposed BloodLab / impact-geometry teaching application". Roger, 24 December 2026: "Please carry on!"*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the program, the reading of the sources and the checks were done with Claude (Anthropic).*

BloodLab is a candidate for Volume III (`candidates/README.md`). It is not one of the *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. **It has run in simulation and on the Virtual Calculator, and not on a real Prime** (a G1 or a G2). What the Virtual Calculator showed is in [`verify/bloodlab_ver01/calculator_check.md`](../../verify/bloodlab_ver01/calculator_check.md).

## What it teaches

A drop that falls straight down leaves a round stain. A drop that lands at a slant leaves a long one. So a stain's width over its length gives the angle, and the angle has a margin of error.

| Page | What the student does and sees |
|---|---|
| **The stain** (first page) | Drags four marks to the left end, right end, top and bottom of a made-up stain. A magnifier shows the edge. The width, the length, the angle and its 95% margin follow. **Check** gives the true angle, the error, and what the tail says about the direction. |
| **Math** | Every step from the pixels to the angle, and why it is an arcsine. |
| **Steep stains** | The curve of the angle against W/L. A finger drags along it, and the same error in W/L grows from a few degrees to many. |
| **Margin of error** | How much the width and the length each add to the margin. **Many** measures the stain 500 times to test it. |
| **What goes wrong** | Five mistakes to switch on and off: the tail is counted, the blood spreads, the camera leans, bumps are counted, the ruler is off. Four of them move the angle. The wrong ruler does not. |
| **What studies found** | Ten examiners' errors at five known angles, with the student's own as blue dots; and stains made at 30° on glass and six fabrics. |
| **A bullet hole** | The same formula for a hole in a thin wall: a path to drag, a clean, torn or crushed edge, and how far apart the ends of the margin are some meters back. |
| **What can one mark show?** | Twelve statements to sort: seen on the mark, worked out from W and L, or not in one mark at all (a weapon, a person, a time). |
| **Your own numbers** | The student's own W and L, with SDs, for a stain or a hole. |
| **Help** | 13 pages, with the sources. |

`BL_VALS` in Home keeps W, L, the angle, the two ends of its margin, the number of stains checked, their average error and the SD of the errors.

**Measured geometry and conclusions are kept apart**, as the design suggestion asked. The opening page says that an angle does not say who, or what happened. The page of twelve statements is about nothing else.

## What was there already

**SpatterLab** (`extras/showcase/`) starts where BloodLab ends: many stains, the place where their lines cross, and strings to the origin. It takes the angle of each stain as given. BloodLab is about measuring one mark, and its help points to SpatterLab. **PhotoGramLab** has the same kind of marks, magnifier and margin, for a person's height in a photo. Its small helpers for commas, keys and pages are used here under another prefix.

## What is a choice and not a measurement

- **The SDs at the start:** 0.1 mm for W and 0.2 mm for L on a smooth surface, 0.3 and 0.4 mm on a rough one. The help says that they are choices, and **SDs** changes them.
- **The sizes of the five mistakes** and **the torn and crushed edges** of the bullet hole are made up. The pages say so.
- **The gray lines behind the ten examiners** are our own fit. If W/L is off by an SD of 0.055 at every angle, their SDs at 30°, 45°, 60° and 75° follow roughly. The paper does not give that number.
- **A tail below 60° and none above** is a rule of this program. Real stains are less tidy.
- **The formula for the margin** needs small SDs. For the student's own numbers they may reach a quarter of W or a tenth of L.
- **The made-up stains are true ovals.** That makes them easier than real ones, and a page says so.

## The sources, and how much of each was read

The facts used are in `verify/bloodlab_ver01/source_facts.json`, and a check compares the program with that file. The texts were read on 24 December 2026 through a web reading tool, which returns text and not the printed page. **Please have somebody hold the two tables against the papers before a class relies on them.**

| Source | Read | Used for |
|---|---|---|
| Kowalske, Snively, Oleiwi, and Williams (2025). *Forensic Science International: Reports* 11, 100418. [doi 10.1016/j.fsir.2025.100418](https://doi.org/10.1016/j.fsir.2025.100418) | the article | the formula; Table 2, ten examiners |
| Drazdik, Hammond, Worst, and Oechsle (2024). *Forensic Science International* 361, 112096 | the article | stains made at 30° on glass and six fabrics |
| ASB Technical Report 033, first edition (2017) | the report | the meaning of angle of impact, directionality |
| Hicklin and others. *Black Box Evaluation of Bloodstain Pattern Analysis Conclusions*, report 304645 to the National Institute of Justice | most of it | 75 analysts, 192 patterns, 11.2% of the answers wrong where the cause was known |
| Liscio and Moore. *A large-scale study of bloodstain ellipse marking* | abstract | 454 people; an average error close to 8° at 90° |
| Mattijssen and Kerkhoff (2016). *Forensic Science International* 262, 204–211. [doi 10.1016/j.forsciint.2016.03.039](https://doi.org/10.1016/j.forsciint.2016.03.039) | abstract (PubMed) | a rod against the oval for bullet holes |
| Walters and Liscio (2020). *Journal of Forensic Sciences* 65, 1120–1127. [doi 10.1111/1556-4029.14309](https://doi.org/10.1111/1556-4029.14309) | abstract (PubMed) | drywall, better below 64° |
| Liscio and Imran (2020). *Forensic Science International* 317, 110504. [doi 10.1016/j.forsciint.2020.110504](https://doi.org/10.1016/j.forsciint.2020.110504) | abstract (PubMed) | sheet metal, considerable errors |

The help marks the four that were read as abstracts.

## Checks

- **R** (`verify/bloodlab_ver01/check.R`): the angle, the SD of W/L and the margin for 416 marks, unusual ones among them. The program gives R's numbers in all of them, with the calculator in radians and in degrees. In R's simulations the margin holds the true angle about 95% of the time (94.7% to 95.3%).
- **`verify/verify_BloodLab_beta_ver01.py`**: 63 checks, 0 failed.
- **The four-point standard**, `verify/standard/tests/test_BloodLab.py`: 141 checks, 0 failed, in the second runner. It works every page out again from the numbers that the page shows.
- **The monkey test**: 1,000 runs of random keys, taps and entries, all OK.
- **The gate**: PASS. No name clashes with another program.
- **Time**: by a count of its statements, the longest job, 500 repeats, takes about 1.5 seconds on a G1 at least. On the Virtual Calculator, which is much faster, they took about 0.2 seconds. No real Prime has timed it.
- **The pictures** in `verify/bloodlab_ver01/screens_simulation.png` are drawn by the simulation, and its letters are not the calculator's.

- **The Virtual Calculator** (24 December 2026, by another Claude session on the author's PC): Check says "No errors in the program". Of the 16 steps, 15 came out as written. The other had a fault in the step's own words, not in the program: in Home, `BloodLab()` with its parentheses gives "Syntax Error", and `BloodLab` without them runs. With the current app in degrees, the same four marks gave the same angle.

**Not run:** a G1, a G2, an iPhone or an iPad. So the time of the 500 repeats, the line "Stopped by Esc" on the page Many (the Virtual Calculator is done before Esc arrives), and the marks under a real finger are not checked yet.

**The program's own first lines are out of date.** They still say that it has run in the PC simulation only. They were left alone, because the text that was tested has to stay the text that is here. The next version changes them. The checked file is on the author's PC and not in the repository.

## Faults that the checks found, mended before this version

1. **A soft key's label was too long.** "Not here", "Measure", "Formula" and "SD 0.05" would have been cut at the edge of their keys. They are "Cannot", "Look", "Math" and "SD" now.
2. **"Expected: about 97.5%" was too low.** Where the margin ends at 90°, up to 99.7% of the repeats fall inside it. The page says "97.5% or more" there.
3. **An SD of 0.0004 was shown as 0.** Numbers are kept to 0.001 now, with a sentence, and SDs that round to 0 are refused.
4. **Names that differed only in their capitals**, which the calculator takes for one name, were changed.
5. **Two sentences that did not agree** on the page Margin of error, when both sides of the margin are equal, became one.

## For ChatGPT, who copyedits the wording

All of the words on the screens are new. The help is in `verify/bloodlab_ver01/help_text.py`, in plain sentences. The other pages are in `verify/bloodlab_ver01/BloodLab_template.txt`, in the lines with `wbSay`, `wbLn`, `TEXTOUT_P` and `wbMsg`. These carry the most weight:

- The opening page: "The stains are made up. An angle does not say who, or what happened. This is a teaching aid, not a tool for casework."
- The question of the first page: "At what angle did this drop land?" and "Drag the magenta mark to the oval's edge. Leave the tail out."
- The margin: "95% margin of the measuring alone", "The SDs are choices. The margin counts small random errors and no others: see What goes wrong, in Menu."
- The twelve statements and their reasons (the routine `wbQSet`), and the three answers: "Look: you can see it or measure it on the mark itself." "Math: you can work it out from W and L." "Cannot: one mark cannot show it, however well you measure."
- Your own numbers: "It holds for a clean oval on a hard, smooth, flat surface, measured without the tail."

A line on a page holds about 60 letters. After a change, `python3 verify/bloodlab_ver01/make_bloodlab.py` writes the program again and wraps the help.

## If it is taken in

The README lines that list the candidates were left alone, because round 140 (BetaDistLab) has them locked. They need one line for BloodLab. A calculator check comes first, then the author's word.
