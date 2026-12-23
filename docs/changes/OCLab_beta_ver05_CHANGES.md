# OCLab_beta_ver05: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `OCLab_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_OCLab.py` builds this version from beta ver04.

## What changed

1. **Four of Hewlett-Packard's published examples.** "Load an example" had two sampling plans from the HP-65. They now have a page of credit, and two tests of a mean are new (items 3 to 6). Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that OCLab works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the chart.
2. **Help page 6** names HP's books.
3. **The header** lists every book, part number, year and page.

| Menu item | HP's book | HP printed | OCLab |
|---|---|---|---|
| HP-65: one lot of 200 (type A) | HP-65 Stat Pac 2, 1975, program 28, page 110 | 1.00, 0.65, 0.42, 0.27, 0.17, 0.11, 0.07, 0.04 | the same, to three decimals |
| HP-65: a process (type B) | HP-65 Stat Pac 2, program 29, page 113 | 1.00, 0.40, 0.09, 0.02, 0.0027 | the same, to four decimals |
| HP-75: five IQ scores | HP-75 Users' Library Solutions: Test Statistics, 00075-90076, page 2 (program by George and Richard Rankin) | z = 1.9379 | 1.9379; the test finds a true mean of 113 less than half of the time |
| HP-55: 16 values | HP-55 Statistics Programs, 00055-90004, 1974, page 95 | z = −.57 | −0.565; H₀ (the hypothesis that the mean is 2) is not rejected |

The other books that print the same examples are in the program's header.

**What a test can find.** HP's programs gave the z of a test. OCLab adds how often such a test finds a true difference of that size, and what a larger sample would do.

No formula and no older example changed.

## For the book and the pages

- New pictures: "Load an example".
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_OCLab.py`: 139 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and all four examples, their charts and help page 6 were opened. The numbers are those of the PC tests, and no text is cut off.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
