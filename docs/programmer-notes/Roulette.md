# Roulette: notes for programmers

`extras/games/Roulette_beta_ver06.txt`. PPL only. One exported routine, `Roulette()`. A bonus game: it is in no student download and in no volume's Sample.

The three games (Roulette, Blackjack, Keno) were written together and share their helpers. Roulette was the first; the other two take its helpers word for word, with their own prefix. `extras/games/README.md` tells what each game teaches.

## What it does

A student bets on red, black, odd, even, low, high, a dozen, or one number, on a European or an American wheel, and watches the ball roll. The pages of statistics show the expected value of every bet, a histogram of where the ball landed with a chi-square test against a fair wheel, and a histogram of many players' nets.

## How it is built

- **Every bet has the same expected net:** 36/N - 1 for a chip, which is -1/37 on the European wheel and -2/38 on the American. The program works with that one formula for every kind of bet.
- **"Ahead" is an exact binomial probability,** taken as a lower tail (`BINOMIAL_CDF` of the losses), never as 1 minus a CDF.
- **Many players are not played spin by spin.** Each player's number of wins is drawn from its binomial distribution by the exact table (the inverse CDF). That gives the same results as spinning, much faster: one draw for a player in place of hundreds of spins.
- **The chi-square's upper tail is a finite sum of positive terms,** a routine taken from DiceLab.
- **Nine help pages,** three of them shared by all three games: a casino with only a coin, where probability began, and Gosset at the brewery.

## Decisions, and why

- **Draw from the distribution, do not simulate the game.** A G1 is slow; a histogram of 100 players of 50 spins each would be 5,000 spins. This choice is used in all three games.
- **Under 5 spins a number, the p-value is called a rough guide.** The usual rule for expected counts; the page says so.
- **No one's code and no casino's table.** The rules of the game are centuries old. The games in the HP Prime archive were not opened.

## What we learned

- **Sentences written for one bet, or one wheel, stood for all.** "Every bet loses 2.70% of its stake": on the American wheel it is 5.26%. "More spins: fewer players ahead": false for a bet on one number. "Over thousands of spins the edge wins": on one number 32% of players are still ahead after 10,000 spins, because that bet spreads the players far more.
- **The edge of a bar is not a value of the data.** The right end of a chart read +11 where 10 is the most that can be won, and +80 with 10 spins on one number. The ends were the edges of the bars, not nets that a player can have.

## How long it took

Roger asked for the games on 17 December 2026 in messages from 07:21 to 08:11 (quoted in `extras/games/README.md`). The commit that holds all three games is stamped 09:26 the same day. It holds the three programs, the two exact models and build scripts, the verify scripts with their outputs, 1,000 runs of random use for each game, and the files that the Virtual Calculator wrote back after Check. So, by the clock, the first versions of all three took at most 2 hours 5 minutes from the first message.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 17 December 2026, 09:26 (commit `c5eae3b`, "Round 91: Roulette, Blackjack and Keno, three bonus casino games (extras/games)").
- **Now:** beta ver04, 1,448 lines, 58,004 characters, 61 PPL routines.
- **Changed on 3 days** (17 December, 22 December, 23 December), in 6 commits that touch a file of its name.
- **4 notes of changes**, one for each version: `extras/games/Roulette_*`.
- What was recorded about the time it took is told above.

## Its tests

- **`verify/standard/tests/test_Roulette.py`** (108 lines): 105 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **Tests of single rounds** that still run with the others: `verify/round105/test/test_Roulette.py` (12 checks).
- **Older verify scripts**, one for a version, each with its saved output beside it: 1 (`verify_Roulette_beta_ver01.py`).
- **Saved runs of random use** (keys, taps, drags, and typed values chosen by chance): 1.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** beta ver04: Check, the first page, and the page after it, 23 Dec 2026 (beta ver03: every step as listed but one, whose words were not right, 22 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
