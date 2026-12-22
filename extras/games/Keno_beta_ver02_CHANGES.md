# Keno_beta_ver02: changes (22 December 2026)

Round 105 of 22 December 2026. Five faults found by reading are mended. No pay, probability or expected net changed. Line numbers are those of Keno_beta_ver02.

## What changed

1. **The median** (line 942): "Median net −10.0: half the players did worse." is now "Median net −10.0: the middle of the players' nets." With 2, 8, 9 or 10 spots and 10 games the median is −10, the worst net there is, and no one does worse; with 1 spot 24.4% do (exact).
2. **A rough interval** (line 941): "95% CI" is "rough 95% CI", and when the expected net is above it the page says "the CI misses it: few big prizes." (line 945). With 100 players of 50 games the interval holds the expected net 95% of the time for 2 spots, 86% for 5, 74% for 10 and 57% for 8 (R, 20,000 runs of each).
3. **No chips left** (`keDraw`, line 501): Draw said "The bet is more than your chips: Menu, Settings.", but no bet of 0 is allowed. Now "No chips left: Menu, then Start a new game.", as in Blackjack.
4. **"1 spot"** on the pay table (line 704), your catches (lines 749 and 779) and many players (line 866); it was "1 spots".
5. **The heading Adds** (line 706) stands over its column, at the right.
6. **The version**: the banner, the note on where it has run, the history (line 64) and the opening page (line 1104).

The script `verify/round105/fix/fix_Keno.py` builds the file from Keno_beta_ver01 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- Pictures of many players, the pay table and the opening page need a new capture.
- `extras/games/README.md` names the beta ver01 files. The build scripts in `extras/games/build/`, `vc_tour.py` and `verify_Keno_beta_ver01.py` read beta ver01, which is no longer in this folder (it is in the history of the repository). None of them was edited here.

## Checks

- `verify/round105/test/test_Keno.py` (its output is beside it): 7 checks, 0 failed: each fault in the old and the new version, with the exact distribution of ten games.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Tap two numbers; Many; Set, 100 players, 10 games: the Median line and "rough 95% CI".
2. Tap one number; Menu, 2: "The pay table for 1 spot", with Adds over its number.
3. Menu, 5, bet 100; lose it; Draw: "No chips left: ...".

## Unresolved

- **`extras/games/Keno_beta_ver01_checked.zip` still holds the old version, beta ver01**, and the Program file button of the download page takes its `.hpprgm` from that zip. A new Checked file needs the Virtual Calculator.
