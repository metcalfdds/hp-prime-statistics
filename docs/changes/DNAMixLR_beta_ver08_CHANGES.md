# DNAMixLR_beta_ver08: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver07 (5 of 7 steps as listed, 22 Dec 2026). Everything in `DNAMixLR_beta_ver07_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_DNAMixLR.py` builds this version from beta ver07.

## What changed

1. **Too few people under both hypotheses.** Five or more alleles with "victim + suspect" against "victim + 1 unknown" gave "Hd cannot produce this mixture (P = 0) ... Check the genotypes." The genotypes were right. A third person is needed on both sides. Every page and Home now say so and say what to try: "try one more unknown under Hp and Hd." The number of people named is the smallest that gives an LR. When a known person has an allele that the mixture does not show, the page still says "Check the genotypes."
2. **Eight alleles in two forms of four.** The calculator shows seven boxes on a page of a form. The seventh Enter went back to box 1, so the eighth number replaced the first one and box 8 kept its default, without a word. The names and the frequencies of eight alleles are now asked in two forms of four.
3. **No probability without its power of ten.** With six names in the line "4 unknowns must supply ...: P = 3.178E-4" the end was cut, and it read "P = 3.177". When the names do not fit, the line now gives their number: "4 unknowns must supply 8 alleles: P = 3.178E-4".
4. **The plot of LR against theta.** The two factors have three digits (0.000157, not 0.000). After an LR of 0 the plot says what to try. When no other locus has an LR, there is no curve, and a message says why.
5. **No LR at all.** The ladder says "No combined LR" and marks no step. The waterfall draws no total of 0.00.
6. **Small words.** "Single source: LR = 1/RMP" stands only beside an LR above 0. A frequency below 0.00005 reads "tiny" in a narrow box. The third typed person is in the color key. "1 locus", not "1 loci".

No probability, LR or formula changed.

## For the book and the pages

- A picture of a locus page with eight alleles, or of a page that said "Check the genotypes" for five or more alleles, needs a new capture.
- Where the text tells students to type eight alleles, say that they come in two forms of four.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_DNAMixLR.py`: 162 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: The formula view made by the calculator's algebra system was not run. Text widths are estimates.
