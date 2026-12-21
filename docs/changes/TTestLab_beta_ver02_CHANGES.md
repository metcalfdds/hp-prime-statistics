# TTestLab_beta_ver02: changes (20 December 2026)

Round 99 of 20 December 2026, the usability check that followed the freeze (usability only: menus, prompts, soft keys, Esc and readability; no number was recomputed). The main menu's first item, "Choose the test", leads to a second menu, "Which test?", then (for two means) the flowchart, a data form and the two tails menus. Esc in any of them ended the program with "TTestLab: cancelled", so a student who opened "Which test?" to look and pressed Esc lost the program (the Virtual Calculator, 20 December 2026, `verify/round99/`). They are now asked inside the main menu's loop: Esc in any of them comes back to the main menu, and Esc in the main menu still ends the program, as in the rest of the book's programs.

TTestLab is the advanced version; TTestLabG, the general one, is built from it (`tools/make_tlg1_v8.py`), so the same change reaches both. The check found the fault in TTestLabG first (Volume I), and in TTestLab when Volume III had its first look.

## What changed

1. **The title, line 4**: `// TTESTLAB - beta ver01` became `// TTESTLAB - beta ver02`.
2. **The header's history, lines 21 to 27**: a new entry, round 99's, which says what changed and why.
3. **TTESTLAB(), lines 2514 to 2553**: a fourth local, `mgo`; `mt` and `mgo` are cleared with `ms` at the top of the loop; and the test, its numbers and its tails are asked inside the loop, which now ends when Esc is pressed in the main menu, an example is chosen, or a test has its numbers and its tails. The three early returns ("TTestLab: cancelled" after the test menu, the data and the tails) are gone; the one after the main menu stays.

No other line changed: no string on a screen, no number, no other routine. The file has 2,553 lines (TTestLab_beta_ver01 had 2,541). `verify/round99/make_ttestlab_ver02.py` builds it from beta ver01 by these exact replacements. The name to type is still `TTESTLAB()`; the Program Catalog lists it as `TTestLab_beta_ver02`.

## For the book

No screen, menu item or soft key changed, and no number. Where the book says what Esc does in TTestLab, it can now say: Esc goes back to the main menu, and Esc in the main menu leaves the program. A figure that shows the Program Catalog with TTestLab in it would show `TTestLab_beta_ver02`.

## Checks

- `verify/verify_TTestLab_beta_ver02.py` (its output is beside it): the build gives the file byte for byte, and `tools/make_tlg1_v8.py` builds `programs/TTestLabG_beta_ver02.txt` from it byte for byte (B); each of the ways out of "Choose the test" (Esc in "Which test?", in the flowchart, in the data forms, in "Tails", in the alpha menu) comes back to the main menu in beta ver02 and ended the program in beta ver01, Esc in the main menu ends both with the same line, and Help still comes back to the menu (1); the six examples and three tests typed in give the same menus, screens, boxes and line in both versions (2); the routine that differs is `TTESTLAB` alone, and the code lines that changed are the loop's (3); every string on a screen was in beta ver01 (4); 300 runs of the monkey test all end OK (5); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (6); the checked file holds this source (K). 37 passed, 0 failed.
- `tools/ppl_gate_v1e.py` (`verify/round99/gate_TTestLab_beta_ver02.txt`): PASS, the kit's lint 0 errors, the same tallies as beta ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC: Check found no errors; in "Which test?", Esc came back to the main menu; the first example ran to its first step, and Esc there ended the program with its line (`verify/round99/vc/TTestLab_t01.png` to `t12`; see `verify/round99/README.md`).

## On a G1 or a G2

1. Put `TTestLab_beta_ver02.hpprgm` on the calculator (the Prime Loader's Sample for Volume III), which takes the older copy off first.
2. In the Program Catalog, move the highlight to it and tap Run. Choose "Choose the test".
3. In "Which test?", press Esc: the main menu should come back. Press Esc again: the program ends with "TTestLab: cancelled".

## Unresolved

- Not yet on a G1 or a G2 as this version.