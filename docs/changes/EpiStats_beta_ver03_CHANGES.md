# EpiStats_beta_ver03: changes (21 December 2026)

Round 100 of 21 December 2026, the usability check that followed the freeze (usability only: menus, prompts, soft keys, Esc and readability; no number was recomputed). A form on the HP Prime shows about 100 pixels of a label and cuts the rest to "...". On the Virtual Calculator, Incidence Rate Analysis read "Cases (expose...", "Cases (unexpo...", "Person-Time ..." and "Person-Time ...", so a student could not tell the two person-times apart (`verify/round100/`). By the same measure four other forms cut their labels. Every label is now whole.

## What changed

1. **The title, line 3**: `// EPISTATS - beta ver02` became `// EPISTATS - beta ver03`.
2. **The header's history, lines 31 to 37**: a new entry, round 100's, which says what changed and why.
3. **The main menu's title, line 789, and the first line of help page 1, line 5989**: `EpiStats beta ver03`.
4. **Risk Analysis, its Values form (line 1823)**: `Exp+/Case:`, `Exp+/No Case:`, `Exp-/Case:`, `Exp-/No Case:` (they were `Exposed+/Case:` and so on; "Exposed+/No Case:" was 120 pixels).
5. **Incidence Rate Analysis (line 4676)**: `Cases (exp):`, `Cases (unexp):`, `Time (exp):`, `Time (unexp):` (they were `Cases (exposed):`, `Cases (unexposed):`, `Person-Time (exp):` and `Person-Time (unexp):`, up to 139 pixels).
6. **Sample Size, Two Means (line 5727)**: `Mean Diff (δ):` (it was `Mean Difference (δ):`, 136 pixels).
7. **Sample Size, Single Proportion and Single Mean (lines 5810 and 5874)**: `Margin (E):` (it was `Margin of Error (E):`, 121 pixels).

Each new label is 98 pixels or less at the form's font; the widest shown whole on the Virtual Calculator is 98 pixels. Each help line at the foot of these forms is as it was, and it says the rest: "Person-time, exposed: up to 100,000", "Exposed AND has outcome", "Difference in means, −10,000 to 10,000". No other line changed, and no code changed. The file has 6,334 lines (EpiStats_beta_ver02 had 6,327). `verify/round100/make_round100.py` builds it from beta ver02 by these exact replacements.

## For the book

A figure that shows one of these five forms needs a new capture, and a figure that shows the Program Catalog with EpiStats in it would show `EpiStats_beta_ver03`.

## Checks

- `verify/verify_round100_v1.py` (its output is beside it): the build gives the file byte for byte, and only quoted text and the header changed (T1); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (T2); every label in its forms is 98 pixels or less, where beta ver02 had nine wider (T3); 400 runs of random keys on both versions draw the same screens, forms and boxes once the old labels are read as the new, and return the same line (T4).
- `tools/ppl_gate_v1e.py` (`verify/round100/gate_EpiStats_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC: Check gave "No errors in the program", and the five forms showed their labels whole (`verify/round100/vc/`).

## On a G1 or a G2

1. Put `EpiStats_beta_ver03.hpprgm` on the calculator (the Prime Loader's Sample 9), which takes the older copy off first.
2. Run it, choose EpiStats in the list of two names, then 4, Incidence Rates.
3. The four labels should read whole: Cases (exp), Cases (unexp), Time (exp), Time (unexp).

## Unresolved

- Not yet on a G1 or a G2 as this version.
- Seen and not changed: Incidence Rate Analysis opens at zeros, and OK with a person-time of 0 says "Error: Cases ≥ 0, Person-time > 0" and goes back to the menu, so the numbers typed are lost.
