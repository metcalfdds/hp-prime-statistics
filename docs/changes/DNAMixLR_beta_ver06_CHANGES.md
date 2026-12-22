# DNAMixLR_beta_ver06: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `DNAMixLR_beta_ver05_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver05 with `verify/round107/patch/DNAMixLR.diff`.

## What changed

1. **A locus that fits neither hypothesis (lines 1259 to 1273, 2123 to 2126, 2372 to 2375, 2461 to 2465, 2917 and 2918, 3117 to 3138, 3220 to 3226, 3597, 3642 and 3650).** With an allele of the victim outside the mixture, P(E|Hp) and P(E|Hd) are both 0, so there is no LR.
   - As the only locus it gave "Combined LR = 1.000, about equal support for Hp and Hd". Now every page says "No combined LR: every locus is dropped or has no LR."
   - Beside other loci it was left out of the product without a word. Now the pages count "1 of 2 loci", and the locus page says "This locus is left out of the combined LR."
   - With every locus dropped by hand the same false "1.000" came, and the same line now stands in its place. `DM_LR` is then −1.
2. **Typed numbers that were changed without a word are refused.** 2.7 alleles was used as 2 (line 3525); allele number 1.5 as 1 (1639 to 1646); 1.5 unknowns as 1 (1713); an allele named 14.35 was shown as 14.3 or 14.4 (3537). In the custom hypotheses, a contributor who is not a typed person was dropped (1723 to 1726).
3. **Frequencies (line 3556).** Below 0.000001 a frequency is refused: twelve such loci pass the largest number that the calculator holds. The refusals name the numbers that are allowed and say that nothing was stored or changed.
4. **P(E|Hp) and P(E|Hd) have the digits that give the LR (new routines `dmSig` and `dmPrb`, lines 661 to 693; used at 1860, 1861, 2879, 2881 and 2970).** The worked example's first locus read 1 / 0.018 = 56.793, but 1 / 0.018 is 55.6. It reads 0.0176078.
5. **Frequencies as typed (new routine `dmPF`, line 696; used at 2673 to 2675, 2990, 2993 and 2994).** 0.1081 stood as 0.108 in the θ formula.
6. **Results and the fallacy page (lines 2495, 2517, 2518, 3244 and 3250).** Six digits of each LR and four of the odds, and "(LRs shown rounded)" on Results.
7. **The θ plot (lines 2308 and 2340).** At your own θ it reads the LR worked out there, not one read off the curve between two points. "No band edge" comes only below θ = 0.25, the end of the plot.
8. **Small ones.** 9.9999E-6 no longer prints as "10.00E-6" (line 653). Help page 2 says "EXCLUDED means LR = 0, for any reason: see the locus page." (line 3386). The genotype form says which persons are not used (lines 1620 and 1635).

The file has 3,652 lines (beta ver05 had 3,554).

## Worked example

Item 1, two loci, θ = 0.01, first hypotheses (Hp: victim and suspect, Hd: victim and 1 unknown):

1. Locus 1: mixture 12, 13, 14, and the victim has an allele outside it. The victim is a contributor under Hp and under Hd, and no contributor can have an allele that the mixture lacks. So P(E|Hp) = 0 and P(E|Hd) = 0, and 0/0 is no number.
2. Locus 2: alleles 1 and 2 with p 0.1 and 0.2; victim and suspect are both 1/2. Under Hp nothing more is needed: P = 1.
3. Under Hd the unknown must bring only alleles 1 and 2. Four alleles are typed, two of each. First draw: 2(0.01) + 0.99(0.1) = 0.119 and 2(0.01) + 0.99(0.2) = 0.218, together 0.337, over 1 + 3(0.01) = 1.03.
4. Second draw: one more of the two has been seen, so 0.347, over 1.04.
5. P(E|Hd) = 0.337 × 0.347 / (1.03 × 1.04) = 0.116939 / 1.0712 = 0.1091664. LR = 1 / 0.1091664 = 9.16033.
6. The combined LR is 9.16033, from 1 of 2 loci.

R (every ordered draw listed) gives 0.1091664 and 9.16033. The program shows 9.16033 and "1 of 2 loci"; locus 1 alone gives "No combined LR".

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- On a freshly started calculator the page "Plot: LR against θ" never came: "Working out the curves ..." stayed on the screen. Cause: the hidden picture that the page is drawn in has no size until a program gives it one; the runner on the PC did not know that.

## For the book and the pages

- A figure of the main menu, of help page 2, or of the fallacy page with an LR below 1 needs a new capture. The worked example's figures of the locus pages, Results, the θ formula and the fallacy page need one too, for their digits (items 4 to 6). Its LRs do not change.
- `docs/book/`, the guides, the README files and the `*.html` pages: none has the old menu item, the old title, "th" in the formula or the fallacy line. `docs/dev/emulator-round1-2026-10-17.md` quotes the worked example's LRs, which still hold.
- The file's name and version stand in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader; not edited here.
- `docs/changes/DNAMixLR_beta3c_CHANGES.md` (device checklist, step 4) and `verify/verify_DNAMixLR_beta3b.py`, `beta3c` and `beta3e` quote the old first menu item. They are records of those versions.

## Checks

- `verify/standard/tests/test_DNAMixLR.py`: 145 checks, 0 failed, with 1,872 entries, each against the wanted answer or a refusal. The expected LRs are exact fractions, worked out a second way by listing every ordered draw; R gave the same for the unusual loci. The test fails on the version before items 1 to 8.
- `verify/round105/test/test_DNAMixLR.py` (output beside it): 18 checks, 0 failed, on a runner on a PC, both versions side by side, with R.
- `ppl2.py`, six students who press everything, with and without lists in the fields: no error. The five menu titles that were too long in beta ver04 are gone, and nothing new is reported.
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver04 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2. The runner has no CAS, so the formula view was not run; its code is unchanged.

## On a G1 or a G2

1. New case, one locus: alleles 12, 13, 14, victim 1 and 0 (0 = outside the mixture), suspect 2 and 3. Every page says "No combined LR", whole and in red.
2. A locus with 2.7 alleles: refused.

## Unresolved

- **Point 2 of the standard does not pass because of this one. A choice for Roger: "Excluded" for every LR of 0.** Mixture 12, 13, 14, 15, victim 12/13, suspect 14/14, first hypotheses: both suspect alleles are in the mixture, and only the claim of two contributors fails. The program says "Excluded" on the locus page, the plots, the table and the ladder, "not rescued without a dropout model" on the table, and "the posterior is 0 whatever the prior" on the fallacy page. With the menu's fourth hypotheses the same data give LR 2.879. The locus page does give the reason ("under Hp the contributors cannot account for every allele of M"). The words are his choice (open since beta 3c) and are left as they are. "Not rescued without a dropout model" is false for this case, because one more unknown contributor gives an LR: 0.0476193 / 0.0165389 = 2.879, in R and by exact fractions. Words that would be true: "LR = 0 with this number of contributors: try one more unknown", with "Excluded" kept for an allele outside the mixture.
- The new first menu item is one of the two wordings that `DNAMixLR_beta3b_CHANGES.md` offered him; the other was "Hp V+S / Hd V+1 unknown".
