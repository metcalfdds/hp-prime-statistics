# ProfileLab_beta_ver02: changes (1 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/ProfileLab_beta_ver02.txt`, and the zip with its checked file is now `verify/round72/checked/ProfileLab_beta_ver02_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 9, Section II (forensic statistics), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

Round 44 of 1 December 2026, found while the text of the second volume's chapters was written. The *Handbook of Forensic Statistics* (Banks, Kafadar, Kaye and Tackett, editors; CRC Press) was cited as 2020. The book's own copyright page says "First edition published 2021" and "© 2021" (the author's copy, read by tesseract on 1 December 2026; that copy is the paperback of 2022, a reprint), Routledge's page for the book says "Copyright 2021", and the catalogue of the Texas A&M University Libraries gives "Chapman & Hall/CRC, 2021". So every citation of the Handbook, and of the chapters that it holds, says 2021 now. A citation must be "dead on accurate" (the book's style rules, rule 4.2), and a student who looks the book up by its year should find it.

## What changed

1. **the title line** (line 4): `// PROFILELAB - beta ver01` became `// PROFILELAB - beta ver02`.
2. **the header** (line 90): `//   13.8), and the Handbook of Forensic Statistics' (2020, Chapter` became `//   13.8), and the Handbook of Forensic Statistics' (2021, Chapter`.
3. **the header** (line 98): `//     Aitken and Taroni 2004, Equations 13.6 to 13.8; Weir 2020,` became `//     Aitken and Taroni 2004, Equations 13.6 to 13.8; Weir 2021,`.
4. **The header's history** (lines 132 to 138): a new entry, round 44's, which says what changed and why.
5. **the form for theta's help line** (line 1075): `{"From 0 to 0.1; Weir (2020): 0.01 to 0.05"});` became `{"From 0 to 0.1; Weir (2021): 0.01 to 0.05"});`.
6. **a comment** (line 1916): `// the Handbook of Forensic Statistics (2020, p. 331): 1 in a` became `// the Handbook of Forensic Statistics (2021, p. 331): 1 in a`.
7. **a comment** (line 1923): `// about 18 million profiles in 2020 (Weir 2020, p. 255)` became `// about 18 million profiles when Weir wrote (Weir 2021, p. 255)`.
8. **help page 1** (line 1961): `pfLn("System; Weir, 2020).  ProfileLab lists all 20 of them.", 183, pfBLK);` became `pfLn("System; Weir, 2021).  ProfileLab lists all 20 of them.", 183, pfBLK);`.
9. **a help page** (line 1993): `pfLn("use θ.  Weir (2020) suggests θ from 0.01 to 0.05, and with", 165, pfBLUE);` became `pfLn("use θ.  Weir (2021) suggests θ from 0.01 to 0.05, and with", 165, pfBLUE);`.
10. **help page 7** (line 2052): `pfLn("1 " + pfMn + " (1 " + pfMn + " p)^N (Lucy, Section 15.2; Sjerps, 2020).  So a", 82, pfBLK);` became `pfLn("1 " + pfMn + " (1 " + pfMn + " p)^N (Lucy, Section 15.2; Sjerps, 2021).  So a", 82, pfBLK);`.
11. **help page 7** (line 2060): `pfLn("in 2020 (Weir, 2020).", 196, pfBLUE);` became `pfLn("when Weir wrote (Weir, 2021).", 196, pfBLUE);`.
12. **help page 8** (line 2071): `pfLn("the Handbook of Forensic Statistics (2020).", 108, pfBLK);` became `pfLn("the Handbook of Forensic Statistics (2021).", 108, pfBLK);`.
13. **a comment** (line 2136): `//      against a database the size of the FBI's in 2020 ----` became `//      against a database the size of the FBI's when Weir wrote ----`.
14. **the opening page** (line 2160): `TEXTOUT_P("beta ver01", G1, 244, 14, 1, pfGRAY, 64);` became `TEXTOUT_P("beta ver02", G1, 244, 14, 1, pfGRAY, 64);`.

No other line changed. The file has 2,302 lines (ProfileLab_beta_ver01 had 2,295).

## For the book

Four help pages and the help line of the form for θ say 2021, and help page 7 says that the FBI's database held about 18 million profiles "when Weir wrote" (his chapter, p. 255: "There are currently 18 million profiles in NDIS"), where it said "in 2020". No menu item moved.

## Checks

- `verify/verify_round44_v1.py` (one script for the round's seven programs; its output is beside it): 56 checks, 0 failed. For ProfileLab: T1 (`verify/round44/make_round44.py` writes the file from ProfileLab_beta_ver01 as main had it, and every line that differs is one of its replacements, which read back gives the old line, or a line of the header's new entry), T3 (Help drawn in the harness in both files: 8 help pages drawn, and each changed line fits the screen at the Virtual Calculator's glyph widths), T2 (the gate's record, `case_scan_v3.py --strict`, the fleet's names, the screen text, and no citation of the Handbook as 2020) and T4 (60 seeds of the same random keys on the old file and the new one: 60 seeds in 62 s; 60 the same in both, 0 not; 19 showed a help page; 0 stopped (the same in both)).
- `tools/ppl_gate_v1e.py` (`verify/round44/gate_ProfileLab_beta_ver02.txt`): PASS, the kit's lint 0 errors.
- The monkey test (`tools/monkey_v1b.py candidates/ProfileLab_beta_ver02.txt "ProfileLab()" --runs 1000 --lists`): 1,000 runs, 1,000 OK, 482 s (`verify/monkey_ProfileLab_beta_ver02_output.txt`).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 1 Dec 2026: Program Catalog, Edit, Check at 15:34 under the name ProfileLab_beta_ver02: "No errors in the program". That Checked file was collected before anything ran (`candidates/ProfileLab_beta_ver02_checked.zip`). Then: the opening page "beta ver02"; the soft key θ, whose form's help line read "From 0 to 0.1; Weir (2021): 0.01 to 0.05" (ProfileLab_theta_form.png), and Esc; the eight help pages, "System; Weir, 2021)" on page 1, "Weir (2021) suggests" on page 3, "Sjerps, 2021)" and "about 18 million profiles when Weir wrote (Weir, 2021)." on page 7, and "the Handbook of Forensic Statistics (2021)." on page 8; Esc, and the returned box (15:44 to 15:45, 14 captures).

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes a minute:

1. Put `ProfileLab_beta_ver02.hpprgm` on the calculator (from `candidates/ProfileLab_beta_ver02_checked.zip`, with the Connectivity Kit), and take any older copy of ProfileLab off first, because two copies share one pool of routine names.
2. Run it from the Program Catalog. The opening page says "beta ver02".
3. The soft key θ: the form's help line reads "Weir (2021): 0.01 to 0.05". Menu, Help: page 7 ends "when Weir wrote (Weir, 2021).", and page 8 names "the Handbook of Forensic Statistics (2021)."

## Unresolved

- Not yet on a G1 or a G2.
