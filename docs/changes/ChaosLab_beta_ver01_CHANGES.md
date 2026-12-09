# ChaosLab beta ver01: the fifth showcase program (9 December 2026, round 77)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

## Why

Roger, 9 December 2026, 10:57: "are there any new plots you would add to the Gallery/Showcase?", and at 11:00, of three more programs: "Sure add them in--we want to show off the HP and your amazing work". Bloodstains (SpatterLab) was the first. ChaosLab, the chaos game, is the second, and the Lorenz attractor is still to come.

ChaosLab is a showcase program for the programmers' section of the *Statisticles* book. It is in `extras/showcase/`, and it is not one of the 64 *Statisticles*: it is in no starter pack and in no Sample of the Prime Loader.

## What it does

A figure has corners, and one point jumps about inside it. One move of the game: a corner is drawn at random, and the point jumps part of the way toward that corner. Every place where the point lands is marked. Chance alone chooses every corner, and still a pattern appears.

- **The page of the game.** The corners are discs with the letters A, B, C and so on, each in its own color, and each point takes the color of the corner that came up. Soft key **Step** makes one move and shows it: a black dot where the point was, a gray line toward the corner, a red ring where the point is now, the corner's letter, and the chance that the corner had. Soft key **+1,000** makes 1,000 moves, and the **+** key makes 100; the page is drawn again after every 100 points, so the pattern is seen growing. The **−** key clears the points.
- **A finger drags a corner.** At each new place the points are cleared and 150 new ones are marked, so the pattern follows the finger. When the finger lifts, 850 more points make 1,000.
- **Eight rules** (soft key **Rule**): the triangle with the jump halfway (the Sierpinski triangle); the square with the jump halfway, which shows no pattern at all, because the points fill the square evenly; the square where the corner that came up last may not come up again at once, which does show a pattern; the pentagon with the jump 0.618; the hexagon with the jump 2/3; the carpet (the 4 corners of a square and the 4 middles of its sides, with the jump 2/3); Barnsley's fern, which has four moves with the chances 0.01, 0.85, 0.07 and 0.07; and a rule of the student's own, with 3 to 8 corners and a jump from 0.3 to 0.8.
- **The page of the shares** (soft key **Shares**). For each corner, a bar shows the share of the moves that went toward that corner, and a black line shows the corner's chance. After a few moves the bars are uneven, and after thousands of moves each bar is close to its line. This is the statistical point of the program: chance decides how often each corner comes up, the shares settle near the chances as the moves pile up, and the rule of the game decides which places the point can reach.
- **A loaded corner** (Menu, "Chances: load corner A"). Corner A gets the chance 1/2, and the other corners share the other half. The pattern keeps its shape, and the part near A gets more of the points.
- **Five help pages**: what you see, why a pattern appears, chance and the long run, the fern, and how the picture is drawn.
- `KG_VALS` in Home holds the rule's number, the number of corners, the jump, the number of points, the count for each corner, and the corners' pixels. The program returns one line, for example "ChaosLab: Triangle, 20,000 points; see KG_VALS".

The picture holds 20,000 points at most. A 21st thousand is refused with a sentence, and nothing is added.

## How it was written

`verify/round77/make_chaoslab.py` writes the program from `verify/round77/ChaosLab_template.txt`, as SpatterLab's build script does. The helpers for numbers, waits and pages are FieldLab's, word for word but the prefix (`kg`). The five help pages and the opening page are set by the glyph widths that were measured on the Virtual Calculator, and the build stops when a line is too wide or a page too long. The build also measures the widest text of the band and of the line under the picture, for every rule and every corner's letter at 20,000 points.

**The loop for 1,000 points is short on purpose.** A G1 takes about 0.17 ms for each PPL statement. The first build sent every point through two routines, `kgMove` and `kgDot`, 26 statements for each point, so +1,000 took about 4.4 seconds on a G1 by that count, and the fern 6.3 seconds. The program now has a short loop of its own for the two plain cases, a figure whose corners have equal chances and the fern: 6 statements for each point of a figure, and about 10 for the fern. By the same count +1,000 takes about 1.0 second for the triangle and 1.6 seconds for the fern, and one place of a dragged corner takes 0.18 seconds. The rule with no corner twice, and a loaded corner, keep to `kgMove` and `kgDot` (about 3.9 to 4.6 seconds for 1,000 points). The verify script shows that the short loops mark the same points as the two routines: every pixel and every color of whole runs is compared with a replica in Python that draws the same random numbers.

## The sources

- Barnsley, M. F. (1988), *Fractals Everywhere*, Academic Press, Boston. **Not read.** The year is the one in the catalogue of the Texas A&M University Libraries, and the fern's four moves and their chances are as they are widely given from the book.
- Sierpinski, W. (1915), "Sur une courbe dont tout point est un point de ramification", *Comptes rendus de l'Académie des sciences* 160, 302–305. **Not read.**
- That Michael Barnsley named the chaos game: Lynch, P. (2014), "The Chaos Game", thatsmaths.com, read on 9 December 2026.
- That the square with the jump 1/2 fills evenly, that the square with no corner twice gives a pattern, and that the carpet comes from 8 points and the jump 2/3: Weisstein, E. W., "Chaos Game", *MathWorld*, and the page "Chaos game" of Wikipedia, both read on 9 December 2026. The verify script checks each of these by counting, and it works out the jump at which the small copies of a regular figure just touch.

## What was searched, and the credits

The library in `D:\HP-Prime` was searched for the chaos game before the program was written. Two programs play it on the Prime: the Sierpinski triangle in HP's workshop handout "Programming in HP PPL" (10,000 points, colored from red to blue), and Wes Loewer's IFS ver 0.2 (iterated function systems, the fern among them). Both were looked at to see what each one draws. ChaosLab was written new, and none of their code is in it. The program's header and its help page 5 say so.

## Verification

- **The gate** (`verify/round77/gate_ChaosLab_beta_ver01.txt`): PASS; the kit's linter finds 0 errors. `tools/case_scan_v3.py --strict` finds nothing (its first run found a routine `kgFoot` beside the color `kgFOOT`, and the routine is now `kgBase`). `tools/fleet_names_v2.py` over the main set and the extras finds no clash.
- **The verify script** (`verify/verify_ChaosLab_beta_ver01.py`, with its output beside it): 48 checks, 0 failed. S, the source. A, the arithmetic: each rule's corners, jump and chances; 48,000 moves compared one by one with the replica in Python; and the facts that the help pages state, each by counting or by geometry (the triangle's empty middle, the square that fills evenly, the square with no corner twice, the pentagons and hexagons that just touch, the carpet's empty middle, the fern's bounds, the long-run shares); and a model of the calculator's 12 digits. B, whole runs with every soft key, key, tap, drag and menu item, every refusal and Cancel, and the same pictures with the calculator in degrees. T, the work of the longest jobs. D, the layout of 547 different screens. Z, the checked file.
- **The monkey test** (`verify/round77/monkey_ChaosLab_beta_ver01.txt`): 1,000 runs of 120 random events each, 1,000 OK.
- **The Virtual Calculator** (`verify/round77/vc_record_r77.txt`): Check said "No errors in the program", and the file that the calculator wrote back was collected before anything ran (`extras/showcase/ChaosLab_beta_ver01_checked.zip`). The tour, `verify/round77/vc_tour.py`, took 62 captures of every page, rule and refusal. `verify/round77/read_tour.py` reads the captures pixel by pixel: 9 checks, 0 failed. The calculator draws its own random numbers, so its pictures cannot be compared with the harness's. What the reader checks is what the rule says about every point: on every capture, every colored pixel lies in the small copy of the figure at the corner of its color, within 1.5 pixels, and no pixel lies in the triangle's middle or in the carpet's middle ninth.

## What the checks found

- **A page's text was one pixel too wide.** "Square, no corner twice.  Soft key Step makes one move of the game." is 313 pixels, and the band holds 312. The build script stopped, and the sentence is now "... makes one move."
- **The sentence about a move was too long for one line** with a jump such as 0.618: "Move 20,000: corner H came up; the point went 0.618 of the way to H." is 324 pixels. The band now names the corner and its chance, and the line under the picture says how far the point jumped.
- **The label "100.0%" above a bar** is 35 pixels wide, and its width was 34. The width is 36 now.
- **Help page 2 said too much.** "A jump halfway toward corner A lands in the half-size triangle at corner A, wherever the point was" is true only for a point inside the big triangle, and the program starts the point anywhere. The page now says "wherever in the big triangle the point was", and the verify script checks both cases.
- **Check S7 of the other showcase programs' verify scripts had failed since round 74**, and nobody had run FieldLab's script since then. S7 said that none of a program's names is spelled like any word of the other programs, and it read their comments too; SpatterLab's header credits FieldLab's helpers. `verify/round77/mend_s7.py` makes S7 read the other programs' code and leave their comments out, in the four scripts, and all four pass again.

## Device checklist (not yet run on a G1 or a G2)

1. Run ChaosLab from the Program Catalog: move the highlight to it with the arrow keys, and tap Run. Does it start with no Check?
2. Tap **Step** a few times. Does each move show the gray line, the black dot and the red ring?
3. Tap **+1,000**. How many seconds does it take, and is the pattern seen growing in ten steps? (The count says about 1 second on a G1 for the triangle.)
4. Put a finger on corner A and drag it. Does the pattern follow the finger, and how quickly? (The count says about 5 pictures a second on a G1.)
5. **Rule**, Fern, then **+1,000** six times. Is the fern clear, and are its four colors easy to tell apart?
6. **Rule**, Square, no corner twice, then **+1,000**. How many seconds? (The count says about 4.)
7. **Shares**. Are the bars and the black lines easy to read?
8. Do taps on the six soft keys land on the right keys?

## Not yet done

- No G1 or G2 has run the program.
- The operating guide for the book's programmers' section is a note for ChatGPT in the private repository, with screens from the tour.
- The Lorenz attractor, the third of the three, is still to write.
