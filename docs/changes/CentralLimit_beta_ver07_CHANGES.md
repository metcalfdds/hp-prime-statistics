# CentralLimit_beta_ver07: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `CentralLimit_beta_ver06_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver06 with `verify/round107/patch/CentralLimit.diff`.

## What changed

1. **Decimals cut without a word.** A size N of 20.9 became 20, and 200.9 samples became 200. Both are refused now, with a sentence that gives the range and says that nothing changed.
2. **A D1 that holds something that is not a number** stopped the program. Now: "D1 holds something that is not a number, so the population did not change."
3. **The box of an end bar of the means** gave that bar's own range, but the bar also counts every mean beyond it (more than 4 standard errors from μ; common for skewed populations at a small n). It now reads "x̄ = 23 or more" or "x̄ below 4".
4. **The opening page** said that "the means pile up in a bell shape" for any n. For a skewed population and n = 1 they do not. Now: "The means form a bell when n is large,".
5. **The square-root law's plot**: an SD more than 15% above σ (possible with a few samples) was drawn at the top edge. The plot now grows to hold it.
6. **After a stopped run**, single samples past the number asked for read "201 of 200 samples (stopped)". Now "201 'means' of 1 member each".
7. **Help 1/3** says what the two SDs divide by, and that σ/SD is close to √n "after many samples". **Help 2/3** gives the most members of a run (60,000, so at most 600 samples at n = 100) and the reason (to stay quick), and says what an end bar counts.

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No sample, mean, SD or curve is worked out in another way.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.

## For the book and the pages

- A picture taken while samples are drawn, or of help 2/3, needs a new capture. The finished dashboard looks as it did.
- Text that says that n- at n = 1 draws samples must change; none was found.
- The version number `beta ver05` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `docs/book/Appendix_F_For_HP_programmers_Draft105.md` still calls CentralLimit an app (lines 72, 86 and 207), as it did before this round. Those files were not edited here.

## Checks

- `verify/round105/test/test_CentralLimit.py` (its output is beside it): 14 checks, 0 failed: each fault in the old and the new version; the mean and SD after a stopped run are those of the 25 samples kept; with the same random numbers both versions draw the same samples.
- `verify/standard/tests/test_CentralLimit.py`: 172 checks, 0 failed, for the four-point standard: the five population forms and the number of samples at their ends and past them, 16 lists in D1, runs stopped after 1, 25 and 199 samples, every number of the dashboard from the lists CLT_POP and CLT_MEANS, the box of every bar counted again, and the exact curve against fractions.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have (it has the same two pairs of names that differ by case as the old file). `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- **A choice for Roger: the length of the usual run.** It stays at 200 samples with 55 redraws (about 73 s on a G1), because beta 2's change note (item 10) and the comment above `cltSample` give a reason: the first few means landing one by one is what teaches. Redrawing after samples 1 to 5 and then about 10 times would take about 15 s.
- The first frame at n = 9 to 49 with a uniform population still works out the exact curve before it shows anything. It was not one of the faults to mend.
