# MandelLab beta ver01: the third showcase program (6 December 2026)

*The third of three programs that show off the HP Prime's graphics in the programmers' section of the* Statisticles *book. Roger, 6 December 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one from mathematics that really show off the HP's graphics...."; for mathematics he chose the Mandelbrot set.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

MandelLab is not one of the *Statisticles*. Like FieldLab and TrussLab, it is kept in `extras/showcase/`, and it is in no starter pack and in no Sample of the Prime Loader.

## What it is

The Mandelbrot set in color, 320 by 192 pixels, under a band of two lines and above the soft keys.

- **Each pixel is a number c** (a complex number: a part across and a part up). z starts at 0 and becomes z² + c again and again. If z stays near 0, c is in the set and the pixel is black. Otherwise the pixel's color says how many steps z took to get farther than 2 from 0. The colors go round every 32 steps.
- **A tap zooms in 4 times** about the place tapped, and the program keeps going as deep as the calculator's numbers allow. The arrow keys move the picture by a quarter of its width, + and − zoom in and out, Back goes to the picture before (the last 30 are kept), and Out zooms out 4 times.
- **Steps** doubles the number of steps, from 32 to 1,024 and round to 32 again; deep in, more steps show more of the edge and take longer. **Colors** goes through three sets of 32 colors.
- **The menu**: six Places to visit (the whole set, Seahorse Valley, Elephant Valley, a small copy of the set, a spiral, and branches), Draw with PPL only (or Draw with MicroPython), Fewer steps, Help and Quit.
- **The band**: the first line gives the middle of the picture and the steps; the second gives how many times the picture is magnified and which engine drew it in how many seconds (green for MicroPython, magenta for PPL), or that it was stopped (orange).
- **The picture comes in four passes**: blocks of 8 by 8 pixels, then 4, 2 and 1, each point worked out once, so that the whole picture shows at once and then sharpens. A key or a tap stops the drawing, and the key or the tap then does what it does on the page.
- **Four help pages**: what you see, with the history (Mandelbrot's pictures of 1979 and 1980, and the name that Douady and Hubbard gave the set in the early 1980s); numbers with two parts; things to try; how it is drawn.
- **MB_VALS** in Home: {the middle across, the middle up, the width, the steps, the engine that drew the last picture (1 MicroPython, 2 PPL), the milliseconds it took}.

## How it is drawn: MicroPython inside a PPL program

- **The Python engine** (`#PYTHON zkPyDraw`, line 284) lives in the program's own file and is run by `PYTHON(zkPyDraw)` in `zkRender` (line 510): Route A of Lessons Learned section 8. PPL puts the middle, the width, the steps and the palette in five EXPORTed variables, MB_CX, MB_CY, MB_W, MB_IT and MB_PAL. Python reads them with `hpprime.eval`, draws each block with `hpprime.fillrect`, and writes one number back, MB_OUT: 1 when the picture is whole and 2 when a key or a finger stopped it.
- **Python's answer is checked by using it** (Lessons Learned section 9): MB_OUT is set to −1 before Python runs, and only a 1 or a 2 counts. If Python does not answer, **the PPL engine** (`zkPplDraw`, line 411, and `zkEsc`, line 374) draws the same picture in the same four passes.
- **The key or the finger that stops Python** is read by `zkCatch` (line 495) once Python has returned, and the main loop acts on it. Python waits up to 1.5 seconds at the start for the key or the finger that started the drawing to be let go.
- **No steps are spent** on the main cardioid and the disc to its left, which a formula shows are in the set.
- **The narrowest picture** (`zkWMin`, line 591): 1E-10 wide for MicroPython, whose numbers have 52 binary digits (measured on the Virtual Calculator by `diagnostics/PyFloatProbe_beta1.txt`), and 3E-7 for PPL's 12 decimal digits. The middle itself is a PPL number of 12 digits, so the picture is also kept at least 640 times the step of the middle's 12th digit wide: 6.4E-10 for a middle from 0.1 to 1, and 6.4E-9 from 1 to 10. A tap then lands within a quarter of a pixel of the place tapped. A first draft allowed 1E-10 everywhere, where the middle's 12 digits would have put a tap at −1.75 up to 16 pixels from the place tapped.
- **While a zoom is worked out**, the part of the old picture that the new one shows is stretched over the screen at once with the 10-argument `BLIT_P`.

## What was found while it was written

- **The whole set was not whole.** At 3.2 wide, the picture's 192 rows reach 0.96 up and down, and the set reaches about 1.12. The whole set is now 3.84 wide about −0.75, and the magnification is counted from there.
- **The band's first line was 367 pixels wide** at the deepest zoom, with the middle and the magnification together, where the band has 312. The magnification moved to the second line; the widest line of either is now 298 pixels (verify script, D11).
- **The harness keeps every shape ever drawn**, and a picture is 61,440 of them, copied into G2, into G1 and onto every screen. A run of ten pictures filled the memory. `verify/round60/py_engine.py` keeps the picture's blocks apart and lets a large filled rectangle cover what is under it, and it stretches the 10-argument `BLIT_P` as the calculator does.

- **Codex's review of pull request #83** found that after MicroPython had zoomed below 3E-7 and the menu then chose PPL only, Back brought one of the narrower views back, and PPL drew it, below the width its 12 digits allow. The PPL engine is now guarded where it is called (`zkRender`, line 546): a picture narrower than 3E-7 is widened to 3E-7 before PPL draws it, whether it came by Back or from a Python that stopped answering. The verify script's B16 drives Codex's steps, and the Virtual Calculator showed them (`codex_c1` to `codex_c4`).

## The sources

- **Horgan, J. (1990)**, on the Mandelbrot set, in *Scientific American*: that Mandelbrot made recognizable pictures of the set from late 1979, and that Douady and Hubbard named it after him in the early 1980s. I read those passages, not the whole article.

## Credits

Written new. D:\HP-Prime has Mandelbrot programs by Stefan Wolfrum (2013, PPL), Simon Bryntse (2024, under the GPL) and Gunter Schink (Mandelbrot Explorer, Python, 2021 to 2022), and a Julia set program. The stretched picture while a zoom is worked out is Schink's idea, as the Project's Technique Catalog describes it, and help page 4 says so. None of the code of any of them is in MandelLab. The helpers are FieldLab's (and so NetworkLab's and FishLab's), word for word but the prefix `zk`.

## Checks

- **The gate**: PASS (`verify/round60/gate_MandelLab_beta_ver01.txt`). The kit's lint finds 0 errors. `lint_ppl` counts the `#END` of the Python block as a PPL `END`, as it does in BurrLab; that is the tool's limit. `case_scan_v3 --strict`, `fleet_names_v2` and `screen_text_v1` find nothing.
- **`verify/verify_MandelLab_beta_ver01.py`**: 48 checks, 0 failed, with the checked file.
  - The three palettes are the same in PPL, in Python and in a model written in the script.
  - **The Python engine, run in CPython** by `verify/round60/py_engine.py`, draws every pixel of the six places as the model does (numpy, binary64), in four passes, each point once.
  - **The PPL engine, run by the harness**, does the same at the whole set and at Elephant Valley.
  - **In a model of the Prime's 12 digits**, the PPL engine's whole set is the binary64 one, pixel for pixel. Near the edge with 512 steps, beside steps worked out in 34 digits, about 2 pixels in 100 take another colour in 12 digits and fewer than 1 in 200 in binary64, at 3E-6 and at 3E-7 alike: the many steps, not the width, make the difference. The header says so.
  - The band's numbers for every zoom from the start and from each place, the tap's arithmetic, the limits, and every key, tap, soft key, menu item and refusal; a picture stopped by a key and by a finger, in Python and in PPL; Python that does not answer; a key still held when Python starts.
- **The monkey test**: 1,000 runs of 120 random events each, 1,000 OK, with 11,092 calls of the Python engine (`verify/round60/monkey_MandelLab_beta_ver01.txt`). It runs a copy in which each engine draws only its first pass and follows each point for at most 8 steps, so that a run takes seconds (`verify/round60/monkey_run.py`); the pictures themselves are the verify script's.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 40 captures with 4 after Codex's review (`verify/round60/vc_record_MandelLab.txt`). `verify/round60/read_tour.py` compared 15 of the pictures with the model (`read_tour_output.txt`): 14 had every one of their 61,440 pixels the model's colour, among them the picture that PPL drew, and the one with 1,024 steps had 16 pixels another colour, all on points of 768 to 1,024 steps.
  - **MicroPython drew the whole set in 0.6 seconds, and PPL in 3.6 seconds**: six times as fast. Seahorse Valley took 3.8 seconds with 256 steps, 4.9 with 512, and 7.1 with 1,024.
  - A tap on Help while Python drew stopped the drawing and opened the help page; a key (Right) stopped it and moved the picture.

## Device checklist

1. Run it on a G1 and on a G2, and time the whole set with MicroPython and with PPL only (Menu, item 2).
2. While Seahorse Valley draws with 1,024 steps, tap Help, and press an arrow key: each should stop the drawing and then act.
3. Zoom in by taps until "This is as far in as the calculator's numbers can go."
4. The four help pages; Esc; the returned line.

## Unresolved

- Not run on a G1 or a G2. Whether a G1 or a G2 keeps a key pressed during Python's drawing for GETKEY, as the Virtual Calculator did, is not known.
- On the Virtual Calculator, the + key lost 3 presses of 16 (CLAUDE.md, "Key presses on the Virtual Calculator"); a tap was never lost.
- At 1,024 steps, 16 of 61,440 pixels differed from CPython's arithmetic. Why the Virtual Calculator's MicroPython rounds those steps differently is not known.
