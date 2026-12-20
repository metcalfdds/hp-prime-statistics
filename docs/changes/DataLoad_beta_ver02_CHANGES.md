# DataLoad_beta_ver02: changes (20 December 2026)

Round 96 of 20 December 2026. Help page 4, "Then run", lists the programs that read what DataLoad loads, and its line for one sample, D1, named ExhibitLab. Round 95 renamed ExhibitLab DrugSampLab (Roger's decision, recorded in the BUS on 20 December 2026; `DrugSampLab_beta_ver02_CHANGES.md`), so the line now names DrugSampLab. Round 95's notes called it help page 3: the note of beta 1d (4 November 2026) did, and beta 1i (27 November 2026) made help four pages, so the page that names the programs is the fourth.

## What changed

1. **The title, line 4**: `// DATALOAD - beta ver01` became `// DATALOAD - beta ver02`.
2. **The credit, lines 15 and 16**: "beta 1i with Claude Opus 5.5, November 2026." became "beta 1i and ver02 with Claude Opus 5.5, November and December 2026."
3. **The header's history, lines 24 to 28**: a new entry, round 96's, which says what changed and why.
4. **Line 1,202**: `TEXTOUT_P("FitCheck, ExhibitLab", ...)` became `TEXTOUT_P("FitCheck, DrugSampLab", ...)`, at the same place and in the same colour. The line is 107 pixels at font 1; the widest line of its page is 222 (`verify/round81/fit.py`, the glyph widths measured on the Virtual Calculator).

No other line changed. The file has 1,266 lines (DataLoad_beta_ver01 had 1,261). `verify/round96/make_dataload_ver02.py` builds it from beta ver01 by these exact replacements. The name to type is still `DATALOAD()`; the Program Catalog lists it as `DataLoad_beta_ver02`.

## For the book

No menu item, soft key or page moved, and no number changed. Two things in the book name this program by its label:

- **The steps that send the student to DataLoad** name it as the Program Catalog shows it, `DataLoad_beta_ver02` from now on (the Data Loader's page does, v11).
- **Figure A.6** (the Program Catalog with DataLoad highlighted, beside the Connectivity Kit's view) shows `DataLoad_beta_ver01`. A new capture would show `DataLoad_beta_ver02`. On the Virtual Calculator, 20 December 2026, the catalog listed it as 98 KB when it had just been copied in and 104 KB once it had been checked and run (`verify/round96/vc/t01_catalog.png`, `t03_catalog_before_run.png`).

A figure of help page 4 needs a new capture (`verify/round96/vc/t08_help4.png` is one).

## Checks

- `verify/verify_DataLoad_beta_ver02.py` (its output is beside it): 20 passed, 0 failed. The build gives the file byte for byte (B); the four help pages are drawn as beta ver01 drew them but for page 4's one line, which reads "FitCheck, DrugSampLab" at its place and in its colour (1); the routine that differs is `dd_Help` alone, and every line that changed but the help line is a comment (2); no screen says "chance" or "share", or ExhibitLab or SeizureLab, and no glyph is new (3); `text_overlap_v1` finds no new firm overlap (4); 300 runs of the monkey test, writing the D and C lists, all end OK (5); the gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (6); the checked file holds this source (K).
- `tools/ppl_gate_v1e.py` (`verify/round96/gate_DataLoad_beta_ver02.txt`): PASS, the kit's lint 0 errors, the same tallies as beta ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC, 20 December 2026: Program Catalog, Edit, Check at 16:43 under the name DataLoad_beta_ver02: "No errors in the program". That checked file was collected before anything ran (`verify/round96/checked/DataLoad_beta_ver02_checked.zip`). Then a tour: the menu, the four help pages, and Quit, which left "DataLoad: nothing loaded" (`verify/round96/vc/`, with its record).

## On a G1 or a G2

To see this version there, which takes a minute:

1. Put `DataLoad_beta_ver02.hpprgm` on the calculator (the Prime Loader's Sample 1, Volume I), which takes the older copy of DataLoad off first, because two copies share one pool of routine names.
2. In the Program Catalog, move the highlight to it with the up and down arrow keys and tap Run.
3. Choose Help and step to page 4: its line for one sample should read "D1 (one sample): NormExplorer, BurrLab," and then "FitCheck, DrugSampLab".

## Unresolved

- Not yet on a G1 or a G2 as this version.
