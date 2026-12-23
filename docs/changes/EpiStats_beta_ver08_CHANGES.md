# EpiStats_beta_ver08: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `EpiStats_beta_ver07_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_EpiStats.py` builds this version from beta ver07.

## What changed

1. **Five of Hewlett-Packard's published examples.** The fourth soft key under the entry grid was blank. In module 1 (2×2 tables) and module 3 (diagnostic tests) it now reads "HP ex.": four examples in module 1, one in module 3. Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that EpiStats works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the grid with HP's four counts; Run works them out as usual.
2. **Help pages 1 and 9** have a line about the new key.
3. **The header** lists every book, part number, year and page.

| Menu item | HP's book | HP printed | EpiStats |
|---|---|---|---|
| Television poll | HP-67/HP-97 Stat Pac I, 00097-90021, 1976, pages 17-04 and 17-05 | χ² = 13.33 | Pearson 13.333 |
| Yates' correction | HP-55 Statistics Programs, 00055-90004, 1974, page 105 | χ² = 3.33 | Yates 3.326, p = 0.0682; Pearson has p below 0.05 |
| Two groups (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program III-6, page 18 | χ² = 2.381 | Pearson 2.381 |
| Fisher's exact test | HP-65 Stat Pac 2, 1975, program 24, pages 92 to 94 | 0.16, 0.06, 0.01; sum 0.23 | 0.1614; one side 0.2311; both sides are shown too |
| Bayes' formula (module 3) | HP-55 Statistics Programs, page 11 | P(E₁/A) = .09 | 95/1,090 = 0.0872, which is 1 − PPV (PPV, the positive predictive value, is the proportion of positive tests that are right) |

The other books that print the same examples are in the program's header.

**HP's Bayes example as a diagnostic test.** HP gave four probabilities and no story. The page reads them as a disease that 5 people in 100 have, and a test that is wrong for 5 people in 1,000. Of every 100 positive tests, 9 are wrong.

No formula and no other screen changed.

## For the book and the pages

- New pictures: the entry grids of modules 1 and 3, with the soft key "HP ex.".
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_EpiStats.py`: 71 checks, 0 failed (1,929 entries tried).
- `verify/round105/test/test_EpiStats.py`: 43 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: 905 without a stop; the other 95 opened a page of exact answers, which needs the CAS (the calculator's algebra system) and cannot run in this test on the PC.
- `tools/ppl_gate_v1e.py`: PASS. `tools/screen_text_v1.py`: no complaint. `tools/case_scan_v3.py --strict` names the same six pairs of variables as in beta ver07; they differ only in capital letters and do no harm.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and all five examples were opened, with their counts in the grid and the results of two of them. The numbers are those of the PC tests, and no text is cut off.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
