# BurrLab_beta_ver04: changes (22 December 2026)

Round 105: faults found by reading the program, each confirmed on a runner before it was mended. `verify/round105/fix/fix_BurrLab.py` builds the file from beta ver03 by exact, counted replacements. Line numbers are beta ver04's.

## What changed

1. **How rare is this? after a fit** (`bu_Rare`, line 4520) used whatever shape Explore or Family had been left at, under the data set's name. Fit BJS, press Reset in Explore, and x = 216 months gave P(X > x) = 0.0001, "1 in 10,000"; the fitted model gives 0.0285, 1 in 35. The page now uses the fitted shape, as help page 5 says (at the Weibull limit its K = 50 equivalent, as before), and gives Explore its own shape back when it closes.
2. **The hazard page at the Weibull limit** (line 4150; the Rossi preset) said "C > 1: Burr hazard rises, peaks, then FALLS" over a curve that only rises. It says "Weibull limit, C > 1: the hazard keeps rising".
3. **The Weibull animation** (line 3470) said "near Weibull(...)" from K = 1. It says "moving toward Weibull(...)" until K reaches 64.
4. **How rare is this? with data and no fit** refused, and offered a choice ("with no data") that could not be taken without quitting. It opens with the explorer's shape and says so on the plot (line 4500): "no fit yet: the explorer's shape".
5. **The messages of a fit** (`bu_Prog`, line 1787) were printed on top of one another. The line is cleared first.
6. **A step up of K from 128**, where the animation ends, went down to 50 (lines 3209 and 3607). K still stops at 50 from below; one already above stays, as S does.
7. **Histogram, Survival and Hazard** (lines 3905, 4009 and 4113) light the hourglass before they are worked out.
8. **The help line of Observation x** (line 4571): "Above 0, at most 10,000: a sentence, a wait" is "The value to judge: above 0, at most 10,000".
9. **"1 in 2" for a probability above one half** (`bu_OneIn`, line 849): 0.5 to 0.67 now reads "more likely than not".
10. **A failed engine** (line 4258): with Python only, the engine's own message was followed by "Fit stopped (Esc)". Only Esc brings that message now.
11. **The box that refuses a seed** (line 4433): the keys and the finger are drained after it, as Lessons Learned §7 asks after every box in a loop that reads `MOUSE`.

No fit and no formula changed.

## For the book and the pages

- A figure of the Rossi hazard page, of the Weibull animation, or of the opening page (the version) needs a new capture.
- A printed value from How rare is this? that was read after Explore had been used on the same fit would have come from the explorer's shape; read straight after the fit, it stands.
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 85: the length of the program (4,728 lines; now 4,792).
- `program-index/index.html` (line 147), `starter-pack/README.md` and the Prime Loader's pages name beta ver03.
- `docs/burrlab-guide.md` says "under the fit", which now holds; it needs no change.

## Checks

- `verify/round105/test/test_BurrLab.py` (output beside it), a runner on a PC: 19 PASS, 0 FAIL. R (`optim` on the 41 BJS values) gives C 10.84034, K 0.898092, S 150.1382 and P(X > 216) = 0.02848689, and 0.0000989 for the starting shape. The runner has no MicroPython, so the fits here are the PPL engine's.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver03.
- Item 11 was confirmed against the house rule by reading, not by seeing a key left over.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Fit BJS homicide. More, Explr, More, Reset, Esc, Esc, then How rare is this?: at x = 216 it reads "1 in 35".
2. During that fit, the line above the bar shows one message at a time.
3. Fit Rossi, Hazrd: "Weibull limit, C > 1: the hazard keeps rising".
4. Load Rossi, press Esc on its page, then How rare is this?: the plot opens with "no fit yet: the explorer's shape".
5. Family, Weibl: "moving toward" becomes "near" at K = 64; then K+ leaves K at 128.

## Unresolved

- Nothing of the list is left.
