# TrussLab beta ver01: the second showcase program (6 December 2026)

*The second of three programs that show off the HP Prime's graphics in the programmers' section of the* Statisticles *book. Roger, 6 December 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one from mathematics that really show off the HP's graphics...."; for engineering he chose the bridge truss.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

TrussLab is not one of the *Statisticles*. Like FieldLab, it is kept in `extras/showcase/`, and it is in no starter pack and in no Sample of the Prime Loader.

## What it is

A truss bridge 24 m long, in six panels of 4 m, with a load that a finger drags across.

- **Three trusses**: Warren (triangles with three equal sides of 4 m, 13 joints and 23 bars), Pratt and Howe (square panels 4 m high, 12 joints and 21 bars, the diagonals leaning down toward the middle in the Pratt and up toward the middle in the Howe). The soft key Truss goes from one to the next.
- **Each bar is colored by its force**: blue for tension (stretched), red for compression (squeezed), and thin gray for no force. A bar is drawn thicker for a bigger force, from 1 pixel to 8 pixels at the largest force that a load of 100 kN can put into any bar of that truss.
- **The load** is from 10 kN to 100 kN (50 kN at the start), and a finger drags it along the bridge or along the plot. The bars change color and width while the finger moves. The left and right arrow keys move it half a metre, and + and − (or Load + and Load −) change it by 10 kN.
- **The supports' forces** are green arrows with their values, by the lever rule.
- **A tap on a bar picks it** (green lines beside it), and so do the up and down arrow keys. The plot under the bridge shows the picked bar's force for every place of the load (its influence line), blue above the middle line and red below it, with a mark at the load's place now.
- **Roll** sends the load across the bridge in 49 steps of half a metre and then puts it back; a key or a finger stops it.
- **The menu**: the three trusses, Roll the load across, The bar with the most force, Help and Quit.
- **Four help pages**: what you see; the three famous trusses, with their dates; things to try; how the forces are worked out.
- **TS_VALS** in Home: {the truss (1 Warren, 2 Pratt, 3 Howe), the load in kN, its place in m from the left end, the largest tension, the largest compression, the left support's force and the right support's force, all in kN}.

## How the forces are worked out

- **The method of joints**: each joint stands still, so the forces on it add up to nothing, across and up. With two equations for each joint, there are as many equations as unknowns (the bars and the three support forces): 26 for the Warren and 24 for the Pratt and the Howe.
- `jwSolve` (line 335) solves them by Gaussian elimination with partial pivoting, written in PPL, five times over: once for a load of 1 at each of the five bottom joints between the supports. It does this once for each truss, and `jwSetType` (line 408) keeps the answers.
- `jwForce` (line 440) then finds the forces for any load at any place as a mix of two of those answers: the deck hands a load between two joints to those two joints by the lever rule. That is why the page keeps up with a finger.
- A force smaller than a billionth of the load is set to 0. A force is shown with one decimal after 0.0000001 is added to it, so that a force that is exactly half-way between two tenths is rounded up on the calculator's 12 digits as it is on paper.

## The sources

- **Howe (1840) and the Pratts (1844)**: Tennessee Department of Transportation, "History of a Truss Bridge". It says that the Howe truss's diagonals are in compression and its uprights in tension, and the Pratt's the other way round. Help page 2 says this for a load in the middle, and the verify script (A6) checks it.
- **Warren and Monzani (1848)**: F. E. Griggs in *STRUCTURE* magazine, which gives their English patent of 15 August 1848.
- I read each page's passage on the date, not the whole page.

## Credits

Written new. D:\HP-Prime has two truss programs. Eddie Shore's WTRUSS (2015) works out the supports' forces of a Warren truss, and RLado's PrimeMatTruss is a set of matrix functions for the stiffness method. Neither draws anything, and none of their code is in TrussLab. The helpers are FieldLab's (and so NetworkLab's and FishLab's), word for word but the prefix `jw`.

## Checks

- **The gate**: PASS (`verify/round59/gate_TrussLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2` and `screen_text_v1` find nothing.
- **`verify/verify_TrussLab_beta_ver01.py`**: 41 checks, 0 failed, with the checked file.
  - The trusses are written again in Python from the header.
  - `jwSolve` agrees with numpy's solve to about 1E-12.
  - With the program's forces every joint is in balance, for 180 random loads and places.
  - The method of sections gives the same middle bottom bars.
  - The same elimination in 12 digits gives the same text for every bar, every load and every pixel of the deck (156,650 texts).
  - Every key, tap, drag, menu item and refusal is driven, along with Roll and Roll stopped by a key, the help pages and the widest pages.
- **The monkey test**: 1,000 runs of 120 random events each, 1,000 OK (`verify/round59/monkey_TrussLab_beta_ver01.txt`).
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 20 captures (`verify/round59/vc_record_TrussLab.txt`). Every force read on the screens agrees with numpy: 72.2, 28.9, 19.2, 11.5, 60.0 and 113.1 kN.

## Device checklist

1. Time the first page and each Truss key on a G1 and on a G2. Each truss's equations are solved once, the first time it is shown.
2. Drag the load slowly and quickly, on the bridge and on the plot: the bars should keep up with the finger.
3. Roll, and stop a roll with a tap.
4. Tap a bar near another bar: the nearer bar should be picked.
5. The four help pages; Esc; the returned line.

## Unresolved

- Not run on a G1 or a G2.
- A real bridge carries its own weight as well as the load; TrussLab leaves that weight out, and help page 4 says it is a teaching aid, not for design.
