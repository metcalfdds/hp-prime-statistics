# Keno_beta_ver03: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `Keno_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver02 with `verify/round107/patch/Keno.diff`.

## What changed

1. **The pay table's sum.** The page called the chips that come back "the sum of the column Adds", but the rounded numbers of the column can miss it by 0.0001 (5 spots: 0.7081 beside 0.7080; also 3, 8 and 9 spots). It now says "the sum of Adds before rounding".
2. **Help 6/9** said that the chart stops at the outer fence; it also never stops below the 90th or above the 98th percentile, and now says so. It explains the gray bars and the place of the average line when that is past the end, and gives the formula of the 95% interval.

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No pay, probability or expected net changed.

## For the book and the pages

- Pictures of many players, the pay table and the opening page need a new capture.
- `extras/games/README.md` names the beta ver01 files. The build scripts in `extras/games/build/`, `vc_tour.py` and `verify_Keno_beta_ver01.py` read beta ver01, which is no longer in this folder (it is in the history of the repository). None of them was edited here.

## Checks

- `verify/round105/test/test_Keno.py` (its output is beside it): 7 checks, 0 failed: each fault in the old and the new version, with the exact distribution of ten games.
- `verify/standard/tests/test_Keno.py`: 105 checks, 0 failed, for the four-point standard: the probability of all 65 catches against exact fractions, every catch of 1 to 10 spots paid with a bet of 1 and of 100, 400 tickets at random, the last chips, and every number quoted in the help.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- **`extras/games/Keno_beta_ver01_checked.zip` still holds the old version, beta ver01**, and the Program file button of the download page takes its `.hpprgm` from that zip. A new Checked file needs the Virtual Calculator.
