# ResampLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_ResampLab.py` builds this version from beta ver02 by 22 exact, counted replacements. The file has 3,138 lines (beta ver02 had 3,081).

## What changed

1. **The version**: the banner, line 17, the version notes, and the opening page's last line, line 3055 ("beta ver03 22 Dec 2026").
2. **Details with no shuffle as extreme (lines 2403 to 2408)**: after 10 shuffles of the 5 v 5 numbers with none as extreme, the page said "If H₀ were true, a d this extreme would turn up less than once in 10,000." Ten shuffles cannot say that: the exact count is 12 of 252 splits, 0.0476. It says "0 of 10 shuffles gave a d this extreme so far: run more." ("run more" below 1,000 shuffles).
3. **The margin of a count of 0 or of all (line 2379)**: "give or take √(p(1 - p)/B) = 0" is left out; the plus-one p follows, as before. Every other count reads as before.
4. **The end of the Details page (line 2408)**: with random and exact counts both on it, the page lost "a difference." The sentence is "Small p: evidence against H₀; large p: no evidence." No word is lost on 570 pages tried (six data sets, each Ha, B up to 111,110); beta ver02 lost words on 33.
5. **Darwin, page 2 of Details**: "his figures: the book (not checked here)" is gone. The two counts, 1,726 and 863 of 32,768, stand.
6. **The first four menu items with no data yet (line 3117)** ended in "No data yet". They load a usual data set and say which, as RankLab does: "No data yet: Darwin loaded. (Load a preset or Use my data to change it.)" MockJury for two groups, Darwin for pairs, BJS for one sample.
7. **Too few resamples for the level (lines 1720, 1797, 2485)**: at 99.9% with B = 100 the percentile interval was narrower than it can be known to be, with no word. The lab page says "Too few for 99.9%: use 2,000", the page of intervals "B is too small for 99.9%: run 2,000 or more". The rule: at least one resample beyond each end, B of 2/(1 - level) or more: 20, 40, 200 and 2,000 for 90, 95, 99 and 99.9%. The intervals are as they were.
8. **"Tap Once, x10, x100 or x1000." (line 1713)** stands on a white box; the red line crossed it.
9. **A key or a tap that does nothing (lines 2835 to 2866)** drew the page again: 5.9 s with 500 values in each list. It draws nothing now. "Working ..." shows before more than 100 values are set up (line 2631). The seconds are estimates for a G1.
10. **One list in D1, the paired page (line 633)**: "Ha: A ≠ B" with no B is "Ha: mean ≠ 0" (or > 0, < 0).

No count, p, interval or random draw changed: five presets with one seed give the same screens and the same Home variables.

## For the book

New pictures: the opening page; any fresh lab page (the hint's white box); the Details page; an interval page at 99% or more with B below 200; the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the README files and the web pages: nothing states the old behaviour. Program pages that name the version, `program-index/index.html`, the README files, the starter pack and the Prime Loader, still carry beta ver02.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_ResampLab.py`, its output beside it: 24 passed, 0 failed. It plays the entries that showed each fault on beta ver02 and on this version in the runner `ppl2.py`, and compares the numbers with R or with a count in Python.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver02 did not have. No new routine name is used by another program.

## On a G1 or a G2

1. Run it and choose 1 at once: "No data yet: MockJury loaded."
2. Seed 3, load 5 v 5, x10, Enter, Details. With a count of 0 the page says "0 of 10 shuffles gave a d this extreme so far: run more." (the calculator's own random numbers may need another seed).
3. Load Darwin, x100, More, Exact, Ha twice (A < B), Info: the last line ends "large p: no evidence."
4. Seed, confidence level: level 0.999. Load BJS, x100: "Too few for 99.9%: use 2,000".
5. Load Rossi: "Working ..." shows; then press a key with no use there: the page must not blink.

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- A page with a useful key still takes about 6 s to draw with 500 + 500 values.
