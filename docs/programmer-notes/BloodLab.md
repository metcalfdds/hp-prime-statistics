# BloodLab: notes for programmers

`programs/BloodLab_beta_ver05.txt`. PPL only. One exported routine, `BloodLab()`, one exported list, `BL_VALS`, and 82 private routines, all named `wb...`.

It is a program of Volume III, written on 24 December 2026 and taken into `programs/` on 28 December 2026 (round 143; Roger: "Put them all in please"). It was made and tested in the PC simulation, and the same afternoon the 16 steps were run on the Virtual Calculator on Roger's PC with beta ver01. Beta ver02 and beta ver03, of 25 December, have the same math and ChatGPT's wording. On 28 December the 16 steps were run with beta ver03, all as listed. None has been on a real HP Prime. Its page stands here because the way it is built belongs to the same story as the others. The last parts, its history and its tests, were written by hand while it was a candidate.

## What it does

A drop of blood that falls straight down leaves a round stain. One that lands at a slant leaves a long one, and the width over the length gives the angle. BloodLab asks the student to measure one made-up stain, and shows how far off the answer can be.

- **The stain:** four marks to drag to the ends and edges of an oval, a magnifier, and the width, the length, the angle, and its 95% margin. **Check** gives the true angle.
- **Math** shows every step. **Steep stains** shows why the same small error costs a few degrees at 30° and many near 90°. **Margin of error** tells how much the width and the length each add, and **Many** measures the stain 500 times to test the margin.
- **What goes wrong** has five mistakes to switch on and off. **What studies found** draws the errors of ten examiners from a published table. **A bullet hole** uses the same formula for a thin wall.
- **What can one mark show?** gives twelve statements to sort: seen on the mark, worked out from it, or not in one mark at all.
- **Your own numbers** takes a width and a length from the student. Help has 13 pages.
- It leaves `BL_VALS` in Home: W, L, the angle, the two ends of its margin, the number of stains checked, their average error, and the SD of the errors.

## How it is built

- **The file is written by a script.** `verify/bloodlab_ver03/make_bloodlab.py` puts it together from a template with the routines, a file with the help text, and 20 small helpers taken from PhotoGramLab and renamed. The script wraps the help pages. With `--check` it compares, so a change made by hand in the program is noticed.
- **The formula:** A = arcsin(W/L), the angle with the surface. `wbGo` works out the ratio, the two parts of its SD, the margin, and the angle.
- **The margin goes through the formula.** The two ends of W/L ± 1.96 SDs are each turned into an angle. The angle does not change in a straight line near 90°, so a margin of the form "angle ± something" would be wrong there, and it could pass 90°.
- **Each step uses the rounded number that the page shows.** A student who repeats the lines on Math gets the numbers on Math.
- **Degrees and radians both work.** `wbInit` measures the calculator's angle unit once and keeps it in `wbUn`. The program changes no setting for it.
- **Random errors need no sine.** `wbNorm` is the polar method of Marsaglia and Bray, so it gives the same in either unit.
- **One pixel is 0.1 mm.** The stain's width is a whole number of pixels. The stain is drawn once into the hidden picture `G2`; each frame copies it into `G1`, adds the marks, the magnifier, and the words, and goes to the screen in one piece.
- **The magnifier is one command.** `BLIT_P` with ten arguments copies 25 by 15 pixels to a place four times as large in each direction.

## Decisions, and why

- **Geometry and conclusions are kept apart.** The opening page says "One angle cannot tell you who was there or what happened." and "Do not use for casework." The page of twelve statements is about nothing else.
- **The range is marked "Random error only".** It counts small random errors. The five mistakes on What goes wrong are of the other kind, and **Many** says that a bias does not show there.
- **What was made up is said to be made up:** the SDs at the start (0.1 and 0.2 mm on a smooth surface, 0.3 and 0.4 on a rough one), the sizes of the mistakes, the torn edges of the bullet hole. The gray lines behind the ten examiners are our own fit, and not a number of the paper.
- **The stains are true ovals,** which makes them easier than real ones. A page says so.
- **A tail below 60° and none above** is a rule of this program. Real stains are less tidy.
- **The formula has limits, and the form keeps to them.** It needs small SDs, so for the student's own numbers they may reach a quarter of W or a tenth of L.
- **The next stain does not depend on what the student does in between.** With a seed, each new stain draws the seed of the one after it (`wbNSd`). The pages in between can use random numbers as they like.
- **Without a seed the clock is mixed in** (`wbSet0`), because `RANDOM` starts at the same place on every new calculator and a whole class would see the same stains.
- **Every wait for a finger has an end.** A reading of `MOUSE` can stay "down" on some hardware, so `wbDrain` gives up after one second and `wbDrag` after 20.
- **SpatterLab goes on from here.** It takes the angle of each stain as given and looks for the place where many stains meet. BloodLab is about measuring one.

## What we learned

The first four were found by the checks on the PC, before the first version.

- **A soft key is narrower than the word one has in mind.** "Not here", "Measure", "Formula", and "SD 0.05" would have been cut. They are "Cannot", "Look", "Math", and "SD".
- **An expected proportion can depend on the case.** "Expected: about 97.5%" was too low. Where the margin ends at 90°, up to 99.7% of the repeats fall inside it, because nothing can come out above 90°. The page says "97.5% or more" there.
- **An SD of 0.0004 was shown as 0.** Typed numbers are kept to 0.001 now, with a sentence that says so, and an SD that rounds to 0 is refused.
- **Two names that differ only in capitals are one name** on the calculator. Some such names were found and changed.
- **Two sentences on one page can each be right and still disagree.** On Margin of error, two of them did when both sides of the margin were equal. They are one sentence now.
- **On the Virtual Calculator nothing wrong was found in the program, and one thing in our own instructions.** Fifteen of the 16 steps came out as listed. The other told the tester to type `BloodLab()` in Home, and that gave "Syntax Error". The name alone, without the parentheses, opened the program. Lessons Learned had said so since October (section 16), and the step was written without a look there.
- **A calculator on a PC can be too fast to test.** The 500 repeats of **Many** were over in about a tenth of a second, before Esc arrived, so the line "Stopped by Esc" could not be seen there.
- **What earlier programs had taught was built in from the start:** the clock in the random start, a stream of random numbers that other pages cannot move, `G1` given its size before every frame, and refusals that name the range. [The faults that taught the most](FaultsThatTaughtTheMost.md) tells where each of these comes from.

## Limits, and what is not done

- **It has not been on a G1, a G2, an iPhone, or an iPad.** How fast it is there, "Stopped by Esc", and a finger on the glass are still to be tried. The checked file from the Virtual Calculator is `verify/round143/checked/BloodLab_beta_ver03_checked.zip`.
- By a count of its statements, the 500 repeats take at least 1.5 seconds on a G1. No real calculator has timed them.
- The two published tables (Kowalske and others, 2025, Table 2; Drazdik and others, 2024) were held against the papers by ChatGPT on 25 December, and they agree. A person has not done that. The three papers on bullet holes were read as abstracts only, and the help marks them.
- One stain, one flat surface. No curve of flight, no origin, no cause.

## Its history in the repository

- **First there:** 24 December 2026 (commit `1010543`), from a design suggestion of 23 December in the shared log. It came to the main branch the same day with pull request 150.
- **Now:** beta ver03 (25 December 2026), 2,122 lines, 88,335 characters, 83 PPL routines. Beta ver02 and beta ver03 change the words of beta ver01 and no line of its math (`verify/bloodlab_ver03/only_words.py`).
- **Its notes:** `docs/changes/BloodLab_beta_ver01_CHANGES.md`, `..._ver02_CHANGES.md` and `..._ver03_CHANGES.md`.
- Nobody recorded how long the work took, so no such number is given here.

## Its tests

All but the last two ran in a simulation on a PC, and all of these ran again on beta ver03.

- **`verify/bloodlab_ver03/check.R`:** R works out the angle, the SD of W/L, and the margin for 416 marks, unusual ones among them. The program gives the same numbers in all of them, in radians and in degrees. In R's simulations the margin holds the true angle 94.7% to 95.3% of the time.
- **`verify/verify_BloodLab_beta_ver03.py`:** 64 checks, 0 failed. The last one, added on 28 December, compares the source with the checked file from the Virtual Calculator.
- **`verify/standard/tests/test_BloodLab.py`:** 141 checks, 0 failed, in the second runner. It works out every page again from the numbers that the page shows.
- **Random use:** 1,000 runs of keys, taps, and typed values chosen by chance, all OK.
- **The gate:** PASS, and no name clashes with another program (`verify/bloodlab_ver03/gate_output.txt`).
- **On the Virtual Calculator, with beta ver01:** Check says "No errors in the program", and 15 of the 16 steps of `verify/bloodlab_ver01/calculator_check.md` came out as listed (24 December 2026). The other had a fault in its own wording, told above. The angle and the margin of the measured stain were worked out again on the PC and agree. **With beta ver03,** on 28 December 2026: "No errors in the program", and all 16 steps of `verify/bloodlab_ver03/calculator_check.md` as listed, with pictures. Beta ver02 was not run there; its code is the same.
- **On a real HP Prime:** not run yet.
