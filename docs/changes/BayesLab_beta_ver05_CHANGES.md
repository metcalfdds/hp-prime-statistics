# BayesLab_beta_ver05: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `BayesLab_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_BayesLab.py` builds this version from beta ver04.

## What changed

1. **Four of Hewlett-Packard's published examples.** "Load an example" has a new last item, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that BayesLab works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the chart.
2. **Help page 11** is new. It says where the examples come from and lists HP's books.
3. **The header** lists every book, part number, year and page.

| Menu item | HP's book | HP printed | BayesLab |
|---|---|---|---|
| Television poll (HP-67/97) | HP-67/HP-97 Stat Pac I, 00097-90021, 1976, pages 17-04 and 17-05 | χ² = 13.33 | z² = 13.33; the probability that the first proportion is the smaller one is above 0.999 |
| Samples 1 and 3 (HP-55) | HP-55 Statistics Programs, 00055-90004, 1974, page 117 | χ² = 6.47 for three samples | two of the three samples: z² = 6.16 |
| Five IQ scores (HP-75) | HP-75 Users' Library Solutions: Test Statistics, 00075-90076, page 2 (program by George and Richard Rankin) | z = 1.9379 | z = 1.9379; P(μ < 100) = 0.0263 |
| 16 values, a mean (HP-55) | HP-55 Statistics Programs, page 95 | z = −.57 | z = −0.565 |

The other books that print the same examples are in the program's header.

**The same numbers, another question.** HP's programs gave a test statistic. BayesLab gives the probability that one proportion is larger than another, or that a mean lies below a value. With a flat prior (one that prefers no value) the probability P(μ < 100) for the five IQ scores is the one-tailed p-value of HP's z.

No formula and no older example changed.

## For the book and the pages

- New pictures: "Load an example", and any help page, whose number changed from /10 to /11.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BayesLab.py`: 124 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/screen_text_v1.py`: no complaint. `tools/case_scan_v3.py --strict` names one pair of variables that differ only in capital letters; it was in beta ver04 too, and does no harm.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and all four examples, their charts and help page 11 were opened. The numbers are those of the PC tests, and no text is cut off.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
