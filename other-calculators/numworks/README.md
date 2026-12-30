# *Statisticles* for the NumWorks

*15 December 2026. Roger D. Metcalf, DDS, JD, DFSc. Written with AI assistance: the questions, the direction, and the decisions are the author's; the code, the drafting, and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

Five small programs in Python for the NumWorks calculator. The NumWorks is a fine calculator, but it is not as capable as the HP Prime, so each of these shows one idea with one picture, is changed with the arrow keys, and says on its notes page (press OK) what the HP Prime's version adds.

**Download all of them at once:** [Statisticles_NumWorks.zip](https://github.com/metcalfdds/hp-prime-statistics/raw/main/other-calculators/numworks/Statisticles_NumWorks.zip), which holds the seven script files and a short note on putting them on the calculator.

| Program | What it shows | Script files for the calculator |
|---|---|---|
| STATDIST | Probabilities and percentiles for the 17 distributions of the HP Prime's StatDist that the NumWorks's own Distributions app does not have, with a picture of the curve | [statdist.py](scripts/statdist.py), [sdui.py](scripts/sdui.py), and [sdmath.py](scripts/sdmath.py): all three are needed, and `statdist` is the one to run |
| BAYESTREE | A tree of 10,000 people for one test: why most positive tests are false alarms when the condition is rare | [bayestree.py](scripts/bayestree.py) |
| CICATCHER | Fifty confidence intervals: what "95% confident" means | [cicatcher.py](scripts/cicatcher.py) |
| POWERVIZ | Two curves and the power of a test: how the true change, n, and alpha decide it | [powerviz.py](scripts/powerviz.py) |
| SAMPDIST | The curve of single values and the narrower curve of sample means: the standard error | [sampdist.py](scripts/sampdist.py) |

## Putting them on the calculator

NumWorks's support page (<https://numworks.com/support/connect/script>) gives the steps: connect the calculator to the computer with its USB cable, log into a NumWorks account on NumWorks's website, add each file as a new script in the "My scripts" section, with exactly the file's name (`statdist`, `sdui`, `sdmath`, and so on), and click "Send to my calculator". On the calculator, open the Python app, highlight the script, press the right arrow to reach the three dots, press OK, and choose "Execute script". Back stops a program, which is how the NumWorks stops every Python program.

The files in `source/` are the same programs with heavy comments for students and programmers to read (the calculator copies have the comments taken out, because comments take storage on the calculator), and each program's notes say what it shows, which keys do what, and how it was checked.

## What has been tested

**These programs have not yet run on a real NumWorks.** They ran on NumWorks's own simulator, built for our own testing from NumWorks's published code (software version 26.1.0), and their arithmetic was checked against SciPy, as each program's notes describe. How fast they redraw and how the keys feel on a real calculator are not yet known, and only version 26.1.0 of the calculator's software was tried.

**DISCLAIMER: these programs are teaching and demonstration aids. They are not validated for forensic, clinical, or legal use; do not rely on their results for legal purposes.**
