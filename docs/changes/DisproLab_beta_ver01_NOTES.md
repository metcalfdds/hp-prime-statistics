# DisproLab beta ver01: a candidate, 17 December 2026 (round 91)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the question, the direction and the decisions are the author's; the code, the drafting and the source-checking were done with Claude Opus 5.5 (Anthropic) on 17 December 2026.*

## Why

Roger, 17 December 2026, 06:58: "Is there some sort of weighted statistical analysis in Crim Justice for problems like: Group A is 10% of the population but accounts for 50% of the crime. Group B is 90% of the population and accounts for 50% of the crime." Then, at 07:05: "Right now i;m not interested in interpretation why rates are like they are, i want to know the methods and how to do them". And at 07:10: "Can we make it an interactive Stata or Python program or, hey, one of our Statisticles?"

And at 07:57: "Awesome, please put in in the book and our online resources…maybe show that AI can easily make Python or R versions of such programs too", so the same program is in base R too, `r/disprolab.R`, and the book's Volume II, Chapter 14, and Volume IV's programmers chapter tell about all three versions.

So DisproLab shows the methods and how to do each one. It explains why the rates differ only in one help line, the benchmark problem. That line is about method, not cause.

## What it does

Run `DisproLab()` from the Program Catalog. It has eight pages in three groups, and a soft key opens each one.

| Pages | Soft keys | What they show |
| --- | --- | --- |
| Two groups | Data, Table, Test, Bars, Lorenz, Menu | **Table:** people, counts, proportions, rates, the disproportionality index (DI), the rate ratio with its CI, the rate difference with its CI, the count at the other group's rate, and the excess as the PAF. **Test:** the chi-square of proportionality with observed and expected counts, the same test as z for one proportion, and the decision in words that name H₀ and H₁. **Bars:** each group's proportion of the people and of the counts. **Lorenz:** the Lorenz curve and the Gini. |
| Stage by stage | Data, Table, Plot, Help, Menu | **Table:** OJJDP's Relative Rate Index at six stages. Arrests are per 1,000 people. Referrals are per 100 arrests. Detentions and petitions are per 100 referrals. Adjudications are per 100 petitions, and placements are per 100 adjudications, as OJJDP's R/ED Databook sets the bases. Each stage shows the RRI and its CI, in red where the CI leaves out 1. **Plot:** a forest plot on a log scale with base 2. |
| Adjusted for age | Data, Table, Plot, Help, Menu | **Table:** rates in three age groups, crude and direct (the standard is both groups together), the SIR with its CI (exact Poisson limits up to 1,000 counts, Byar's approximation above that), and the Mantel-Haenszel rate ratio with Greenland and Robins's CI. **Plot:** the rates by age, and how each group's people are spread over the ages. |

The Menu holds the three groups of pages, Load an example (five examples, all made up), Settings (rates per 100, 1,000, 10,000 or 100,000 people, and alpha from 0.001 to 0.2), Help (six pages), and Quit.

The keys also work:

- **Esc:** from a later page, goes back to the first page of its group; on a group's first page, quits.
- **Enter:** opens the Menu.
- **Left and Right:** move through the pages of the group.

When the program ends, `DP_VALS` in Home holds twelve numbers: A's DI, A's rate, B's rate, RR and its two limits, RD, the chi-square, its p-value, the PAF, the Gini, and the Mantel-Haenszel rate ratio. The line the program returns is, for example, "DisproLab: rate ratio 9.000, 95% CI 7.951 to 10.19; see DP_VALS".

**What a student may type:**

- **Populations:** 1 to 1,000,000,000.
- **Counts on the two-group pages:** 1 to the group's population.
- **A stage's count:** 0 to the count of the stage that feeds it.
- **An age group's count:** 0 to that age group's people, and each group needs a count above 0 at some age.

A value outside its range is refused with a sentence that names the field and its range, and nothing changes. Ten different refusals are drawn from the source, and each one fits five lines of a message box.

## The sources, and what was read

- **The stages and the bases of their rates:**
  - OJJDP's R/ED Databook page "Data Needed to Measure Disparity" (ojjdp.ojp.gov), read on 17 December 2026. It lists referrals as the base for detention, diversion and petition, petitions as the base for adjudication and waiver, and adjudications as the base for probation and placement.
  - Colorado's "Implementing the Relative Rate Index Calculation", an excerpt of the manual, read the same day for the arrest rate per 1,000 youth.
  - The manual itself, OJJDP's *Disproportionate Minority Contact Technical Assistance Manual*, 4th edition (July 2009), was not opened past its title page.
- **The PAF:** Levin, M. L. (1953), "The occurrence of lung cancer in man", *Acta Unio Internationalis Contra Cancrum* 9(3), 531–541. The citation was checked against two reference lists; the paper was not opened.
- **The Mantel-Haenszel variance:** Greenland, S., and Robins, J. M. (1985), "Estimation of a common effect parameter from sparse follow-up data", *Biometrics* 41(1), 55–68. The citation was checked against PubMed's reference lists. The formula is the one checked below by simulation; the paper was not opened.
- **Indirect standardization and Byar's approximation:** Breslow, N. E., and Day, N. E. (1987), *Statistical Methods in Cancer Research, Volume II*, IARC Scientific Publications No. 82. The citation was checked on IARC's own copy. The approximation was checked below against the exact limits.

## How it was checked (17 December 2026)

| Check | Result |
| --- | --- |
| Gate, `tools/ppl_gate_v1e.py` | **PASS**: kit linter 0 errors; `ppl_check_v5` no hard errors; `lint_ppl` v4 only the usual notes about the label and EXPORTs; fleet names 0 collisions. Its "PARSE FAIL" at line 132 is the kit's limit on a file-level LOCAL after an EXPORT, as for RateLab. |
| `tools/case_scan_v3.py --strict` | 0 errors |
| `tools/fleet_names_v2.py programs/*.txt candidates/*.txt` | 65 files, 4,584 routine names, 0 collisions |
| `tools/screen_text_v1.py` | 405 strings, 0 places against the rules |
| `python/test_disprolab.py` (the reference against SciPy, statsmodels, exact fractions and simulation) | 30 checks, 0 failures ([output](../../python/test_disprolab_output.txt)) |
| `verify/round91/check_python_r_v1.py` (the R twin, `r/disprolab.R`, against the Python version at 1,000 random settings, and its menus from a terminal) | 5 checks, 0 failed ([output](../../verify/round91/check_python_r_v1_output.txt)) |
| `verify/verify_DisproLab_beta_ver01.py` | 53 checks, 0 failed ([output](../../verify/verify_DisproLab_beta_ver01_output.txt)) |
| `tools/monkey_v1b.py ... --runs 1000 --lists` | 1,000 of 1,000 runs OK ([output](../../verify/monkey_DisproLab_beta_ver01_output.txt)) |
| HP's Virtual Calculator | **not done**: HP's installer is on `D:\HP-Prime` and is not in a cloud session, so there is no Check and no checked file yet |
| A G1 or a G2 | **not done** |

The verify script compares every number of the three groups of pages with `python/disprolab.py`. It uses the five examples and random settings: 1,500 of the two groups, 1,200 sets of stages with zeros put in at random, and 800 sets of age groups. It checks the Table, Test and age Table pages text for text, the bars, the Lorenz curve and the forest plot pixel for pixel, and every soft key, Esc, Enter, Left and Right, Cancel and refusal. It also checks the layout at the widest numbers, using the glyph widths measured on the Virtual Calculator.

`python/test_disprolab.py` checks `disprolab.py` itself:

- **Two groups:** the rate ratio's and the rate difference's CIs equal statsmodels' (`confint_poisson_2indep`, wald-log and wald). The chi-square equals SciPy's. The PAF equals Levin's formula. All of these hold on 3,000 random tables.
- **The RRI:** its CI equals statsmodels' `Table2x2.riskratio_confint` on 12,000 random stages.
- **Adjusted for age:**
  - The direct rates equal exact fractions.
  - The exact Poisson limits equal SciPy's chi-square quantiles to within 1E-9, and Byar's limits are within 0.01% above 1,000 counts.
  - The Mantel-Haenszel rate ratio equals the common ratio when every age group has it, and comes within 0.1% of a Poisson regression's adjusted ratio on the example.
  - In 4,000 simulated studies, the Mantel-Haenszel CI covers the true ratio 95.0% of the time and the SIR's CI 95.5%.

**What the checks changed on the way:**

- Three locals of `dqCalcAg` were renamed: `caT` (cat), `caS` (CAS) and `caSe` (CASE). The kit's linter read `caSe` as an extra CASE and reported unbalanced blocks.
- Byar's approximation was replaced by exact limits up to 1,000 counts. Its lower limit is 48% low at a count of 1 and still 0.03% off at 101 counts with alpha 0.001.
- Four layouts were made wider after the layout checks at the widest numbers:
  - The stage table's columns.
  - The Test page's columns.
  - The age plot's lower panel. Its "100%" had stood at x = −6.
  - The age table's ratio column. A crude ratio of 987,654,321 met the rate column there.
- `dqSt` writes a stage's rate, RRI and limits, and an age group's ratio, in at most seven characters. It uses the Prime's scientific form with two digits from 1E6 up and below 0.001.

## Device checklist (least risky first)

1. Paste `DisproLab_beta_ver01.txt` into a new program in the Connectivity Kit, named `DisproLab_beta_ver01`. Check should say "No errors in the program".
2. In the Program Catalog, move the highlight to DisproLab_beta_ver01 with the up and down arrow keys, and tap Run. The opening page should appear. Press any key.
3. **Table:** People 10,000 and 90,000. Rate per 1,000: 50.00 and 5.556. DI 5.000 and 0.5556. "Rate ratio A / B = 9.000", "95% CI 7.951 to 10.19". "Rate difference A − B = 44.44 per 1,000", "95% CI 40.03 to 48.85". "Excess: 444.4 of 1,000 counts, 44.4% (the PAF)".
4. **Test:** expected 100.0 and 900.0; "χ² = 1,778 with 1 df, p < 0.0001"; "α = 0.05, critical value 3.841"; "z = 42.16"; "REJECT H₀ ... and ACCEPT H₁" in red. Look at the subscripts of H₀ and H₁ and at χ².
5. **Bars:** four bars, with 10.0% and 50.0% for A and 90.0% and 50.0% for B; DI 5.000 and 0.5556.
6. **Lorenz:** "Gini = 0.400". The light orange bow (one opaque `FILLPOLY_P`) lies under the red curve and above the dashed diagonal, with the corner at 0.9 across and 0.5 up.
7. **Left, Right and Esc:** Left and Right move through the four pages; Esc goes back to the Table.
8. **Menu, Stage by stage:** RRIs 9.00, 1.14, 1.50, 1.17, 0.964 and 1.56. Arrests to Petitions are in red; Adjudications and Placements are in black. "Arrests: 50.00 / 5.556 = 9.000".
9. **Plot:** ticks 1/2, 1, 2, 4, 8 and 16. Each dot has its CI line and its value above it, and a dashed line stands at 1.
10. **Menu, Adjusted for age:** crude 22.60 and 10.80, ratio 2.09. Direct 15.94 and 11.36, ratio 1.40. "SIR = 226 / 164.0 = 1.378", "95% CI 1.204 to 1.570". This is the first use of `CHISQUARE_ICDF` with 452 and 454 df on a calculator. Then "Mantel-Haenszel rate ratio = 1.381", "95% CI 1.194 to 1.598".
11. **Plot:** ratios 1.33, 1.50, 1.50 and 2.09 above the pairs, and the people by age in the lower panel.
12. **Data on the two groups:** a count of 0 for A is refused with a sentence; then Cancel.
13. **Menu, Settings:** 100000 and 0.001. The Table says "Rates per 100,000 people; α = 0.001." and "99.9% CI".
14. **Menu, Load an example, Counts in proportion:** on the Test page, "χ² = 0 with 1 df, p = 1.0000" and "DO NOT REJECT H₀ ...".
15. **Menu, Help:** six pages; Esc from any of them goes back.
16. **Menu, Quit:** the returned line shows whole in the box.

## Not yet known

- The Prime's `CHISQUARE_ICDF` has not been tried at up to 2,002 df (SIR counts up to 1,000). The harness answers with SciPy.
- The width of the small capital ᴇ of the Prime's scientific form is not in the measured glyph widths. Texts that can hold it, at the extreme ends of the ranges, are measured with a 6-pixel guess.
- The forest plot's value labels can come near the dashed line at 1 when an RRI is close to 1. The layout check found no overlap of texts, but it does not compare a text with a line.
- No Virtual Calculator tour has been made, so no screen has been read pixel by pixel. The PNGs that `tools/page_render_v1.py` painted are an estimate.
