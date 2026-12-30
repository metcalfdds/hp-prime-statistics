# Blackjack: notes for programmers

`extras/games/Blackjack_beta_ver07.txt`. PPL only. One exported routine, `Blackjack()`. A bonus game. See `Roulette.md` for what the three games share and for how long they took.

## What it does

A student plays hands against the dealer (Hit, Stand, Double). A Hint key gives basic strategy, and the program counts how many decisions were made "by the book". The pages of statistics show why playing first is the house's edge, the exact expected value of basic strategy, and many players with three strategies.

## How it is built

- **The numbers are not in the program's arithmetic at all. They are worked out exactly, in fractions, by a model on the PC** (`extras/games/build/blackjack_model.py`) and written into the program by the build script (`make_blackjack.py`), never typed. The model gives the dealer's totals, basic strategy for these rules, and the exact distribution of a hand's net for three strategies.
- **The program is built from a template.** The build fills in the tables, and it stops unless the strategy it is about to write passes a list of known facts: stand on a hard 17 to 21 against every card; stand on 13 to 16 against a 2 to 6 and hit otherwise; double on 11 against all but an ace.
- **Hint reads basic strategy from tables** of hard and soft hands.
- **Many players draws each hand's net from a strategy's exact distribution,** which gives the same results as dealing the cards, much faster.

## Decisions, and why

- **An endless shoe, a dealer who stands on every 17, no splitting.** Simple rules that can be worked out exactly. With an endless shoe every card is as likely every time, so the model is a finite calculation in fractions and no card can be counted. Help page 1 says all of it.
- **Exact values, to many digits:** basic strategy loses 0.0108674 of a bet a hand; copying the dealer 0.0567; never busting 0.0637. Both bust in 7.9% of hands, which the player loses: that is the edge.
- **100 players of 50 hands at first.** It halves the wait on a G1. Roger asked for the change on 22 December 2026; the form takes 20 to 500.

## What we learned

- **Item 0 of a list is the last item on the Prime.** Hint said to stand on two aces, whatever the dealer shows; to hit is right. The table of soft hands starts at 13. Two aces count 12, so the program asked for item 0, and the calculator gave the last one without an error.
- **"1.09% of every chip bet" was wrong.** The strategy's value is worked out for each hand, not for each chip: it is 1.09% of the first bets. And the count of chips bet left out the second bet of a double.
- **The usual 95% needs many players.** Help said that about 95 runs in 100 hold the expected net; with few players it is 93.
- **A condition left out.** "Stand on 17 or more" holds for hands with no ace counted as 11.
- **A note written for 0 chips.** With half a chip left it said that no chips were left.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 17 December 2026, 09:26 (commit `c5eae3b`, "Round 91: Roulette, Blackjack and Keno, three bonus casino games (extras/games)").
- **Now:** beta ver05, 1,309 lines, 54,479 characters, 57 PPL routines.
- **Changed on 3 days** (17 December, 22 December, 23 December), in 9 commits that touch a file of its name.
- **5 notes of changes**, one for each version: `extras/games/Blackjack_*`.
- What was recorded about the time it took is told above.

## Its tests

- **`verify/standard/tests/test_Blackjack.py`** (166 lines): 103 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_Blackjack.py` (4 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_Blackjack_beta_ver01.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver05: Check, the first page, the page after it, and the new first page of Help, 23 Dec 2026 (beta ver04: 4 of 4 steps as listed, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
