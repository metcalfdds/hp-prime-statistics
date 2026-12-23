# TrendTest_beta_ver06: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `TrendTest_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_TrendTest.py` builds this version from beta ver05.

## What changed

1. **Three of Hewlett-Packard's published examples.** "Examples" has a new last item, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that TrendTest works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the usual pages.
2. **Help page 6** is new. It says where the examples come from and lists HP's books.
3. **The word "overall" in the plot of proportions** stands above its dotted line, as before. Where the trend line would run through the word, it now stands below the dotted line. This happened in the example of the school children, and in the older example "Sleep: a U shape".
4. **The header** lists every book, part number, year and page.

| Menu item | HP's book | HP printed | TrendTest |
|---|---|---|---|
| Three samples (HP-55) | HP-55 Statistics Programs, 00055-90004, 1974, page 117 | χ² = 6.47, θ = .53 | Pearson 6.473, p = 0.0393; θ = 0.53 |
| School children (HP-75) | HP-75 Users' Library Solutions: Test Statistics, 00075-90076, page 73 (program by George and Richard Rankin) | chi-square = 16.50082, df = 3, theta = .19799 | 16.50082; 0.19799 |
| A 2 by 3 table (HP-55) | HP-55 Statistics Programs, page 103 | χ² = .02, C = .03 | Pearson 0.0221; C = 0.0276 |

The other books that print the same examples are in the program's header.

**A trend needs an order.** HP's programs asked whether the proportions differ, and that is Pearson's test. TrendTest shows the trend test beside it. The pages say that a trend test means something only when the groups have an order, as doses do. The four groups of the school children (long or short training, before or after lunch) have none.

No formula and no number of an older example changed. The score labels that round 127 repaired in beta ver05 (scores close together were written on each other) are in this version too.

## For the book and the pages

- New pictures: "Examples", and any help page, whose number changed from /5 to /6.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TrendTest.py`: 105 checks, 0 failed. One new check looks at the word "overall" in all six examples.
- 1,000 random sessions with up to 120 key presses, taps and entries each: 934 without a stop; the other 66 opened the page of exact answers, which needs the CAS (the calculator's algebra system) and cannot run in this test on the PC.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and all three examples and help page 6 were opened. The numbers are those of the PC tests, and no text is cut off. After the last change, the place of the word "overall", Check, the three examples and the plots of all six examples were looked at again.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
