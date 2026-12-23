# TTestLabG_beta_ver05: changes (22 December 2026)

Round 129. Roger, 22 December 2026: "it's cool to use the old HP examples--and credit them too please", and "Yes please add many of the HP examples, especially in Vol 4". Everything in `TTestLabG_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round129/fix_TTestLab.py` builds this version from beta ver04.

## What changed

1. **Six of Hewlett-Packard's published examples.** The opening menu and the menu "Examples" each have a new item, "HP's published examples". Each example first opens a page of its own. The page names HP's book with its part number and page, prints the answer that HP printed, and prints the answer that TTestLabG works out from the same data. One or two sentences say what the example shows. The last line says that the data are Hewlett-Packard's. Any key or tap goes on to the five steps.
2. **Step 1 names the book** where the older examples name the outcome that was measured.
3. **Help page 4** is new. It says where the examples come from and lists HP's books. The pages are numbered 1/4 to 4/4.
4. **The header** lists every book, part number, year and page.

| Menu item | HP's book | HP printed | TTestLabG |
|---|---|---|---|
| Five pairs (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, 09100-70800, program III-2, page 6 | mean difference −3.2, t = −7.1554, df = 4 | t(4) = −7.1554, p = 0.0020 |
| Two means, pooled (HP 9100) | the same book, program III-1, page 2 | t = 1.73, df = 16 | t(16) = 1.7316, p = 0.1026 |
| The same, separate (HP-55) | HP-55 Statistics Programs, 00055-90004, 1974, page 109 | Behrens-Fisher d = 1.73, angle 47.88 degrees | t(15.22) = 1.7338, p = 0.1032 |
| Is the mean 188? (HP 9100) | HP 9100A/B Stat-Pac, Vol. I, program III-3, page 9 | t = −2.01395 | t(14) = −2.0140, p = 0.0636 |
| Sixteen scores (HP-55) | HP-55 Statistics Programs, page 95 | t = −0.69 | t(15) = −0.6919, p = 0.4996 |
| Five IQ scores (HP-75) | HP-75 Users' Library Solutions: Test Statistics, 00075-90076, page 2 (program by George and Richard Rankin) | t = 3.5781, z = 1.9379 | t(4) = 3.5781, p = 0.0232 |

The other books that print the same examples are in the program's header.

**Two of them say something that a class can use.** The second and third examples are the same two samples, with pooled variances and with separate ones. In the sixth, HP gave both a t and a z: the t rejects H₀ at α = 0.05 and the z does not, because the z uses 15, the SD of everyone, and the t uses 8.124, the SD of these five scores.

No formula, no test, no older example and no key changed.

## For the book and the pages

- New pictures: the opening menu and the menu "Examples", if the book shows them; and any help page, whose number changed from /3 to /4.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_TTestLabG.py`: 53 passed, 0 failed. HP's six answers are compared with R 4.6.1 and with HP's printed numbers.
- `verify/round105/test/test_TTestLabG.py`: 36 passed, 0 failed.
- 1,000 random sessions with up to 120 key presses, taps and entries each: no stop.
- `tools/ppl_gate_v1e.py`: PASS. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py`: no complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". All six examples were opened, and their pages show the numbers above; a page of the five steps was looked at for every one. Help page 4 was not opened there.
- **Not yet run on a G1 or a G2.** `verify/round129/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. HP's numbers were read from scans of the books, and each answer was worked out again from HP's data.
