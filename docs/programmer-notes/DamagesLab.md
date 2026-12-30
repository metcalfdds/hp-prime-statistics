# DamagesLab: notes for programmers

`programs/DamagesLab_beta_ver05.txt`. PPL only. One exported routine, `DamagesLab()`, one exported list, `DMG_VALS`, and 61 private routines, all named `dj...`.

It is a program of Volume III, written on 25 December 2026 and taken into `programs/` on 28 December 2026 (round 143; Roger: "Put them all in please"); beta ver02 has the wording of ChatGPT's copyedit, and beta ver03 the corrections from its check of the sources. Beta ver02 has run on a PC and on the Virtual Calculator. Beta ver03 has run on a PC and, on 28 December 2026, on the Virtual Calculator on Roger's PC, 16 of 16 steps as listed (`verify/damageslab_ver03/calculator_check.md`). No version has run on a real Prime.

## What it does

It turns years of lost pay into one lump sum today, from two rates: pay growth and the discount rate. Then it sets two experts side by side, draws the lump sum against the discount rate, puts the lump sum in a bank and pays it out, and gives the numbers that repeat the answer in FinanceLab. [The change note of beta ver01](../changes/DamagesLab_beta_ver01_CHANGES.md) has the pages, the math, and the sources; those of [beta ver02](../changes/DamagesLab_beta_ver02_CHANGES.md) and [beta ver03](../changes/DamagesLab_beta_ver03_CHANGES.md) have what changed.

## How it is built

- **A script writes the file.** `verify/damageslab_ver03/make_damageslab.py` puts it together from a template, a file of words (Help and the quiz), and 13 small helpers taken from PhotoGramLab and renamed. It is MatchLab's script with other names.
- **One loop does the money.** `djSum` adds up q^t for the payments, with q = (1 + growth) / (1 + discount rate). It multiplies and adds, one payment at a time, so equal rates give exactly the number of years.
- **The graph uses the closed formula**, because 61 points of 50 payments each would be slow. Near q = 1 the formula divides by almost nothing, so `djFast` goes back to the loop there.
- **The bank does not carry a balance forward.** What the bank holds after year k is the lump sum for the payments still to come. So the last balance is exactly 0. A balance carried forward for 50 years at 15% would multiply every rounding error by about 1,000.

## Decisions, and why

- **A payment has grown for as many years as it is away.** A payment made today is today's pay. With this one rule, equal rates give years × pay whenever the payments fall, taking inflation out of both rates changes nothing, and FinanceLab gives the same answer from the pay, the years, and the net discount rate. If growth started a year later, each of these would be off by one year of one rate.
- **The four lines of the bank add up in whole dollars.** The interest shown is the difference of the other three. Where that would be below 0, the odd dollar goes to the pay, and the page says that it is rounded to whole dollars.
- **Text is darker than the house red, green, and orange**, which have less than 4.5 to 1 on white. The bars and lines keep the house colors.

## What we learned

- **Test the edge where a number should be 0.** With a discount rate of 0%, the first version showed interest of −$1 in one year. The test that runs every year of every case found it.
- **Run the other program, do not only quote it.** The page first promised FinanceLab's answer to the cent. FinanceLab shows very large answers in whole dollars or as −6.40150E8, so the page now says "to the nearest dollar" and mentions the E.
- **A line that stays on every question must fit every question.** The quiz names 3% growth and 5% discount above each question. For the question with two pairs of equal rates that line was in the way, and `djQDraw` now has another one for it.
- **"Up 0.0%" is not a change.** One year of pay, paid today, is worth the same at any rate, so the page of the rates wrote "up 0.0%". ChatGPT saw it while it read the text. The page now says "no change". The test had let it through: it compared the size of the change and not the words.
- **Change words with a script, and compare the two programs.** The 112 new texts went in by line number and old text, all places found before the first change. `old_and_new.py` then gives both versions the same keys and compares the dollars, the bars, the score, and the list.
- **A pattern can skip what it should check.** The check of the soft keys, taken from MatchLab, read only some of the labels where a list held empty ones. It reads all 20 now. MatchLab's own script still has the old line.

## Limits, and what is not done

- No version has run on a real Prime. Beta ver03 was Checked and run on the Virtual Calculator on 28 December 2026.
- One payment a year, one steady rate of growth, one steady discount rate. A help page lists what else is left out.
