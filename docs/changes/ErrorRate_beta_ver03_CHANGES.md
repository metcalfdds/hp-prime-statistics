# ErrorRate_beta_ver03: changes (19 December 2026)

Round 93 of 19 December 2026. The last line of help page 10, "Three engines", said "It has run on the Virtual Calculator." ErrorRate has also run on Roger's G1: beta 1j went onto it by the Prime Loader's cable on 18 November 2026 (Loader v2g, Advanced 1: EpiStats, ErrorRate and TrendTest; `prime-loader/usb/logs/PrimeLoader_v2g_G1_Edge_2026-11-18_1659.txt`), and Roger reported that ErrorRate and TrendTest ran (`prime-loader/usb/README.md`, "What ran afterwards"). The book's checklist for its next draft asks for ErrorRate's test status (the BUS of 19 December 2026, Appendix A), and Roger said to go ahead (19 December 2026, 15:36: "go for it"). So the line now names the G1.

Since beta 1j, one statement was added (beta 1k, 22 November 2026: the four Home settings at the start), with the label (beta ver01) and words on the screen (beta ver02). Not yet seen: a run on a G2, and whether the MicroPython simulation ran on the G1.

## What changed

1. **The title line 4**: `// ERRORRATE LAB - beta ver02` became `// ERRORRATE LAB - beta ver03`.
2. **The credit, lines 7 to 11**, in the house's words, as round 87 gave TestChooser: "Written with AI assistance. The concept, direction, decisions and all hardware testing are Roger D. Metcalf's; the code, drafting and source-checking were done with Claude Opus 5.5 (Anthropic), October to December 2026."
3. **The header's status sentence, lines 29 to 31**: "and nothing has run on a G1 or G2." became "and nothing had run on a G1 or G2 then (beta 1j ran on the author's G1 on 18 Nov 2026: beta ver03, below)."
4. **The header's history, lines 50 to 57**: a new entry, round 93's, which says what changed and why.
5. **Line 2,644**: `"It has run on the Virtual Calculator."},` became `"It has run on the Virtual Calculator and on an HP Prime G1."},`. The line is 272 pixels at font 1, of the 296 that its `TEXTOUT_P` allows (`verify/round81/fit.py`, the glyph widths measured on the Virtual Calculator).

No other line changed. The file has 2,891 lines (ErrorRate_beta_ver02 had 2,879). `verify/round93/make_errorrate_ver03.py` builds it from beta ver02 by these exact replacements.

## For the book

No menu item, soft key or page moved, and no number changed. A figure that shows help page 10 needs a new capture (`verify/round93/vc/t05_help10.png` is one).

## Checks

- `verify/verify_ErrorRate_beta_ver03.py` (its output is beside it): 21 passed, 0 failed. The build gives the file byte for byte (B); the ten help pages are drawn as beta ver02 drew them but for page 10's last line, which reads the new sentence at its place and in its colour (1); the routine that differs is `erlHelp` alone, and every line that changed but the help line is a comment (2); no screen says "chance" or "share" and no glyph is new (3); `text_overlap_v1` finds no new firm overlap (4); 300 runs of the monkey test all end OK (5); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` (6); the log of 18 November 2026 sent 115,298 characters, beta 1j's length at 98b4b7d less its last newline, `usb/README.md` records that it ran, and beta 1k added one line of code (7); and the checked file holds this source (K).
- `tools/ppl_gate_v1e.py` (`verify/round93/gate_ErrorRate_beta_ver03.txt`): PASS, the kit's lint 0 errors. Its full parse stops at the `#PYTHON` block, as it does on beta ver02.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 19 December 2026: Program Catalog, Edit, Check at 15:41 under the name ErrorRate_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`verify/round93/checked/ErrorRate_beta_ver03_checked.zip`). Then a tour: the welcome page, the main plot, More, Help, and help page 10, whose last line reads whole on the screen (`verify/round93/vc/`, with its record).

## On a G1 or a G2

The G1 ran beta 1j on 18 November 2026. To see this version there, which takes a minute or two:

1. Put `ErrorRate_beta_ver03.hpprgm` on the calculator (the Prime Loader's Sample 5, Volume III), which takes any older copy of ErrorRate off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Tap More, then Help, and step to page 10: its last line should read "It has run on the Virtual Calculator and on an HP Prime G1."

## Unresolved

- Not yet on a G2, and whether the MicroPython simulation has run on a G1 or a G2 is not recorded.
