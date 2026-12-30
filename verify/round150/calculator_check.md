# The 97 programs on the Virtual Calculator (30 December 2026)

HP Prime Virtual Calculator 2.4.2 (firmware of 9 September 2026), in the cloud session under Wine (`tools/vc_cloud_v2/README.md`), driven by a script that presses the keys and photographs the screen.

## Pass 1: Check, and nothing else

Each program was put on a calculator that had been cleared to a factory-clean one, in groups of at most 12 programs, opened in the editor, and Checked. **"No errors in the program" for 97 of 97.** The calculator was then closed, and the file that it wrote back was kept: its source is the repository's text, character for character, and it holds the calculator's compiled block. Those files are the ones in starter pack v60, in the zips of the Math Labs and CipherLab, and in the checked zips of the candidate, the games, RetroRPN, and four showcase programs. EpiStats and OCLab got one more comma each after their first Check and were Checked again.

## Pass 2: the first screen

Then each program was put alone on a clean calculator, from its checked file, and Run, and its first screen was photographed. Claude looked at all 97 photographs. What was looked for: the warning, whose line is three pixels longer than before, stands whole inside the screen and inside its frame, and no text stands on another. No fault was found. (EpiStats has two routines that can be run, so its first screen is the calculator's own box, Choose Prog Function, and Norm3's is the calculator's own form for its three numbers.)

`calculator/` holds 15 of the photographs.

## What this does not show

The other pages, the messages, and the forms were not photographed: their changed words were measured on a PC with the letter widths of the Virtual Calculator (`build.py`), and the saved tests read them there. **Nothing was run on a G1, a G2, an iPhone, or an iPad.**
