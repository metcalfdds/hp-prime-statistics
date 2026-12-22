# BenfordLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026. Five faults found by reading, and two smaller ones, are mended. No count, chi-square, p-value, MAD or z changed. Line numbers are those of BenfordLab_beta_ver03.

## What changed

1. **Nigrini's words only for a set that is large enough** (`bjWords`, line 474, and the MAD line, line 725). A small set has a large MAD even when it follows Benford's law exactly. Of sets that follow the law, 60% of those of 201 values and 99.9% of those of 23 were called "nonconformity", and for the first two digits all sets of 201 and 94% of 1,000. Below 1,000 values (3,000 for the first two digits) the line now reads `MAD = 0.1685: too few values for Nigrini's words (see Help)`. The MAD itself is as it was. The line that the program returns gives the p-value in place of the words.
2. **Help 4/8** (from line 1037) says so: "A small set has a large MAD even when it follows the law, so no words are shown below 1,000 values (3,000 for two digits)." The lines above it are a little shorter to make room. It calls Mark Nigrini an "accounting professor" (it said "auditor"); a web search for the author of *Benford's Law* (2012) gives a professor of accounting.
3. **How often z passes 1.96**: Every said "seen 5% of the time when the law holds"; now "5% of the time or less when the law holds" (line 963), and help 5/8 says "at most about 5% of the time" (line 1063). The exact rate for one digit of 23 values is 0.9% to 3.7%.
4. **The caution about p shows at once** (line 1148). After a set was chosen, a note with its name took the place of "83 expected counts are below 5, so p is only a rough guide" until the next key. The title names the set, so the note gives way. A note that D1 had values of 0 or below stays, and adds "p is only a rough guide" when that is so.
5. **The factor 10** (line 911, and `bjShift`, line 816): a tap on the 10 at the right end of the track gave a factor of 9.92 to 9.98; it now gives 10.00, whose bars are those of the factor 1.
6. **A box while the program works**: for the 201 growing values (line 564), for made-up amounts (line 596; 2,000 of them take about 9 s on a G1) and for a change of test with more than 500 values (line 1258; about 2.5 s for 2,000).
7. **The version**: the banner (line 4), the note on where it has run, the history (line 84) and the opening page (line 1189).

The script `verify/round105/fix/fix_BenfordLab.py` builds the file from BenfordLab_beta_ver02 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- A picture of the main page of Arizona v. Nelson's checks or of $100 at 7% needs a new capture: the MAD line has no words now. So do pictures of help 4/8, help 5/8, Every and the opening page.
- A text that quotes "nonconformity (Nigrini)" for the 23 checks, or "close conformity" for the 201 growing values, must change. No such text was found in `docs/book/`; the draft of the second volume is not in this repository. `docs/changes/BenfordLab_beta_ver01_CHANGES.md` quotes both in its checklist, as history.
- The sibling program FirstDigitLab (`math-theory-claude/FirstDigitLab_Claude.txt` and its web page) also gives Nigrini's words at every size. It was not changed here.
- The version number `beta ver02` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `candidates/README.md` describes beta ver01. Those files were not edited here.

## Checks

- `verify/round105/test/test_BenfordLab.py` (its output is beside it): 17 checks, 0 failed: each fault in the old and the new version; chi-square, df, p and MAD of both built-in sets under all three tests are the same as before (Nelson: 129.952 and 0.16848, as in R); the rates above come from made-up sets that follow the law (R: 4,000 sets of each size) and from exact binomial sums.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Run it. The first page: "MAD = 0.1685: too few values for Nigrini's words (see Help)".
2. Menu, 3, 2,000 amounts, seed 1: a box says "Making 2,000 amounts ...", and the MAD line has a word again.
3. Tap 1st 2, then Menu, 2: the box, and at once the orange line about expected counts below 5.
4. Units: tap the 10 at the right end: "Every value × 10.00".
5. Menu, 7, page 4: every line within the frame.

## Unresolved

- **A choice for Roger**: the limits of 1,000 and 3,000 values are this program's, from the made-up sets above; Nigrini's book was not read (as before). At 1,000 values a set that follows the law gets "nonconformity" about 1 time in 1,000 for the first digit, and at 3,000 almost never for the first two digits.
- **A choice for Roger**: the opening example, the 23 checks, no longer shows a word. Chi-square (p below 0.0001) still says that the checks do not follow the law.
