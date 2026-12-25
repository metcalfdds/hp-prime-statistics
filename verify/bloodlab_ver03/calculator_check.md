# BloodLab beta ver03 on the Virtual Calculator: the steps

**Not done yet.** One run of this list is enough: beta ver02 was never run on the Virtual Calculator, and beta ver03 has the same code. These are the 16 steps that beta ver01 went through on 24 December 2026 ([its results](../bloodlab_ver01/calculator_check.md)), with the words of beta ver03. Write what each step showed in the last column.

**Before you start:** use a clean calculator that holds only this program, and keep a picture of each step. Afterwards put the calculator's folder back as it was.

The calculator's random numbers are not the simulation's, so a seed gives other stains here than on the PC. What must hold is that the same seed gives the same stains twice, and that the numbers on a page agree with each other.

| Step | Do | It should show | It showed |
|---|---|---|---|
| 1 | Paste `candidates/BloodLab_beta_ver03.txt` into a new program named BloodLab. Edit, **Check**. Close, and collect the `.hpprgm` before anything is run. | "No errors in the program" | |
| 2 | Run it from the Program Catalog. Then Esc, and run it by typing `BloodLab` in Home, without parentheses. | The opening page both times, with "beta ver03", "One angle cannot tell you who was there or what happened." and "Teaching aid only. Not validated for clinical, forensic or legal use. Do not use for casework." No line is cut. | |
| 3 | Menu, 8 **Settings and Quit**, **Seed**, 5, Enter. Drag the magenta mark slowly along the stain with the mouse. | "New set. The checked list is empty. Place all four marks." The magnifier follows, and its two blocks sit on the marked column. | |
| 4 | Place all four marks on the last dark pixels, and leave the tail out (drag, then the arrow keys; **Mark** goes to the next). Write down W, L and the angle. | "Estimated angle" is the arcsine of W/L on another calculator. The two ends after "Approx. 95% range" are the arcsines on the page Margin of Error for This Stain. With W 8.6 and L 10.9 mm: W/L 0.7890, 52.1°, 49.1° to 55.4°. | |
| 5 | **Math**, then a key, then **Check**, then **New**. | Check: an error of a degree or less for a stain below 60°, "The true angle is within your range of ...", and the green oval on the stain's edge. New: "Stain 2" and "Saved 1", four marks to place. Then the seed 5 again: the first stain comes back. | |
| 6 | Menu 1. Drag from left to right. Press **SD** three times. | At W/L = 0.50 and an SD of 0.02: 30.0°, from 27.5° to 32.6°. | |
| 7 | Place the marks of the stain in sight. Menu 2, **Many**, **Again**. Then **Many** once more and Esc at once. **SDs**: type 9 for W. | "500 Simulated Measurements". Esc: "Stopped by Esc after ... of 500." or the whole 500, if it was faster. The SD of 9 is refused: "Enter an SD for W from 0 to 0.5 mm. Nothing was changed." | |
| 8 | Menu 3. Tap each of the five rows, then press the keys 1 to 5. **Angle** 85. **All off**. | At 30° the tail alone gives 24.6°, and the ruler alone 30.0°. All off: "All effects are off. The ovals match." | |
| 9 | Menu 4, **Fabrics**, **People**. | The words are clear of the drawings. The dot of the checked stain is blue, and "Blue dots for 1 stain. Mean error ..." counts it. | |
| 10 | Menu 5. Drag the path from level to steep. **Edge** three times. **Sizes**: the angle 40. | A 9 mm bullet at 40°: "Hole W 9.0 mm, L 14.0 mm", 40.0°, 36.4° to 43.9°, the orange endpoints 0.65 m apart. | |
| 11 | Menu 6. Sort all twelve statements, some wrong on purpose. | The labels Look, Math and Cannot are whole. "You got ... of 12 right. Tap Next to start over." Next starts again at 1. | |
| 12 | Menu 7. **Type** 4 and 8; then 500 and 500; then 8 and 4. **Kind**. **Many**. | 30.0°, 27.7° to 32.3°. The third is refused: "Length L must be at least as large as width W. Nothing was changed." | |
| 13 | **Help** from the first page: all 13 pages with the right arrow, then back. | Every line is inside its page. Pages 1 to 12 say "Tap or press Right for next. Left goes back. Esc exits." Page 5: "At 90°, the mean absolute error was about 8°." Page 7 begins "Ten examiners measured photos of horse bloodstains". Page 12 has "J Bloodstain Pattern Anal." and "NCJ 304645". | |
| 14 | Menu 8, Quit. Type `BL_VALS` in Home (Enter on an empty line would run the program again). | "BloodLab. ... checked, mean error ... degrees. See BL_VALS". Then eight numbers. The sixth is the number of stains that were checked. | |
| 15 | Set the angle of the current app to degrees (Shift, Symb), and do steps 3 and 4 again. | The same angle. | |
| 16 | With a watch: the 500 repeats, and **New** on a rough surface (Settings, **Rough surface**). | By count, a G1 needs at least 1.5 s for the repeats. The Virtual Calculator says nothing about that. | |

**Look at three places in particular,** because their new texts are the longest: Help page 7, whose 13 lines come close to the footer (step 13); the line "SD of W/L = square root of the sum of squared effects" beside its number (step 7, on Margin of Error), and the row "Ruler reads ...% high. Multiply W and L by ..." (step 8).

## Still open, on a G1 and a G2

Steps 7 (Esc) and 16 (the time), and the touch screen: does the mark follow a finger without lag, and can the ends of the oval be told from the background in class light?
