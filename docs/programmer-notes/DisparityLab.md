# DisparityLab: notes for programmers

`candidates/DisparityLab_beta_ver02.txt`. PPL only. One exported routine, `DisparityLab()`, one exported list, `DY_VALS`, and 62 private routines, all named `dy...`.

It is a candidate for Volume III, written on 25 December 2026 from one line of a plan by Gemini. Beta ver02 has the same code with ChatGPT's wording ([its change note](../changes/DisparityLab_beta_ver02_CHANGES.md)). It has run in simulation on a PC only.

## What it does

It takes two groups, some of whom were picked, and shows what three checks say about the gap: the four-fifths rule, Castaneda's standard deviations and Fisher's exact test. The arrow keys change the size of the groups and keep the rates. [The note of beta ver01](../changes/DisparityLab_beta_ver01_CHANGES.md) has the pages, the math and the sources.

## How it is built

- **A script writes the file.** `verify/disparitylab_ver02/make_disparitylab.py` puts it together from a template, a file of words (Help, the examples and the quiz), and 13 small helpers taken from PhotoGramLab and renamed.
- **Sizes are multiples of the smallest whole numbers.** 10 of 20 against 7 of 20 cannot be made smaller, so `dyMul` finds the greatest common divisor of the four counts, and the arrow keys step it through 1, 2, 5, 10, 20 and so on. So the rates stay exactly the same, and not only nearly.
- **Fisher's test needs no factorial.** `dyFis` gives the real split the size 1 and finds every other one from its neighbor by a ratio. p is the sum of the splits that are no more probable, over the sum of all. No large number ever comes up, and 12 digits are plenty.
- **It stops early when it can.** A split 10^12 times more probable than the real one means that p is far below 0.0001. The page says "under 0.0001", so the rest need not be counted.

## Decisions, and why

- **A result without a flag is blue, not green.** Green reads as "fair", and the numbers cannot say that.
- **A number is never rounded onto its line.** 79.99% would be shown as 80% and still have a flag. `dySh` gives it more decimals instead.
- **A real case loses its names when a count is changed.** A made-up number must not stand beside the name of a court case.

## What we learned

- **Look a rule up again, even an old one.** The four-fifths rule had stood since 1978. The EEOC voted to withdraw it 17 days before this program was written.
- **The same table can have two honest numbers of SDs.** The court in *Jones v. City of Boston* wrote 7.148 and this lab gives 7.55. The court's figures for single years are what one gets from Fisher's one-sided p.
- **The gate caught two names that the first runner let pass**, `caT` and `roW`, which the calculator reads as CAT and ROW.

- **A change of wording can be shown to be only that.** `verify/disparitylab_ver02/only_words.py` puts the approved replacements into the old inputs and gets the new ones, compares the code with its texts taken out, and runs both programs through the same 300 random sessions.

## Limits, and what is not done

- Not Checked and not run on the Virtual Calculator or on a real Prime. The wrapping rests on `TEXTOUT_P` returning the end of its text, as in MatchLab.
- Two steps of the gate need hp-prime-kit and have not been run.
- The lab treats every person as a separate pick, looks at two groups and one step, and does not ask who was qualified. A help page says so.
