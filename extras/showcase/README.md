# Showcase programs for the programmers' section

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

Programs that show off the HP Prime's graphics, for the programmers' section of the *Statisticles* book. Roger, 6 December 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one from mathematics that really show off the HP's graphics....". He chose the electric field for physics, the bridge truss for engineering, and the Mandelbrot set for mathematics.

These programs are not *Statisticles*. Like Sudoku in `../sudoku/`, they are kept apart from the 36 programs in `programs/` and from the candidates in `candidates/`, and they are in no starter pack and in no Sample of the Prime Loader. Each one is checked by the same rules as a *Statisticle*: the gate, `case_scan_v3`, a verify script that drives every key, tap and refusal, the monkey test, and a Check and a tour on the Virtual Calculator, with its checked file beside it.

| Program | What it shows | Status |
| --- | --- | --- |
| `FieldLab_beta_ver01.txt` | **The electric field** of up to six charges: field lines from the + charges to the − charges, colored volt rings, charges that a finger drags, and a probe that gives the field and the voltage at a point. Help page 4 tells how the picture is drawn. | Checked and toured on the Virtual Calculator (round 58); not yet on a G1 or a G2. Change note: `docs/changes/FieldLab_beta_ver01_CHANGES.md`. |
| `TrussLab_beta_ver01.txt` | **A truss bridge** (Warren, Pratt or Howe) with a load that a finger drags across: each bar blue when stretched and red when squeezed, thicker for a bigger force, and the picked bar's force for every place of the load in a plot under the bridge. Help page 4 tells how the forces are worked out. | Checked and toured on the Virtual Calculator (round 59); not yet on a G1 or a G2. Change note: `docs/changes/TrussLab_beta_ver01_CHANGES.md`. |
| `MandelLab_beta_ver01.txt` | **The Mandelbrot set** in color: a tap zooms in 4 times about the place tapped, as deep as the calculator's numbers go, with six famous places in the menu and three sets of colors. MicroPython draws the picture inside the PPL program, six times as fast as PPL, and PPL draws the same picture when Python does not answer. Help page 4 tells how. | Checked and toured on the Virtual Calculator (round 60); not yet on a G1 or a G2. Change note: `docs/changes/MandelLab_beta_ver01_CHANGES.md`. |

Each program's `_checked.zip` holds the file that the Virtual Calculator wrote back after Check, collected before anything ran, with a note on how to load it.
