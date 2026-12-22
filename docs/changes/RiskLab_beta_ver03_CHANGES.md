# RiskLab_beta_ver03: changes (22 December 2026)

Round 111: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `RiskLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round111/fix_RiskLab.py` builds this version from beta ver02.

## What changed

1. **Help tells two kinds of fairness apart.** The same risk at each score (calibration within groups) is not the same as an equal PPV above a cut-off, because the groups differ in how many people have the high scores. The old help said that the one gives the other. In the program's own COMPAS example the risk at each decile is alike, and yet the PPV is 0.645 against 0.608.
2. **A sentence on the table, the curve, the ROC and the calibration pages,** which says what the numbers mean for the people in the data.
3. **On the fairness pages Right and + raise the cut-off, Left and − lower it.** It was the other way round there, and + and − jumped ten steps, which with ten deciles meant "everybody" or "nobody".
4. **The ROC plot is kept.** The Rossi plot took about 7 s on a G1 each time; it now takes about 1 s the first time and next to nothing after that.
5. **A page that cannot be shown says why and goes back** to the page it was asked from, not to the main menu.
6. **A Help key on every page** opens that page's own explanation. There are ten help pages; the words, the limits and the sources are new.
7. **"unflagged" in the 2 x 2 table** replaces "not", which stood alone.
8. **A new opening page** says what the program is for and what to do first.

No count, rate, AUC, coefficient or p-value changed.

## For the book and the pages

- A picture of the 2 x 2 table, of a fairness page, of the ROC page, of the help or of the opening page needs a new capture.
- If the text says that an equal risk at each score gives an equal PPV, or that Right lowers the cut-off on the fairness pages, it needs the new wording.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_RiskLab.py`: 73 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round111/calculator_check.md` has the steps.
- Limits: The fit of the logistic model was compared with my own fit, not with another package.

## Choices that the screen explains

- A fitted model is judged on the same people it was fitted to: the help says that new people would give somewhat worse numbers.
