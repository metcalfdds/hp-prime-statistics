# Blackjack_beta_ver03: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `Blackjack_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver02 with `verify/round107/patch/Blackjack.diff`.

## What changed

1. **1.09% of what.** The table, the page Why, help 2/9 and help 4/9 said that the house keeps 1.09% of "every chip bet". It is 1.09% of the first bets. A double, in 9.4% of hands, adds a second bet, which the count "Chips bet" never held; of all the chips it would be 0.99%. The pages say "First bets" and "the first bets" now.
2. **Half a chip left** (after a 3-to-2 win) said "No chips left". Now "Only half a chip left: Menu, then Start a new game."
3. **Help 1/9**: "Double needs chips for twice the bet; without them the best play loses 2.42% of the bets, not 1.09%." (exact)
4. **Help 5/9**: "Neither one doubles.  Never bust stands on a hard 12 or more."
5. **Help 6/9** gives the formula of the 95% interval, says that a gray bar holds a net of 0 and what Esc does, and says "93 to 95 runs in 100" (it was "about 95"): with 20 players of 10 hands it is 93 to 94.

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No table, probability or expected net changed.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- Help page 5 said to stand on 17 or more without saying that this is for hands with no ace counted as 11. Cause: a condition was left out.

## For the book and the pages

- Only a picture of the opening page needs a new capture.
- `extras/games/README.md` names the beta ver01 files. The build scripts in `extras/games/build/`, `vc_tour.py` and `verify_Blackjack_beta_ver01.py` read beta ver01, which is no longer in this folder (it is in the history of the repository). None of them was edited here.

## Checks

- `verify/round105/test/test_Blackjack.py` (its output is beside it): 4 checks, 0 failed: the exact expected nets of two aces from `build/blackjack_model.py` (against a 6: hit +0.186, stand −0.154, double +0.180; against a ten: hit −0.070, stand −0.540, double −0.514), so hit is best against all ten cards; the other 540 first hands get the same advice as before and as the exact model.
- `verify/standard/tests/test_Blackjack.py`: 103 checks, 0 failed, for the four-point standard: an exact solver written new for this test gives the same six probabilities, expected nets and SDs, and the same best play for every first hand (with and without the chips to double) and for longer hands; 20 hands card by card, 1,500 at random, the last chips, and every number quoted in the help.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- **`extras/games/Blackjack_beta_ver01_checked.zip` still holds the old version, beta ver01**, and the Program file button of the download page takes its `.hpprgm` from that zip. A new Checked file needs the Virtual Calculator.
- **A choice for Roger: many players at 200 of 50 hands** take about 16 s to the first picture on a G1 by the runner's count (beta ver01's change note counted about 10.5 s), and opening Many again plays them all again. That note gives 200 as the usual number on purpose, with a counter on the screen and Esc, so it stays. 100 players, as in Keno, would halve it.
- The exact expected values of the many players do not use the Hint, so they were right in beta ver01 too.
