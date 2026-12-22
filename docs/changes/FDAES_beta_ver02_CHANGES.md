# FDAES_beta_ver02: changes (22 December 2026)

Round 105 of 22 December 2026: faults found by reading the program. No table, equation or SD changed, and no pooled number changed for estimates that may still be pooled. `verify/round105/fix/fix_FDAES.py` builds this version from beta ver01 by exact, counted replacements.

## What changed

1. **The banner (line 4), the header (lines 53 and 61 to 82), the opening page (line 4154), About (line 5532) and the help topic "What FDAES is not" (lines 2222 to 2225)**: beta ver02. The help topic says that this version has run on a PC test harness only.
2. **A Liversidge estimate that its own page rejects is not pooled (lines 4323 to 4326 and the four tests at 4331, 4342, 4351 and 4360).** A girl with tooth 31 at G and 32 to 37 at H: the page gives 7.66 yr from that one tooth and draws no band, because the teeth at H say at least 14.78 yr. The pool still offered it, and Bayesian Combination then said "probably < 18, P(age ≥ 18) < 0.1%". The pool question now uses the page's own test, the floor above the estimate. The page adds "and the pool is not offered it." (line 2783), and help topic 3 says "no band, not pooled" (lines 1957 to 1959).
3. **The same teeth twice (new routine `fdAgain`, lines 1381 to 1419; used at 4371, 4387, 4701, 4865 and 5154).** Willems twice and then Liversidge from one staging gave "3 method(s) active" with no warning, although help topic 1 says never to do this. FDAES now asks "Same teeth: count them once": replace the stored estimate, or leave the pool as it is. Willems and Liversidge count as one, and so do Lamendin and Prince-Ubelaker. For Lamendin, Prince-Ubelaker and Johanson a third answer is "Add it: these are other teeth".
4. **The report template (lines 5320 to 5328)** always said "SD is floored, not covariance-corrected". It says so now only when the floor was used. Otherwise it says "SD × 1.25, not covariance-corrected.", and for one method "One method; its SD was multiplied by 1.25, FDAES's own allowance."
5. **Johanson below 18 (lines 4880 to 4882 and 4750).** Right scores that give 11.0 or 16.2 yr were answered with "outside valid range 18-110. Check scores." Now: "These scores give 11.0 yr.  FDAES gives no Johanson age below 18: his people were 23 to 79.  Nothing stored." The first page says "For adults: no age below 18 is given."
6. **Leaving (lines 4193 to 4203 and 5801 to 5803).** With stored estimates that were not combined, Exit or Esc now asks "Leave FDAES?" first, and the returned line says "1 estimate(s) stored, not combined" (it said "no estimate").
7. **About, "v3.5 CHANGES" (line 5664)**: "Setup sex not applied." has not been true since v3.7. It reads "from v3.7 by Setup's sex."
8. **M3, "Not visible / absent" (lines 4449 to 4453)** went back to the menu without a word. A box says that Mincer's Table 4 has grades D to H only.
9. **A typed threshold age (lines 3529 and 3540 to 3547)** outside 0 to 110 was changed to 0 or 110 in silence. It is refused with a sentence, and the form gives the range.
10. **Footers (new routine `fdPageN`, line 1374, and the one-off footer before eight result pages)**: "any key or tap = next" where another page, form or menu of the same method follows. They said "back". The misprint's second page says "go on".
11. **"Setup saved" (line 4262)** says "They keep the sex they were made with." when estimates are stored.

The file has 5,807 lines (beta ver01 had 5,650).

## Worked example

Item 2, by hand, from the program's own tables:

1. Girls, tooth 31 at stage G, Table X: mean 7.66 yr, SD 0.89. It is the only tooth below H, so the estimate is 7.66 and its SD 0.89.
2. Girls, Table IX, the mean ages of reaching H for 32 to 37: 8.81, 11.72, 12.24, 13.47, 9.30, 14.78. The largest is the floor, 14.78 yr.
3. 14.78 > 7.66: the teeth at H contradict the estimate. A mouth with 32 to 37 all mature is also an adult's.
4. Pooled all the same, z = (7.66 − 18) / 0.89 = −11.6, so P(age ≥ 18) is about 2E-31: "< 0.1%", red. That is what beta ver01 printed.

R's `pnorm` gives 1.67E-31. The program (runner) gives estimate 7.66, SD 0.89, floor 14.78, and in beta ver02 "Nothing to add to the pool". Over 4,000 random stagings the pool is offered Liversidge exactly when its page draws the band.

Item 4: one Johanson estimate, A 0.5 and T 1.5, two or more teeth: 11.02 + 5.14(0.5) + 8.98(1.5) = 27.06 yr. Its SD on the combination page is 5.16 × 1.25 = 6.45, with no floor. R: P(age ≥ 18) = 96.04% with 5.16 and 91.99% with 6.45, as the two pages show.

Item 5: all six scores 0 give 11.02 yr; A = 1 alone gives 11.02 + 5.14 = 16.16 yr; all six at 3 give 11.02 + 3(29.84) = 100.54 yr. So no scores can pass 110, and only the lower limit is ever met.

## For the book and the pages

- Figures of the opening page, About's first page, Johanson's first page, the report template without a floor, and any result page with its footer need a new capture.
- `extras/fdaes/FDAES_Student_Guide_v1e.md`, a guide to v3.9: line 256 lists the Liversidge floor under "no band" and could add "and nothing to pool"; line 335 the same. Line 35 already says what item 3 now enforces.
- `candidates/README.md`, `extras/fdaes/README.md`, `CLAUDE.md`, `program-index/index.html`, `starter-pack/README.md` and the Prime Loader name beta ver01; not edited here.
- `docs/book/` does not mention any of these screens.

## Checks

- `verify/round105/test/test_FDAES.py` (output beside it): 33 checks, 0 failed, on a runner on a PC, both versions side by side, with R. The teeth were staged with the keys, not by taps.
- `ppl2.py`, six students who press everything, with and without lists: no error, nothing off the screen. They did not reach the posterior curve, the threshold table or the forest plot; the test script opens the curve and the forest plot.
- `verify/round29/msgbox_static.py`: 26 boxes, none over five lines.
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver01 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. The opening page reads "FDAES beta ver02".
2. Setup: Female, White. Willems 2001: tooth 31 at G, 32 to 37 at H, Done. The Liversidge page ends with "and the pool is not offered it.", and the menu after it is "Nothing to add to the pool".
3. Stage all seven at G, add Willems. Stage them again and choose Liversidge: the menu "Same teeth: count them once" comes. "Replace Willems 2001" leaves one estimate.
4. Exit: "Leave FDAES?" comes. "Stay" goes back to the menu.
5. Johanson with all six scores 0 and 2+ teeth: the box gives 11.0 yr and the limit.
6. Bayesian Combination, Age, 500: refused, and the line stays at 18.0.

## Unresolved

- **A choice for Roger: the × 1.25 for one method alone.** The calculation is left as it is. The 1.25 is there because methods are not independent, and one method has nothing to depend on. It changes a verdict: Johanson 27.06 yr is "probably ≥ 18, 96.0%" on its own page and "uncertain, 92.0%" on the combination page. The page and the forest plot say that the SD was multiplied, and now the report does too.
- **A choice for Roger: "BAYESIAN POSTERIOR" and "95% CI"** (his open decision D6, v3.9). No screen says that no prior is used.
- **Liversidge's floor, for Roger to know.** No reason for the old offer was found in the header, the change notes, the student guide or `verify_FDAES_v3.9b.py`. That script did list the offer (near ceiling, girls, 31 and 32 at G) among the menus that it expected, as a record of what the program did. The new rule is the one the band already used, so a child with one tooth just past its mean age of reaching H can lose the Liversidge offer too; Willems, which reads the same teeth, is still offered.
- The change pages in About (v3.4 to v3.9) are left on the screen; taking them off would be a larger change.
