# OCLab beta ver01: changes (28 November 2026)

**29 November 2026, afternoon (round 30): taken into `programs/`.** The program is the same file, byte for byte, now `programs/OCLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round30/checked/OCLab_beta_ver01_checked.zip`. It is in starter pack v32 and in the Prime Loader v2w, where a real HP Prime gets it in Sample 7 (Advanced 2), and the book's Draft 140 counts it among the 36 *Statisticles* (Roger, 29 November 2026: "Book and Loader now"). **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 30 ([verify/round30/README.md](../../verify/round30/README.md)).

First version, and the first of the candidates (`candidates/README.md`). Roger, 28 November 2026: "yes lets start working on these extra programs for our advanced section"; and, of every screen that prints a tail area: "report both".

`candidates/OCLab_beta_ver01.txt`, with its checked calculator file in `candidates/OCLab_beta_ver01_checked.zip` beside it (`OCLab_beta_ver01.hpprgm`, the file that the Virtual Calculator wrote back after Check, collected before anything was run: copy it into the Virtual Calculator's folder, or send it with the Connectivity Kit, and it runs with no Check). It is **not** in `programs/`, in the starter pack or on the Prime Loader page yet, and the book does not count it: a candidate joins the *Statisticles* when the author has run it on a calculator and says so.

## What it is

Operating characteristic (OC) curves and power curves, one curve for each sample size, with a marker to drag.

- **A test of a mean.** μ₀, the standard deviation and α are typed; the test is a z-test (σ known) or a t-test (s from the sample), two-sided, upper-tail or lower-tail. Up to five sample sizes give five colored curves of P(do not reject H₀) against the true mean. Soft key 3 turns the chart over to power. A finger on the chart drags the marker, and beside each curve stand the chance of not rejecting and the chance of rejecting at the marker, side by side.
- **A sampling plan.** An inspector takes n items and accepts the lot with c or fewer defective ones. Up to three plans (n, c) give curves of P(accept) against the fraction defective p, for one lot of N items (type A, hypergeometric) or for an endless process (type B, binomial).
- **Tails** (soft key 4): for every curve, every area at the marker side by side, with a bar cut in the same proportions. A two-sided test has a lower tail, a middle and an upper tail; a one-sided test has the tail that rejects and the rest; a plan has P(X ≤ c) and P(X > c). This is Roger's rule, "report both", for the whole page.
- **Find n** (soft key 5 in a test): the smallest n whose power reaches a wanted power at a typed true mean, for the z-test and for the t-test side by side, each with its power and, beside it, β; Enter draws that n as a curve.
- **Find** (soft key 5 in a plan): the smallest plan (n, c) that rejects a good lot (fraction p₁) with a chance of α at most and accepts a bad lot (p₂) with a chance of β at most, with both chances at each fraction on the page; Enter draws the plan.
- **Examples:** made-up scores (μ₀ = 100, σ = 15); Student's sleep data of 1908 (the ten differences have a mean of 1.58 and s = 1.23, which the verify script works out again); and the two worked examples of HP's own manuals (below). Each says where it comes from under the chart.
- **Keys:** Left and Right move the marker; + narrows the chart and − widens it; a tap on the numbers at the right opens a form for the marker's value; Enter is the menu; Esc leaves. Six pages of help.
- **Home:** the list `OC_PA` keeps, for each curve, the chance of not rejecting (or of accepting) at the marker. The line returned is at most 80 characters and takes four of the five lines of the Program Catalog's box (seen on the Virtual Calculator).

## Where the idea comes from, and what was read

The library search of `D:\HP-Prime` (28 November 2026) found no Prime program that draws an OC curve. It found that Hewlett-Packard's own statistics programs worked out the points of one, for acceptance sampling:

- **HP-65 Stat Pac 2**, programs 28 and 29, "Operating Characteristic Curve", Type A (hypergeometric) and Type B (binomial), Stat 2-28A and 2-29A, pp. 108 to 114 of the scan in `MoHPC CDs\Version 3.10\volume 4\PACS\65STAT2.PDF`;
- **HP-67/97 Stat Pac 1**, program 20, "Operating Characteristic Curves", pp. 20-01 to 20-05 (`67STAT1.PDF`, same folder).

Both were read as page images. Each gives the probability of acceptance of a single sampling plan, and both name Dodge and Romig's *Sampling Inspection Tables* (1959) and Grant and Leavenworth's *Statistical Quality Control* (1972) as their sources. **OCLab does on the Prime what those programs did, written new; none of their code is in it** (they are keystroke programs for another machine). Their two worked examples are two of OCLab's examples, and the verify script compares OCLab's numbers with the values that the manuals print (A7, A8). The curves for a test of a mean, the marker, the Tails page and the two Finds are OCLab's own. PowerViz already draws the classic picture of two normal curves with α, β and power shaded, and a curve of power against n; OCLab does not repeat those.

Urroz's book for the HP 48G (2000) has a directory of operating curves for tests of a mean; it was not read for this program beyond its table of contents.

## How the numbers are made

Every probability is a lower tail or a sum of positive terms; nothing is worked out as 1 minus a number close to 1.

- **z-test** (`ocZArea`): three calls of `NORMALD_CDF`, worked out for |δ| and mirrored, so the middle area is never a difference of two numbers close to 1.
- **t-test** (`ocGLInit`, `ocTPrep`, `ocTArea`): when H₀ is false the statistic follows the noncentral t-distribution, for which the Prime has no command. With T = (Z + δ)/S and S = √(χ²ᵥ/ν), each area is an integral, and OCLab uses **two forms of the same integral, each where it is smooth**:
  - form 1, over S: P(T > c) = ∫ Φ(δ − c·s) f(s) ds, used when c/√(2ν) ≤ 1, where the step in Φ is no sharper than the density of S;
  - form 2, over Z: P(T > c) = ∫ φ(z) P(χ²ᵥ < ν((z + δ)/c)²) dz over z > −δ, used otherwise (a few degrees of freedom and a large t crit; with α from 0.001 to 0.2 that is df 1 to 10 and no others). The middle area uses the chi-square's upper tail as a finite sum of positive terms (`ocQChi`).
  - Both use a 32-point Gauss–Legendre rule whose nodes and weights **the program works out itself** when a t-test is first asked for (Newton's method on the Legendre polynomial), so no table of digits is typed into the source. In form 1 the density of S is written relative to its top and the weights are divided by their sum, so no log-gamma is needed.
  - The first prototype used Simpson's rule over S alone and was wrong by 0.09 at 1 df: with t crit = 12.7 the step in Φ is far narrower than a Simpson panel. That is why there are two forms.
- **One lot** (`ocHyp`): the hypergeometric terms are built outward from the most likely count, each from its neighbor by one multiplication, with the largest counted as 1, and both sums are divided by their total. No factorials, no overflow, both tails positive. The walk away from the mode goes on, however small the terms, until it has reached c (the first version stopped at terms below 1E−17 and returned a tail of 1.5E−33 as nothing).
- **An endless process**: `BINOMIAL_CDF(n, p, c)` for accepting and `BINOMIAL_CDF(n, 1 − p, n − c − 1)` for rejecting, which is the lower tail of the good items.
- **A chance that is small but not zero never prints as 0.0000**, nor one close to 1 as 1.0000: such values print as "< 0.0001" and "> 0.9999". Only a chance that is 0 or 1 by logic (no defective items at all, for one) prints as 0.0000 or 1.0000.

## Limits, each refused with a sentence that gives the range (nothing changes)

μ₀ and a typed true mean from −10,000 to 10,000; the standard deviation from 0.0001 to 1,000, and not smaller than a millionth of |μ₀| (the calculator keeps 12 digits); α from 0.001 to 0.2; a sample size for a test a whole number from 2 to 10,000; for a plan n from 1 to 2,000 and c from 0 to (n − 1); a lot from 2 to 1,000,000 and not smaller than a plan's sample; the power wanted from 0.5 to 0.999; in Find, p₁ from 0.0001 to 0.5, p₂ above p₁ and at most 0.9, α from 0.001 to 0.2 and β from 0.001 to 0.5. A menu's Esc and a form's Cancel change nothing.

## Checks

- **Gate** (`tools/ppl_gate_v1e.py`): PASS. hp-prime-kit lint 0 errors; `ppl_check_v5` has no hard error (its three E7 are the Home settings of round 18, as in every program, and its six W3 are estimates of width at 6 pixels a character, which D4 below replaces with measured widths); `lint_ppl`'s five lines are the known EXPORT noise; the parse failure is the kit's known limit (`EXPORT OC_PA;`).
- **Names:** `tools/fleet_names_v2.py programs/*.txt candidates/*.txt` and the bonus: 33 files, 2,632 routine names, 0 collisions. `tools/case_scan_v1.py`: nothing. (The first draft had a helper `ocLab`, which is the program's own name `OCLab` in another case; `case_scan` reports that, and the gate does not run `case_scan`. The verify script now checks it too, S7.)
- **`tools/screen_text_v1.py`:** 0 places against the rules for a statistic's letter ("Working: the t table" became "the t-table").
- **`verify/verify_OCLab_beta_ver01.py`: 94 checks, 0 failed** (about two minutes). S, 10 static checks, the last of which reads the checked file in the zip beside the source. A, 15 of arithmetic: the Gauss–Legendre table against NumPy's (1E−16); the chi-square upper tail (relative error 2E−13); the three formulas of the z areas, with their mirror image, down to areas of 1E−290 (the harness's `NORMALD_CDF` is SciPy's own, so the Prime's normal curve itself is what the Virtual Calculator's screens show); the noncentral t at 75 df, 7 tail areas and 15 noncentralities against SciPy's `nct` (largest absolute error 1.0E−10); 600 random lots against `hypergeom` (absolute 7E−12, and relative 1.4E−10 on tails from 1E−250 to 0.001); the binomial; **HP's printed values, all thirteen**; 720 points of `ocEval` for z and t and the three alternatives; 432 searches for the smallest n against a search of SciPy and against statsmodels' `TTestPower.power`; Student's ten differences; the helpers. B, 63 of behaviour: every soft key and key, every form with its Cancel and each of its refusals, every menu with its Esc, the drag, the zoom to both ends, the Tails page for each kind of test and for plans, both Find pages with Enter and without, twelve more pairs of fractions and risks against a brute-force search, the four examples, the six help pages. D, 6 of layout over 117 runs of the whole program: `text_overlap_v1` and `label_fit_v1`, every one of 777 different texts inside its width argument at the glyph widths measured on the Virtual Calculator, menu titles within 31 characters and items within 30, form labels within 14 and help lines within 47.
- **The sweep** (`--sweep`, a run of its own; `verify_OCLab_beta_ver01_sweep_output.txt`): the three t areas at **every df from 1 to 9,999** (the rule of Lessons Learned §11: a grid validated at one df is not validated at every df), three tail areas and six noncentralities each: 179,982 calls of `ocTArea`, three areas from each; the largest absolute error against SciPy is 1.0E−10, the largest relative error on an area above 1E−6 is 2.1E−8, and form 2 was used at df of 10 or fewer and nowhere else. SciPy's `nct` gave no number at 5,036 of those points, where the reference is a direct integration by QUADPACK.
- **Two things that the references taught.** SciPy's `nct` returns nan at some points (seen at 5 and 7 df with a noncentrality near 8, and often at large df), so the script's reference falls back on a direct integration by QUADPACK there and counts those points. And statsmodels' `TTestPower.solve_power` came back with 6.1 where the answer is 8, because its root finder met those nan; the script compares with statsmodels' `power` at n and at (n − 1) instead.
- **Monkey test** (`tools/monkey_v1b.py ... --runs 1000 --lists`, seed 1): 1,000 runs of 120 random events, 1,000 OK (`verify/monkey_OCLab_beta_ver01_output.txt`).
- **Labels under random use** (`verify/round24/monkey_labels_OCLab.py`, the job that `tools/monkey_labels_v1.py` does for `programs/`): 300 more runs of 150 random events with the screen recorder on, 2,177 different screens and 3,830 different texts, 1E300 and 1E−300 typed among them: no overlap, no row too close, nothing across a frame's edge or off the screen, and no text wider than its width argument at the measured glyph widths.
- **HP Prime Virtual Calculator 2.4.2** (build 2026-09-09) in the cloud workspace, 28 November 2026 (`verify/round24/`), in two passes, because one page changed after the first (Find n now prints β beside the power): Check said "No errors in the program" at 21:17 and again, on the final file, at 21:41, and the checked file was collected before anything was run. The tour was run whole both times (21:19 to 21:26, and 21:42 to 21:47 on the final file). Then, run from the Program Catalog: the opening page; the chart; Right; a tap and a drag of the marker (87.0, 101.4, 120.7 for a finger at pixels 90, 120, 160); power and back; + and −; Tails for the two-sided z-test, the two-sided t-test and the upper-tail t-test; Find n with Enter (the smallest n = 9: power 0.8038, β = 0.1962 for the z-test, and n = 11: power 0.8226, β = 0.1774 for the t-test); the plans; Find with Enter; the HP-65 lot and process and Student's data; the six help pages; a refusal (119 characters, whole, in four lines); the form for the marker; and Esc, with the returned line in the catalog's box (four lines). **Every number read from those screens (32 readings, `verify/round24/vc_numbers.py`) is SciPy's to the decimals shown.** The t-test's five curves stood about three seconds after the menu closed.

**Not yet run on a G1 or a G2.**

## Device checklist (what to look at first on a calculator)

1. Program Catalog, OCLab_beta_ver01, Check, then Run: the opening page says "beta ver01"; a key shows five colored curves that all touch 0.95 above 100.
2. Drag the marker across the chart: the line follows the finger and the ten numbers at the right change with it. At μ = 110 the first row reads 0.7341 and 0.2659.
3. **Speed, which the Virtual Calculator cannot show.** Setup, "z-test or t-test", the t-test: the screen should say "Working: the t-table" once and then "Working: curve 1 of 5" to "5 of 5". Please time it on the G1. Then drag the marker in the t-test: each move works out five curves' numbers afresh, so the marker will trail the finger on a G1.
4. Tails (soft key 4): three numbers and a red, green, red bar for each sample size.
5. Find n (soft key 5), OK as it stands: a page with n for the z-test and for the t-test; Enter draws the curve.
6. Enter, "Load an example", "HP-65: one lot of 200 (type A)": at p = 0.020, "M = 4 defective", accept 0.6539. Then Plans, n = 2,000 and c = 0 with a lot of 1,000,000: this is the slowest case of all; please time it.
7. Find (soft key 5 in a plan), OK as it stands: n = 110, c = 3.
8. Esc: the box shows the returned line, and `OC_PA` in Home is a list with one number for each curve.

## Unresolved

- G1 and G2: nothing has run there. The slow cases are named in the checklist.
- The harness works in 16 digits and the Prime in 12. The Virtual Calculator runs the firmware, and the numbers read from its screens agree with SciPy to the decimals shown; smaller differences cannot be seen on a screen.
- The book has no section for OCLab yet, and its count of the *Statisticles* stays 31 until the candidates are taken in.
