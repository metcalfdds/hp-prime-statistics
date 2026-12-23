# BiNorm3D_beta_ver06: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `BiNorm3D_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_BiNorm3D.py` builds this version from beta ver05.

## What changed

1. **Three of Hewlett-Packard's published examples.** The menu has a new item 7, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that BiNorm3D works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the picture with the example's ρ (the correlation).
2. **Help pages 6 and 8** name the examples.
3. **The header** lists every book, part number, year and page.
4. **Help and Quit** are items 8 and 9 of the menu (they were 7 and 8).

| Menu item | HP's book | HP printed | BiNorm3D |
|---|---|---|---|
| Two points (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program II-14, page 50 | f(1, 2) = .0400399, f(−1, 1) = .2971487 | the same, to seven decimals |
| Math and reading (HP-75) | HP-75 Users' Library Solutions: Statistics, 00075-90067, pages 55 and 56 (program by George and Richard Rankin) | r = .6477; math 70 predicts reading 79.77 | 79.77 |
| r = 0.12, 31 pairs (HP-55) | HP-55 Statistics Programs, 00055-90004, 1974, pages 96 and 97 | t = .65, z = .64 | 0.651 and 0.638 |

The other books that print the same examples are in the program's header.

**Regression to the mean in HP's own numbers.** A math score of 70 is 1.36 standard deviations below its mean. The reading score that HP predicts from it is only 0.88 standard deviations below its mean. The view from above shows this with the slice at x₀ = −1.35. HP's two standard deviations divide by n, not by n − 1, and the page says so.

BiNorm3D keeps ρ to two decimals and x₀ in steps of 0.05, so the picture has 0.65 for 0.6477. The numbers on the page are worked out with HP's full values.

No formula and no other page changed.

## For the book and the pages

- New pictures: the menu.
- Wherever the book says "menu 7" or "menu 8" of BiNorm3D, add one.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_BiNorm3D.py`: 164 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and all three examples, their pictures and help pages 6 and 8 were opened. The numbers are those of the PC tests, and no text is cut off.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
