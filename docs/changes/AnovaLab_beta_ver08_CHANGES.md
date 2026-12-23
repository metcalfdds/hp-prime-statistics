# AnovaLab_beta_ver08: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `AnovaLab_beta_ver07_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_AnovaLab.py` builds this version from beta ver07.

## What changed

1. **Eight of Hewlett-Packard's published examples.** "Load a preset" has a new last item, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its part number and page, prints the answer that HP printed, and prints the answer that AnovaLab works out from the same data. One or two sentences say what the example shows. The last line says that the data are Hewlett-Packard's, or names the book from which HP took them; for the last example it explains the term RPN instead. Any key or tap goes on to the ANOVA table.
2. **Help page 11** is new. It says where the examples come from and lists HP's books. The pages are numbered 1/11 to 11/11.
3. **The opening page and the header** name HP's examples, and the header lists every book, part number, year and page.
4. **The file map in the header** has the right line numbers again. In beta ver07 they were out of date.

| Menu item | HP's book | F (AnovaLab's F agrees with HP's) |
|---|---|---|
| Four schools (HP-41) | HP-41 Stat Pac, 00041-90030, 1984, page 21 | 1.55 |
| Three treatments (HP-55) | HP-55 Statistics Programs, 00055-90004, 1974, page 87 | 3.79 |
| Three columns (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program VII-1, page 2 | 5.01 |
| 3 rows, 4 columns (HP-41) | HP-41 Stat Pac, pages 24 and 25 | 11.70 rows, 1.00 columns |
| 3 rows, 4 columns (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, program VII-2, page 6 | 0.92 rows, 0.43 columns |
| 2 values per cell (HP 9100) | the same book, program VII-3, page 12 | 4.42, 9.39 and 14.93 |
| An interaction (HP-41C) | HP-41C Users' Library Solutions: Applied Statistics II, 00041-90292, page 5 (data: Philippe, page 133) | interaction 9.838, p = 0.014 |
| RPN or standard? (HP-75) | HP-75 Users' Library Solutions: Test Statistics, 00075-90076, pages 58 to 60 (program by George and Richard Rankin) | 58.505 for the calculator |

The other books that print the same examples are in the program's header.

**The last example is about calculators.** Its numbers are errors per 100 calculations, made with RPN calculators and with standard ones. (RPN, Reverse Polish Notation, is HP's way of entering a calculation, with the numbers first and the operation after them.) The data are made up, and the page says so. The cells do not all hold the same number of people, so the answer depends on the method. AnovaLab uses Type III sums of squares, in which each effect is tested with the others in the model. It gives F = 0.621 and 0.032 for the two smaller effects, where HP's program gave 0.574 and 0.030. The page says why.

No formula, no test, no older preset and no key changed.

## For the book and the pages

- New pictures: the opening page, "Load a preset", and any help page, whose number changed from /10 to /11.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_AnovaLab.py`: 98 checks, 0 failed. HP's eight answers are compared with R 4.6.1 and with HP's printed numbers.
- `verify/round105/test/test_AnovaLab.py`: 20 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". All eight examples were opened, and their pages and tables show the right numbers. Help page 11 was not opened there.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's data.
