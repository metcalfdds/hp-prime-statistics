# ResampLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `ResampLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/ResampLab.diff`.

## What changed

1. **Values that are all equal, such as 1/3 seven times (lines 906, 979, 1094, 1171, 2035)**: rounding in the last of 12 digits was taken for a spread, so the test ran on an SE of about 0.000000000001, and some runs did not end. The same held for values too close together for 12 digits. They are refused with a sentence.
2. **Values beyond 100,000,000 in size (lines 3046, 3050)** were cut on the page. They are refused, and the sentence names the limits.
3. **BCa with jackknife values that are equal but for rounding**: the page gave a BCa interval made from that rounding. It gives none, and says why.
4. **A run stopped by Esc on the BCa page** said "every Ji is equal", which was false. The words are gone. "stopped by Esc" and "capped at" stood on the line of the BCa interval; they have the box of the taps.
5. **One value** gave "s = 0.0". There is no s for one value, and none is given.
6. **A run cut to fit the 9,000 resamples** says so.
7. **Taps (lines 2744, 2745)**: a tap on values that are tied names both groups; a tap on a stack counts all of it; an end bar says "below x" or "x and more", as it holds everything further out.
8. **"BCa details" with two groups** says why there are none. **The trimmed mean (line 2869)** says how many values are left out. Long numbers in the margins are no longer cut.
9. **The median of an even number of values near 100,000,000 (line 555)** could be off in the last digit, as the sum of the two middle values needs 13 digits. It is worked from their difference.
10. **Help has 6 pages; page 5, "Limits and rules" (line 2612), is new**: each limit with its reason, how the ends of an interval are found, the 10% trimming, and that numbers equal to about 9 digits count as equal.

No count, p or interval of the presets changed.

## For the book

New pictures: the opening page; any fresh lab page (the hint's white box); the Details page; an interval page at 99% or more with B below 200; the Program Catalog.

Every help page (they count to 6 now), and the page BCa details.

## For the book and the pages

Searched `docs/book/`, the README files and the web pages: nothing states the old behaviour. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_ResampLab.py`, its output beside it: 24 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/standard/tests/test_ResampLab.py`: 51 passed, 0 failed, 663 entries tried. It compares with values worked out in Python, some confirmed in R.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- A page with a useful key still takes about 6 s to draw with 500 + 500 values.
