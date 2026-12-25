# BloodLab beta ver01 on the Virtual Calculator

**Done on 24 December 2026**, by another Claude session on the author's PC, on a factory-clean Virtual Calculator with the program as it is here (2,099 lines). It reported its results in the project's shared log, and the last column is taken from there. The pictures of every step and the checked file are on that PC, and not in the repository.

**15 of the 16 steps came out as written.** Step 2 had a fault in its own words, which are corrected here. Nothing wrong was found in the program. A real Prime has not run it.

**To do the steps again:** start with a clean calculator that holds only this program, and keep a picture of each step. Afterwards put the calculator's folder back as it was.

The calculator's random numbers are not the simulation's, so a seed gives other stains here than on the PC. What must hold is that the same seed gives the same stains twice, and that the numbers on a page agree with each other.

| Step | Do | It should show | It showed |
|---|---|---|---|
| 1 | Paste `candidates/BloodLab_beta_ver01.txt` into a new program named BloodLab. Edit, **Check**. Close, and collect the `.hpprgm` before anything is run. | "No errors in the program" | "No errors in the program". 171 KB in the Program Catalog. |
| 2 | Run it from the Program Catalog. Then Esc, and run it by typing `BloodLab` in Home, without parentheses. | The opening page both times. No line is cut. | The opening page both ways, every line whole. The step used to say `BloodLab()`, which is a "Syntax Error" in Home. |
| 3 | Menu, 8 **Settings and Quit**, **Seed**, 5, Enter. Drag the magenta mark slowly along the stain with the mouse. | The magnifier follows, and its two blocks sit on the marked column. | The magnifier followed in all 8 looks. |
| 4 | Place all four marks on the last dark pixels, and leave the tail out (drag, then the arrow keys; **Mark** goes to the next). Write down W, L and the angle. | The angle is the arcsine of W/L on another calculator. The margin's ends are the arcsines on the page Margin of error. | W 8.6, L 10.9 mm, W/L 0.7890: 52.1°, margin 49.1° to 55.4°. The PC gives the same arcsines. |
| 5 | **Math**, then a key, then **Check**, then **New**. | Check: an error of a degree or less for a stain below 60°, the true angle inside the margin, and the green oval on the stain's edge. New: stain 2, four marks to place. Then the seed 5 again: the first stain comes back. | Yours 52.1°, true angle 52°, inside the margin. The seed 5 brought the same picture back, point for point. |
| 6 | Menu 1. Drag from left to right. Press **SD** three times. | At W/L = 0.50 and an SD of 0.02: 30.0°, from 27.5° to 32.6°. | As written. |
| 7 | Place the marks of the stain in sight. Menu 2, **Many**, **Again**. Then **Many** once more and Esc at once. **SDs**: type 9 for W. | 500 repeats. Esc: "Stopped by Esc after ..." or the whole 500, if it was faster. The SD of 9 is refused with its range. | 95.4% and 96.4% inside the margin. **"Stopped by Esc" was not seen**: the 500 were done before Esc arrived. The SD of 9 was refused. |
| 8 | Menu 3. Tap each of the five lines, then press the keys 1 to 5. **Angle** 85. **All off**. | At 30° the tail alone gives 24.6°, and the ruler alone 30.0°. | 24.6° and 30.0°. Every line answered a tap and its key. |
| 9 | Menu 4, **Fabrics**, **People**. | The words are clear of the drawings. The dot of the checked stain is blue. | As written. |
| 10 | Menu 5. Drag the path from level to steep. **Edge** three times. **Sizes**: the angle 40. | A 9 mm bullet at 40°: W 9.0, L 14.0, 40.0°, margin 36.4° to 43.9°, 0.65 m apart. | As written. The path followed the drag from 81° to 11°. |
| 11 | Menu 6. Sort all twelve statements, some wrong on purpose. | The labels Look, Math and Cannot are whole. The last page counts the right ones. | Ten wrong on purpose: "2 of 12 right". The labels are whole. |
| 12 | Menu 7. **Type** 4 and 8; then 500 and 500; then 8 and 4. **Kind**. **Many**. | 30.0°, from 27.7° to 32.3°. The third is refused. | As written; 500 on 500 gave 90.0°, from 87.7° to 90.0°. Many: 94.6%. |
| 13 | **Help** from the first page: all 13 pages with the right arrow, then back. | Every line is inside its page. | As written. |
| 14 | Menu 8, Quit. Type `BL_VALS` in Home (Enter on an empty line would run the program again). | Eight numbers. The sixth is the number of stains that were checked. | 4.6, 12.9, 20.9, 19.8, 22, 2, −0.25, 0.2121, after two stains. |
| 15 | Set the angle of the current app to degrees (Shift, Symb), and do steps 3 and 4 again. | The same angle. | The same stain and the same 52.1°. Four more pages were the same in degrees. |
| 16 | With a watch: the 500 repeats, and **New** on a rough surface (Settings, **Surface: rough**). | By count, a G1 needs at least 1.5 s for the repeats. | About 0.2 s each. **This says nothing about a G1 or a G2.** |

## Notes from that run

- **A rough stain** with the marks on the tips of its bumps read 90.0° where the truth was 70°. The page said why, and the margin, 63.9° to 90.0°, held the truth. Help page 3 warns about the bumps.
- **Started from Home,** the program's menus, forms and message boxes were drawn over the Home screen, not over the program's page. It was not compared with a start from the Program Catalog. Look at it on a real Prime.

## Still open, on a G1 and a G2

Steps 7 (Esc) and 16 (the time), and the touch screen: does the mark follow a finger without lag, and can the ends of the oval be told from the background in class light?
