# BetaDistLab beta ver02 on the HP Prime Virtual Calculator 2.4.2 (25 December 2026)

A clean calculator with this program and one small program that fills the lists (`vc/ZData.txt`). The pictures are in `vc/`, nine on a sheet, each at the calculator's own 320 by 240 pixels. The steps are in `vc/tour_steps.txt`, and `vc_tour.py` plays them.

**The order.** Check ("No errors in the program", `vc/check.png`), then the calculator was closed and its file was collected for `candidates/BetaDistLab_beta_ver02_checked.zip`, with nothing run. The tour was played afterward with that checked file, and the first tap on Run opened the program with no Check.

| Sheet | What was done | What the screen showed |
|---|---|---|
| `tour_01` | the opening page; the GRE verbal scores, CDF and Math; the menu of examples; the GRE quantitative and combined scores | The question at the top and the red warning at the bottom are whole. GRE verbal at 700: 0.9493 and 0.9477, "The normal model puts 184 in 10,000 scores off the scale", a = 2.227, b = 2.349. GRE quantitative at 660: 0.8615 and 0.8346. GRE combined at 1,360: 0.9375 and 0.9342. These are beta ver01's numbers. |
| `tour_02` | the IQ example and the quiz; the arrows, the end of the scale, a tap | IQ at 130: 0.9772 and 0.9795. The quiz at 18: 0.7282 and 0.6359, 1,341 in 10,000, "rises at one end". At 20 the beta row reads 1 and 0, and one more press of Right brings "The cutoff has reached one end of the scale." |
| `tour_03`, `tour_04` | Set: a scale from 0 to 60,000; negative scores; a scale that cannot be; −99,999 to 99,999; a = 1.0000002; a U-shaped curve | The long numbers line up with their headings. The refusal is whole, and the page behind it is unchanged. The percentiles outside the scale have a red star; on the widest scale none is, and the page says "All nine normal estimates fall within the scale." |
| `tour_05`, `tour_06` | a percentile of exactly 800.0; two forms with a very small a or b; one number below 1; a flat curve; three refusals; the menu | 800.0 has no star, and 901.1 has one. The smallest numbers read a = 0.00010 and 0.00080, never 0.000. "Rises at both ends", "rises at one end" and "stays on the scale" each stand where they belong. |
| `tour_06` to `tour_08` | Number-correct scores: the made-up test, the form, four refusals, 10 and 100 questions, Reset, the arrows, a tap, the cutoff at 0, Help | 40 questions at 32: 0.0303 by the binomial and 0.2646 by the beta-binomial. 100 questions, mean 99: Beta(0.020, 0.00021), whole in its line. Help opens at page 7. |
| `tour_08` to `tour_10` | Floor and ceiling: View three times, Narrow and Widen to their ends, two sets of limits, the smallest SD, four refusals, Help | 250 and 700 on a mean of 500 and an SD of 100: 0.621% and 2.28%, and SDs of 97.42 and 91.77. The two notes at the ends of Narrow and Widen are orange and whole. Help opens at page 8. |
| `tour_10`, `tour_11` | Your own scores: the quiz, Data, an empty D1 and an empty C1, Help; Math from the menu | Largest gaps of 0.176 and 0.131. Each empty list is refused with a sentence that names the list. Help opens at page 9. |
| `tour_11`, `tour_12` | all 11 Help pages; Help from the menu; the longest numbers on the main page; Quit | Every line is inside its page. The returned line fits its box: "BetaDistLab at or below −88,888.88, normal 0.0794, beta 0.0677. See BD_VALS". |
| `tour_13`, `tour_14` | the lists filled by the small program: D1 with its counts, C1 alone, scores off the scale, 3 scores with 2 counts, a count of 0, scores that are all alike, a mean near the end; Esc | D1 with counts: n = 26, mean 14.81, SD 3.83. C1: n = 12, mean 13.42. Each refusal is whole and says that nothing was changed. The mean of 19.90 has a normal curve only, and a magenta line says why. After BetaDistLab had read them, D1 and D2 held the same numbers as before (`lists-after`). |

**Compared with the PC.** The numbers on these pages are the ones that the verify script checks against SciPy.

**What stopped the tour once.** Run did nothing with `ZData` until it had been Checked, so the player stopped there ("STOP at line 415") and went on from that line after a Check. BetaDistLab itself, which had its Check, opened at the first tap.

**What the pictures do not show.** How long the CDF view and the percentiles take on a real Prime: the Virtual Calculator is much faster. By a count of the statements it is about 4 seconds and 3 to 15 seconds on a G1.

**Not run:** a G1, a G2, an iPhone or an iPad.
