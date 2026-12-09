# IDLab_beta_ver02: changes (1 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/IDLab_beta_ver02.txt`, and the zip with its checked file is now `verify/round72/checked/IDLab_beta_ver02_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 9, Section II (forensic statistics), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

Round 44 of 1 December 2026, found while the text of the second volume's chapters was written. LRLab, GlassLab and TippettLab draw the prosecution's side (Hp; the same source) in blue and the defense's side (Hd; a different source) in magenta. IDLab's stature page drew "if him" (the identification, which is Hp) in magenta and "if someone else" (Hd) in blue, the other way round, so that a student who read the second volume's Chapter 2 (LRLab) and then its Chapter 5 (IDLab) would meet the two colors swapped.

## What changed

1. **the title line** (line 4): `// IDLAB - beta ver01` became `// IDLAB - beta ver02`.
2. **The header's history** (lines 79 to 84): a new entry, round 44's, which says what changed and why.
3. **the stature page** (lines 807 to 808): `// ---- the two curves: him (magenta), someone else (blue) ----` became `// ---- the two curves: him (blue), someone else (magenta), the colors / //      of Hp and Hd in LRLab, GlassLab and TippettLab ----`.
4. **the curve if him** (line 814): `IF spI > 0 THEN LINE_P(G1, spPx, spPy, spX, spY, idMAG); END;` became `IF spI > 0 THEN LINE_P(G1, spPx, spPy, spX, spY, idBLUE); END;`.
5. **the curve if someone else** (line 817): `IF spI > 0 THEN LINE_P(G1, spQx, spQy, spX, spY, idBLUE); END;` became `IF spI > 0 THEN LINE_P(G1, spQx, spQy, spX, spY, idMAG); END;`.
6. **the two dots, the two labels** (lines 824 to 827): `idDisc(spX, 150 - ROUND(120 * spD(1) / spTop, 0), 3, idMAG); / idDisc(spX, 150 - ROUND(120 * spD(2) / spTop, 0), 3, idBLUE); / TEXTOUT_P("if him (1,829 mm tall)", G1, 44, 26, 1, idMAG, 120); / TEXTOUT` became `idDisc(spX, 150 - ROUND(120 * spD(1) / spTop, 0), 3, idBLUE); / idDisc(spX, 150 - ROUND(120 * spD(2) / spTop, 0), 3, idMAG); / TEXTOUT_P("if him (1,829 mm tall)", G1, 44, 26, 1, idBLUE, 120); / TEXTOU`.
7. **the opening page** (line 1344): `TEXTOUT_P("beta ver01", G1, 244, 14, 1, idGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, idGRAY, 64);`.

No other line changed. The file has 1,425 lines (IDLab_beta_ver01 had 1,418).

## For the book

The stature page (Figure 5.2 of the second volume's draft) shows the curve for "if him" in blue and the curve for "if someone else" in magenta, and the draft's text and caption say so. No menu item moved and no text changed.

## Checks

- `verify/verify_round44_v1.py` (one script for the round's seven programs; its output is beside it): 56 checks, 0 failed. For IDLab: T1 (`verify/round44/make_round44.py` writes the file from IDLab_beta_ver01 as main had it, and every line that differs is one of its replacements, which read back gives the old line, or a line of the header's new entry), T2 (the gate's record, `case_scan_v3.py --strict`, the fleet's names, the screen text, and no citation of the Handbook as 2020) and T4 (60 seeds of the same random keys on the old file and the new one: 60 seeds in 83 s; 60 the same in both, 0 not; 9 showed a help page; 0 stopped (the same in both)).
- `verify/verify_IDLab_beta_ver02.py` (beta ver01's script on the new file, with S1b, the colors of the stature page in the source, and B7b, the labels' colors on every stature page that the harness drew; its output is beside it): 49 checks, 0 failed, the checked file (Z1) among them.
- `tools/ppl_gate_v1e.py` (`verify/round44/gate_IDLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test (`tools/monkey_v1b.py candidates/IDLab_beta_ver02.txt "IDLab()" --runs 1000 --lists`): 1,000 runs, 1,000 OK, 720 s (`verify/monkey_IDLab_beta_ver02_output.txt`).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 1 Dec 2026: Program Catalog, Edit, Check at 15:37 under the name IDLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`candidates/IDLab_beta_ver02_checked.zip`). Then: the opening page "beta ver02"; Down twice and the soft key Detail: the stature page at 476 mm (IDLab_stature.png), where the taller, narrower curve, for "if him", is blue (RGB 0, 60, 200: its highest pixel in the column of 496 mm is at y = 36) and the lower, wider curve, for "if someone else", is magenta (RGB 200, 0, 200), and the labels "if him (1,829 mm tall)" and "if someone else" are blue and magenta; Esc; the twelve help pages; Esc, and the returned box (15:49 to 15:51, 18 captures).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute:

1. Put `IDLab_beta_ver02.hpprgm` on the calculator (from `candidates/IDLab_beta_ver02_checked.zip`, with the Connectivity Kit), and take any older copy of IDLab off first, because two copies share one pool of routine names.
2. Run it from the Program Catalog. The opening page says "beta ver02".
3. Down twice to Stature, the soft key Detail: the taller, narrower curve and its label "if him (1,829 mm tall)" are blue, and the lower, wider curve and "if someone else" are magenta.

## Unresolved

- Not yet on a G1 or a G2.
