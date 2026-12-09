# LineupLab_beta_ver02: changes (1 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/LineupLab_beta_ver02.txt`, and the zip with its checked file is now `verify/round72/checked/LineupLab_beta_ver02_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 9, Section II (forensic statistics), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

Round 44 of 1 December 2026, found while the text of the second volume's chapters was written. The *Handbook of Forensic Statistics* (Banks, Kafadar, Kaye and Tackett, editors; CRC Press) was cited as 2020. The book's own copyright page says "First edition published 2021" and "© 2021" (the author's copy, read by tesseract on 1 December 2026; that copy is the paperback of 2022, a reprint), Routledge's page for the book says "Copyright 2021", and the catalogue of the Texas A&M University Libraries gives "Chapman & Hall/CRC, 2021". So every citation of the Handbook, and of the chapters that it holds, says 2021 now. A citation must be "dead on accurate" (the book's style rules, rule 4.2), and a student who looks the book up by its year should find it.

## What changed

1. **the title line** (line 4): `// LINEUPLAB - beta ver01` became `// LINEUPLAB - beta ver02`.
2. **the header** (line 47): `//   - THE STORY (Handbook of Forensic Statistics, 2020, Chapter 21, by` became `//   - THE STORY (Handbook of Forensic Statistics, 2021, Chapter 21, by`.
3. **The header's history** (lines 109 to 113): a new entry, round 44's, which says what changed and why.
4. **a help page** (line 1305): `luLn("2020, Chapter 21, pp. 499 and 500).", 108, luBLK);` became `luLn("2021, Chapter 21, pp. 499 and 500).", 108, luBLK);`.
5. **the help page of sources** (line 1421): `luLn("Forensic Statistics, 2020, Chapter 21.", 152, luBLUE);` became `luLn("Forensic Statistics, 2021, Chapter 21.", 152, luBLUE);`.
6. **the opening page** (line 1491): `TEXTOUT_P("beta ver01", G1, 244, 14, 1, luGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, luGRAY, 64);`.

No other line changed. The file has 1,595 lines (LineupLab_beta_ver01 had 1,590).

## For the book

Two help pages say 2021. No menu item moved and no page changed in any other way.

## Checks

- `verify/verify_round44_v1.py` (one script for the round's seven programs; its output is beside it): 56 checks, 0 failed. For LineupLab: T1 (`verify/round44/make_round44.py` writes the file from LineupLab_beta_ver01 as main had it, and every line that differs is one of its replacements, which read back gives the old line, or a line of the header's new entry), T3 (Help drawn in the harness in both files: 8 help pages drawn, and each changed line fits the screen at the Virtual Calculator's glyph widths), T2 (the gate's record, `case_scan_v3.py --strict`, the fleet's names, the screen text, and no citation of the Handbook as 2020) and T4 (60 seeds of the same random keys on the old file and the new one: 60 seeds in 50 s; 60 the same in both, 0 not; 29 showed a help page; 0 stopped (the same in both)).
- `tools/ppl_gate_v1e.py` (`verify/round44/gate_LineupLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test (`tools/monkey_v1b.py candidates/LineupLab_beta_ver02.txt "LineupLab()" --runs 1000 --lists`): 1,000 runs, 1,000 OK, 366 s (`verify/monkey_LineupLab_beta_ver02_output.txt`).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 1 Dec 2026: Program Catalog, Edit, Check at 15:36 under the name LineupLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`candidates/LineupLab_beta_ver02_checked.zip`). Then: the opening page "beta ver02"; the eight help pages, "Handbook of Forensic Statistics, 2021, Chapter 21" on pages 1 and 8 (LineupLab_help_1.png, LineupLab_help_8.png); Esc, and the returned box (15:47 to 15:49, 12 captures).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute:

1. Put `LineupLab_beta_ver02.hpprgm` on the calculator (from `candidates/LineupLab_beta_ver02_checked.zip`, with the Connectivity Kit), and take any older copy of LineupLab off first, because two copies share one pool of routine names.
2. Run it from the Program Catalog. The opening page says "beta ver02".
3. Menu, Help: "2021, Chapter 21, pp. 499 and 500)." and "Forensic Statistics, 2021, Chapter 21."

## Unresolved

- Not yet on a G1 or a G2.
