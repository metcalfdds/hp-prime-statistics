# RankLab_beta_ver08: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `RankLab_beta_ver07_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_RankLab.py` builds this version from beta ver07.

## What changed

1. **Eight of Hewlett-Packard's published examples.** "Load a preset" has a new last item, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its part number and page, prints the answer that HP printed, and prints the answer that RankLab works out from the same data. One or two sentences say what the example shows. The last line says that the data are Hewlett-Packard's, or names the book by S. Siegel from which HP took them. Any key or tap goes on to the result page of the test.
2. **Help page 11** is new. It says where the examples come from and lists HP's books. The pages are numbered 1/11 to 11/11.
3. **The opening page and the header** name HP's examples, and the header lists every book, part number, year and page.

| Menu item | HP's book | HP printed | RankLab |
|---|---|---|---|
| Two samples (HP-55) | HP-55 Statistics Programs, 00055-90004, 1974, page 125 | U = 66.00, z = 1.71 | U = 66, exact p = 0.0947 |
| Four samples (HP-55) | the same book, page 123 | H = 2.29 | H = 2.123, p = 0.5473 |
| 26 pairs (HP-41C) | HP-41C Users' Library Solutions: Applied Statistics II, 00041-90292, page 57 | T = −53.00, z = 3.11, p = 0.0023 | T− = 53, exact p = 0.0011 |
| 18 rows of 3 (HP-41C) | the same book, page 59 | χ² = 8.58, p = 0.014 | Q = 8.704, p = 0.0129 |
| 3 rankings of 10 (HP-55) | HP-55 Statistics Programs, page 120 | W = 0.69, χ² = 18.64 | W = 0.690, Q = 18.636, p = 0.0285 |
| Math and stat grades (HP-55) | the same book, page 115 | rs = 0.76, z = 2.85 | rs = 0.7607, p = 0.0010 |
| Grades, activities (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, program III-14, page 43 | rs = 0.6150, Z = 2.6809 | rs = 0.6150, p = 0.0039 |
| Roulette (HP-65) | HP-65 Stat Pac 2, 1975, page 86 | mean 13.32, SD 2.41, z = −1.79 | the same; 9 runs, exact p = 0.1101 |

The other books that print the same examples are in the program's header.

**Where RankLab and HP differ, the page says why.** For the four samples, HP's H comes from the ranks that HP printed, and nine of those ranks are wrong; RankLab ranks the data itself. For the 18 rows of 3, one row has a tie, and HP did not correct for it. For the 26 pairs, HP did not correct the SD for ties.

No formula, no test, no older preset and no key changed.

## For the book and the pages

- New pictures: the opening page, "Load a preset", and any help page, whose number changed from /10 to /11.
- The four samples are a good lesson about ranking by hand. Credit HP as the example's page does.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RankLab.py`: 65 passed, 0 failed. HP's eight answers are compared with R 4.6.1 and with HP's printed numbers.
- `verify/round105/test/test_RankLab.py`: 16 passed, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". All eight examples were opened, and their pages and result pages show the numbers above. Help page 11 was not opened there.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's data.
