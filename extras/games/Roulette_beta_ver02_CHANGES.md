# Roulette_beta_ver02: changes (22 December 2026)

Round 105 of 22 December 2026. Seven faults found by reading are mended. No pay, probability or expected net changed. Line numbers are those of Roulette_beta_ver02.

## What changed

1. **When the edge wins** (many players, line 1204): "More spins: fewer players ahead, as the edge adds up." is not so for the numbers the page invites. On one number the exact probability of ending ahead is 0.240 after 10 spins, 0.509 after 100 and 0.451 after 1,000; on red 0.344, 0.355 and 0.188. Now: "In the long run, over thousands of spins, the edge wins."
2. **No ball that did not roll** (`rwTable`, line 539): after +100 or +1000 with no spin played, the table showed a ball on 0. Now it shows none until the first spin.
3. **Help 5/9 on the interval** (line 855): "About 95 runs in 100" is "About 90 to 95 runs in 100". With 20 players of 10 spins on one number it is 90; with 100 players on red, 95.
4. **The left end of the histogram** (line 1181): it was labeled with the edge of a bar, −28 when 10 spins can lose at most 10. The label is now −10, under its own place.
5. **Gray bars** (help 5/9, line 851): "gray for a bar that holds the players who broke even."
6. **"+1 chip"** on the table (line 554) and on the page Why (line 1299); it was "+1 chips".
7. **Waiting**: +1000 shows a box, "Spinning 1,000 times ..." (line 1018; about 1.8 s on a G1), and a key with no job on the page of many players no longer works the page out again (line 1237; about 1.7 s at 1,000 players).
8. **The version**: the banner, the note on where it has run, the history (line 89) and the opening page (line 1355).

The script `verify/round105/fix/fix_Roulette.py` builds the file from Roulette_beta_ver01 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- Pictures of many players, help 5/9 and the opening page need a new capture.
- `extras/games/README.md` names the beta ver01 files. The build scripts in `extras/games/build/`, `vc_tour.py` and `verify_Roulette_beta_ver01.py` read beta ver01, which is no longer in this folder (it is in the history of the repository). None of them was edited here. `make_blackjack.py` and `make_keno.py` also take their helpers from Roulette beta ver01; those helpers did not change.

## Checks

- `verify/round105/test/test_Roulette.py` (its output is beside it): 12 checks, 0 failed: each fault in the old and the new version, with exact binomial probabilities; the numbers of the page of many players are the same as before.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Landed, +100, Back: no ball on the wheel. Spin: a ball.
2. Landed, +1000: the box.
3. Bet, 8, number 17; Many; Set, 200 players, 10 spins: −10 at the left, and the last line "In the long run ...".
4. On that page press + or a digit: nothing happens, at once.
5. Menu, 7, page 5: every line within the frame.

## Unresolved

- **`extras/games/Roulette_beta_ver01_checked.zip` still holds the old version, beta ver01**, and the Program file button of the download page takes its `.hpprgm` from that zip. A new Checked file needs the Virtual Calculator.
