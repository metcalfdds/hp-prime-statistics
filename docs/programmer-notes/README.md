# Notes for programmers: the programs of Volume IV

Roger asked on 23 December 2026 that Volume IV, the one for programmers, have "clear explanations of what the programs do, how you decided to implement features, what we learned, how long it took us to write and test the program", and the same for the testing programs. These pages are that, one for each program, written by Claude from the programs' own headers, change notes, tests, and READMEs. They are source notes for the book, not the book's text.

## How each page is laid out

- **What it does**, in a paragraph.
- **How it is built:** the methods, the data structures, which of PPL, the CAS, and MicroPython does what.
- **Decisions, and why:** the choices that could have gone another way.
- **What we learned:** the faults that were found, each with its cause, and what the calculator taught.
- **Limits, and what is not done.**
- **Its history in the repository** and **its tests.** These two parts are not written by hand. `verify/round137/facts_sections.py` fills them in from the repository: the first commit, the size now, the days it changed, its tests with their counts of checks, and what was seen on the Virtual Calculator and on a real HP Prime.

## About "how long it took"

Hours of work were written down for two things only, and both are told on their pages: CipherLab (about 14 hours 15 minutes for the five first versions) and the three casino games (at most 2 hours 5 minutes from Roger's first message to the commit). For everything else the repository keeps the times of commits, not hours of work, and no number is given. Where a program's first commit followed the commit before it by between half an hour and a day, the page says so, as the most that the first version can have taken if work began after that commit; it is a limit and not a measurement. A date is never turned into hours.

## The pages

**The testing story** (24 December 2026)

Roger asked for it on 24 December 2026: "And of course we need to put info in the Vol 4 and and lessons learned". The general rules that came out of it are in `docs/lessons-learned_v7zzzzc.md`.

| Page | What it tells |
|---|---|
| [How the programs were tested](HowTheProgramsWereTested.md) | What each program was asked, where each check ran, which kind of check found which kind of fault, and what nobody has tried |
| [The faults that taught the most](FaultsThatTaughtTheMost.md) | Eighteen faults: what a student saw, why, why the tests had missed it, how it was solved, and the lesson |

**The eight advanced programs** (`programs/`)

| Page | The program in one line |
|---|---|
| [OCLab](OCLab.md) | Operating characteristic and power curves, one for each sample size, with a marker to drag |
| [BayesLab](BayesLab.md) | Bayes' rule as a picture: the prior, the data's own curve, and the posterior |
| [RegressLab](RegressLab.md) | A curve of degree 1 to 5 through points, or a model with up to five predictors |
| [StudRange](StudRange.md) | The studentized range (Tukey's q) and the Tukey HSD, in PPL and in MicroPython |
| [TrendTest](TrendTest.md) | The chi-square test for a linear trend in proportions, with a page from the CAS |
| [BiNorm3D](BiNorm3D.md) | The bivariate normal surface as a wire mesh that a finger turns |
| [BurrLab](BurrLab.md) | The Burr XII distribution as a model for a long right tail, fitted by maximum likelihood in two engines |
| [EpiStats](EpiStats.md) | Seven modules for the statistics of epidemiology |

**The six showcase programs** (`extras/showcase/`)

| Page | The program in one line |
|---|---|
| [ChaosLab](ChaosLab.md) | The chaos game: the Sierpinski triangle, a carpet, a fern |
| [FieldLab](FieldLab.md) | The electric field of up to six charges, with field lines and rings of equal voltage |
| [TrussLab](TrussLab.md) | A truss bridge with a load that a finger drags, and the force in every bar |
| [MandelLab](MandelLab.md) | The Mandelbrot set in color, drawn by MicroPython |
| [LorenzLab](LorenzLab.md) | The Lorenz attractor and the butterfly effect |
| [SpatterLab](SpatterLab.md) | Bloodstains seen from above, and the lines back to their source |

**CipherLab** (`cipherlab/`)

| Page | The programs in one line |
|---|---|
| [CipherLab, Parts 1 to 5](CipherLab.md) | Old codes, RSA, the attack on it, SHA-256 and signing, and a QR code; PPL, the CAS, and MicroPython together |

**Claude's twelve Math Labs** (`math-theory-claude/`)

| Page | The lab in one line |
|---|---|
| [CollatzLab_Claude](CollatzLab_Claude.md) | The 3n + 1 problem |
| [EuclidLab_Claude](EuclidLab_Claude.md) | Euclid's algorithm, its worst cases, and coprime pairs |
| [FirstDigitLab_Claude](FirstDigitLab_Claude.md) | Benford's law of first digits |
| [GoldbachLab_Claude](GoldbachLab_Claude.md) | Even numbers as sums of two primes, and the comet |
| [LogicLab_Claude](LogicLab_Claude.md) | Truth tables, valid arguments, Venn diagrams, and syllogisms |
| [PerfectNumberLab_Claude](PerfectNumberLab_Claude.md) | Perfect, abundant, and deficient numbers; aliquot chains |
| [PiDigitsLab_Claude](PiDigitsLab_Claude.md) | Five tests of randomness on the digits of pi |
| [PrimeRaceLab_Claude](PrimeRaceLab_Claude.md) | Prime races and Chebyshev's bias |
| [PrimeSpiralLab_Claude](PrimeSpiralLab_Claude.md) | The Ulam spiral and prime-rich quadratics |
| [PvsNPLab_Claude](PvsNPLab_Claude.md) | Checking an answer against searching for one |
| [RiemannLab_Claude](RiemannLab_Claude.md) | Zeta on the critical line, its zeros, and the count of primes |
| [TwinPrimeLab_Claude](TwinPrimeLab_Claude.md) | Twin primes against the Hardy-Littlewood prediction |

**The games** (`extras/games/`, `extras/sudoku/`)

| Page | The program in one line |
|---|---|
| [Roulette](Roulette.md) | Roulette on a European or an American wheel, with the expected value of every bet; this page also tells what the three casino games share and how long they took |
| [Blackjack](Blackjack.md) | Blackjack with a Hint key that gives basic strategy |
| [Keno](Keno.md) | Keno, with the hypergeometric distribution of the catches |
| [Sudoku](Sudoku.md) | Sudoku with a solver that shows its work |

**A program of Volume IV that was a candidate until round 143** (`programs/`)

| Page | The program in one line |
|---|---|
| [BetaDistLab](BetaDistLab.md) | A normal curve and a beta curve fitted to the same test scores, and what the choice does to the tails |

**A program of Volume III that was a candidate until round 143** (`programs/`), here because it is new and its design belongs to the same story

| Page | The program in one line |
|---|---|
| [BloodLab](BloodLab.md) | The angle at which one drop of blood landed, from four marks on its stain, with a margin of error |

The history and the tests of these two were written by hand on their pages while they were candidates.

**The testing programs**

| Page | What it covers |
|---|---|
| [The testing tools](TestingTools.md) | The gate, the two PC runners, the test kits, the monkey, the probes, the Virtual Calculator, and the tests of the downloads |

## What is not here

- **ChatGPT's eight number-theory labs** (`extras/number-theory-chatgpt/`: CollatzLab, EllipticLab, EuclidLab, GoldbachLab, PerfectLab, PrimeLab, RiemannLab, and TwinPrimeLab, each `_ChatGPT`). Their design is ChatGPT's, and so is the account of it: `NumberTheory_ChatGPT_HANDOFF.md` in that folder. What Claude's tests found in them is in `verify/standard/RESULTS.md`.
- **The six combined labs** (`math-theory-combined/`), which have their own README.
- **The two templates** (`templates/`: HelloDice and TouchKit), which are starting points to copy and are explained in their own comments and in `templates/README.md`.
- **Older and longer accounts** that these pages lean on: `docs/implementation-notes.md` (why the code looks the way it does, with excerpts), `docs/lessons-learned_v7zzzzc.md` (how the Prime really behaves), `docs/micropython-on-the-prime.md`, and `docs/book/Appendix_F_For_HP_programmers_Draft105.md`.
