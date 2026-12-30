# The 100 programs on the Virtual Calculator (29 December 2026)

HP Prime Virtual Calculator 2.4.2 (firmware of 9 September 2026), in the cloud session under Wine (`tools/vc_cloud_v2/README.md`), driven by a script that presses the keys and photographs the screen.

## Pass 1: Check, and nothing else

Each program was put on a calculator that had been cleared to a factory-clean one, in groups of at most 12 programs, opened in the editor and Checked. **"No errors in the program" for 100 of 100.** The calculator was then closed, and the file that it wrote back was kept: its source is the repository's text, character for character, and it holds the calculator's compiled block. Those files are the ones in starter pack v59, in the zips of the Math Labs and CipherLab, and in the checked zips of the bonus programs, the showcase programs and DisparityLab (`checked_sha256.txt`).

## Pass 2: the first screens

Then each program was put alone on a clean calculator, from its checked file, and Run. The first screen was photographed, then the next two, after one press of Enter each, and Claude looked at all 300 photographs. What was looked for:

- the first activity names a button or a line of the menu that is there, in the words that are on it;
- the line at the bottom says in a whole sentence what to press, tap or drag;
- nothing is cut off, and no text stands on another.

One fault was found: NetworkLab's opening page said "Tap the circles E and I", and the people of its network are drawn as squares. It says "Tap the squares" now, and that version was Checked and photographed again.

Four programs were taken further: TippettLab (a tap on the new button, Type an LR, opens the form), HotSpotLab (the Help pages, whose last line is "Page 2 of 4.  Arrow keys turn the page.  Press Esc to go back."), EpiStats (the table: "Tap a cell to type its count.  Then tap Run.") and StatDist (its menus).

`calculator/` holds 21 of the photographs.

After the photographs were taken, one comment in the note at the head of each file was made shorter. No other line changed. All 100 programs were then Checked again ("No errors in the program" for 100 of 100), and the files that the calculator wrote back after that second Check are the ones in the downloads.

## What this does not show

Most Help pages, messages and forms were not photographed: their words were measured on a PC with the letter widths of the Virtual Calculator (`build.py`, `pages.py`), and the saved tests read them there. **Nothing was run on a G1, a G2, an iPhone or an iPad.**
