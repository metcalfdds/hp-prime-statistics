# DrugSampLab_beta_ver03: changes (22 December 2026)

Round 111: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `DrugSampLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round111/fix_DrugSampLab.py` builds this version from beta ver02.

## What changed

1. **Weights that vary too much for the method are named.** Five units with a mean of 25 g and an SD of 200 g gave "total ≥ −16,085 g" with no word about it. The page now says that the weights vary too much for this method and that all you can say is the 125 g that you weighed. An interval never starts below what was weighed.
2. **A sentence on the OC curve and on the weight page:** "θ = 0.800, K = 80: the claim is false; supported with P = 0.0027" and "At 95% confidence the total is at least 49.96 g."
3. **The set-up form states the limits that hold.** c = 1.2 was answered with "between 0 and 1", and then 0.3 was refused as well. The limits are 0.5 to 0.9999. The same goes for p₀ and for the prior. A number of units such as 22.5 is refused, not rounded.
4. **A probability never looks like the limit it is held against.** P = 0.0500252 (27 of 337 units) was shown as 0.0500 above "> 0.05: NOT supported". Such a number now gets seven decimals.
5. **A prior that supports the claim before any test is named** in red: "Least n 0: the prior alone reaches c, before any test."
6. **The OC page answers faster.** A new n shows a quick curve after about 1.5 s on a G1 and then the full one; it was 3.0 s with nothing on the screen. Moving the red line draws one line. The binomial page's curves take 0.1 s where they took up to 9.7 s.
7. **Help on this page** stands in every page's menu. There are ten help pages; the words, the OC curve and the limits are new, and ENFSI, OC, SE and θ are spelled out.
8. **Zoom says what it does** or, with a p₀ too near 0, why it cannot. Long numbers on the axes and at the slider are whole. A key without a job draws nothing, and what is still pressed after a form does not act on the page behind it.

No least n, probability, bound, posterior or table entry changed, except the two named above.

## For the book and the pages

- A picture of any page of the program needs a new capture.
- The Home variable EX_TLB is the weight of the units weighed when the formula gives less than that.
- The soft key "Example" on the weight page is now "Demo".
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DrugSampLab.py`: 148 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round111/calculator_check.md` has the steps.
- Limits: The ENFSI guideline was not opened again for this round; its printed numbers are as an earlier version recorded them.

## Choices that the screen explains

- A bound that ties with its limit counts as met, within a millionth of it: the calculator keeps 12 digits, so an exact tie can come out a hair too high; the change notes of beta 1a have the numbers.
- The total is not scaled down when some units test negative: the help says so and names the guideline that does it.
