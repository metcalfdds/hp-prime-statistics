# RegressLab_beta_ver05: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `RegressLab_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_RegressLab.py` builds this version from beta ver04.

## What changed

1. **Eight of Hewlett-Packard's published examples.** "Load an example" has a fourth item, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its part number and page, prints the answer that HP printed, and prints the answer that RegressLab works out from the same data. One or two sentences say what the example shows. The last line says that the data are Hewlett-Packard's. Any key or tap goes on to the chart. The data can then be used like those of every other example.
2. **Help page 7** is new. It says where the examples come from and lists HP's books.
3. **The opening page and the header** name HP's examples, and the header lists every book, part number, year and page.

| Menu item | HP's book | HP printed | RegressLab |
|---|---|---|---|
| Exact parabola (HP 9100B) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, program IV-8, page 31 | y = 2 + 3x + 2x² | the same; R² 1.0000 |
| Falling parabola (HP-65) | HP-65 Stat Pac 1, 00065-90212, 1974, page 63 | y = 2.28 + 1.85x − 3.66x²; −48.83 at x = 4 | 2.275 + 1.855x − 3.658x²; −48.83 |
| Rising parabola (HP-41) | HP-41 Stat Pac, 00041-90030, 1984, page 49 | y = −4.00 + 6.64x + 1.64x²; R² = 0.98 | −4.000 + 6.643x + 1.643x²; 0.9828 |
| Cubic for 5 points (HP-41) | HP-41 Stat Pac, page 47 | y = 47.94 − 9.76x − 41.07x² + 20.83x³; R² = 0.87 | 47.94 − 9.762x − 41.07x² + 20.83x³; 0.8685 |
| Cubic for e^x (HP-65) | HP-65 Stat Pac 2, 1975, page 39 | y = −1.79 + 7.03x − 3.85x² + 1.31x³ | −1.795 + 7.025x − 3.852x² + 1.313x³ |
| Two predictors (HP-65) | HP-65 Stat Pac 1, page 61 | y = −0.10 + 0.79x₁ + 1.63x₂; R² = 0.998411259; 6.37 | −0.09707 + 0.7914x₁ + 1.627x₂; 0.9984; 6.37 |
| Three predictors (HP-41) | HP-41 Stat Pac, page 41 | y = 103.4473 − 1.2841x₁ − 1.0369x₂ − 1.3395x₃; R² = 0.9989 | 103.4 − 1.284x₁ − 1.037x₂ − 1.339x₃; 0.9989 |
| Land appraiser's lots (HP-41) | HP-41 Users' Library Solutions: Business Stat, Marketing, Sales, 00041-90094, pages 14 and 15 | value = −118,499.03 + 314.71 depth + 2,892.02 frontage; $99,678.08 | −118,499 + 314.7 depth + 2,892 frontage; $99,678.08 |

The other books that print the same examples are in the program's header.

**What HP did not say.** HP's books of that time gave the equation and R², and no tests. RegressLab adds the tests, so the examples teach more than they did. The cubic for five points has R² = 0.87, and yet p = 0.45 for all its terms together, because four coefficients for five points leave only 1 degree of freedom.

No fit, no test, no older example and no key changed.

## For the book and the pages

- New pictures: the opening page and "Load an example". Help pages are numbered 1/7 to 7/7.
- Volume IV can use these examples where it teaches polynomial and multiple regression. Credit HP as the example's page does.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RegressLab.py`: 206 passed, 0 failed. HP's eight fits are compared with R 4.6.1 and with HP's printed numbers.
- `verify/round105/test/test_RegressLab.py`: 24 passed, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". All eight examples were opened, and their pages and charts show the numbers above. Help page 7 was not opened there.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's data.
