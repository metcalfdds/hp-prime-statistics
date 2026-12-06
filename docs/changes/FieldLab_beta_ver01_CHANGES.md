# FieldLab beta ver01: a showcase program for the programmers' section (6 December 2026)

*The first of three programs that show off the HP Prime's graphics in the programmers' section of the* Statisticles *book: one from physics, one from engineering and one from mathematics. Roger, 6 December 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one from mathematics that really show off the HP's graphics....". For physics he chose the electric field ("I kinda' like the electric field"), for engineering the bridge truss, and for mathematics the Mandelbrot set.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FieldLab is not one of the *Statisticles*. It is kept in `extras/showcase/`, the way Sudoku is kept in `extras/sudoku/`, and it is in no starter pack and in no Sample of the Prime Loader. Whether the starter pack or the Loader should offer the three showcase programs is Roger's decision.

## What it is

The electric field of up to six electric charges. The screen's field is 16 cm across and 10 cm up, with a grid of 1 cm squares.

- **The charges** are discs: red for a + charge and blue for a − charge. Each charge is 1, 2 or 3 nC (nanocoulombs, billionths of a coulomb), and a bigger charge has a bigger disc. Each has a letter, A to F.
- **The field lines** are dark gray. They show which way a small + charge would be pushed at each point. Twelve lines for each nC leave each + charge, and each line ends on a − charge or runs off the screen. A small arrowhead on each line points along the field.
- **The volt rings** are colored lines. Every point on one ring has the same voltage. The rings are 150 volts apart, from −750 to 750 volts: red for + volts, blue for − volts, and gray for 0 volts.
- **A finger drags a charge.** While the finger is down, the page shows arrows on a grid of 8 by 5 points, so that it keeps up with the finger. When the finger lifts, the lines and the rings are drawn again.
- **A tap on a charge picks it**: three green rings mark it, and the band at the top gives its size and its place. The soft key Size, or the + and − keys, change its size; Delete takes it out; the menu flips its sign.
- **A tap on empty space puts the probe there.** The band gives the field E in newtons per coulomb and the voltage V in volts at that point, and a magenta line is the field line through it.
- **Add + and Add −** put a new charge of 1 nC at the probe, or in the free place nearest the middle.
- **The menu** has five sets of charges to start with (+ and −; two + charges; +2 nC and −1 nC; four charges in a square; two rows of three), Flip the picked charge, Hide or Show the field lines and the volt rings, Take the probe away, Help and Quit.
- **Four help pages**: what you see; Coulomb's law, with the numbers for 1 nC at 1 cm and the history; things to try; and how the picture is drawn, for programmers.
- **FD_VALS** in Home: {the charges, the net charge in nC, the probe's E in N/C (−1 when there is no probe), the probe's V in volts (0 when there is no probe)}.

## The physics and the drawing

- E = k q / r² and V = k q / r, with k = 8.9875517923 × 10⁹ N m²/C² (CODATA 2018). One pixel is 0.0005 m, so with q in nC and r in pixels, E = 35,950,207.1692 q / r² and V = 17,975.1035846 q / r. One nC at 1 cm gives 89,875.5 N/C and 898.8 V, which help page 2 gives as 89,900 N/C and 899 volts.
- **A field line** is followed in steps of 1.5 to 6 pixels, a quarter of the distance to the nearest charge, by the midpoint method (a Runge–Kutta method of order 2), for at most 400 steps (`vxTr`, line 437). A line from a + charge that reaches a − charge is counted there; each − charge then gets the lines it is still short of, started in the widest gaps between the lines that came in (`vxFill`, line 481; `vxLines`, line 774).
- **The volt rings** come from the volts at 1,066 points, 41 across and 26 down, 8 pixels apart, by the marching squares method (`vxRings`, line 713; `vxCell`, line 695; `vxLev`, line 647). Where a ring crosses a side of a square is interpolated in T = ln(1 + V/150) (and −ln(1 − V/150) below 0), which follows 1/r near a charge much better than V does.
- **The picture is kept in the graphic G2** (`vxRender`, line 826), and the page copies it to G1 and draws the probe, the picked charge and the band over it (`vxDraw`, line 886). While the picture is drawn, a key or a finger stops it at once (`vxPoll`, line 317), and the main loop takes the press as if the drawing had finished.
- **Every angle goes through the unit the calculator is set to** (`vxU`, `ASIN(1) / 1.5707963267949`), so the picture is the same in degrees.
- The helpers are NetworkLab's (and so FishLab's), word for word but the prefix `vx`.

## The sources

- **Coulomb, 1785**: the American Physical Society's *APS News* of June 2016, "June 1785: Coulomb Measures the Electric Force", which tells how Coulomb measured the force between charges with his torsion balance.
- **Faraday, 1837**: Faraday, M. (1838), Experimental researches in electricity, eleventh series, *Philosophical Transactions of the Royal Society of London, 128*, read 21 December 1837. Its table of contents has a part "Induction in curved lines". I read the title page and the table of contents, not the whole paper. Help page 2 says that Faraday "showed that the push can follow curved lines, and he pictured it as lines of force".
- No program like FieldLab was found in `D:\HP-Prime`, with its index of about 72,000 files, or in the Project's program library.

## Checks

- **The gate**: PASS (`verify/round58/gate_FieldLab_beta_ver01.txt`). The kit's parser stops at the file-level `LOCAL` lines after `EXPORT FD_VALS;`, which is the kit's limit. `case_scan_v3 --strict`, `fleet_names_v2` over `programs/`, `candidates/` and FieldLab, and `screen_text_v1` find nothing.
- **`verify/verify_FieldLab_beta_ver01.py`**: 53 checks, 0 failed, with the checked file.
  - The field and the volts agree with numpy to 1 part in 10¹² for 600 random sets of charges.
  - Along every field line of four sets of charges on one line, the flux (a number that stays the same along a true field line) moves by less than 0.01.
  - For four charges in a square, the program's lines stay within half a pixel of SciPy's `solve_ivp` over their first 150 pixels.
  - The volt rings are the same, piece for piece, as a model of the same method, and, more than 20 pixels from a charge, each piece stands within half a pixel of the place where the volts are exactly the ring's (0.41 pixels at most).
  - Every soft key, key, tap, drag, menu item and refusal is driven, along with a drawing stopped by a tap and by a key, the four help pages, the same picture with the calculator in degrees, and the widest texts.
- **The monkey test**: 1,000 runs of 120 random events each, 1,000 OK (`verify/round58/monkey_FieldLab_beta_ver01.txt`).
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 25 captures (`verify/round58/vc_record_FieldLab.txt`). The probe's "E = 7,800 N/C and V = 0 volts" agrees with numpy (7,803.32 N/C and 0). The first file's tour found one thing to change: the orange rings of a picked charge were hard to tell from the red volt rings round a + charge, so the mark is now three green rings.

- **Codex's review of pull request #82** found one fault, and it was real. When a key stopped the drawing after a charge had moved, and the program then ended, FD_VALS kept the probe's E and V from before the move. A probe that a moved charge now covered was also still counted. The probe's numbers are now worked out on their own (`vxProbeNum`) before FD_VALS is written at the end. The verify script's B17a and B17b fail on the first file and pass on this one.

## Device checklist

1. Time the first picture on a G1 and on a G2 (the Virtual Calculator took about a second, on a fast computer).
2. While a picture is drawn, tap Add +: the drawing should stop at once, and the new picture should have three charges.
3. Drag a charge slowly and quickly: the arrows should follow the finger.
4. Tap empty space for the probe, and read E and V.
5. Menu, Other charges, each of the five sets.
6. The four help pages; Esc; the returned line.

## Unresolved

- Not run on a G1 or a G2, so its speed there is not known.
- The names: "FieldLab" and the prefix `vx` are new, and no other program uses them.
- Whether the three showcase programs go into the starter pack and the Prime Loader is Roger's decision.
