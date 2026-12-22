# Round 111 (22 December 2026): the four-point standard for the t surface and the three laboratories

The next batch after round 110, lowest scores first: TDist3D, RiskLab, SurvLab and DrugSampLab. **All four pass the four points of `../standard/README.md`, in simulation.** `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. `fix_*.py` build the new versions from the old ones with counted replacements; they use `pk.py`.

| Program | What was wrong | Why it happened |
|---|---|---|
| TDist3D | The surface ran through the numbers after a few turns | They were placed for the opening angle only |
| TDist3D | "By ν = 10 the curve is nearly normal" | A sentence that nobody had held against the numbers above it |
| TDist3D | Frame timing left the surface turned by 20° | The angle was not put back |
| TDist3D | The name of the normal curve ran off the left edge at some angles | Placed for the opening angle only |
| RiskLab | Help said that the same risk at each score makes the PPV equal | Two kinds of fairness were taken for one |
| RiskLab | On the fairness pages the Right key lowered the cut-off | The key was tied to the place on the curve, and those pages have no curve |
| RiskLab | The Rossi ROC plot took about 7 s, again on every visit | Every point was worked out and drawn anew |
| RiskLab | A tap on Fair with data that has no groups ended at the main menu | The page did not remember where it was asked from |
| SurvLab | The life-table form named a rule that was not the whole rule | The lower limit follows from 100 intervals at most, and the message was older than that limit |
| SurvLab | Keys were thrown away for 4 s behind "Any key or tap = menu" | The page was drawn before the data was worked out |
| SurvLab | The CI key did nothing in the H(t) view and did not say so | Band and Zoom had such a message, CI was forgotten |
| SurvLab | The median page worked everything out again after every key | It drew on every pass of its loop |
| DrugSampLab | The weight page could state a total below 0 g | The formula was used without a look at whether it suits the weights |
| DrugSampLab | Three refusals named a range that was then refused as well | An older check stood in front of the one with the real limits |
| DrugSampLab | P = 0.0500 stood above "> 0.05" | Four decimals hide a difference in the fifth |
| DrugSampLab | "P(X ≥ 0) > 0.9999" for something certain, and "= 0" for something very rare | Rounding in the last digits of a sum, and a cut-off that returned 0 |
| DrugSampLab | Axis numbers and the end of the n slider were cut off | Room for three digits only |

What else is new is in the change notes: a sentence for each result, an opening page, help pages with the words, the limits and the sources, and forms that name their limits.

DrugSampLab's `fix_DrugSampLab.py` reads its help pages from `dl_help.txt`.
