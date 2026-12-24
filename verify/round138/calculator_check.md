# Round 138 on the calculator

## Seen on the Virtual Calculator, 23 December 2026

Each of the 13 changed files was put alone on a factory-clean Virtual Calculator, so that no program met the variables of another. `calculator.json` has one line for each program, and `verify/standard/RESULTS.md` shows it. `calculator_pages.png` holds the 31 pages named below as the calculator drew them, at its own 320 by 240 dots, each with its number and name.

**Check, all 13.** Check says "No errors in the program" for the five programs of Volumes I to III, HelloDice v3 and the seven labs of ChatGPT. The box with the verdict is the same picture, dot for dot, in all 13, and the file that the calculator wrote back holds the built source and a compiled part. The account of these Checks, with each file's size and SHA-256, is `vc/vc_record.txt`: for the five programs, the files that passed are the ones the starter pack holds.

**StatDist (pages 1 to 8).**

- The log-normal form: the second label reads "σ (log std dev):" in full.
- Under the log-normal plot (μ = 0, σ = 1): "mean = 1.6487, std dev = 2.1612" stands on one line, inside the screen. The Numbers page says "mean = 1.6487,  std dev = 2.1612" in its list.
- Beta, Between: the help lines read "Lower ≥ 0 (default = mean − std dev)" and "Upper ≤ 1 (default = mean + std dev)", each whole.
- Gompertz, Between: "Lower ≥ 0 (default = mean − std dev)" and "Upper (default = mean + std dev)", each whole.
- The Maxwell form: "Up to 1,000 (the std dev of each axis)", whole.

**AgreeLab (page 9).** The intraclass correlations page, with the example the program brings ("Peak flow: 2 meters, 17 people"): "n = 17 targets, k = 2 raters; mean squares (MS): targets 25,572.3," and under it "raters 38.12, error 751.37 (two-way analysis of variance)". Both lines end inside the screen.

**BayesTree (pages 10 and 11).** The ROC picture has "True positive rate (sens)" in green above the plot at the left and "False positive rate (1 − spec)" in red under it; the d′ and AUC line stands at the right of the first, and the two do not touch. With the marker moved 22 steps (sens 0.990, spec 0.730) the marker stands just under the name: the name's dots are in rows 19 to 29 of the screen and the marker's box in rows 29 to 35, and no dot of the name is inside the box. At a sensitivity still nearer 1 the top two rows of the marker can reach the rows where a g or a p of the name hangs down. The d′ and AUC line stood at that height before this round, so this is not new; it is written down here because the name is.

**FinanceLab (page 12).** Forecasting, Help 1/2: the paragraph reads "... a chosen number of minutes. CORR, the correlation coefficient, describes the fitted relationship on the model's scale. Two distinct pairs can fall exactly on a line all by themselves. A perfect fit to two points tells you little about the next week. A ? marks a value the calculator cannot resolve." Five lines, each inside the frame, the last one clear of the line at the foot of the page.

**ScatterLab (pages 13 and 14).** The guessing page: the button reads "Reveal least-sq", inside its frame; after a tap it reads "Hide least-sq" and the line is drawn.

**HelloDice v3 (page 15).** It starts as v2 did: the first message box. Only a comment changed, so nothing on the screen can differ.

**CollatzLab (page 16).** The Burr XII fit of the peaks of 1 to 300: "Shape c = 1.06", "Shape k = 0.576", "Scale = 254". (Before: four decimals each.)

**EllipticLab (pages 17 and 18).** p = 199, a = 2, b = 3: the page "Elliptic curve: finite field" with "Please wait; ON aborts." was on the screen 74 thousandths of a second after Enter, and then the answer: "#E = 184 including infinity", "Hasse bound: 172 to 228".

**EuclidLab (pages 19 to 21).** Modular exponentiation: "Fermat tests can be fooled by composites." stands under 7^560 mod 561 ("Remainder: 1") and does not stand under 3^5 mod 7 ("Remainder: 5"). A modulus of 1 gets the message "Use whole numbers: base 0 to 1000000, exponent 0 to 1000000000 and modulus 2 to 1000000."

**GoldbachLab (pages 22 and 23).** One even integer, 50,000: the page "Goldbach partitions" with "Please wait; ON aborts." was on the screen 30 thousandths of a second after Enter; the answer is 450 pairs. The batch 49,002 to 50,000: the page "Counting prime pairs" with the same line came at once, before the primes were found.

**PerfectLab (page 24).** A search of 5,000 odd integers: the page says "Checked 1750 of 5000" while it runs (the picture caught that count).

**PrimeLab (page 25).** The plot to 10,000: the line under it reads "Exact (teal); asymptotic (orange)", and the exact curve is drawn in teal.

**RiemannLab (pages 26 to 31).** The three forms show "sigma (real):" and "t (imaginary):", "Start t:" and "End t:", each label in full. A sigma of 1 gets "Use sigma from 0.1 to 0.9 or from 1.1 to 3, and t from 0 to 50."; in the plot's form it gets the same with "with the end above the start"; an end below the start in the third form gets "Use t from 0 to 50, with the end above the start."

**How the looking went.** A program that was never Checked opens in the editor, so every script began with Check; the first pass had left that out for the fresh files and was made again. Three scripts then went astray, and each was run again; no program was at fault in any of them.

- GoldbachLab, one number: my step typed 50,000 and pressed Enter, and in a form of one field that Enter already accepts the form, so the film began after the wait page had gone. The second run typed the number without Enter and filmed the Enter.
- EllipticLab: it has no page at the start, only its form, so the key I pressed to pass a first page went into the form. The second run began at the form.
- StatDist, Gompertz: eleven presses of Down arrived as twelve, and Erlang opened. The second run pressed Down one at a time and waited for the screen to change after each.

**Not seen in this round.**

- CollatzLab's "1.000E9" for 999,995,001. It is checked on the PC only (`verify/standard/tests/test_ChatGPTLabs.py`): reaching that number on the calculator takes a search the simulation puts at many minutes.
- Any page that round 138 did not change.
- No program was tried on a G1 or a G2, and no time was measured. The times in this round's notes ("about 42 seconds on a G1") come from the simulation.

## For a G1 or a G2

Put a program's `.txt` into the calculator, press Check, and run it.

1. StatDist: choose Log-normal. Is the second label "σ (log std dev):" whole? Is the green line under the plot whole?
2. AgreeLab: Intraclass correlations, with the example. Do the two lines that begin "n = 17 targets" end inside the screen?
3. BayesTree: the ROC picture. Do the two axis names stand clear of the plot and of the d′ and AUC line? Move the marker up as far as it goes: does it cover any of the name?
4. FinanceLab: Forecasting, Help. Does the paragraph with "CORR, the correlation coefficient," end inside the frame?
5. ScatterLab: the guessing page. Is "Reveal least-sq" inside its button?
6. EllipticLab, p = 199: is there a page while it counts? GoldbachLab, 50,000: is there a page while it finds the primes, and how long does it take? PerfectLab, a search near 1,000,000: does the count move?
7. RiemannLab: are the labels of the three forms whole?
