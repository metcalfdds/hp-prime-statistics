# FinanceLab_beta_ver12: changes (22 December 2026)

Round 105 of 22 December 2026: a reading of the whole program, line by line, with its numbers worked again, found the faults below. `verify/round105/fix/fix_FinanceLab.py` builds this version from beta ver11 by 31 exact, counted replacements. The file has 7,700 lines (beta ver11 had 7,593). Seconds are estimates for a G1, 0.17 ms a statement. Line numbers are those of this version.

## What changed

1. **The version**: the banner, line 4, the version notes (line 264) and the opening page (line 7645).
2. **Cash flows, a flow with more than two decimals (line 2935)**: TOTAL added whole cents while NPV used the number as typed, so the two did not agree. The form refuses it: "A flow is money, to the cent (at most two decimals), so nothing was changed."
3. **IRR% when every flow is 0 (line 2709)** gave rates of -10%. It says "IRR%: every flow is 0, so there is no rate of return."
4. **Forecasting, the plot with All (lines 5449, 5504 to 5536, 5612)**: every step of x drew all the curves again, 4.8 to 5.0 s. The curves are kept, and a step takes 0.2 s (with 50 pairs 0.9 s). "Drawing the curves ..." shows before the first one.
5. **Long work with no word (routine `fyBusy`, line 709; lines 2715, 3221, 3450)**: "Working out IRR% ..." and "Working out the curve ...". The rates are kept while the flows are the same, so IRR% a second time takes 0.3 s, not 3.2.
6. **The cash-flow diagram (lines 3097 to 3192)**: with 1,035 periods it took 17.6 s, and 17.1 s again at each key. It takes 3.6 s once, and 0.1 to 0.2 s a key. With 360 periods, 0.1 s a key where it took 1.9.
7. **Amortization while a register is "?" (line 3494)**: it worked out a schedule from the old value of the unknown register ("Interest -21,174.74 and principal 4,608.62"). It says "PMT is ? on the Classic 12C page: not worked out yet. Tap Solve there first, or choose an example (Ent)." The page also names the rate and the payment it uses: "i 0.4375%, PMT -1,380.51" (line 3647).
8. **The last payment (line 3653)**: "the balance after payment 328 is -181.63" had no explanation. It says "Balance after payment 328: -181.63; the last one is smaller", or "; the loan ends sooner" when that comes earlier.
9. **Cash flows help 2/3 (line 3362)** said that a positive NPV means that the flows earn more than I%. For a loan (receive first, pay later) the opposite is true. It says "When you pay first and receive later, a positive NPV means that the flows earn more than I%."
10. **Linear programming with many best mixes (lines 6822, 6848, 7069, 7288)**: where the best corner starts an edge that goes on forever, only the corner was named. It adds "From there an edge goes on forever: each mix on it has this P."
11. **Break-even (line 6266)**: "Solved: UNITS = 3,265.3061, so sell 3,266 (round up)". It gave the decimal alone.
12. **Depreciation (line 4529)**: the table's rows are named "DB, declining balance, 200%", "SOYD, sum of years' digits" and "SL, straight line". They had the letters alone.

No formula changed: the examples of the HP manuals in the test give the same numbers.

## For the book

New captures for a picture of Amortization, Depreciation's table, Break-even solved for UNITS, Cash flows help 2/3, a linear program with an endless edge, the opening page and the Program Catalog.

## For the book and the pages

Searched `docs/book/`, the guides, the README files and the web pages for the old words and numbers. No book page states the old behavior. `docs/README-history.md` (line 344) describes beta ver11. Pages that name the version and still carry beta ver11: `program-index/index.html`, `starter-pack/README.md`, the Prime Loader page, `prime-loader/README.md` and `CLAUDE.md`. None was edited.

## Checks

Each of these was run on a PC, on 22 December 2026. **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

- `verify/round105/test/test_FinanceLab.py`, its output beside it: 32 passed, 0 failed. It plays the entries that showed each fault on beta ver11 (read from git) and on this version in the runner `ppl2.py`, and prints the old answer once. The rates are compared with R, the balances with a schedule in Python, and the linear programs' endless edges with 3,000 random problems.
- `verify/round105/test/ppl2.py` on this file, 6 random students, once plain and once with lists typed into number fields: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: nothing that beta ver11 did not have. No routine is called before the line where it is defined, and no new routine name is used by another program.

## On a G1 or a G2

1. Classic 12C: set PMT to "?" and do not solve. Amortization: "PMT is ? on the Classic 12C page". Solve there, come back: the schedule names i and PMT.
2. Cash flows: type a flow of 10.005. It is refused, with the reason.
3. Cash flows, all flows 0, IRR%: "every flow is 0".
4. Forecasting, the plot, All, then Right several times: only the red point and the words move, at once.
5. Cash flows with some hundred periods, the diagram: after the first picture, Left and Right answer at once.
6. Break-even, PRICE 299, solve UNITS: "so sell 3,266 (round up)".

## Unresolved

- Not yet on the Virtual Calculator, a G1 or a G2 as this version.
- The first drawing of a long diagram (3.6 s for 1,035 periods) and of all the forecasting curves (4.8 s) still takes its time. It happens once.
