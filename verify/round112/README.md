# Round 112 (22 December 2026): the four-point standard for BayesLab, ErrorRate, BiNorm3D and GlassLab

The next batch after round 111, lowest scores first: BayesLab, ErrorRate, BiNorm3D and GlassLab. **All four pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| BayesLab | Narrow curves were drawn far too low | A curve is drawn from 65 points, and its top can fall between two of them |
| BayesLab | Help said that each added case makes the curve narrower | True over many cases, but one surprising case makes it wider |
| BayesLab | The green curve was missing with a flat prior and nothing said why | It lies exactly under the blue one |
| BayesLab | P(Z < z) stood under P(p₁ < p₂), which means the opposite | The two lines were written apart from each other |
| BayesLab | An SD inside the stated range was refused without the limit | The message named the reason and not the number |
| ErrorRate | The simulation could run for half an hour | The number of examiners did not depend on how many errors each one makes |
| ErrorRate | 1 typed for 1% was taken as 100% | The form took both a proportion and a percent |
| ErrorRate | A typed rate was replaced when n grew | The plot's window was kept and the rate was moved into it |
| ErrorRate | "Expected random matches = 0.000", "0 %" for a small probability | A fixed number of decimals, and numbers below the calculator's smallest |
| ErrorRate | Python could cut a whole number to the next lower one | int() of a number that came through a hair too low |
| BiNorm3D | Two false sentences at ρ = 0 | They were written for ρ above 0 and stood there for every ρ |
| BiNorm3D | Frame timing left the surface turned, without a word | It turned the surface to time it and did not turn it back |
| BiNorm3D | "will score closer to the average", of single offenders | "on average" was missing |
| GlassLab | "Extremely strong support for Hp" for two values that no window comes near | The words were read off the LR alone; whether the data reach that far was never asked |
| GlassLab | The found value ran over the next column, and the note over the twelfth element | Both were tried only with the ten elements of the example |
| GlassLab | A mean inside the form's range was refused without the limit | The refusal named the reason but not the number |
| GlassLab | 2,269 fragments were called windows | One word was used for every background |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

`check.R` works a few numbers of the four programs out with R's own functions; all of them agree (`REPO=. Rscript verify/round112/check.R`). `fix_BayesLab.py` and `fix_BiNorm3D.py` read their help pages from `by_help.txt` and `bn_help.txt`.
