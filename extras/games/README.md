# Just for fun: three casino games (bonus programs)

Three bonus programs for the HP Prime, written 17 December 2026, that join Sudoku (`extras/sudoku/`) under "Just for fun". Like Sudoku, they are **not among the seventy-one *Statisticles***: they are in no Sample of the Prime Loader and in no volume of the book. Each one is a game that a student can play for a few minutes and that ties straight into a statistics class, and each answers the same question in its help: **why does the casino always come out ahead in the long run?**

Roger asked for them on 17 December 2026: "The games blackjack and roulette have been around forever, so if we do those we don't have to credit anyone" (07:21), "keep the statistics maybe in a histogram or something the students can tie into class" (07:22), "Maybe a Keno game too, and in all three put in a note explaining 'Here's the reason the Casino always comes out ahead in the long run' ... And explain the statistics" (07:26), and then the casino with only a coin (07:41 and 07:47), where probability began (07:54) and Gosset at the brewery (08:11), which are help pages 3, 8 and 9 of every game.

| Program | What a student does | The statistics |
|---|---|---|
| **Roulette** (`Roulette_beta_ver04.txt`, `Roulette()`) | Bets on red, black, odd, even, low, high, a dozen or one number, on a European or an American wheel, and watches the ball roll. | Expected value (every bet loses 1/37 = 2.70% of its stake, or 2/38 = 5.26% with the 00); a histogram of where the ball landed beside a fair wheel's count, with chi-square and its p-value (no number is "hot" or "due"); a histogram of many players' nets with the average, its 95% confidence interval, the expected net and the exact binomial probability of coming out ahead. |
| **Blackjack** (`Blackjack_beta_ver05.txt`, `Blackjack()`) | Plays hands against the dealer (Hit, Stand, Double), with Hint for basic strategy and a count of decisions made "by the book". | Why playing first is the house's edge (both bust in 7.9% of hands); basic strategy's exact expected value, −1.09% of a bet, worked out in fractions for this table's rules; a histogram of the student's nets beside basic strategy's exact probabilities; many players with three strategies, and the normal curve's (central limit theorem's) probability of coming out ahead. |
| **Keno** (`Keno_beta_ver06.txt`, `Keno()`) | Taps 1 to 10 of the 80 numbers (or Quick), and watches the house draw 20. | The hypergeometric distribution (a histogram of the student's catches beside the exact probabilities); the pay table as an expected value, row by row; a skewed distribution, where the mean and the median of many players' nets differ (with 5 spots and 50 games, the expected net is −14.60 chips and the median −34). |

On 23 December 2026 (round 133) each game took the next version: the opening page gives a first activity, and Help begins with a new page on how to read the result. The words are ChatGPT's, and no calculation was changed (`verify/round133/README.md`). The nine numbered help pages follow that new page.

Every game has nine help pages: the game; why the casino comes out ahead; a casino with only a coin (the rake, the ante and the vig, "a service fee on other people's money"); the long run (the edge grows like n and the luck only like √n); a page on the game's own statistics; many players; a little history (or, in Keno, three games and three edges); where probability began (Pascal and Fermat, 1654); and Gosset and the brewery, in Roger's words.

## Credits

Each game was written new, in PPL, from the rules of the game, which are centuries old and belong to everyone. No other program's code was used, and the files of the HP Prime archive's casino games were not opened. The Keno pay table is our own, not any casino's. The numbers in the programs are worked out exactly, in fractions, by the scripts in `build/` and written into the programs by them, never typed: `blackjack_model.py` (the dealer's totals, basic strategy for these rules, and the exact distribution of a hand's net for three strategies) and `keno_model.py` (the pay table and the hypergeometric probabilities).

## The files

| File | What it is |
|---|---|
| `Roulette_beta_ver04.txt`, `Blackjack_beta_ver05.txt`, `Keno_beta_ver06.txt` | The programs: paste each into a new program in HP's Connectivity Kit, named as the file is. |
| `Roulette_beta_ver04_checked.zip`, `Blackjack_beta_ver05_checked.zip`, `Keno_beta_ver06_checked.zip` | Each program as the Virtual Calculator wrote it back after Check on 23 December 2026, collected before anything ran, with a note on how to load it (round 134). It runs with no Check. |
| `build/make_blackjack.py`, `build/make_keno.py` | Build Blackjack and Keno from their templates; their helpers are Roulette's, word for word, with their own prefix. |
| `build/blackjack_model.py`, `build/keno_model.py`, `build/page_origins.py` | The exact models, and help pages 8 and 9. |
| `verify_<Name>_beta_ver01.py` and its output | The verify scripts (see below). |
| `monkey_<Name>_beta_ver01_output.txt` | 1,000 runs of random use each. |
| `<Name>_beta_ver01_CHANGES.md` | The change notes, with a checklist for a calculator; the later versions each have a note of their own. |

## How they were checked

Each passed the gate (`tools/ppl_gate_v1e.py`), `tools/case_scan_v3.py --strict` and `tools/fleet_names_v2.py` with the main set, Sudoku and the showcase programs (no routine name in common), its verify script (in the PC harness: the arithmetic against exact fractions and SciPy, every soft key, Cancel and refusal, the layout at the glyph widths measured on the Virtual Calculator, the message boxes, the menus and the line returned), and 1,000 runs of the monkey test. What ran on the Virtual Calculator is in each change note. None has yet run on a G1 or a G2.
