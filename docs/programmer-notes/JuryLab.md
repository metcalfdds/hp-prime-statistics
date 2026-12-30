# JuryLab: notes for programmers

`programs/JuryLab_beta_ver06.txt`. PPL only. One exported routine, `JuryLab()`, one exported list, `JB_VALS`, and 63 private routines, all named `jb...`.

It is a program of Volume III, written on 25 December 2026 and taken into `programs/` on 28 December 2026 (round 143; Roger: "Put them all in please"). Beta ver02 has ChatGPT's wording and two repairs of the page of deals, beta ver03 a repair that the Virtual Calculator asked for, and beta ver04 15 texts corrected against the opinions. Beta ver03 has run on the Virtual Calculator, and so has beta ver04, on 28 December 2026 on Roger's PC, 9 of 9 steps as listed (`verify/jurylab_ver04/calculator_check.md`). None has run on a real Prime.

## What it does

It follows a jury through three steps (the pool, the strikes, the jury) and asks at each one how often random picking would do what really happened. A student can change the numbers, open five real cases, and deal up to 5,000 times at random. [Beta ver01's change note](../changes/JuryLab_beta_ver01_CHANGES.md) has the pages, the math, and the sources, and [beta ver02's](../changes/JuryLab_beta_ver02_CHANGES.md), [beta ver03's](../changes/JuryLab_beta_ver03_CHANGES.md), and [beta ver04's](../changes/JuryLab_beta_ver04_CHANGES.md) what changed since.

## How it is built

- **A script writes the file.** `verify/jurylab_ver04/make_jurylab.py` puts it together from a template, a file of words (Help, the cases, and the quiz), and 13 small helpers taken from PhotoGramLab and renamed. Beta ver03's changes, once made by a script of their own, are in these parts now.
- **Three steps, one set of routines.** Every number of a step stands at its place in a list (`jbPa(1)` for the pool, `jbPa(2)` for the strikes, `jbPa(3)` for the jury), so one page, one form, and one deal page serve all three.
- **One recursion for two distributions.** `jbCalc` starts at the most probable number, calls it 1, and works out each neighbour from the last one. Then it divides by the sum. Every term is positive, nothing overflows, and no factorial is needed. The binomial and the hypergeometric differ only in the ratio of two neighbours.
- **The dealing is real dealing.** Strikes and juries are picked person by person. A pool jumps from one member of the smaller side to the next (`1 + IP(LN(RANDOM)/LN(1 − p))`), which gives the same result as asking for each person in turn, with far fewer steps.
- **The deals are kept as a count for each number.** So when the student moves the real number, the program can count the same deals again.

## Decisions, and why

- **The words follow the percent on the screen.** "Unusual" is decided on the probability rounded to two digits, as shown. Otherwise a page could say "5%" and "below 5%" together.
- **A step without numbers stays empty.** *J.E.B.* does not say how many jurors sat, and gives no percent for the community. The page says that the example skips the step, and offers the form.
- **One side first.** The question is "this few or fewer?". Both sides are one tap away, by the rule that R's `binom.test` and `fisher.test` use.

## What we learned

- **A simulation knows only what somebody has asked the calculator.** Beta ver01 and beta ver02 passed every test on the PC and stopped on the Virtual Calculator after 16 presses of Down. `ROUND(p, 1 - FLOOR(LOG(p)))` keeps two digits of any p, but the Prime rounds to at most 12 decimals. Write `MIN(12, ...)` around decimals that are worked out.
- **Test the sentences, too.** The first draft of a case page said "about 7% of the time". The exact number is 6.1%. A saved test now works out every number that the words quote.
- **Say whose number it is.** "The State struck 41 of the 42" is the majority's count in *Flowers*, and the record says nothing about the race of the people called in trial 5. ChatGPT's source audit asked for the difference, and the page makes it now.
- **A local variable can clash with a CAS command.** `caS`, `caT`, `deT`, and `inV` look harmless, but the calculator reads CAS, CAT, DET, and INV. The gate found all four.
- **A rare bar is not always a fault.** One run of 500 deals showed a bar far from the others. We checked 400,000 deals against the exact numbers, and the far ends were right. A smaller check of the ends is now a saved test.
- **A bar needs at least one pixel.** The width of a bar was the page's width divided by the number of counts, cut to a whole number. With more than 290 counts from end to end that is 0, and every bar stood on one spot. Our layout check looked at the texts and not at the bars, so it passed. ChatGPT found it while it read the code for the wording. Now each bar gets at least one pixel, and a saved check gives each bar of 80 pools a place of its own.
- **Longer words can need their own line.** Two notes on the page of deals grew and lay over the line beside them. They have a line of their own now.
- **Change words and code apart.** `verify/jurylab_ver02/only_words.py` holds the two versions against each other line by line and through 400 random sessions, so a reader can see that new words did not change a number.

## Limits, and what is not done

- Beta ver04 went through the gate, the monkey test, and the Virtual Calculator on 28 December 2026, as beta ver03 had before it.
- Not run on a real Prime. The times for dealing are counts of statements, not measurements.
- Every set of strikes of the same size is treated as equally probable. Real strikes come one at a time. A help page says so.
