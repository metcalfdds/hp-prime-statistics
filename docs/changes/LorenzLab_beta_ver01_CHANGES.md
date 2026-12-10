# LorenzLab beta ver01: the sixth showcase program (9 December 2026, round 78)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

## Why

Roger, 9 December 2026, 10:57: "are there any new plots you would add to the Gallery/Showcase?", and at 11:00, of three more programs: "Sure add them in--we want to show off the HP and your amazing work". Bloodstains (SpatterLab) was the first and the chaos game (ChaosLab) the second. LorenzLab, the Lorenz attractor, is the third and the last of the three.

LorenzLab is a showcase program for the programmers' section of the *Statisticles* book. It is in `extras/showcase/`, and it is not one of the 64 *Statisticles*: it is in no starter pack and in no Sample of the Prime Loader.

## What it does

A point has three numbers, x, y and z. Three short rules say, at every moment, how fast each of the three numbers changes. There is no chance anywhere in the rules. The point's path is drawn with x across the screen and z up the screen, and the path makes a figure with two wings. The point circles inside one wing for a while, and now and then it crosses over to the other wing.

The rules are Edward Lorenz's of 1963, with his numbers 10, 28 and 8/3. The number 28 is called rho in the program.

- **Twins** (the page that the program opens on). Two paths start 0.001 apart: a blue path and a magenta path. At first the blue line covers the magenta line. After about 10 units of time the two paths go to different wings, and from then on one path says nothing about the other. This is the butterfly effect. The band at the top of the page says how far apart the twins are now.
- **Soft key Go** lets the paths run, and any key or tap stops them. **Soft key +10** moves the paths 10 units of time at once, and a key or a tap stops that too, at a whole unit of time. A run ends at 60 units of time, and Go and +10 are then refused with a sentence.
- **A tap on the picture** starts the paths at the place that the finger touched. **Soft key New** starts them at a place drawn at random.
- **The page of the gap** (soft key Gap). The gap is the distance between the twins. The page plots the gap against time on a scale of powers of 10, where one line up is 10 times wider. A magenta line shows the rule of thumb: the gap grows about 10 times in every 2.5 units of time. The blue line of the gap climbs along the magenta line until the gap is as wide as the wings, and then it stays there.
- **A cloud of 20 paths** (Menu). Twenty points start within 0.001 of one another. For a while the cloud is one dot, then it stretches, and at last the 20 points lie over both wings. This is the statistical point of the program: when a small error at the start grows like this, the only honest forecast is a chance, the share of the 20 points on each wing. Weather services forecast in this way.
- **rho = 14** (Menu). With 14 in place of 28, each path winds in to one of two points and stays there. Twins stay together and the gap shrinks, so a forecast holds for all time.
- **One path** (Menu) draws the wings alone.
- **Five help pages**: what you see, the butterfly effect, a forecast is a chance, when the gap shrinks, and how the picture is drawn.
- `ZX_VALS` in Home holds the number of paths, rho, the time, the start's x, y and z, the gap at the start and the gap now. The program returns one line, for example "LorenzLab: twins at time 10.0, gap 19.9; see ZX_VALS".

## How it was written

`verify/round78/make_lorenzlab.py` writes the program from `verify/round78/LorenzLab_template.txt`, as ChaosLab's build script does. The helpers for numbers, waits and pages are FieldLab's, word for word but the prefix (`zx`). The five help pages and the opening page are set by the glyph widths that were measured on the Virtual Calculator, and the build stops when a line is too wide or a page too long. The build also measures the widest text that the band can show.

**One statement moves every path.** x, y and z are lists with one number for each path, and the Prime does arithmetic on lists element by element. `diagnostics/ListMath_beta1.txt` showed this on the Virtual Calculator before the program was written, for +, -, * and / between two lists and between a list and a number, and `tools/prime_facts_v1.py` (fact 16) now makes the PC harness do the same. So a step is 24 statements whether the program moves 1 path, 2 paths or 20 paths. Each step is the classical Runge-Kutta rule of four stages, with a step of 0.01 of time.

**The lines are kept in a picture of their own.** The paths' lines are drawn in the graphic G2 and stay there. A frame is G2 copied into G1, with the red rings (or the cloud's 20 blue squares), the band and the footer drawn on top, and G1 copied to the screen in one step, so nothing flickers.

## The sources

- Lorenz, E. N. (1963), "Deterministic nonperiodic flow", *Journal of the Atmospheric Sciences* 20, 130–141. **Not read.** The three rules and the numbers 10, 28 and 8/3 are as every textbook gives them from the paper.
- Lorenz, E. N. (1993), *The Essence of Chaos*, University of Washington Press. **Not read.** His account of the day in 1961 when he typed 0.506 in place of 0.506127 is as it is widely told from the book.
- The numbers that the help pages state are counted by the verify script, and none is taken from a source: the gap's growth (10 times in every 2.5 units of time), the time at which twins part (about 10 units), what rho = 14 does, and the time at which the calculator's 12 digits leave the path that more digits give (about 20 units).

## What was searched, and the credits

The library in `D:\HP-Prime` was searched for the Lorenz attractor before the program was written. One program draws it on the Prime: Chaos Explorer v.0.1 (Nikos Koskinas, February 2026), an app that draws eight attractors in 3D and turns them. Its page of notes was read to see what it draws. LorenzLab was written new, and none of that app's code is in it; help page 5 and the header say so.

## Verification

- **The gate** (`verify/round78/gate_LorenzLab_beta_ver01.txt`): PASS; the kit's linter finds 0 errors. `tools/case_scan_v3.py --strict` finds nothing. `tools/fleet_names_v2.py` over the main set and the extras finds no clash.
- **The verify script** (`verify/verify_LorenzLab_beta_ver01.py`, with its output beside it): 43 checks, 0 failed. S, the source. A, the arithmetic: 30,000 steps compared with a replica in Python, number for number with no difference at all, for 1 path, twins and the cloud; the step against SciPy's `solve_ivp`; the two points that the paths circle; and each number of the help pages by counting, over 1,000 pairs of twins and 200 clouds. B, whole runs with every soft key, key, tap and menu item, both refusals, and the same pictures with the calculator in degrees. T, the work of the longest jobs. D, the layout. Z, the checked file.
- **The monkey test** (`verify/round78/monkey_LorenzLab_beta_ver01.txt`): 1,000 runs of 120 random events each, 1,000 OK.
- **The Virtual Calculator** (`verify/round78/vc_record_r78.txt`): Check said "No errors in the program", and the file that the calculator wrote back was collected before anything ran (`extras/showcase/LorenzLab_beta_ver01_checked.zip`). The tour, `verify/round78/vc_tour.py`, took 46 captures of every page, menu item and refusal. `verify/round78/read_tour.py` reads the captures against a model of the calculator's 12 digits: 11 checks, 0 failed. At t = 10 and at t = 20 the red rings stand where the model has the paths, to the pixel, and the gap in the band is the model's gap.
- **The other showcase programs' verify scripts** read every program of `extras/showcase/`, so all five were run again with LorenzLab in the folder, and all five pass.

## What the checks found

- **The calculator's own path and the model's path part, and that is the program's lesson.** At t = 44.2 on the Virtual Calculator the two red rings were in other places than the model of 12 digits has them, whichever way the model rounds a half. A difference in a last digit grows about 10 times in every 2.5 units of time, so no model can follow the calculator for long. The agreement to the pixel at t = 20 shows that the calculator's 2,000 steps and the model's agree to about 1 part in 1,000,000,000. The first draft of help page 4 said "after about 30 units of time" for the time at which 12 digits and 16 digits part; the count gave a median of 21 units over 30 starts, and the page now says "about 20".
- **The returned line ended a line of the Program Catalog's box with "=".** "LorenzLab: one path, t = 0.0; see ZX_VALS" breaks after "t =". The line now reads "... one path at time 0.0; see ZX_VALS".
- **The numbers under the plot of the gap stood too close to the footer**, 1 pixel from it, and the "0" under the plot touched the "0.0001" beside it. The plot is now 6 pixels shorter, with 24 pixels for each power of 10.
- **The band said "began 0.001 apart; now 0.0010 apart"**, the same gap written in two ways. Both are written with four decimals now.
- **+10 could not be stopped.** It is 1,000 steps, about 6 seconds on a G1 by the count of statements and probably more. It now looks for a key or a finger after each unit of time, and stops there.
- **A help page said that Lorenz "drew" the three rules** and that `ZX_VALS` "holds the paths". The page now says that he "took the three rules in 1963 from a model of air that is heated from below", and that `ZX_VALS` holds the number of paths.
- **The Virtual Calculator is far faster than a G1 here.** Go ran 34 units of time in well under a second on the Virtual Calculator, so the tour sends its stopping key at once.

## Device checklist (not yet run on a G1 or a G2)

1. Run LorenzLab from the Program Catalog: move the highlight to it with the up and down arrow keys, and tap Run. Does it start with no Check?
2. Tap **+10**. How many seconds does it take? (The count of statements gives about 6 seconds on a G1 as a floor.) Are the two wings drawn, with a blue line and a magenta line?
3. Tap **Go**, wait a few seconds, and press any key. Do the paths stop at once? How many units of time pass in 10 seconds?
4. Tap **Gap**. Does the blue line climb along the magenta line and then level off?
5. Tap the picture near its top left corner, then **+10**. Does the path leave the top of the picture and come back with nothing drawn wrong?
6. **Menu**, A cloud of 20 paths, then **+10** three times. Is the cloud one dot at first, and over both wings at the end? Is +10 slower than with twins, and by how much?
7. **Menu**, rho = 14, then **+10** three times. Does the path wind in to a gray cross?
8. Do taps on the six soft keys land on the right keys?

## Not yet done

- No G1 or G2 has run the program, and its speed on a G1 is not known.
- The operating guide for the book's programmers' section is a note for ChatGPT in the private repository, with screens from the tour.
