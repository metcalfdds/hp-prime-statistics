# Round 110 (22 December 2026): the four-point standard for four programs of the normal curve and the two-way table

The next batch after rounds 107 and 109, lowest scores first: SampDist, ChiTable, PowerViz and NormExplorer. **All four pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| SampDist | A σ of 0.004 was shown as 0.00, in the line that explains σ/√n too | A fixed number of decimals |
| SampDist | With μ = 10,000 the form refused the bound that it had filled in itself | The limit of the bounds was that of μ |
| SampDist | The page said that z equals a percentage | Two results on one line, joined by an equals sign |
| SampDist | An area too small for the calculator read exactly 0 | The rule for small numbers left out the 0 itself |
| SampDist | After a bound was moved, Tail could bring back its old value as the second bound | The second bound was not moved along |
| SampDist | A bound far from the curve shrank the curve to a line | The axis was stretched to any bound |
| ChiTable | The page after "times 10" said "a tiny effect" for any table | A fixed sentence |
| ChiTable | A count that was too large was refused with the wrong limit | The limit had changed, the sentence had not |
| ChiTable | A strength was named for a table that gave no evidence of a link | The words looked at V alone |
| ChiTable | A risk ratio below 0.0005 read 0.000 | A fixed number of decimals |
| ChiTable | Large counts ran into the next column | The columns were made for four digits |
| PowerViz | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47 |
| PowerViz | A small p was called "likely to be real" | The usual misreading of a p-value |
| PowerViz | Dragging the critical line could take α to 0.5, which the form does not take | The drag had a limit of its own |
| PowerViz | A simulated power read 1.00 ± 0.00 | The margin of an estimate of 1 is not 0 |
| PowerViz | The effect page of two proportions named p₀ for p₁ | One label for two tests |
| NormExplorer | The 0 key did nothing, and the 1 key did its work | The program asked for key 42, which is the 1 key; the 0 key is 47 |
| NormExplorer | An area just below 1 was printed as 1.0000, and 99.99% as 100.0% | Rounding without a look at the limit |
| NormExplorer | σ = 0.125 was shown as 0.13, and the worked line of the z-solver did not give its answer | Two decimals everywhere |
| NormExplorer | After the z-solver Home got the area of an earlier page | The area was not worked out again |
| NormExplorer | The power picture used a second mean that the form did not show | It asked for α alone |
| NormExplorer | The standardize animation was a flat line and then a spike | The height and the window were made for N(0,1) only |
| NormExplorer | With the arrows μ and σ could pass the limits of the form | The limit was only in the form |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

Two faults came from the walk on the Virtual Calculator of 22 December 2026: the 0 key of PowerViz and NormExplorer, and the whole number that MicroPython cut in NormExplorer.
