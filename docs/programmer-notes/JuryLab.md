# JuryLab: notes for programmers

`candidates/JuryLab_beta_ver01.txt`. PPL only. One exported routine, `JuryLab()`, one exported list, `JB_VALS`, and 62 private routines, all named `jb...`.

It is a candidate for Volume III, written on 25 December 2026. It has run in simulation on a PC only.

## What it does

It follows a jury through three steps (the pool, the strikes, the jury) and asks at each one how often random picking would do what really happened. A student can change the numbers, open five real cases, and deal up to 5,000 times at random. [The change note](../changes/JuryLab_beta_ver01_CHANGES.md) has the pages, the math and the sources.

## How it is built

- **A script writes the file.** `verify/jurylab_ver01/make_jurylab.py` puts it together from a template, a file of words (Help, the cases and the quiz), and 13 small helpers taken from PhotoGramLab and renamed.
- **Three steps, one set of routines.** Every number of a step stands at its place in a list (`jbPa(1)` for the pool, `jbPa(2)` for the strikes, `jbPa(3)` for the jury), so one page, one form and one deal page serve all three.
- **One recursion for two distributions.** `jbCalc` starts at the most probable number, calls it 1, and works out each neighbour from the last one. Then it divides by the sum. Every term is positive, nothing overflows, and no factorial is needed. The binomial and the hypergeometric differ only in the ratio of two neighbours.
- **The dealing is real dealing.** Strikes and juries are picked person by person. A pool jumps from one member of the smaller side to the next (`1 + IP(LN(RANDOM)/LN(1 − p))`), which gives the same result as asking for each person in turn, with far fewer steps.
- **The deals are kept as a count for each number.** So when the student moves the real number, the program can count the same deals again.

## Decisions, and why

- **The words follow the percent on the screen.** "Unusual" is decided on the probability rounded to two digits, as shown. Otherwise a page could say "5%" and "below 5%" together.
- **A step without numbers stays empty.** *J.E.B.* does not say how many jurors sat. The page says that, and offers the form.
- **One side first.** The question is "this few or fewer?". Both sides are one tap away, by the rule that R's `binom.test` and `fisher.test` use.

## What we learned

- **Test the sentences, too.** The first draft of a case page said "about 7% of the time". The exact number is 6.1%. A saved test now works out every number that the words quote.
- **A local variable can clash with a CAS command.** `caS`, `caT`, `deT` and `inV` look harmless, but the calculator reads CAS, CAT, DET and INV. The gate found all four.
- **A rare bar is not always a fault.** One run of 500 deals showed a bar far from the others. We checked 400,000 deals against the exact numbers, and the far ends were right. A smaller check of the ends is now a saved test.

## Limits, and what is not done

- Not Checked and not run on the Virtual Calculator or on a real Prime. The times for dealing are counts of statements, not measurements.
- Two steps of the gate need hp-prime-kit and have not been run.
- Every eligible person is treated as equally likely to be struck. Real strikes come one at a time. A help page says so.
