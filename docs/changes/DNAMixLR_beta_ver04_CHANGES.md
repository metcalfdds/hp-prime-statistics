# DNAMixLR_beta_ver04: changes (21 December 2026)

Round 100 of 21 December 2026, the usability check that followed the freeze (usability only: menus, prompts, soft keys, Esc and readability; no number was recomputed). A form on the HP Prime shows about 100 pixels of a label and cuts the rest to "...". On the Virtual Calculator the form for a locus read "Alleles in the ..." (`verify/round100/`). By the same measure the forms of typed persons and of who contributed cut their labels. Every label is now whole.

## What changed

1. **The title, line 4**: `// DNAMIXLR - beta ver03` became `// DNAMIXLR - beta ver04`.
2. **The header's history, lines 38 to 44**: a new entry, round 100's, which says what changed and why.
3. **Typed persons (line 1601)**: `Third person?` (it was `Third person typed?`, 127 pixels); `Victim typed?` and `Suspect typed?` were whole and stay.
4. **Who contributed, under Hp and under Hd (lines 1617 and 1622)**: `Victim?`, `Suspect?`, `Third person?`, `Unknowns:` (they were `Victim contributes?`, `Suspect contributes?`, `Third contributes?` and `Unknown contributors:`, up to 146 pixels).
5. **A locus (line 3396)**: `Alleles seen:` (it was `Alleles in the mixture:`, 143 pixels).

Each new label is 98 pixels or less at the form's font. Each form's title and help line are as they were, and they say the rest: "Typed persons (1 = yes, 0 = no)", "Hp (prosecution): who contributed?", "DIFFERENT alleles in the mixed profile: 2 to 8". No other line changed, and no code changed. The file has 3,513 lines (DNAMixLR_beta_ver03 had 3,506). `verify/round100/make_round100.py` builds it from beta ver03 by these exact replacements.

## For the book

A figure that shows one of these forms needs a new capture, and a figure that shows the Program Catalog with DNAMixLR in it would show `DNAMixLR_beta_ver04`.

## Checks

- `verify/verify_round100_v1.py` (its output is beside it): the build gives the file byte for byte, and only quoted text and the header changed (T1); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (T2); every label in its forms is 98 pixels or less, where beta ver03 had ten wider (T3); 400 runs of random keys on both versions draw the same screens, forms and boxes once the old labels are read as the new, and return the same line (T4).
- `tools/ppl_gate_v1e.py` (`verify/round100/gate_DNAMixLR_beta_ver04.txt`): PASS, the kit's lint 0 errors.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC: Check gave "No errors in the program", and the locus, typed persons, Hp and Hd forms showed their labels whole (`verify/round100/vc/`).

## On a G1 or a G2

1. Put `DNAMixLR_beta_ver04.hpprgm` on the calculator (the Prime Loader's Sample 5), which takes the older copy off first.
2. Run it and choose 2, Enter a locus: the label should read "Alleles seen:".
3. Choose 1, then 5, Custom: the labels should read whole, through the Hp and Hd forms.

## Unresolved

- Not yet on a G1 or a G2 as this version.
