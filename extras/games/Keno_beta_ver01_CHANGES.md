# Keno_beta_ver01: a new bonus game (17 December 2026)

Keno is a bonus, just for fun, and not one of the *Statisticles*. Roger, 17 December 2026, 07:26: "Maybe a Keno game too" (Roulette's change note quotes the rest).

## What it is

- **The board**: the numbers 1 to 80 in 8 rows of 10; a tap picks a number or takes it off (1 to 10 spots), Quick picks at random, Clear takes them off. Draw: the house draws 20 of the 80 without replacement, one at a time on the screen; spots blue, catches green, other numbers drawn yellow.
- **The pay table** is our own (`build/keno_model.py`): it returns 0.7080 to 0.7542 chips for each chip bet, so the house keeps 25% to 29%, as real keno does. Menu, The pay table, sets it out as an expected value: each paying catch, what it pays, its probability, and what it adds.
- **Your catches** (soft key Caught): a histogram of the student's catches beside the hypergeometric probabilities C(k, c) C(80 − k, 20 − c) / C(80, 20), worked out with `COMB`.
- **Many players**: 20 to 500 players of 10 to 500 games (at most 10,000 games in all); a skewed histogram, stopped at the 98th percentile with a count of the players past it; the average with its 95% CI, the median, the expected net and the players ahead. With 5 spots and 50 games, the expected net is −14.60 chips and the median −34 (`build/make_keno.py` works it out exactly).
- **Nine help pages**, as Roulette's, with the mean and the median, the hypergeometric distribution, and three games with three edges.
- **Returned line**: "Keno: n games; chips c; net d; expected net e".

## Checks (17 December 2026)

- `tools/ppl_gate_v1e.py`: PASS (the kit's linter, 0 errors; no hard error of `ppl_check_v5`; `fleet_names_v2` clean). The full parse stops at the first file-level `LOCAL`, the kit's limit, as for Sudoku.
- `tools/case_scan_v3.py --strict`: no error. `tools/fleet_names_v2.py` over the main set, Sudoku, the showcase programs and this game: 0 collisions.
- `verify_Keno_beta_ver01.py`: 41 checks, 0 failed (its output is beside it).
- `tools/monkey_v1b.py ... --runs 1000 --lists`: 1,000 runs, OK 1000 (Keno_beta_ver01.txt  Keno(): 1000 runs, 120 events each, 647 s).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 17 Dec 2026: Program Catalog, Edit, Check under the name Keno_beta_ver01: "No errors in the program". The Checked file, collected before anything was run, is `Keno_beta_ver01_checked.zip`, and the Program file button of the download page of Statisticles.com takes `Keno_beta_ver01.hpprgm` out of it, because the repository keeps no `.hpprgm` of its own (`.gitignore`).
- The tour on the same calculator (`build/vc_tour.py`; captures in `vc_2026-12-17/`, whose names begin with `k`): the opening page, the board, five spots tapped, draws, the pay table for 5 spots, your catches, many players with 5 spots, ten spots, a draw, the pay table for 10 spots, many players with 10 spots, why the casino comes out ahead, the nine help pages, and the returned line, whole.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes five minutes:

1. Put `Keno_beta_ver01.hpprgm` on with the Connectivity Kit (or paste `Keno_beta_ver01.txt` into a new program named `Keno_beta_ver01`).
2. Shift, Program; move the highlight to `Keno_beta_ver01` with the up and down arrow keys, and tap Run. (A tap on the name opens the program's text; press Esc, then tap Run.)
3. Tap five numbers; Draw a few times; Menu, The pay table; Caught; Back; Many; Back.
4. Menu, Help: nine pages, each within its frame; Esc on any page goes back.
5. Menu, Quit: the box shows one line, whole.

## Unresolved

- Whether a G1 is quick enough on a draw's 20 frames, and Many at 10,000 games. The step counts say it should be: `verify/round68/run_cost_v1.py` counts 26,987 PPL statements for many players at their usual 100 of 50 games of 5 spots (about 4.6 s on a G1 at 0.17 ms a statement, a floor) and 65,103 at 20 players of 500 games of 10 spots (about 11 s); a draw paints the board once and then one number a frame.
- A finger: every tap on the Virtual Calculator was a click of the mouse.
