# BenfordLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `BenfordLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/BenfordLab.diff`.

## What changed

1. **Units counted for another factor than the one it showed.** The track moves in steps of the logarithm, so the title could say "× 1.02" while the bars were those of 1.0233, and a student who multiplied the values by 1.02 got other digits. The page now uses the factor with the two decimals that it shows.
2. **A product that ends exactly on a digit's edge** (4 × 1.25 = 5) could be counted one digit too low, by a rounding in the twelfth digit. The count allows for 1E-10 now.
3. **Units says when p is rough**: "(only a rough guide)" stands beside it when an expected count is below 5, as on the main page.
4. **The MAD beside Nigrini's words.** A MAD of 0.005999 read "0.0060: close conformity", though the limit is 0.006. When the rounded MAD sits on a limit, more decimals are shown.
5. **Orange in Every**: a z of 1.9611, shown as 1.96, was orange under "Orange: z above 1.96". The rounded z decides now.

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No count, chi-square, p-value, MAD or z of the main page changed.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- On the page of units, a tap on the printed 10 gave a factor of 9.27 or 9.50. Cause: the 10 stands left of the end of the track.

## For the book and the pages

- A picture of the main page of Arizona v. Nelson's checks or of $100 at 7% needs a new capture: the MAD line has no words now. So do pictures of help 4/8, help 5/8, Every and the opening page.
- A text that quotes "nonconformity (Nigrini)" for the 23 checks, or "close conformity" for the 201 growing values, must change. No such text was found in `docs/book/`; the draft of the second volume is not in this repository. `docs/changes/BenfordLab_beta_ver01_CHANGES.md` quotes both in its checklist, as history.
- The sibling program FirstDigitLab (`math-theory-claude/FirstDigitLab_Claude.txt` and its web page) also gives Nigrini's words at every size. It was not changed here.
- The version number `beta ver02` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `candidates/README.md` describes beta ver01. Those files were not edited here.

## Checks

- `verify/round105/test/test_BenfordLab.py` (its output is beside it): 17 checks, 0 failed: each fault in the old and the new version; chi-square, df, p and MAD of both built-in sets under all three tests are the same as before (Nelson: 129.952 and 0.16848, as in R); the rates above come from made-up sets that follow the law (R: 4,000 sets of each size) and from exact binomial sums.
- `verify/standard/tests/test_BenfordLab.py`: 117 checks, 0 failed, for the four-point standard: 13 lists in D1 under all three tests, nine that are refused, a list of 10,000 values, every bar and every row of both built-in sets, and all 901 factors from 1.00 to 10.00.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- **A choice for Roger**: the limits of 1,000 and 3,000 values are this program's, from the made-up sets above; Nigrini's book was not read (as before). At 1,000 values a set that follows the law gets "nonconformity" about 1 time in 1,000 for the first digit, and at 3,000 almost never for the first two digits.
- **A choice for Roger**: the opening example, the 23 checks, no longer shows a word. Chi-square (p below 0.0001) still says that the checks do not follow the law.
