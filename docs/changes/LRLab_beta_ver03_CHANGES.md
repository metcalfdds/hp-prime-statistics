# LRLab_beta_ver03: changes (1 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/LRLab_beta_ver03.txt`, and the zip with its checked file is now `verify/round72/checked/LRLab_beta_ver03_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 9, Section II (forensic statistics), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

Round 44 of 1 December 2026, found while the text of the second volume's chapters was written. The *Handbook of Forensic Statistics* (Banks, Kafadar, Kaye and Tackett, editors; CRC Press) was cited as 2020. The book's own copyright page says "First edition published 2021" and "© 2021" (the author's copy, read by tesseract on 1 December 2026; that copy is the paperback of 2022, a reprint), Routledge's page for the book says "Copyright 2021", and the catalogue of the Texas A&M University Libraries gives "Chapman & Hall/CRC, 2021". So every citation of the Handbook, and of the chapters that it holds, says 2021 now. A citation must be "dead on accurate" (the book's style rules, rule 4.2), and a student who looks the book up by its year should find it.

## What changed

1. **the title line** (line 4): `// LRLAB - beta ver02` became `// LRLAB - beta ver03`.
2. **the header** (line 66): `//   (2020, p. 21).  Help page 6 notes a difference to be aware of: the` became `//   (2021, p. 21).  Help page 6 notes a difference to be aware of: the`.
3. **The header's history** (lines 135 to 139): a new entry, round 44's, which says what changed and why.
4. **a comment** (line 693): `// Taroni give it in the Handbook of Forensic Statistics (2020, p. 21):` became `// Taroni give it in the Handbook of Forensic Statistics (2021, p. 21):`.
5. **help page 5** (line 1927): `lrLn("Institutes (2015), as Aitken and Taroni give it (2020):", 56, lrBLK);` became `lrLn("Institutes (2015), as Aitken and Taroni give it (2021):", 56, lrBLK);`.
6. **a comment** (line 1945): `//      continuum"; Aitken and Taroni (2020, p. 21) give weak support for` became `//      continuum"; Aitken and Taroni (2021, p. 21) give weak support for`.
7. **help page 6** (line 1953): `lrLn("one continuous scale.  Aitken and Taroni (2020) begin weak", 82, lrBLK);` became `lrLn("one continuous scale.  Aitken and Taroni (2021) begin weak", 82, lrBLK);`.
8. **the opening page** (line 2082): `TEXTOUT_P("beta ver02", G1, 244, 14, 1, lrGRAY, 64);` became `TEXTOUT_P("beta ver03", G1, 244, 14, 1, lrGRAY, 64);`.

No other line changed. The file has 2,202 lines (LRLab_beta_ver02 had 2,197).

## For the book

Help pages 5 and 6 say "(2021)". No menu item moved and no page changed in any other way. The second volume's Draft 4 already cites the Handbook as 2021 (Aitken and Taroni, 2021).

## Checks

- `verify/verify_round44_v1.py` (one script for the round's seven programs; its output is beside it): 56 checks, 0 failed. For LRLab: T1 (`verify/round44/make_round44.py` writes the file from LRLab_beta_ver02 as main had it, and every line that differs is one of its replacements, which read back gives the old line, or a line of the header's new entry), T3 (Help drawn in the harness in both files: 8 help pages drawn, and each changed line fits the screen at the Virtual Calculator's glyph widths), T2 (the gate's record, `case_scan_v3.py --strict`, the fleet's names, the screen text, and no citation of the Handbook as 2020) and T4 (60 seeds of the same random keys on the old file and the new one: 60 seeds in 84 s; 60 the same in both, 0 not; 12 showed a help page; 0 stopped (the same in both)).
- `tools/ppl_gate_v1e.py` (`verify/round44/gate_LRLab_beta_ver03.txt`): PASS, the kit's lint 0 errors.
- The monkey test (`tools/monkey_v1b.py candidates/LRLab_beta_ver03.txt "LRLab()" --runs 1000 --lists`): 1,000 runs, 1,000 OK, 648 s (`verify/monkey_LRLab_beta_ver03_output.txt`).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 1 Dec 2026: Program Catalog, Edit, Check at 15:32 under the name LRLab_beta_ver03: "No errors in the program". That Checked file was collected before anything ran (`candidates/LRLab_beta_ver03_checked.zip`). Then: the opening page "beta ver03"; the eight help pages, "as Aitken and Taroni give it (2021):" on page 5 (LRLab_help_5.png) and "Aitken and Taroni (2021) begin weak" on page 6 (LRLab_help_6.png); Esc, and the returned box "LRLab: LR = 1.947, weak support for Hp; see LR_VALS" (15:39 to 15:40, 12 captures).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute:

1. Put `LRLab_beta_ver03.hpprgm` on the calculator (from `candidates/LRLab_beta_ver03_checked.zip`, with the Connectivity Kit), and take any older copy of LRLab off first, because two copies share one pool of routine names.
2. Run it from the Program Catalog. The opening page says "beta ver03".
3. Menu, Help: on page 5, "as Aitken and Taroni give it (2021):"; on page 6, "Aitken and Taroni (2021) begin weak".

## Unresolved

- Not yet on a G1 or a G2.
