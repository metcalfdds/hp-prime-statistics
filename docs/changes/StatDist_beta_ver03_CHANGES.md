# StatDist_beta_ver03: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `StatDist_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver02 with `verify/round107/patch/StatDist.diff`.

## What changed

1. **A k that cannot happen (line 2622)** was moved to the nearest k without a word, and the answer belonged to another question: 25 to 30 successes in 20 trials read "P(20 ≤ X ≤ 20)", and k = 3 for 15 drawn from 50 with 40 positive read "P(X ≤ 5)". It is refused, with the range: "k must be from 5 to 15 with these numbers."
2. **-0.5 for a count (line 878)** became 0. It is rounded down to -1, a box says so, and it is refused.
3. **a above b (line 2648)**: the two were swapped without a word. A box says so.
4. **x, a, b and the parameters (routine at line 835)** were rounded to four decimals beside a P that belonged to the number typed: 3.10015 read 3.1002. Every decimal typed is shown. Under a finger, x is rounded first and P is worked out for that x (line 4290).
5. **The density at the edge of a range (routine at line 1526)** read 0. It is 0.5 for a chi-square with df 2 at 0, and infinite with df 1; the Weibull, F, Burr, Erlang, Gamma and Beta have the same cases.
6. **A probability that is not 0** read 0.000000 in a far tail. It reads "< 0.000001". The normal approximation reads "< 0.0001" and "> 0.9999" in the same way (line 3961).
7. **The variance of a Burr with large shapes (routine at line 3565)**: C = 100, K = 100, S = 1,000 read 147.1242, and R gives 147.1212. The two terms of the variance are nearly equal there, and the first digits cancel. The figures that are right are shown: 147.1. The Weibull and Frechet follow the same rule.
8. **The variance of a Gompertz and of a LogNormal (lines 1188 and 2187)** was off in the seventh figure (981.0394 for 981.0397). The Gompertz uses Boole's rule on the same 400 steps, and the LogNormal a short series when σ is below 0.03.
9. **P for a Gamma, Beta, F, chi-square or Erlang with large shapes (routines at lines 971 to 980)** was right to 0.00000003, so the sixth decimal could be one off. It is right to 0.000000001 in 1,057 random problems against R.
10. **Densities of 1 or more (line 3511)** show six figures, and means and SDs below 0.1 four. A variance of 0.00000004 read "< 0.0001".
11. **Limits**: a df of 6,000 was refused with "5,000", and the limit is 1,000. The forms of the geometric and the negative binomial name the smallest p. "Too narrow" names its limits.
12. **"Working ..." (routine at line 2409)** stayed on the screen behind the next form or message. It is wiped off first.
13. **"the red bar" (line 3907)** was said of a bar that is not on the plot. It says "off the plot" then.
14. **Help page 5 (line 3379)**: the limits, the rounding, what the plot leaves out, and the rule of thumb of the normal approximation.

The formulas are the same. Items 7 to 9 change how a few of them are worked out.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.
- The touch keys "Numbers" and "Formula" lost their last letter; they are "Values" and "Math" now. Cause: the words are wider than a key.

## For the book

New captures for a picture of the Probability Type menu, of a count's plot with its soft keys, of help page 2, of the line in Home, of the Weibull, geometric and negative binomial forms, of help page 5, and of the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/book/Appendix_F_For_HP_programmers_Draft105.md` (line 108) gives its length as 5,111 lines, already the length of an older version. `docs/README-history.md` (line 152) describes beta ver01. Pages that name the version and still carry beta ver01: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_StatDist.py`, its output beside it: 44 passed, 0 failed. It plays the entries that showed each fault on beta ver01 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The probabilities are compared with R, and F(x) of all 27 families with beta ver01, to 1E-10.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `verify/standard/tests/test_StatDist.py`: 310 passed, 0 failed, 1,583 entries. It is the test of the four-point standard (`verify/standard/README.md`): the unusual entries, the screen against the mathematics, and what the program says about its own choices. P, density, mean, SD and variance of all 27 distributions are compared with R, from `ref_StatDist.txt`, which `ref_StatDist.R` makes.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver01 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Gamma, lower tail, the form as it opens: "Working ..." and then the plot in about 8 s on a G1. Press 0: the plot comes back at once.
2. Turn on the cumulative curve: about 10 s on a G1, once.
3. Hypergeometric, lower tail, N 50, K 40, n 15, k 3: "k must be from 5 to 15 with these numbers."
4. χ², lower tail, df 1, x 0: "f(x) is infinite". With df 2: 0.5.
5. Normal, Between: the form for a and b comes up on a clean screen.
6. Help page 5 of 5: no line passes the right edge.
7. Uniform, a = 2, b = 200: the last number on the axis, 200, is whole.

## A choice for Roger

- **The numbers a and b are limited to -10,000 to 10,000 when they are typed as the ends of Between.** v2.7k set that from "cap everything at reasonable values" (5 November 2026), so it stays, and help page 5 says it.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The Formula page asks the CAS, which cannot be run on a PC. Only its opening and its fallback were tested here.
