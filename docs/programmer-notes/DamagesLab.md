# DamagesLab: notes for programmers

`candidates/DamagesLab_beta_ver01.txt`. PPL only. One exported routine, `DamagesLab()`, one exported list, `DMG_VALS`, and 61 private routines, all named `dj...`.

It is a candidate for Volume III, written on 25 December 2026. It has run in simulation on a PC only.

## What it does

It turns years of lost pay into one lump sum today, from two rates: pay growth and the discount rate. Then it sets two experts side by side, draws the lump sum against the discount rate, puts the lump sum in a bank and pays it out, and gives the numbers that repeat the answer in FinanceLab. [The change note](../changes/DamagesLab_beta_ver01_CHANGES.md) has the pages, the math and the sources.

## How it is built

- **A script writes the file.** `verify/damageslab_ver01/make_damageslab.py` puts it together from a template, a file of words (Help and the quiz), and 13 small helpers taken from PhotoGramLab and renamed. It is MatchLab's script with other names.
- **One loop does the money.** `djSum` adds up q^t for the payments, with q = (1 + growth) / (1 + discount rate). It multiplies and adds, one payment at a time, so equal rates give exactly the number of years.
- **The graph uses the closed formula**, because 61 points of 50 payments each would be slow. Near q = 1 the formula divides by almost nothing, so `djFast` goes back to the loop there.
- **The bank does not carry a balance forward.** What the bank holds after year k is the lump sum for the payments still to come. So the last balance is exactly 0. A balance carried forward for 50 years at 15% would multiply every rounding error by about 1,000.

## Decisions, and why

- **A payment has grown for as many years as it is away.** A payment made today is today's pay. With this one rule, equal rates give years × pay whenever the payments fall, taking inflation out of both rates changes nothing, and FinanceLab gives the same answer from the pay, the years and the net discount rate. If growth started a year later, each of these would be off by one year of one rate.
- **The four lines of the bank add up in whole dollars.** The interest shown is the difference of the other three. Where that would be below 0, the odd dollar goes to the pay, and the page says that it is rounded to whole dollars.
- **Text is darker than the house red, green and orange**, which have less than 4.5 to 1 on white. The bars and lines keep the house colors.

## What we learned

- **Test the edge where a number should be 0.** With a discount rate of 0%, the first version showed interest of −$1 in one year. The test that runs every year of every case found it.
- **Run the other program, do not only quote it.** The page first promised FinanceLab's answer to the cent. FinanceLab shows very large answers in whole dollars or as −6.40150E8, so the page now says "to the nearest dollar" and mentions the E.
- **A pattern can skip what it should check.** The check of the soft keys, taken from MatchLab, read only some of the labels where a list held empty ones. It reads all 20 now. MatchLab's own script still has the old line.

## Limits, and what is not done

- Not Checked and not run on the Virtual Calculator or on a real Prime.
- Two steps of the gate need hp-prime-kit and have not been run.
- One payment a year, one steady rate of growth, one steady discount rate. A help page lists what else is left out.
