# Round 58: FieldLab beta ver01, the first showcase program (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

At 11:19 on 6 December 2026 Roger wrote: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one from mathematics that really show off the HP's graphics....". Asked which, he chose the electric field ("I kinda' like the electric field"), the bridge truss and the Mandelbrot set. At 11:26: "GO on with electric field". This round is the electric field: FieldLab beta ver01, in `extras/showcase/`, which is not one of the *Statisticles* and is in no starter pack and no Sample of the Prime Loader. What it is, and why, is in [the change note](../../docs/changes/FieldLab_beta_ver01_CHANGES.md).

Before writing it, D:\HP-Prime was searched through its index (`Library_Index.db`, about 72,000 files) and the Project's program library was searched too. Neither has a program that draws an electric field. For the truss there are two: Eddie Shore's WTRUSS (2015), which works out the forces at a Warren truss's two supports, and RLado's PrimeMatTruss, a set of matrix functions; neither draws anything. For the Mandelbrot set there are four: Stefan Wolfrum's (2013), Simon Bryntse's (2024, under the GPL), Günter Schink's Mandelbrot Explorer in Python (2021–2022), and a Julia set program.

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/FieldLab_beta_ver01.txt` | the program, 1,360 lines, written new |
| `../../extras/showcase/FieldLab_beta_ver01_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_FieldLab_beta_ver01.py`, `../verify_FieldLab_beta_ver01_output.txt` | the verify script and its output: 53 checks, 0 failed |
| `gate_FieldLab_beta_ver01.txt` | the gate's record: PASS |
| `monkey_FieldLab_beta_ver01.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FieldLab.txt`, `vc_fieldlab/` | the two Checks and the tour on the Virtual Calculator (2.4.2, build 2026-09-09), with 25 captures |

## What was found

- **The first draft drew 8 field lines for each nC.** Drawn in the harness and looked at, the picture was thin, so it draws 12.
- **An arrowhead at the middle of a line** was off the screen for a line that runs far off the screen and back. The arrowhead now stands at the middle of the part of the line that is on the screen.
- **A charge's letter** went off the screen for a charge at the right edge, and into the band for a charge at the top (the verify script's widest pages). The letter now goes to the left of the disc at the right edge and under it at the top.
- **The picked charge's orange rings** were hard to tell from the red volt rings round a + charge on the Virtual Calculator. The mark is now three green rings, and a note is orange.
- **Codex's review of pull request #82**: when a key stopped the drawing after a charge had moved, and the program then ended, FD_VALS kept the probe's numbers from before the move. `vxProbeNum` now works them out again before the program ends, and the verify script checks it (B17a, B17b).
- **The harness captures a screen at each `BLIT_P`**, before the band of progress that `vxShow` writes after it, so the verify script counts the screens of progress from the texts drawn (`h.texts`), not from the screens.

## Not yet done

- **A G1 and a G2.** FieldLab has not run on either, so its speed there is not known; the Virtual Calculator drew each picture in about a second.
- **The truss and the Mandelbrot set**, the two other showcase programs.
- **Lessons Learned.** The findings above go into the next letter of Lessons Learned, after pull request #81 (round 57), which makes v7zzzb, is merged; writing a new letter on this branch would clash with it.
