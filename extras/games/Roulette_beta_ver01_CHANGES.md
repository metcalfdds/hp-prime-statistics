# Roulette_beta_ver01: a new bonus game (17 December 2026)

Roulette is a bonus, just for fun, and not one of the *Statisticles*. Roger, 17 December 2026: "The games blackjack and roulette have been around forever, so if we do those we don't have to credit anyone" (07:21); "keep the statistics maybe in a histogram or something the students can tie into class" (07:22); "in all three put in a note explaining 'Here's the reason the Casino always comes out ahead in the long run' ... And explain the statistics" (07:26); the casino with only a coin (07:41; the vig set right at 07:47, "Did I explain the vig correctly...or does the loser have to add that to their loss?"); "when you started studying statistics did you think you would be learning about Gosset trying to brew better ale or bettors trying to figure out how to beat 'house odds?'" (07:54); Gosset at the brewery (08:11), with "ale" (08:34).

## What it is

- **The table**: a European wheel (37 pockets) or an American one (38, with the 00), drawn as a ring of pockets in the order of a real wheel, with the ball rolling about two and a half laps to the pocket drawn at random. Eight bets (red, black, odd, even, low, high, a dozen, one number), a stake of 1 to 100 chips, 100 chips to start. Beside the chips: the spins, the chips bet in all, the net, and the net that the house edge expects, −(chips bet) × (N − 36)/N.
- **Where the ball landed** (soft key Landed): a histogram of every number, red, black and green, beside a fair wheel's count n/N (dashed); chi-square with (N − 1) df and its p-value (a finite sum of positive terms); the proportions of red, black and green beside a fair wheel's. +100 and +1000 spin the wheel with no bet.
- **Many players** (soft key Many): 20 to 1,000 players, each spinning 10 to 1,000 times with 1 chip on the current bet; a histogram of their nets (green ahead, red behind), break-even, the expected net (dashed) and the average (blue), with its 95% confidence interval, and the players ahead beside the exact binomial probability of coming out ahead. Each player's wins are drawn from the exact binomial by its table (inverse CDF), which gives the same results as the spins one by one, much faster.
- **Why the casino comes out ahead** (Menu): the player's own numbers, and the reason.
- **Nine help pages**: the game; why the casino comes out ahead (every bet pays as if there were 36 pockets, so every bet's expected value is 36/N − 1); a casino with only a coin; the long run; many players; where the ball landed and the gambler's fallacy; a little history (the Blancs' single zero at Bad Homburg in 1843; 0 to 36 add up to 666); where probability began; Gosset and the brewery.
- **Returned line**: "Roulette: n spins with a bet; chips c; net d; expected net e".

## Checks (17 December 2026)

- `tools/ppl_gate_v1e.py`: PASS (the kit's linter, 0 errors; no hard error of `ppl_check_v5`; `fleet_names_v2` clean). The full parse stops at the first file-level `LOCAL`, the kit's limit, as for Sudoku.
- `tools/case_scan_v3.py --strict`: no error. `tools/fleet_names_v2.py` over the main set, Sudoku, the showcase programs and this game: 0 collisions.
- `verify_Roulette_beta_ver01.py`: 50 checks, 0 failed (its output is beside it).
- `tools/monkey_v1b.py ... --runs 1000 --lists`: 1,000 runs, OK 1000 (Roulette_beta_ver01.txt  Roulette(): 1000 runs, 120 events each, 707 s).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 17 Dec 2026: Program Catalog, Edit, Check under the name Roulette_beta_ver01: "No errors in the program". The Checked file, collected before anything was run, is `Roulette_beta_ver01_checked.zip`, and the Program file button of the download page of Statisticles.com takes `Roulette_beta_ver01.hpprgm` out of it, because the repository keeps no `.hpprgm` of its own (`.gitignore`).
- The tour on the same calculator (`build/vc_tour.py`; captures in `vc_2026-12-17/`, whose names begin with `r`): the opening page, the table, a spin, a bet on a dozen with a stake of 5, ten spins from the menu, where the ball landed after 14, 1,014 and 3,014 spins, many players (200 of 100 spins), why the casino comes out ahead, the nine help pages, the American wheel with a spin and its histogram of 38 bars, and the returned line in the Program Catalog's box, whole. Every number agreed with its page's own counts, and every text stood inside its frame.

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes five minutes:

1. Put `Roulette_beta_ver01.hpprgm` on with the Connectivity Kit (or paste `Roulette_beta_ver01.txt` into a new program named `Roulette_beta_ver01`).
2. Shift, Program; move the highlight to `Roulette_beta_ver01` with the up and down arrow keys, and tap Run. (A tap on the name opens the program's text; press Esc, then tap Run.)
3. Spin a few times; Bet, a dozen; Stake, 5; Landed, +1000; Back; Many; Back.
4. Menu, Help: nine pages, each within its frame; Esc on any page goes back.
5. Menu, Quit: the box shows one line, whole.

## Unresolved

- Whether a G1 is quick enough on the ball's 30 frames, and Many at 1,000 players. The step counts say it should be: `verify/round68/run_cost_v1.py` counts 507 PPL statements for a spin (with its 30 frames, each two blits and a WAIT of 0.02 s), 6,454 for many players at their usual 200 of 100 spins (about 1.1 s on a G1 at 0.17 ms a statement, a floor), 43,596 at their largest, 1,000 of 1,000 (about 7.4 s), and 7,951 for +1000 (about 1.4 s).
- A finger: every tap on the Virtual Calculator was a click of the mouse.
