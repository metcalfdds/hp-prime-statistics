# BurrLab_beta_ver03: changes (21 December 2026)

Round 100 of 21 December 2026, the usability check that followed the freeze (usability only: menus, prompts, soft keys, Esc and readability; no number was recomputed). A form on the HP Prime shows about 100 pixels of a label and cuts the rest to "..." (`verify/round100/`). Two of BurrLab's forms had a label too long for that room. Both are now whole.

## What changed

1. **The banner, line 17, and the header's history, lines 18 to 24**: beta ver03, and round 100's entry, which says what changed and why.
2. **The seed form (line 4405)**: the label `Seed (0 = fresh random numbers)` (215 pixels) is `Seed:`, and its help line says what the label said with the rest: `0 = fresh numbers; 1 to 9,999 repeats a run` (it was `0 to 9,999; a whole number repeats the same run`, 318 pixels, at the screen's edge).
3. **How rare is this? (line 4539)**: the label `"Observation x (" + buUnit + ")"` is `Observation x:`. The unit was cut off for every data set ("x (M DKK over 1M):" alone is 122 pixels); the plots ("x: weeks") and the data page name it. Its help line is as it was.
4. **The opening page's title, line 4700**: `BurrLab beta ver03: the long right tail`.

No other line changed, and no code changed but the label of item 3, which was built from the unit and is now a fixed text. The file has 4,759 lines (BurrLab_beta_ver02 had 4,752). `verify/round100/make_round100.py` builds it from beta ver02 by these exact replacements.

## For the book

A figure that shows either form needs a new capture, and a figure that shows the Program Catalog with BurrLab in it would show `BurrLab_beta_ver03`.

## Checks

- `verify/verify_round100_v1.py` (its output is beside it): the build gives the file byte for byte, and only quoted text, the header and the one label changed (T1); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (T2); both labels in its forms are 98 pixels or less (T3); 400 runs of random keys on both versions draw the same screens, forms and boxes once the old labels are read as the new, and return the same line (T4).
- `tools/ppl_gate_v1e.py` (`verify/round100/gate_BurrLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC: Check gave "No errors in the program", and both forms showed their labels whole (`verify/round100/vc/`).

## On a G1 or a G2

1. Put `BurrLab_beta_ver03.hpprgm` on the calculator (the Prime Loader's Sample 8), which takes the older copy off first.
2. Run it, choose 5, How rare is this?, Enter, then 3, Type a value: the label should read "Observation x:".
3. Choose 4, The mean that never settles, Enter, then 4, Seed: the label should read "Seed:".

## Unresolved

- Not yet on a G1 or a G2 as this version.
