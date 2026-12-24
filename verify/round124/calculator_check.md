# For the Virtual Calculator: the eleven programs of round 124

*The first seven were followed on 22 December 2026 (second comment on draft 131). GlassLab, FDAES, RankLab and TestChooser have a newer version since: see `../round125/calculator_check.md`.*

For each: put the `.txt` into the calculator, press Check ("No errors in the program" expected), open it from a freshly started calculator, and follow its steps. Look for text that is cut off or on top of other text, and note any difference from what the step says. The older steps for the first seven were followed on 22 December 2026 and need not be repeated. For FishLab, TDist3D, AnovaLab and StatDist the older steps still have to be followed too (`../round123/all_versions_to_check.md` says where they are).

## DNAMixLR_beta_ver08

`programs/DNAMixLR_beta_ver08.txt`; `docs/changes/DNAMixLR_beta_ver08_CHANGES.md`

1. Leave the opening hypotheses. Enter a locus with 5 alleles 12, 13, 14, 15, 16 (0.1, 0.2, 0.15, 0.05, 0.1), victim 12/13, suspect 14/15: the locus page says "No LR: under Hd these are too few people ... try one more unknown under Hp and Hd." Nothing says "Check the genotypes".
2. With that locus: Results; Plot: LR by locus, and its waterfall; Ladder. Each says that there is no combined LR; the ladder has no mark, and the waterfall draws no bar "all". Plot: LR against theta gives a message and no curve.
3. Hypotheses, Custom: Hp = the suspect and 3 unknowns, Hd = nobody known and 4 unknowns. Enter a locus with 8 alleles: the names come in two forms of four, then the frequencies in two forms of four. Type 0.01 to 0.08 and press Enter after each: every number stands at its own allele.
4. On that page the line "4 unknowns must supply 8 alleles: P = ..." ends with the same number as the top of the page, with its power of ten.
5. Enter a locus with 4 alleles 12, 13, 14, 15 (0.1, 0.2, 0.15, 0.05), victim 12/13, suspect 14/14: "Not an exclusion: try one more unknown." Then the theta plot says what to try.
6. Two loci with an LR, then the theta plot: move theta a little; both factors under the plot show digits that are not all 0.
7. The same locus with an allele of the suspect that is not in the mixture (0): "Excluded" on every page.

## GlassLab_beta_ver05

`programs/GlassLab_beta_ver05.txt`; `docs/changes/GlassLab_beta_ver05_CHANGES.md`

1. Refractive index: press Down until λ = 0.01 (six presses from 0.05). The highest spike stands at 1.5175, and it is more than twice as high as the next group of spikes.
2. Drag the red line to the right end. Then Width, and OK without a change: both lines stay at their values on the axis.
3. Found: mean 1.6 (window 1.518): the line under the chart names ȳ only. Window: mean 1.6 too: it says "them".
4. Every number then reads "LR < 1E−999", with one sign.
5. Data, "A matrix of yours", with concentrations of about 23,000,000: on Every number the columns stand apart, with a power of ten.
6. Help page 10: the first line, "Known: the glass of the broken window. Recovered or found:", is whole.

## FDAES_beta_ver05

`programs/FDAES_beta_ver05.txt`; `docs/changes/FDAES_beta_ver05_CHANGES.md`

1. More options, Bang & Ramm: one good root, then Yes: add, and give the same tooth again: the menu "This root was not added" opens, and nothing in it is cut. "Finish with 1 root" goes on with one root. Do it again with "Add another root".
2. More options, Liversidge with one tooth: one line "SE: ... yr" and nothing about teeth that develop together. With two teeth: both SE lines are there.
3. Johanson, one tooth, the six scores 0.5, 1, 0.5, 0, 0, 0: the message shows 17.96, not 18.0.
4. Help, "What FDAES is not": the last three lines are whole.
5. Setup: male. Willems 2001: all seven teeth at G (pool: Willems). Johanson: 3 for all six scores, two or more teeth (pool: Yes). Pooled estimate: the three red lines still come first.

## RankLab_beta_ver06

`programs/RankLab_beta_ver06.txt`; `docs/changes/RankLab_beta_ver06_CHANGES.md`

1. Load a preset, "Draft 1970: months in order"; Friedman; Ranks: seven rows, and under them two lines of rank sums and two of mean ranks; no number touches another. Tap a cell in the last row: the box below names it.
2. US judges: 3 criteria; Friedman; Ranks: "Integrity", "Oral rulings" and "Written rulings" are whole.
3. The same example, Null: the curve starts at the top left without a flat piece, and "Q = 69.547" can be read.
4. Load a preset, "Mock jury: years by looks"; Null: the red label can be read on the bars.

## BayesTree_beta_ver07

`programs/BayesTree_beta_ver07.txt`; `docs/changes/BayesTree_beta_ver07_CHANGES.md`

1. Enter values: prior 0.01, sens 0.95, spec 0.9. Second test: 0.9 and 0.95. Exact answers: the last line above the footer is the end of a sentence, and no two lines touch. The same with the forensic labels on.
2. Enter values: prior 0.0001, sens 0.9, spec 0.95: tap the box that reads "< 0.001": its page says "(< 0.001 of N)".

## DiceLab_beta_ver07

`programs/DiceLab_beta_ver07.txt`; `docs/changes/DiceLab_beta_ver07_CHANGES.md`

1. Start, any key, then Fair or Loaded without a roll: "You made this call without a roll." stands on the page, whole.

## TestChooser_beta_ver06

`programs/TestChooser_beta_ver06.txt`; `docs/changes/TestChooser_beta_ver06_CHANGES.md`

1. Quiz, case 1 (sentence lengths of three judges): answer Kruskal-Wallis. The green line says "Accepted too: skewed measurements may go to ranks.", and it stays. A key opens the details. (The list of round 107 named Mann-Whitney here; that was a mistake in the list.)
2. Quiz, the next right answer: Back goes to the menu.
3. The pages of the paired t-test and of the one-sample t-test: the last line, "Signed ranks?  Check symmetry ...", is whole.
4. Guide: follow a path: the orange frame stands clear of the text in each box with two lines.

## FishLab_beta_ver06

`programs/FishLab_beta_ver06.txt`; `docs/changes/FishLab_beta_ver06_CHANGES.md`

1. Settings: the largest pond 250 fish, nets of 10 and 10. (Corrected 24 December 2026: this step asked for 100 fish, which Settings does not offer. A pond then holds from 100 to 250 fish.) Net 1, Net 2, and again with new ponds until no fish has a tag (from about one time in three to two in three, by the size of the pond): the page says "Small nets can miss the tagged fish, even in a small pond.", and the line is whole.

## TDist3D_beta_ver04

`programs/TDist3D_beta_ver04.txt`; `docs/changes/TDist3D_beta_ver04_CHANGES.md`

1. Menu, set ν by hand: type 1001: the message starts "Enter ν from 0.5 to 1,000." and is whole; ν stays as it was.

## AnovaLab_beta_ver05

`programs/AnovaLab_beta_ver05.txt`; `docs/changes/AnovaLab_beta_ver05_CHANGES.md`

1. Load a preset, "Insect sprays (6)": the gray line under the title reads "Beall 1942 Biometrika 32:243 (R InsectSprays)" and is whole.

## StatDist_beta_ver04

`programs/StatDist_beta_ver04.txt`; `docs/changes/StatDist_beta_ver04_CHANGES.md`

1. Choose Poisson: the form's title is "Poisson". λ = 0.7, Between, a = 1, b = 2: both bars are marked, the words say a ≤ X ≤ b, and the result is 0.469273.

## Steps of older lists that were wrong

The program is right in each of these; the list was not.

- **CentralLimit beta ver08**, `../round123/calculator_check.md`, step 1: there is no menu item "Samples". `n+`, or a tap on the upper picture, starts a run.
- **CentralLimit**, `../round107/calculator_check.md`, step 2: the calculator itself refuses a text in D1, so the sentence cannot be brought up that way. Steps 3 and 4: n = 2 and n = 30 are not offered; use n = 4 and n = 36.
- **TestChooser**, `../round107/calculator_check.md`, step 1: the case with three judges takes Kruskal-Wallis, not Mann-Whitney.
- **GlassLab**, `../round112/calculator_check.md`, step 7: from 0.05 the slider reaches 0.01 after six presses, not eight.
