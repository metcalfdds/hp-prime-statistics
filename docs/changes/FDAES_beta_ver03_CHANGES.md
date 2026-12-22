# FDAES_beta_ver03: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `FDAES_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver02 with `verify/round107/patch/FDAES.diff`.

## What changed

1. **The threshold line (lines 3526, 3539, 3566 and 3584 to 3588).** The Right key and the finger went past 110 years, to 110.5, 111 and on. The line stops at 110. A typed 18.25 was changed to 18.3 without a word; a box says that the threshold is kept to 0.1 year.
2. **The mean with two decimals (lines 3344, 3358, 3429 and 3744)** on the threshold table, the posterior curve's title and the forest plot. With "15.4, SD 1.13" for 15.36 a student's own P(age ≥ 18) was 1.1% beside the table's 0.9%. The table adds "From the unrounded mean and SD."
3. **"95% (2 SD)" on every interval (lines 2704, 4694, 4710, 4903, 5122, 5179, 5299 and 5357)**, "2 SA" for Bang and Ramm. The curve says "bands: 1 and 2 SD (68%, 95%)" (line 3490).
4. **The pool's page says what it does (lines 5303 and 5311 to 5313)**: "Weights (no prior age is used):", and why the SD is multiplied by 1.25.
5. **The cut-points are FDAES's own (lines 1262 and 1919)**: "FDAES's cut-points 5% and 95%", and in the help "from no paper".
6. **Help (lines 2177 to 2185 and 2226 to 2231)**: what 68% and 95% are, how the screen rounds, that no prior age is used, and that FDAES does not test whether the methods agree.
7. **Lengths as typed (new routine `fdTy`, line 1395; used at 4620 to 4682, 5081 to 5110).** An X of 9.004 read "X = 9.00 mm, > 9.0: 1st degree". It reads "X = 9.004 mm". An age just outside a limit, 24.998 or 110.004, is shown with the decimals that say so. P and T are marked "(rounded)" when they are.
8. **The floor's reason on the forest plot (line 3750)** was "the methods share root transparency: no gain", which is not true of Willems and Liversidge. It is "not independent, so no gain over the best one".
9. **Refusals (lines 4616 to 4625, 4819 and 5078)** name the lengths that are allowed. A Johanson score of 0.5004 was used; it is refused.

The file has 5,853 lines (beta ver02 had 5,807).

## Worked example

Two equal estimates of that kind, item 8's floor: the weighted SD is 1.25 × 5.16 / √2 = 4.56 yr, smaller than the 5.16 yr of one alone. Methods that are not independent do not gain that much, so the floor makes it 5.16.

Item 2: a mean of 15.36 and an SD of 1.125 (shown as 1.13). z = (15.36 − 18) / 1.125 = −2.347, so P(age ≥ 18) = 0.95%. From the rounded 15.4 and 1.13, z = −2.301 and P = 1.07%.

## For the book and the pages

- Figures of the opening page, About's first page, Johanson's first page, the report template, the combination page, the threshold table, the posterior curve, the forest plot, and any result page with its interval or footer need a new capture.
- `extras/fdaes/FDAES_Student_Guide_v1e.md`, a guide to v3.9: line 258 lists the Liversidge floor under "no band" and could add "and nothing to pool"; line 337 the same. Line 35 already says what item 3 of beta ver02's note now enforces.
- `candidates/README.md`, `extras/fdaes/README.md`, `CLAUDE.md`, `program-index/index.html`, `starter-pack/README.md` and the Prime Loader name beta ver01; not edited here.
- `docs/book/` does not mention any of these screens.

## Checks

- `verify/standard/tests/test_FDAES.py`: 100 checks, 0 failed, with 3,311 entries, each against the wanted answer or a refusal. The Willems (112) and Liversidge (315) table values were compared with the copies in `extras/fdaes/verify_FDAES_v3.9b.py`. The papers were not opened again, and Bang and Ramm's numbers have no second copy here to compare with. The test fails on the version before items 1 to 9 and on five copies with a fault put in.
- `verify/round105/test/test_FDAES.py` (output beside it): 33 checks, 0 failed, on a runner on a PC, both versions side by side, with R. The teeth were staged with the keys, not by taps.
- `ppl2.py`, six students who press everything, with and without lists: no error, nothing off the screen. They did not reach the posterior curve, the threshold table or the forest plot; the test script opens the curve and the forest plot.
- `verify/round29/msgbox_static.py`: 26 boxes, none over five lines.
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver01 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Bayesian Combination, Age, 500: refused, and the line stays at 18.0. Age, 18.25: the box says 18.3. Age, 110, then Right: the line stays at 110.
2. The combination page: the lines with "95% CI (2 SD)" and with the 1.25 are whole.

## Unresolved

- **A choice for Roger: the × 1.25 for one method alone.** The calculation is left as it is. The 1.25 is there because methods are not independent, and one method has nothing to depend on. It changes a verdict: Johanson 27.06 yr is "probably ≥ 18, 96.0%" on its own page and "uncertain, 92.0%" on the combination page. The page and the forest plot say that the SD was multiplied, and now the report does too.
- **A choice for Roger: "BAYESIAN POSTERIOR" and "95% CI"** (his open decision D6, v3.9). The page and the help now say that no prior age is used; the titles are as they were.
- **A choice for Roger: a warning when the pooled methods disagree.** Willems 11.74 yr and Johanson 100.54 yr are pooled to 14.36 yr, "probably < 18, < 0.1%". The help now says to look at the forest plot. A warning when the two 95% intervals do not overlap would say it on the page.
- **Liversidge's floor, for Roger to know.** No reason for the old offer was found in the header, the change notes, the student guide or `verify_FDAES_v3.9b.py`. That script did list the offer (near ceiling, girls, 31 and 32 at G) among the menus that it expected, as a record of what the program did. The new rule is the one the band already used, so a child with one tooth just past its mean age of reaching H can lose the Liversidge offer too; Willems, which reads the same teeth, is still offered.
- The change pages in About (v3.4 to v3.9) are left on the screen; taking them off would be a larger change.
