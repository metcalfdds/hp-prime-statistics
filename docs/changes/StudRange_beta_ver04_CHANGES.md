# StudRange_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `StudRange_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/StudRange.diff`.

## What changed

1. **The PPL engine's p-value for more than 10 means** was worked out on too coarse a grid. For k = 87, df = 60, q = 10 the page showed p = 0.00012; it is 0.000006. The largest error seen was 0.00028 (k = 100, df = ∞, q = 4). The page now uses 96 by 128 intervals above k = 10 (it was 48 by 64), and its errors are below 0.00001, so the last decimal may be off by 1, as help 4/5 says. It takes about four times as long there.
2. **A df typed with decimals** was cut to a whole number without a word (12.9 became 12), on all four forms and on the plot. It is refused.
3. **A small MSE and a small HSD** printed as 0.0000, and an MSE below 1E-12 was changed to it. Both show at least four digits that count, and the MSE is taken from 0.000001 to 1,000,000.
4. **α and q as typed**: α = 0.00125 read 0.0013 (0.001 on the plot, which also rounded it to 4 decimals before it used it). Up to six decimals are shown.
5. **The yardstick** showed a difference with three decimals beside an HSD with four, so a difference of 1.365 could be "> HSD" with HSD = 1.3652. The two have the same decimals now, and more when they would look equal. Means are shown as typed, and the page says when the orange bar is "cut off at the edge".
6. **Duncan's rule** on the p-value page used an n that the page does not have: it is 1-(1-α)^(k-1) there.
7. **The PPL engine's warning** gives its size: up to 8 % below α = 0.005 with more than 10 means (6.0 % seen, at k = 87, df = 3, α = 0.001) and 0.1 % with 10 or fewer, up to 1 % for more than 40 means and α below 0.05, up to 0.2 % for any other k above 10.
8. **Help 5/5** gives the range of the α drag.

The file has 2,877 lines (beta ver03 had 2,829).

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

Here some numbers do change, all of them on the PPL engine, which answers when Python does not.

## After the calculator check of the version before

The Virtual Calculator showed this on 22 December 2026 in the version before (comment on pull request 125), and it is mended here:

- The 0 key did nothing, and the 1 key did its work. Cause: the program asked for key 42, which is the 1 key; the 0 key is 47. The runner on the PC had the same wrong number.
- The simulation never ran where MicroPython answers. Cause: 2,000 reached Python a little too small, and the part after the point was cut off, which left 1,999.
- The labels .025 and .01 above the plot ran into each other. Cause: the room for a label was counted for three characters.

## For the book and the pages

- A figure of the Critical value page needs a new capture (one line changed). So does the plot's form.
- `docs/historical-cross-checks.md`, line 14, says "checked this way, against Harter's 1960 tables": a statement about the program, still right, with the other year (below).
- `docs/book/` and the `*.html` pages have none of the old lines. The file's name and version stand in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader; not edited here.

## Checks

- `verify/round105/test/test_StudRange.py` (output beside it): 26 checks, 0 failed, on a runner on a PC, both versions side by side. The runner has no MicroPython, so every number is the PPL engine's. R's double integration: P(Q ≥ 60; 20, 3) = 0.000371 and P(Q ≥ 100; 20, 3) = 0.000080; q crit (100, 3, 0.01) = 25.986, (3, 12, 0.05) = 3.7729, (4, 28, 0.05) = 3.8612.
- `verify/round105/test/sweep_StudRange_ppl.py` (output beside it): the PPL engine against a finer integration at 385 settings (α 0.001, 0.005, 0.01, 0.02 and 0.05; k 2 to 100; df 3 to 30). From α = 0.005 up, the largest miss is 0.66 % (k 87, df 3, α 0.01); for k from 20 to 40 it is 0.11 %, and for k up to 10 it is 0.002 %.
- `verify/standard/tests/test_StudRange.py`: 238 checks, 0 failed, for the four-point standard: the four forms and the plot at their ends and past them, 25 p-values, 21 critical values, 10 HSDs and 8 yardsticks beside an integration of its own (which agrees with R), and the plot after every key, tap, drag and form.
- `ppl2.py`, six students who press everything, with and without lists: no error, nothing off the screen.
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver02 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## Unresolved

- **A choice for Roger: Harter's year**, 1959 on the Critical value page and 1960 in Help. He decided to leave it (D13, beta 15d), so both are as they were.
- **A choice for Roger: a finer grid for the PPL engine's critical values** above k = 10. It would take the misses named in the warning away, but a critical value needs 6 to 9 evaluations, and each would take about four times as long (about 13 s on a G1 by the statement count). The warning says how large a miss can be.
- The time of the PPL engine's plot. A coarser grid would change the curve.
