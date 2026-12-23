# Round 126 (22 December 2026): what the second batch showed

Sixteen more programs went through the Virtual Calculator, and the first of the next batch were looked at too. The sixteen pass Check, and 60 of their 63 steps came out as listed. But it also found two wrong numbers that a student could have copied (StudRange, AnovaLab), three programs that stopped (TDist3D and StatDist below 1 degree of freedom, and ResampLab on its page "BCa details"), and a number that could be misread (NormExplorer). All that is mended here, with the smaller faults.

**Why the earlier tests missed the two wrong numbers.** StudRange was tested with up to 20 means, and the search failed from about 36 on. AnovaLab's Tukey p was worked out right, but no test looked at the page that came up after that one menu item. The stops were missed because the test runner on the PC was more patient than the calculator: it took fewer than 1 degree of freedom, and it looked for a word in an empty text (INSTRING). The runner now stops at both, as the calculator does.

**The same faults were looked for in all 91 programs.** `verify/standard/tests/test_AllPrograms.py` is new. It uses every program at random (300 menus, forms, keys and taps each; the five parts of CipherLab have their own tests) and looks for a stop, a form line past the edge, two texts on top of each other, and an answer that is too long for the box after the program ends. No other program asks the calculator for fewer than 1 degree of freedom, and only FinanceLab also looked in an empty text. Texts that touched were found in SampDist, ErrorRate and EpiStats, and are mended. ErrorRate, GaltonBoard and StudRange also started each day with the same random numbers, as NormExplorer did.

| Program | What changed | How it is now |
|---|---|---|
| StudRange | A critical value that was wrong | With about 36 means or more, q crit and the HSD could be far too large: α = 0.01, k = 40, df = 120 gave 7.0748, and the right value is 6.3156. The search used a secant line that could leave the answer and not come back; after 30 rounds it gave its last guess without a word. The new search always keeps the answer between two values, and needs at most 15 rounds. |
| StudRange | More than 10 means | q crit and the p-value use twice the intervals, so that their last decimals are right too: at α = 0.001, k = 100, df = 60 the old value was off by 0.0002. This takes about three times as long. |
| StudRange | The simulation starts from the clock | The calculator's MicroPython starts with the same random numbers each time the calculator is switched on, so a class could all get the same samples. |
| AnovaLab | "Tukey p for this pair" shows the Tukey p | It was worked out, but the page came back with the method it had before, so the Holm p stood there: for Beautiful and Average it read 0.6601, and the Tukey p is 0.8985. The page now changes to Tukey, as "Tukey p for every pair" always did. |
| TDist3D | Fewer than 1 degree of freedom | The program offers ν = 0.5 itself, and then stopped with "Error: Invalid input", because the calculator's STUDENT_CDF and STUDENT_ICDF take 1 or more. Below 1 the program works out both numbers itself. |
| StatDist | Student's t with fewer than 1 degree of freedom | stopped the program with "Error: Invalid input". The program works these out itself now. |
| StatDist | A value far from the curve | With x = −10,000 for a standard normal the plot was empty, because the window was stretched to show x. The plot now stays on the curve and says "<< x is off the plot". The probability was right and is unchanged. |
| NormExplorer | The power picture | The red line ran through the first digit of x₀, so 124.67 read as 24.67, and three lines of numbers lay on the second curve. The numbers stand above the plot now, and every number beside the curves has a white ground. |
| NormExplorer | The normal probability plot | The program stayed open over the Statistics app, and its menu took the keys. The program now ends when it opens the app, and the message says so. |
| NormExplorer | Samples start from the clock | The first sample after the calculator was started was always the same (x̄ = 99.91, s = 15.16). |
| EpiStats | The forest plot | The name of the axis and "M-H OR = ..." lay on each other. They stand 12 pixels apart now. |
| EpiStats | Fisher's exact test | The box with the picked table covered the student's own red bar. It goes to the side where it covers least, and never over the red bar. |
| EpiStats | The worked arithmetic of an odds ratio | With large counts its last line touched "any key or tap = close". The whole text stands 8 pixels higher. |
| BurrLab | Help pages 4 and 5 | Their last words lay half under the blue line at the bottom. The texts are shorter; what they say about small samples is still there. |
| Keno | The colors of the bars in Many players | A bar holds several nets. The gray one was called "0", though with 2 spots nobody can end at 0: it held players who were 2 chips behind. A bar is green now when all its players are ahead, red when all are behind, and gray when it holds both, or a net of 0. Help page 6 says so. |
| FinanceLab | The break-even chart | refused a UNITS, PRICE, COST or FIXED that came out below 0, but drew it when another key had been pressed for the answer. It refuses it in both cases now. |
| FinanceLab | Why a model of the forecast cannot be fitted | With x values too close together for 12 digits the menu of models stopped the program with "Error: Invalid input", because the calculator's INSTRING refuses an empty first text. The menu now says "x too close for 12 digits". |
| FitCheck | Merged bins of a normal fit | read "62.5-67.5", as if these were the limits. They are the middles of the first and the last bin, and the label says so: "middles 62.5 to 67.5". |
| FitCheck | The Why pages | no longer part a sum or a sentence of up to five lines at the turn of a page. |
| ErrorRate | The simulation starts from the clock | The calculator's MicroPython starts with the same random numbers each time the calculator is switched on, so a class could all get the same examiners. |
| ErrorRate | The word "density" | is left out where it lay under the label of the bound. |
| GaltonBoard | "Drop 100,000" starts from the clock | The calculator's MicroPython starts with the same random numbers each time the calculator is switched on, so a class could all get the same board. |
| SampDist | The label of the population curve | With a long σ, "population (σ = 1,000)" could lie on "Enter = more, help" in the corner of the plot. It stands under these words there. |
| ResampLab | The page "BCa details" | stopped the program every time with "Error: Invalid input", and the run was lost. The calculator's INSTRING refuses an empty first text, and the text was empty whenever the jackknife had not been stopped. The program looks at its length first now. |
| PrimeSpiralLab_Claude | A formula of your own that factors | n² + 2n + 1 is (n + 1)(n + 1) and never a prime, and the page set "The 1923 formula predicts about 50.8" beside "0 of the 500 values are prime". Hardy and Littlewood leave such formulas out (b² − 4ac is a square). The page says so now and draws no green line. |
| TwinPrimeLab_Claude | Gaps Between Primes | When three or more gap sizes tie for the most common, all are named (N = 179: 2, 4 and 6). It named two. |

Left as they are: in TwinPrimeLab five-digit numbers fill their boxes from edge to edge; two labels stand on one place when their two numbers are the same (AgreeLab, StatDist); at a few extreme settings of NormExplorer, GaltonBoard and ErrorRate two labels come within 8 pixels of each other. About 30 matters of taste from the check are kept with its results.

**The sixteen new versions are not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. How long StudRange takes with more than 10 means was not measured.

`fix_a.py`, `fix_b.py` and `fix_c.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

121 tests, 9,970 checks passed, 0 failed
