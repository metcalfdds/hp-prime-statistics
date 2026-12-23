# PhotoGramLab beta ver01: a new candidate for Volume III (23 December 2026)

*Round 131. Roger, 23 December 2026: "yes, build it now, for Volume III. ChatGPT's PhotoGramLab note in the BUS has the description. Treat it as the starting point, and where it leaves something open, use your own rulebook and the four-point testing standard."*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the idea, the direction and the decisions are the author's; the description was written with ChatGPT (OpenAI); the program, the reading of the sources and the checks were done with Claude (Anthropic).*

PhotoGramLab is a candidate (`candidates/README.md`). It is not one of the 64 *Statisticles*, it is in no starter pack and in no Sample of the Prime Loader, and it is not on the website. It goes into `programs/` in a round of its own after Roger has run it on a calculator and says so.

## What it is

How tall is the person in the photo? The program draws a made-up photo from a security camera: a room, a door, a floor of tiles, and a person whose height only the program knows. The student places four marks with a finger and the arrow keys: the head, the feet, and the foot and the top of the door. A magnifier shows the pixels around the mark. The program then works out the height, and **Check** shows the real one.

The point of the program is what stands behind that number.

| Page | What it shows |
|---|---|
| **Math** | Every step, with the numbers of the student's own marks. It also gives the answer that comes from counting pixels alone, and says why that answer is wrong. |
| **Near and far** | A finger moves one person of 178 cm toward the camera and away. By pixels alone the height changes with every step. With perspective it stays 178 cm. |
| **Margin of error** | The seven inputs (four marks, the horizon, the point where the uprights meet, the size of the reference), what the SD of each one does to the height, and which one matters most. **Many** measures the same photo 500 times with random errors, to test the formula. |
| **Sources of error** | Shoes, posture, a wrong size for the door, a platform, and a lens that bends lines. Each can be switched on for 40 made-up people. The page keeps bias (the average error) apart from precision (the SD of the errors). |
| **Class study** | Estimates beside real heights: the bias with its 95% *t*-interval, and the range for one more person. The data are a made-up class of 12, the student's own checked photos, or two lists of the student's (D1 and D2, or C1 and C2). |
| **How many people fit** | The proportion of US men and women whose height is inside the range, and how many that is among 100,000 adults. |
| **Your own photo** | The student types the rows of a real photo. **Meet** finds where two lines cross, for the horizon and for the uprights. |

Settings has three cameras (260 cm up and tilted 18 degrees; 300 cm and 22 degrees; 150 cm and level), two references (the door, or four floor tiles), and a seed, so that a whole class can measure the same photos. There are ten help pages. `PG_VALS` in Home holds the height, its SD, the height by pixels, the photos checked, the average error, and the SD of the errors.

**It says plainly that a height does not say who a person is.** The sentence is on the opening page, on help page 7, and on the page How many people fit, which puts a number on it: a height of 178 cm with a margin of 4 cm fits 20,723 of 100,000 adults. The opening page and the last help page also say that the program is a teaching aid and not a tool for casework.

## The method

The horizon crosses everything that stands on the floor at the height of the camera. So the rows of a photo give each height as a proportion of the camera's height:

(foot − top)/(foot − horizon) × (V − horizon)/(V − top)

V is the row where the uprights would meet when the camera is tilted. For a level camera the second part is 1. The door's known height gives the camera's height, and the camera's height gives the person's. This is the method of Criminisi, Reid, and Zisserman (2000), written here for a camera that was not rolled to a side.

The margin of error adds up the squares of what each input's SD does to the height, and takes 1.96 SDs each way.

## What is a choice and not a measurement

The program says so on its screens.

- **The SDs at the start** (0.5 pixel for a mark, 0.5 for the horizon, 30 for V, 0.5 cm for the door; larger ones for the student's own photo) are choices. **SDs** changes them. Each one is limited to a tenth of the length that it blurs, because the formula fails for larger ones.
- **The sizes on Sources of error** (shoes 3 cm, posture 4 cm, the door 2 cm, a platform 10 cm, the lens 4%) are examples. **Sizes** changes them.
- **The margin holds the errors of measuring alone.** Shoes, posture and a wrong reference are not in it, and the page says so under the table.
- **The curves of How many people fit** are normal curves. Their averages are printed in the CDC's tables. Their SDs, 7.5 cm for men and 6.9 cm for women, are worked out from the 5th and 95th percentiles in those tables.

## The sources

Every fact was read in the source itself (`verify/round131/source_facts.json`).

- Criminisi, A., Reid, I., and Zisserman, A. (2000). Single view metrology. *International Journal of Computer Vision, 40*(2), 123–148.
- SWGDE. *Best Practices for the Forensic Use of Photogrammetry*, version 1.2 (January 13, 2022).
- Alberink, I., Hoogeboom, B., and Bolck, A. (2009), abstract B23, and Alberink, I., Edelman, G., and Hoogeboom, B. (2008), abstract D85, American Academy of Forensic Sciences.
- Fryar, C. D., and others (2021). Anthropometric reference data for children and adults: United States, 2015–2018. *Vital and Health Statistics, 3*(46), Tables 9 and 11.

## Checks

- **The gate**: PASS (`verify/round131/gate_output.txt`). The case scan found nothing, and the names of its 92 routines clash with no other program's.
- **`verify/verify_PhotoGramLab_beta_ver01.py`**: 72 checks, 0 failed. The arithmetic is compared with a camera written on its own as a matrix, in 360 made photos; the SD of the formula agrees with 200,000 random repeats within 3%; SciPy agrees on the *t*-intervals and the curves; every key, every Cancel, every refusal and every message box is driven.
- **The four-point standard**, `verify/standard/tests/test_PhotoGramLab.py`: 146 checks, 0 failed, in the second runner. It works the pages out again from the numbers that they show.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator**: Check says "No errors in the program". All pages and all ten help pages were seen on its screen. A film of a dragged mark, about 50 looks a second, shows the mark and the magnifier following the finger with no blank picture (`verify/round131/calculator_check.md`).
- **Time**: by a count of its statements, the longest job, the 500 repeats of Many, takes about 8 seconds on a G1, and a page about 0.1 second. No calculator has timed it yet.

## Faults that the checks found, mended before this version

Each has a saved test.

1. **A division by zero** in Many when the SDs were so small that the height's SD rounded to 0. It now refuses with a sentence.
2. **A list with a word in it** stopped the class study. It now says which list holds something that is not a number.
3. **An interval that ends at 0.0** was called a bias. The page now says that 0 is at the edge and that it is too close to call.
4. **A typed 178.25 became 178.3** on How many people fit. The page now keeps what was typed.
5. **An impossible height from a student's own rows** (below 1 cm or above 100 m) was shown with a warning. It is now refused when it is typed.
6. **Numbers rounded in different places** did not add up on the class page. The page now works from the numbers that it shows.
7. **Every new calculator showed the same people.** The calculator's `RANDOM` starts at the same place on a calculator that is new or was reset, so a whole class would have seen one photo. Without a seed the program now mixes in the clock. Two factory-clean Virtual Calculators showed the same first two photos before the change, and other photos after it.

## What the photos themselves teach

Marks can only stand on whole rows, and the door does not move between photos. So the rounding of the door's two marks goes into every height in the same direction. With perfect marks this bias is from −1.3 cm to +1.7 cm, by camera and reference, and the errors around it have an SD of about 0.8 cm. Help page 1 explains it. A student who checks ten photos can see it on the class page.

## Device checklist (what to look at first on a calculator)

1. The opening page: "PhotoGramLab", "beta ver01", and the red sentence that a height does not say who a person is.
2. **Drag a mark with a finger**, then use the arrow keys. The magnifier follows. Does it keep up on a G1?
3. Mark goes to the next mark, and so does a tap on its line in the list.
4. After four marks: the height, its margin, and the height by pixels alone.
5. Check: the real height, and green lines at the right rows.
6. Menu, Margin of error, Many: **time it on a G1** (about 8 seconds expected). Esc stops it.
7. Menu, Near and far: drag the person.
8. Menu, Sources of error: tap each source, or press 1 to 5.
9. Menu, Class study, Data, with your own lists in D1 and D2.
10. Menu, Your own photo: Set, and Meet. A refusal says why, and the numbers from before stand.
11. Settings: a seed, the level camera, and the floor tiles.
12. Quit, and `PG_VALS` in Home.

## Unresolved

- Not run on a G1, a G2, an iPhone or an iPad.
- The program works with a camera that was not rolled to a side, a lens that keeps straight lines straight, and a person and a reference that stand upright on the same level floor. Help page 8 says so.
- ChatGPT recorded a further idea of Roger's in the BUS on 23 December 2026, after this work began: a scene-mapping page (reference points, scale, baselines and triangulation, with their uncertainty). It is not in this version.
- The text of Volume III does not mention the program yet. That is ChatGPT's part.
