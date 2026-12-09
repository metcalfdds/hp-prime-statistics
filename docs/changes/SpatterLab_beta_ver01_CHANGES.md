# SpatterLab beta ver01: the fourth showcase program (9 December 2026, round 74)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

## Why

On 9 December 2026 at 10:57 Roger asked: "are there any new plots you would add to the Gallery/Showcase?" Three were offered, bloodstain patterns, the chaos game and the Lorenz attractor, and at 11:00 he said: "Sure add them in--we want to show off the HP and your amazing work". SpatterLab is the first. It is in `extras/showcase/`, it is not one of the *Statisticles*, and it is in no starter pack and in no Sample of the Prime Loader.

The subject is Roger's own field. A bloodstain pattern analyst asks where the blood came from, and answers in two steps: lines drawn back along the stains on the floor cross under the source (the area of convergence), and strings that rise from the stains, each at its stain's angle of impact, meet where the source was (the area of origin). The program lets a student watch both steps work, and then watch the second step go wrong when gravity bends the drops' paths.

## What it does

- **The floor, from above** (160 cm by 100 cm, 1 cm is 2 pixels). Ten bloodstains at random places, each an oval whose width over its length is the sine of the angle at which its drop hit the floor, with a tail that points the way the drop was moving. The source of the blood is a red ring. **A finger on the floor moves the source, and every stain changes its shape and its direction while the finger moves.** Soft key Lines draws a magenta line back along each long stain; the lines cross in a green ring, and the band gives the crossing and the source in cm.
- **From the side** (soft key Side; 1 cm is 1 pixel). Each drop's true path is blue, each long stain's string is magenta, the source is a red ring and the strings' mean height is a green ring, with the numbers in a panel. A finger slid up or down raises or lowers the source, from 10 to 120 cm.
- **Menu, Paths: add gravity.** Each drop leaves the source at 5 to 9 metres a second and falls along a parabola. The stains turn rounder, the lines on the floor still cross under the source, and every string passes above the source. With no measuring error the string is too high by exactly 1/2 g t², the distance that gravity pulled its drop down during a flight of t seconds, and the panel says "Too high by" so many cm.
- **Menu, Add measuring error.** Each stain's direction is off by up to 4 degrees and its width over its length by up to 4 percent, so the lines no longer cross in one point, and the green ring grows to the lines' root mean square distance from the crossing.
- **Menu, Hide the source.** The red ring and the blue paths go, the band asks "Where is the source?", and New gives new stains and a new hidden source to find with the lines and the strings.
- **One stain** (soft key Stain). A drop comes down its path at the angle of impact; the two edges of its path meet the surface W / sin A apart, and the stain is drawn from above with its W and L. A finger slid left or right changes the angle from 10 to 90 degrees.
- **Help**, four pages: what you see; the angle of impact; strings and gravity; how it is drawn. The opening page and help page 4 say "A teaching aid: not validated for forensic or legal use."
- **`SX_VALS`** stays in Home: {the stains, the source's place across and up in cm, its height in cm, the crossing's place across and up in cm, the strings' mean height in cm, 1 with gravity, 1 with measuring error}, with -1 where there is no crossing.

A stain whose width over its length is above 0.95 is nearly round and tells little about its direction, so it gets no line and no string. With fewer than two long stains, with lines that are nearly parallel, or with a crossing that is off the floor, the pages say so and give no crossing.

## How it was written

`verify/round74/make_spatterlab.py` writes the program from `verify/round74/SpatterLab_template.txt`: it puts in FieldLab's eight helpers for numbers, waits and pages with the prefix `sx`, sets the four help pages and the opening page by the glyph widths measured on the Virtual Calculator (a line never breaks inside an expression), and stops when a page runs past its last line or when the widest band or panel line is too wide. The program is 1,080 lines and 42,879 characters.

## The sources

- Balthazard, V., Piédelièvre, R., Desoille, H., and Dérobert, L. (1939), Étude des gouttes de sang projeté, *Annales de médecine légale, de criminologie, police scientifique, médecine sociale et toxicologie* 19, 265–323. Not read: its authors, title, volume and pages are as Camana (2013) cites it. Help page 2 says only that they "published a long study of projected drops of blood in 1939". The program's header writes the names without their accents, because the file is ASCII.
- Camana, F. (2013), Determining the area of convergence in bloodstain pattern analysis: a probabilistic approach, arXiv:1210.6106v2: the angle of impact as the arcsine of a stain's short axis over its long axis, and the lines that cross.
- Laan, N., de Bruin, K. G., Slenter, D., Wilhelm, J., Jermy, M., and Bonn, D. (2015), Bloodstain pattern analysis: implementation of a fluid dynamic model for position determination of victims, *Scientific Reports* 5, 11461: "The true origin of all patterns was at a height of 63.7 cm", and "the straight-line approximation overestimates the point of origin height", 91.1 cm. Help page 3 says "64 cm up at 91 cm". Their stains were on a wall; the program's are on a floor.

## What was searched, and the credits

D:\HP-Prime was searched through its index for programs about bloodstains, among about 1,650 Prime programs of other authors, and so was the Project's program library: none was found, and SpatterLab is written new. **One worksheet was found afterwards, in the same folder:** "Blood Spots" (MORAVIA Education, 2014), in which students drop ink from several heights and fit the stain's diameter to the height with the Statistics 2Var app. It has no program and asks a different question. The program's header says "No program about bloodstains was found", which is true as it stands; the worksheet is to be named there at the next version.

## Verification

- **The gate**: PASS (`verify/round74/gate_SpatterLab_beta_ver01.txt`); `tools/case_scan_v3.py --strict` and `tools/fleet_names_v2.py`: nothing; `tools/screen_text_v1.py`: 0 places.
- **`verify/verify_SpatterLab_beta_ver01.py`**: 51 checks, 0 failed (its output is beside it). Among them: `sxCalc` with straight paths against numpy for 4,000 stains; with gravity, the launch angle against the roots that numpy finds, the landing place, and the angle of impact from the drop's time of flight; `sxEst` against numpy's least squares in 600 cases; the two exact facts of help page 3 (every string through the source with straight paths; each string too high by 1/2 g t² with gravity); every refusal; a model of the calculator's 12 digits, in which every number that a page shows read the same in 399 cases; the page of one stain at its 81 angles; what the floor and the side view draw against what they list in 120 states; every soft key, key, tap, drag, menu item, refusal and Cancel; the hidden source; and the same 1,051 shapes with the calculator in degrees.
- **One frame while a finger drags** is 850 PPL statements on the floor and 1,485 in the side view, about 0.25 s on a G1 at 0.17 ms a statement (a floor: a drawing command costs more). The program has no job longer than one frame.
- **The monkey test**: 1,000 runs of 120 events, 1,000 OK (`verify/round74/monkey_SpatterLab_beta_ver01.txt`).
- **The Virtual Calculator** (2.4.2, build 2026-09-09; `verify/round74/vc_record_r74.txt`): Check said "No errors in the program" at 11:55, and the file that the calculator wrote back, collected before anything ran, is `extras/showcase/SpatterLab_beta_ver01_checked.zip`. The tour of 12:16 to 12:21 has 42 captures in `verify/round74/vc_spatterlab/`; `verify/round74/read_tour.py` reads 16 of them and finds each page's rings where its words say they are.

## What the checks found

- **Six of the program's variables were spelled like locals of other programs** (`sxX`, `sxY`, `sxU`, `sxN`, `sxD`, `sxR`). Only routine names are shared on the calculator, so nothing clashed; they were renamed (`sxStX`, `sxStY`, `sxUn`, `sxNs`, `sxDs`, `sxWL`) so that no word of the program is a word of another.
- **The stains were hard to read at 3 pixels half wide** in the first picture, so they are 4 pixels half wide and up to 24 half long.
- **A string is cut off at the top of the side view only with measuring error**: with none, the highest string that this floor allows passes 183.9 cm above the crossing, just under the plot's top at 184 cm. The verify script builds a case with measuring error to try the cut.
- **A lost key press in the tour.** One Enter did not reach the program (the Virtual Calculator loses about one press in eight where a page waits by polling `GETKEY`), so the page "p17" of the tour still has the measuring error on. The second part of the tour sent every key again when the screen did not change.

## Device checklist (not yet run on a G1 or a G2)

1. Run SpatterLab from the Program Catalog. Does it start with no Check?
2. Touch the floor and slide the finger. Does the source follow the finger, and how many frames a second do the stains redraw at? (The count says about 4 on a G1.)
3. Soft key Side, then slide a finger up and down. Does the source's height follow?
4. Menu, Paths: add gravity. Does the panel say "Too high by" a number of cm?
5. Soft key Stain. Does the angle follow a finger slid left and right, and do the + and - keys change it by 5 degrees?
6. Do taps on the six soft keys land on the right keys?
7. Is the dark red of the stains easy to tell from the bright red ring of the source on the calculator's screen?

## Not yet done

- **A G1 and a G2**: SpatterLab has run on neither.
- **Air.** The program leaves out the drag of the air, which slows a drop and bends its path further; help page 3 says so.
- **The chaos game and the Lorenz attractor**, the two other new showcase programs.
