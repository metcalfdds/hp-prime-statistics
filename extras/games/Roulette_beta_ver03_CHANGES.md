# Roulette_beta_ver03: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `Roulette_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver02 with `verify/round107/patch/Roulette.diff`.

## What changed

1. **Help 2/9**: "every bet loses 2.70% of its stake" stood one line under the 5.26% of the American wheel. Now "every bet loses that much on average, whatever came before."
2. **"In the long run, over thousands of spins, the edge wins"** (1 above) was still false for one number: after 10,000 spins 32% of players are ahead. Now: "In the long run the edge wins; a bet on one number takes longest."
3. **The right end of the histogram** could read +11 where 10 spins on red can win 10 at most, or +1,013 for 1,000. It now stops at the most that can be won.
4. **Help 4/9** adds the numbers of the American wheel (5.3 chips, 526 chips and 5.26%); **help 6/9** its 37 df, and the reason for the rough guide (under 5 spins a number); **help 5/9** the formula of the 95% interval.

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No pay, probability or expected net changed.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- Many players: the numbers at the ends of the picture could be nets that no player can have, such as +80 with 10 spins on one number. Cause: they were the edges of the bars.

## For the book and the pages

- Pictures of many players, help 5/9 and the opening page need a new capture.
- `extras/games/README.md` names the beta ver01 files. The build scripts in `extras/games/build/`, `vc_tour.py` and `verify_Roulette_beta_ver01.py` read beta ver01, which is no longer in this folder (it is in the history of the repository). None of them was edited here. `make_blackjack.py` and `make_keno.py` also take their helpers from Roulette beta ver01; those helpers did not change.

## Checks

- `verify/round105/test/test_Roulette.py` (its output is beside it): 12 checks, 0 failed: each fault in the old and the new version, with exact binomial probabilities; the numbers of the page of many players are the same as before.
- `verify/standard/tests/test_Roulette.py`: 105 checks, 0 failed, for the four-point standard: every bet on every pocket of both wheels, with 1 and with 100 chips; each bet through the menus; seven records of spins on each wheel with chi-square and p worked out apart; nine settings of many players beside the exact binomial probability; and every number quoted in the help.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- **`extras/games/Roulette_beta_ver01_checked.zip` still holds the old version, beta ver01**, and the Program file button of the download page takes its `.hpprgm` from that zip. A new Checked file needs the Virtual Calculator.
