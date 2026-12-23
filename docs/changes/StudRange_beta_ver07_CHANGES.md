# StudRange_beta_ver07: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `StudRange_beta_ver06_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_StudRange.py` builds this version from beta ver06.

## What changed

1. **Three of Hewlett-Packard's published examples.** The main menu has a new item 5, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its page, and with its part number where that is known for certain. It gives the answer that HP printed and the answer that StudRange works out from the same numbers. A few sentences say what the example shows, and the last line says whose data they are. Any key or tap goes on to the page of Tukey's HSD and to the yardstick with HP's means.
2. **Help page 6** is new. It says what HP's books did and did not do.
3. **The header** lists every book, part number, year and page.
4. **Diagnostics, Help and Quit** are items 6, 7 and 8 of the main menu (they were 5, 6 and 7).

| Menu item | HP's book | HP printed | StudRange |
|---|---|---|---|
| Five treatments (HP-41C) | HP-41C Users' Library Solutions: Applied Statistics I, 00041-90246, pages 40 and 53 | least significant difference 3.12 | q crit 4.3327, HSD 4.5068 |
| Three columns (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, 1969, program VII-1, page 2 | F = 5.01 | q crit 3.7729, HSD 25.8989 |
| Three rows (HP-41) | HP-41 Stat Pac, 00041-90030, 1984, pages 24 and 25 | F = 11.70 | q crit 4.3392, HSD 2.2870 |

The other books that print the same examples are in the program's header.

**The step that HP left out.** An analysis of variance says that some means differ, but not which ones. HP's guide for the HP 9805A of 1973 (page 18) says that a test such as Tukey's should follow, and the HP-41C book says on page 50 that a method with the studentized range "has not been included in this program". StudRange is that method. In the HP-41C example, treatments 1 and 4 differ by 4.2. That is more than HP's least significant difference, 3.12, and less than Tukey's HSD (honestly significant difference), 4.51, because the HSD allows for all ten pairs.

The means of an example are not kept: the yardstick's form has the student's own means again afterwards. No formula changed.

## For the book and the pages

- New pictures: the main menu, and any help page, whose number changed from /5 to /6.
- Wherever the book says "menu 5", "menu 6" or "menu 7" of StudRange, add one.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_StudRange.py`: 261 checks, 0 failed.
- `verify/round105/test/test_StudRange.py`: 27 checks, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Virtual Calculator, 23 December 2026: Check says "No errors in the program", and all three examples were opened, each with its Tukey page and its yardstick (MicroPython worked out q), and help page 6. The numbers are those of the PC tests, and no text is cut off.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's numbers.
