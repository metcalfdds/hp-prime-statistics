# BurrLab_beta_ver09: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `BurrLab_beta_ver08_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_BurrLab.py` builds this version from beta ver08.

## What changed

1. **One of Hewlett-Packard's published examples.** The Fit menu has a new item 6, "HP's six failure times". HP used these six numbers for its Weibull programs from the HP 9100 to the HP-65. The page of credit comes after the fit. Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that BurrLab works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the results.
2. **Help page 1** has a line about it.
3. **The header** lists every book, part number, year and page.
4. **Results of the last fit, Engine and Back** are items 7, 8 and 9 of the Fit menu (they were 6, 7 and 8).

| Menu item | HP's book | HP printed | BurrLab |
|---|---|---|---|
| HP's six failure times | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program IX-1, page 2 | Weibull with shape 1.953 and scale 104.091 | in HP's way 1.953 and 104.091; by maximum likelihood 2.424 and 102.03 |

The other books that print the same examples are in the program's header.

**Two ways to fit one curve.** HP's program put a straight line through the points on Weibull paper. BurrLab works that out again and gets HP's two numbers. Its own fit is by maximum likelihood: it takes the shape and the scale that make the six values most probable. The two answers differ, and with six values that is no surprise. The Burr fit itself runs to its Weibull limit, as it should for these data.

The new routine `bu_HPWb` works out HP's line from the formula for the median ranks, (i − 0.3)/(n + 0.4). No older formula and no other page changed.

## For the book and the pages

- New pictures: the Fit menu and the opening page (its version number).
- Wherever the book says "menu 6", "menu 7" or "menu 8" of the Fit menu, add one.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BurrLab.py`: 81 checks, 0 failed (3,379 entries tried).
- `verify/round105/test/test_BurrLab.py`: 19 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: 718 without a stop; the other 282 opened a page of exact answers, which needs the CAS (the calculator's algebra system) and cannot run in this test on the PC.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and the example was fitted with the MicroPython engine; its page, the results and help page 1 were opened. The numbers are those of the PC tests, and no text is cut off.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
