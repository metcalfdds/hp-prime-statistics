# Blackjack_beta_ver01: a new bonus game (17 December 2026)

Blackjack is a bonus, just for fun, and not one of the *Statisticles*. Roger asked for it with Roulette on 17 December 2026 (Roulette's change note quotes him).

## What it is

- **The rules of this table**: an endless shoe (every card as likely as in a full deck, every time, so no card can be counted); the dealer checks for blackjack under an ace or a ten and stands on every 17; blackjack pays 3 to 2; double on the first two cards; no splitting, surrender or insurance.
- **The table**: cards drawn with their suits (pips painted with `FILLPOLY_P`), the dealer's hole card face down until the dealer plays, and the dealer's cards a moment apart. Hit, Stand, Double and Hint (basic strategy's action). Beside the chips: the hands, the chips bet, the net, and the net that basic strategy expects for those bets.
- **Basic strategy**, the best play for these rules, worked out exactly in fractions by `build/blackjack_model.py` and written into the program by `build/make_blackjack.py`: an expected net of −0.010867 bets a hand (SD 1.1095). Copying the dealer gives −0.056746, never busting −0.063724. The dealer busts in 28.2% of hands; a player who copies the dealer busts as often, both bust in 7.9% of hands (the house's edge), and the 3-to-2 blackjack gives back 2.3%.
- **Your hands** (soft key Hands): a histogram of the student's nets (lose 2, lose 1, push, win 1, blackjack, win 2) beside basic strategy's exact probabilities; the average net, the decisions made "by the book", and the blackjacks beside 8/169.
- **Many players**: three strategies; a histogram of the players' nets with the average, its 95% CI, the expected net and the players ahead beside the normal curve's probability (the central limit theorem). Each hand's net is drawn from the strategy's exact distribution.
- **Nine help pages**, as Roulette's, with basic strategy and your hands, many players and the normal curve, and the history of Baldwin, Cantey, Maisel and McDermott (JASA, 1956) and Thorp.
- **Leaving**: Esc leaves between hands. In the middle of a hand, the first Esc says "Esc again to leave; this hand will not count.", and a second Esc straight after it leaves, with the hand not counted (chips are settled only at a hand's end, so nothing is lost or won); Menu, Quit during a hand says "Finish this hand first, or press Esc twice." The first build let no one leave in the middle of a hand, and the monkey test found it: 51 of 1,000 runs ended in a hand with nothing but Esc to come, and never ended.
- **Returned line**: "Blackjack: n hands; chips c; net d; basic strategy expects e".

## Checks (17 December 2026)

- `tools/ppl_gate_v1e.py`: PASS (the kit's linter, 0 errors; no hard error of `ppl_check_v5`; `fleet_names_v2` clean). The full parse stops at the first file-level `LOCAL`, the kit's limit, as for Sudoku.
- `tools/case_scan_v3.py --strict`: no error. `tools/fleet_names_v2.py` over the main set, Sudoku, the showcase programs and this game: 0 collisions.
- `verify_Blackjack_beta_ver01.py`: 47 checks, 0 failed (B6, B6b and B6c drive the Escs in a hand) (its output is beside it).
- `tools/monkey_v1b.py ... --runs 1000 --lists`: 1,000 runs, OK 1000 (Blackjack_beta_ver01.txt  Blackjack(): 1000 runs, 120 events each, 555 s), after the change for Esc; the first build had 949 OK and 51 FREEZE, each a hand with nothing but Esc to come (seed 1000022 replays one).
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), in the cloud workspace, 17 Dec 2026: Program Catalog, Edit, Check under the name Blackjack_beta_ver01: "No errors in the program". The Checked file, collected before anything was run, is `Blackjack_beta_ver01_checked.zip`, and the Program file button of the download page of Statisticles.com takes `Blackjack_beta_ver01.hpprgm` out of it, because the repository keeps no `.hpprgm` of its own (`.gitignore`).
- The tour on the same calculator (`build/vc_tour.py`; captures in `vc_2026-12-17/`, whose names begin with `b`): the opening page, six hands with Hint and Stand (hit 5 against a 2, stand on 19 against a 6 and a jack, double 11 against an 8, stand on 15 against a 5, hit 14 against an 8: each as basic strategy plays it), a blackjack paid 3 to 2 (99.5 chips), a bet of 5 and three doubles, your hands, many players with basic strategy and with copying the dealer, why the casino comes out ahead, the nine help pages, and the returned line, whole. After the change for Esc, the file was Checked again (09:23) and its Checked file collected again before it ran, and a short tour showed a hand in play (`b13_in_hand`), the note after one Esc (`b14_esc_once`) and the Program Catalog's box after the second (`b15_esc_twice`: "Blackjack: 0 hands; chips 100; net 0; ...").

## On a G1 or a G2

Not yet on a G1 or a G2. The check, which takes five minutes:

1. Put `Blackjack_beta_ver01.hpprgm` on with the Connectivity Kit (or paste `Blackjack_beta_ver01.txt` into a new program named `Blackjack_beta_ver01`).
2. Shift, Program; move the highlight to `Blackjack_beta_ver01` with the up and down arrow keys, and tap Run. (A tap on the name opens the program's text; press Esc, then tap Run.)
3. Deal; Hint; Stand; a few hands; Hands; Back; Many; Set, Copy the dealer, OK; Back.
4. Menu, Help: nine pages, each within its frame; Esc on any page goes back.
5. Deal, then Esc: the note says that a second Esc leaves; Esc again: the box shows the line, whole, with 0 hands for that hand.
6. Run it again; Menu, Quit between hands: the box shows one line, whole.

## Unresolved

- Whether a G1 is quick enough on Many at 200 players of 50 hands. The step counts say it should be: `verify/round68/run_cost_v1.py` counts 61,961 PPL statements for many players at their usual 200 of 50 hands (about 10.5 s on a G1 at 0.17 ms a statement, a floor) and 119,930 at the largest, 20,000 hands of never busting (about 20 s); the page shows its progress and reads Esc every 20 players.
- A finger: every tap on the Virtual Calculator was a click of the mouse.
