# StatDist_beta_ver02: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_StatDist.py` builds this version from beta ver01 by 33 exact, counted replacements. The file has 5,258 lines (beta ver01 had 5,152). Seconds are estimates for a G1, 0.17 ms a statement. Line numbers are those of this version.

## What changed

1. **The version**: the banner, line 4, and the version notes under it (line 45).
2. **Right entries were refused (line 2511)**: Normal(10,000, 1) with x = 10,000, or LogNormal(9, 1) with x = 8,000, gave "x must be from -10,000 to 10,000 here", because the program tested two numbers of its own, the ends for the a<X<b key, which the student never typed. Only typed numbers are tested. The 13 entries tried now give R's values.
3. **Time (lines 721, 2361, 3482 to 3552, 3596)**: the first plot worked out the window twice, and the cumulative curve at every column though that curve was not on the plot. Gamma's first plot took 26.8 s and takes 7.5 s; Beta 19.2 and 5.7; F 11.8 and 2.1; the Normal 1.8 and 1.2. "Working ..." shows first. The key 0 with nothing to change draws at once (Gamma's took 22.8 s). The pictures are the same, dot for dot. **What it costs**: turning on the cumulative curve now takes the time it saves before, once, about 9 s for Gamma, Beta and F.
4. **Between, for a count (lines 2465, 3221, 3942)**: both ends are counted, but the menu and the soft key said a < X < b. They say a ≤ X ≤ b for a count, and help page 2 says "both ends are counted". The calculation did not change: Binomial n = 10, p = 0.3, 2 to 5 gives 0.803343, R's value with both ends.
5. **The LogNormal's μ (lines 2422, 2623, 2628)**: the form said "-100 to 100" and then refused -100 as too narrow. It says "-15 to 100", and every μ in that range is taken.
6. **A probability just below 1 (routines at line 3354)** read "= 1.000000": the Normal(10, 1), P(X > 2). It reads "> 0.999999". A probability that is exactly 1, as P(X ≤ 10) for a Binomial with n = 10, still reads 1.000000.
7. **The first menu's letters (line 2465)**: "P(X ≤ x)" and "P(X > x)", with k for a count, as the form and the plot have them. It said a.
8. **The line that Home gets (line 3773)** names the distribution: "StatDist: Normal, μ = 0, σ = 1: P(X ≤ 1.96) = 0.975002". It gave the probability alone. Where the line would be too long for the Program Catalog's box, the parameters are left out.
9. **American spelling (lines 1384, 2591 to 2604)**: "time to re-offense", the Weibull's use. It was "re-offence".

No distribution's formula changed.

## For the book

New captures for a picture of the Probability Type menu, of a count's plot with its soft keys, of help page 2, of the line in Home, of the Weibull form, and of the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 104) gives its length as 5,111 lines, already the length of an older version. `docs/README-history.md` (line 148) describes beta ver01. Pages that name the version and still carry beta ver01: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_StatDist.py`, its output beside it: 44 passed, 0 failed. It plays the entries that showed each fault on beta ver01 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The probabilities are compared with R, and F(x) of all 27 families with beta ver01, to 1E-10.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop. One text is reported at the right edge, on the Uniform from 2 to 200, by both versions (below).
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver01 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Normal, lower tail: μ 10000, σ 1, x 10000. It gives 0.500000 and no message.
2. Gamma, lower tail, the form as it opens: "Working ..." and then the plot in about 7 s on a G1. Press 0: the plot comes back at once.
3. Turn on the cumulative curve: about 9 s on a G1, once.
4. Binomial: the menu says "Between: P(a ≤ X ≤ b)", and the soft key a≤X≤b.
5. Normal, upper tail: μ 10, σ 1, x 2. "P(X > 2) > 0.999999".
6. Leave: Home shows the name of the distribution before the probability.

## A choice for Roger

- **The numbers a and b are limited to -10,000 to 10,000 when they are typed as the ends of Between.** v2.7k set that from "cap everything at reasonable values" (5 November 2026), so it stays.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- **The last number on the axis, Uniform 2 to 200**: the runner reports it up to 3 pixels past its place at the right edge. The note of v2.7h calls that room deliberate ("as every version has drawn it"), and whether anything is cut can only be seen on a calculator. It was left. To look at it: Uniform, a = 2, b = 200.
