# For the Virtual Calculator: the four programs of round 112

For each: put the `.txt` into the calculator, press Check ("No errors in the program" expected), open it from a freshly started calculator, and follow its steps. Look for text that is cut off or on top of other text, and note any difference from what the step says.

## BayesLab_beta_ver03

`programs/BayesLab_beta_ver03.txt`; `docs/changes/BayesLab_beta_ver03_CHANGES.md`

1. The opening page: every line is whole.
2. + Success seven times, + Failure three times: 0.3903 to 0.8907 at the right, "from 0.39 to 0.89 (shaded)." below, and "data = posterior (one curve)" above the chart. Note how long one tap takes.
3. Menu, Show every number, then Enter: help page 7 opens.
4. Menu, A mean; Prior, Normal, 100 and 0.5; Data 150, 100, 15: the blue curve is the tallest of the three.
5. Prior, Normal, 100 and 0.0001: the refusal ends with "at least 0.001."
6. Menu, Load an example, Rossi; Show every number: P(Z > z) stands under P(p₁ < p₂), 0.9753 and 0.9750.
7. Menu, Help, from page 1: ten pages, every line whole.

## ErrorRate_beta_ver04

`programs/ErrorRate_beta_ver04.txt`; `docs/changes/ErrorRate_beta_ver04_CHANGES.md`

1. The opening page: every line is whole.
2. Rate: 1 gives "An examiner whose true rate is 1.0 % has". Rate: 15, then + four times: "your rate 15.00 % →" at the right edge.
3. Sim at n = 30 and 5%: 10,000 examiners with Python. Note the time.
4. n, k: 10,000 and 0; Rate: 20; Sim: it ends within about half a minute and says how many examiners it took.
5. Bayes: the box appears at once; Help opens page 5 of 11.
6. More, Trawl, Exact: "1-e^(-μ) is lower, by a probability of 0.00000018."
7. More, Menu, Engines: "Everything works."
8. Why 3: the badge says "exact (CAS)"; + and − change n.
9. Help 1 to 11: every line is whole.

## BiNorm3D_beta_ver04

`programs/BiNorm3D_beta_ver04.txt`; `docs/changes/BiNorm3D_beta_ver04_CHANGES.md`

1. The opening page: every line is whole. A key: the surface, with a sentence under it that no part of the surface touches.
2. ρ− six times: ρ = 0.00, "Here x tells nothing about y." A box "Working out ρ = ..." shows at each press.
3. Cont: "The average y (magenta) is 0 at every x". CEP: "Blue ellipse: here it is that same circle."
4. 3-D, Reset, Slice: the red sentence fits in one line.
5. Cont, then Right six times: "x₀ stops at 2.9 here".
6. ρ+ to 0.90 and Down twice: the peak stays below the top edge.
7. Menu, Frame timing: the box, then the surface as it was.
8. CEP, Shots, ρ+: "A new ρ: the shots are cleared". Menu, Help: page 5 of 8.
9. Help 1 to 8: every line is whole.

## GlassLab_beta_ver04

`programs/GlassLab_beta_ver04.txt`; `docs/changes/GlassLab_beta_ver04_CHANGES.md`

1. The opening page: every line is whole.
2. A key: "One element outside is enough for the rule to tell them apart." k: 6.7: "Not distinguishable does not mean that it is the same window."
3. Errors: "Working ..." shows, then "Of pairs that differ by 10%, the rule calls ... the same." Help opens page 5 of 10.
4. Esc, Menu, Refractive index: LR = 54.35 and "The data are 54.35 times as likely if Hp is true as if Hd is." in one line.
5. Window: 1.54, 10, 0.00004. Found: 1.5401, 5: LR = 6.698E878, "not reliable: no window is near" in orange, and "do not use this LR".
6. Found: 10,000: refused, "a mean of at most 4,000".
7. Menu, Load an example, Common glass. Down eight times: a box at each step, then "That is the end of the slider."
8. Menu, How often the rule errs, Menu, Refractive index: the chart comes back at once.
9. A 4 by 12 matrix in M1; Data, A matrix of yours; Every, a key: twelve rows, and the note under them is whole.
10. Help 1 to 10: every line is whole.
