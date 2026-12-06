# Round 60: MandelLab beta ver01, the third showcase program (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

The third of the three showcase programs that Roger asked for on 6 December 2026: for mathematics, the Mandelbrot set. MandelLab is in `extras/showcase/` beside FieldLab (round 58) and TrussLab (round 59), and it is not one of the *Statisticles*. What it is, and why, is in [the change note](../../docs/changes/MandelLab_beta_ver01_CHANGES.md).

## The files

| File | What it is |
| --- | --- |
| `../../extras/showcase/MandelLab_beta_ver01.txt` | the program, 889 lines, written new: PPL with one `#PYTHON` block |
| `../../extras/showcase/MandelLab_beta_ver01_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_MandelLab_beta_ver01.py`, `../verify_MandelLab_beta_ver01_output.txt` | the verify script and its output: 48 checks, 0 failed |
| `py_engine.py` | runs the program's `#PYTHON` block in CPython beside the harness, with a stub of `hpprime`, and keeps the picture's blocks apart from the harness's drawing lists |
| `monkey_run.py`, `monkey_MandelLab_beta_ver01.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK, on a copy whose engines draw only their first pass |
| `gate_MandelLab_beta_ver01.txt` | the gate's record: PASS |
| `vc_record_MandelLab.txt`, `vc_mandellab/` | the Check and the tour on the Virtual Calculator (2.4.2, build 2026-09-09), with 40 captures |
| `read_picture.py`, `read_tour.py`, `read_tour_output.txt` | a capture's picture beside the model, pixel for pixel: 14 of 15 pictures exact |
| `../../diagnostics/PyFloatProbe_beta1.txt` | the probe that measured MicroPython's numbers (52 binary digits), its speed beside PPL's, and `hpprime.fillrect`, on the Virtual Calculator before MandelLab was written |

## What was found

- **The whole set was not whole** at 3.2 wide: the picture's 192 rows reached 0.96 up and down, and the set reaches about 1.12. It is now 3.84 wide about −0.75.
- **The band's first line was 367 pixels wide** at the deepest zoom, where the band has 312. The magnification moved to the second line.
- **The middle of the picture is a PPL number of 12 digits**, so at the deepest zoom that MicroPython's numbers allow, a tap at −1.75 could land up to 16 pixels from the place tapped. The narrowest picture now also depends on the middle (`zkWMin`), and a tap lands within a quarter of a pixel.
- **On the 12 digits of a calculator, the PPL engine's pictures** are the binary64 ones at the whole set. Near the edge with 512 steps, about 2 pixels in 100 take another colour, beside fewer than 1 in 200 for binary64 (both against 34 digits). The header says so.
- **On the Virtual Calculator, MicroPython drew the whole set in 0.6 s and PPL in 3.6 s.** Every pixel of 14 pictures was the model's. At 1,024 steps, 16 of 61,440 pixels were not, all on points of 768 or more steps.
- **A key pressed while Python drew was kept for GETKEY** on the Virtual Calculator, and a finger was still on the screen for MOUSE, so the key or the tap that stopped a drawing then acted on the page.
- **The harness keeps every shape ever drawn.** A picture is 61,440 blocks, copied into G2, into G1 and onto every screen, and ten pictures filled the memory. `py_engine.py` keeps the blocks apart, lets a large filled rectangle cover what is under it, and stretches the 10-argument `BLIT_P` as the calculator does.

- **Codex's review of pull request #83**: Back could hand PPL a view narrower than 3E-7 that MicroPython had drawn. The PPL engine now widens such a view to 3E-7 first (verify script, B16; the Virtual Calculator's `codex_c1` to `codex_c4`). The file was Checked again, and the checked zip, the gate's record, the monkey test and the verify output are of this file.

## Not yet done

- **A G1 and a G2.** MandelLab has not run on either.
