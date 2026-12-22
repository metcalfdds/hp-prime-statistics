# Blackjack_beta_ver02: changes (22 December 2026)

Round 105 of 22 December 2026. Two faults found by reading are mended. No table, probability or expected net changed. Line numbers are those of Blackjack_beta_ver02.

## What changed

1. **Two aces** (`bqBasic`, line 461). Dealt two aces, Hint said "Basic strategy says: stand." against every dealer's card, and a student who hit was counted as not playing by the book. The tables begin at soft 13, so a soft 12 read item 0 of a list, which on the Prime is the last item (soft 21, stand). To hit is right against all ten cards, and Hint and the count "by the book" now say so. Two aces come once in 169 hands.
2. **Settings in the middle of a hand** (`bqMenu`, line 1158) threw the hand and the game away without a word. Now it says "Finish this hand first: Hit, Stand or Double.", as Start a new game does.
3. **The version**: the banner, the note on where it has run, the history (line 76) and the opening page (line 1208).

The script `verify/round105/fix/fix_Blackjack.py` builds the file from Blackjack_beta_ver01 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- Only a picture of the opening page needs a new capture.
- `extras/games/README.md` names the beta ver01 files. The build scripts in `extras/games/build/`, `vc_tour.py` and `verify_Blackjack_beta_ver01.py` read beta ver01, which is no longer in this folder (it is in the history of the repository). None of them was edited here.

## Checks

- `verify/round105/test/test_Blackjack.py` (its output is beside it): 4 checks, 0 failed: the exact expected nets of two aces from `build/blackjack_model.py` (against a 6: hit +0.186, stand −0.154, double +0.180; against a ten: hit −0.070, stand −0.540, double −0.514), so hit is best against all ten cards; the other 540 first hands get the same advice as before and as the exact model.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Deal until you hold two aces (or trust the runner): Hint says hit.
2. In the middle of a hand: Menu, 4: the orange note, and the hand is still there.
3. Between hands: Menu, 4 opens the form for the seed.

## Unresolved

- **`extras/games/Blackjack_beta_ver01_checked.zip` still holds the old version, beta ver01**, and the Program file button of the download page takes its `.hpprgm` from that zip. A new Checked file needs the Virtual Calculator.
- **A choice for Roger: many players at 200 of 50 hands** take about 16 s to the first picture on a G1 by the runner's count (beta ver01's change note counted about 10.5 s), and opening Many again plays them all again. That note gives 200 as the usual number on purpose, with a counter on the screen and Esc, so it stays. 100 players, as in Keno, would halve it.
- The exact expected values of the many players do not use the Hint, so they were right in beta ver01 too.
