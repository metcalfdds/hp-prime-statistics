# ErrorRate_beta_ver04: changes (22 December 2026)

Round 112: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ErrorRate_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round112/fix_ErrorRate.py` builds this version from beta ver03.

## What changed

1. **The simulation can no longer freeze the calculator.** At n = 10,000 and a rate of 20% it would have run for about half an hour without Python, with nothing on the screen but "Simulating". The number of examiners now falls from 10,000 to 100 as n x rate grows, and without Python it stops after 10 seconds and says how many examiners it took.
2. **The rate form asks for a percent.** A student who typed 1 for 1% got a true rate of 100%.
3. **The rate that you typed stays.** A rate of 15% became 2.5% without a word when + took n past 75. It is now marked at the right edge of the plot when it is outside.
4. **The Trawl page never says "0.000 expected matches",** and its two lines are sentences: "Searching 1,000,000 profiles that are not the source gives at least one random match with probability 63.2 %."
5. **The Exact page says how far the two formulas differ.** "P = 63.2 % exactly" beside "1-e^(-μ) = 63.2 %" compared nothing. Now: "1-e^(-μ) is lower, by a probability of 0.00000018."
6. **A probability too small for the calculator reads "< 0.0001 %",** not "0 %", which means impossible.
7. **Help keys on Bayes, Sim and Trawl** open the page about that subject. The second set of soft keys has a Menu key, and the engines page, now without notes for the programmer, is in the menu.
8. **A help page with the words, the limits and the sources,** a message while the Bayes curve is worked out, the version on the opening page, and "examiners" where the menu said "programs".

No bound, probability, posterior or rule-of-three number changed.

## For the book and the pages

- The rate form takes a percent only: "0.05" typed for 5% is now 0.05%. If the text tells the student to type 0.05, it needs 5.
- The soft key "Eng" is now "Menu"; the engines page is in the menu.
- A picture of the Bayes, Sim, Trawl or Exact page, or of the help, needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ErrorRate.py`: 92 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round112/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round112/calculator_check.md` has the steps.
- Limits: The CAS lines were not run, and the Python block was run on a PC, not in the calculator's MicroPython.

## Choices that the screen explains

- The bound is one-sided: PCAST asks for the one-sided 95% bound; help pages 1 and 8 say so.
- α goes in steps of 0.001: the form and the refusal say so.
