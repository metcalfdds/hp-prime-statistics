# DNAMixLR_beta_ver05: changes (22 December 2026)

Round 105 of 22 December 2026: five faults found by reading the program. No formula changed. Every LR that beta ver04 gave for a list of different alleles is the same. `verify/round105/fix/fix_DNAMixLR.py` builds this version from beta ver04 by exact, counted replacements.

## What changed

1. **The banner, line 4, and the history, lines 38 to 52**: beta ver05 and this round's entry.
2. **An allele named twice (lines 3444 to 3450; a new local `elJ`, line 3418).** The form asks for different alleles, but it took 10, 10, 10, 10 (OK pressed through the form, whose fields all start at 10) as four alleles and gave "LR = 45.080, moderate support for Hp". Now: "Allele 10 is in the list twice.  List each allele once.  Nothing was stored."
3. **The θ plot says that it is working (lines 2295 to 2300 and 2344 to 2346).** The first plot stood still for about 8 seconds (worked example) to 24 seconds (12 loci) on a G1, by the statement count. The screen now says "Working out the curves ...", and after Enter "Working out the band edge ...". The time itself is the same.
4. **The main menu fits its box (lines 3495 to 3505 and 3516).** About 31 characters show.
   - The first item was "Hypotheses:  V + S, no unknown  vs  V + 1 unknown" (49 characters), cut before Hd. It is "Hypotheses (Hp vs Hd)". The Results page and every locus page name both.
   - The title was up to 40 characters after an exclusion or a dropped locus. "DNAMixLR  loci 3  LR 208.6  (1 dropped)" is now "LR 208.6 (2 of 3 loci)", and "DNAMixLR  loci 4  EXCLUDED at locus 4" is "EXCLUDED at locus 4 (4 loci)". In every other state the title is as it was.
5. **Help page 2 (line 3280)**: NRC II's formula is written with θ, as every other line is. It had "th + (1-th) p_a)/(1 + (n-1) th)".
6. **The fallacy page for an LR below 1 (lines 3174 to 3180).** It printed a probability above 1: "Fallacy: P(Hd|E) = 1/LR = 1.165". It now prints the same mistake the other way round: "Fallacy: P(Hp|E) = LR = 0.858; truly 8.58E-6". For an LR of 1 or more the line is as it was.

The file has 3,554 lines (beta ver04 had 3,513).

## Worked example

Item 6, one locus: alleles 12 and 13, p = 0.6 and 0.3, θ = 0.01, suspect 12/12, Hp: suspect + 1 unknown, Hd: 2 unknowns. Two alleles are typed, both 12.

1. NRC II's numerators. Allele 12, seen twice: 2(0.01) + 0.99(0.6) = 0.614, then 0.624, then 0.634. Allele 13, never seen: 0.99(0.3) = 0.297, then 0.307, then 0.317.
2. The denominators: two draws, 1.01 × 1.02 = 1.0302; four draws, 1.01 × 1.02 × 1.03 × 1.04 = 1.10355.
3. Hp: the unknown must bring at least one 13: (2 × 0.614 × 0.297 + 0.297 × 0.307) / 1.0302 = 0.455895 / 1.0302 = 0.442531.
4. Hd: four draws with both alleles present: 4 × 0.614 × 0.624 × 0.634 × 0.297 = 0.288575; 6 × 0.614 × 0.624 × 0.297 × 0.307 = 0.209604; 4 × 0.614 × 0.297 × 0.307 × 0.317 = 0.070988. Their sum 0.569167 / 1.10355 = 0.515759.
5. LR = 0.442531 / 0.515759 = 0.858. So 1/LR = 1.165, which no one can read as a probability.
6. With a prior of 1 : 100,000, P(Hp|E) = 0.858 / (0.858 + 100,000) = 8.58E-6.

R (every ordered draw listed) gives 0.4425306, 0.5157593, 0.8580176 and 8.58010E-6. The program shows 0.858 and 8.58E-6.

Item 2 needs no number: the refusal stops before any LR. The worked example's LRs, in R and in both versions: θ 0: 66.667, 20, 4, product 5,333.33; θ 0.01: 56.7929, 19.0826, 3.6738, product 3,981.543.

## For the book and the pages

- A figure of the main menu, of help page 2, or of the fallacy page with an LR below 1 needs a new capture. The worked example's figures of the plots, the table and the locus pages do not change.
- `docs/book/`, the guides, the README files and the `*.html` pages: none has the old menu item, the old title, "th" in the formula or the fallacy line.
- The file's name and version stand in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader; not edited here.
- `docs/changes/DNAMixLR_beta3c_CHANGES.md` (device checklist, step 4) and `verify/verify_DNAMixLR_beta3b.py`, `beta3c` and `beta3e` quote the old first menu item. They are records of those versions.

## Checks

- `verify/round105/test/test_DNAMixLR.py` (output beside it): 18 checks, 0 failed, on a runner on a PC, both versions side by side, with R.
- `ppl2.py`, six students who press everything, with and without lists in the fields: no error. The five menu titles that were too long in beta ver04 are gone, and nothing new is reported.
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver04 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2. The runner has no CAS, so the formula view was not run; its code is unchanged.

## On a G1 or a G2

1. Run it. The first menu item reads "Hypotheses (Hp vs Hd)".
2. Enter a locus, 4 alleles, OK on the names as they stand (10, 10, 10, 10): the box says that allele 10 is in the list twice.
3. Load the worked example, then "Plot: LR against θ (drag)": "Working out the curves ..." shows until the plot comes. Press Right, then Enter: "Working out the band edge ..." shows at the top left.
4. Results: Down, Enter drops locus 2; Esc. The menu's title is whole: "LR 208.6 (2 of 3 loci)".
5. Help, page 2: the formula has θ.
6. Hypotheses, "S + 1 unknown vs 2 unknowns"; a locus with 12, 13, p 0.6 and 0.3, suspect 1 and 1; Prosecutor's fallacy: the gray line has "P(Hp|E) = LR = 0.858".

## Unresolved

- **A choice for Roger: "Excluded" for every LR of 0.** Mixture 12, 13, 14, 15, victim 12/13, suspect 14/14, first hypotheses: both suspect alleles are in the mixture, and only the claim of two contributors fails. The program says "Excluded" on the locus page, the plots, the table and the ladder, "not rescued without a dropout model" on the table, and "the posterior is 0 whatever the prior" on the fallacy page. With the menu's fourth hypotheses the same data give LR 2.879. The locus page does give the reason ("under Hp the contributors cannot account for every allele of M"). The words are his choice (open since beta 3c) and are left as they are.
- The new first menu item is one of the two wordings that `DNAMixLR_beta3b_CHANGES.md` offered him; the other was "Hp V+S / Hd V+1 unknown".
