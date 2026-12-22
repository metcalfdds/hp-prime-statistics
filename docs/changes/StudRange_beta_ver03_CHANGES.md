# StudRange_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026: seven faults found by reading the program. No formula changed, and no p, q crit or HSD. The MicroPython block is the same, byte for byte. `verify/round105/fix/fix_StudRange.py` builds this version from beta ver02 by exact, counted replacements.

## What changed

1. **The banner, line 3, and the history, lines 63 to 76**: beta ver03 and this round's entry.
2. **The plot's q obs (lines 2079 to 2082).** The form offered 0 to 100, but the plot's window ends at 60: a typed 100 became "q obs = 60.000   p = 0.0004" without a word. The form takes 0 to 60 and refuses more with a sentence. "p-value from q" still takes 0 to 100.
3. **"(matches Harter 1959 tables)" (lines 1773 and 1781)** stood under every critical value, also for k, df and α that no table has, and right under "q crit may be off by a few %". It reads "(method checked: Harter 1959 tables)", and the page that warns does not have it.
4. **The PPL engine's warning (lines 1761 to 1771 and 1847 to 1857)** came only below α = 0.005. At k = 100, df = 3, α = 0.01 the page gave 26.1014 for a true 25.9860. It comes now also for more than 40 means with α below 0.05: "PPL fallback at k > 40: q crit may be off by up to 1 %", and on Tukey HSD "q crit, HSD may be off by up to 1 %".
5. **Tukey HSD, a negative df (lines 1810 and 1811)** was taken as "auto". It is refused, as on the other forms.
6. **The yardstick with more than six groups (line 1921)**: the form's title is "First 6 of 8 group means" (it was "Group means").
7. **Esc stops the PPL engine's plot (lines 1536 to 1538, 1551, 1561 and 2111 to 2123).** One press of k+ took about 83 s on a G1 (by the statement count), 165 s for k = 20 and df = 3, with no way out. Esc now stops it, and the plot goes back to the k and df it had, or to the menu when there was no plot yet. The busy screen says "a minute or more; Esc = stop". The time itself is the same.
8. **Home's K (lines 1509, 1510, 1583 and 1609)** was the counter of four `MAKELIST`s, which write it. They count with a LOCAL name now, as Home's X was cured in beta 15d.
9. **`docs/studrange-guide.md`**, the section on the plot: q obs from 0 to 60, and Esc.

The file has 2,829 lines (beta ver02 had 2,780).

## For the book and the pages

- A figure of the Critical value page needs a new capture (one line changed). So does the plot's form.
- `docs/historical-cross-checks.md`, line 14, says "checked this way, against Harter's 1960 tables": a statement about the program, still right, with the other year (below).
- `docs/book/` and the `*.html` pages have none of the old lines. The file's name and version stand in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader; not edited here.

## Checks

- `verify/round105/test/test_StudRange.py` (output beside it): 26 checks, 0 failed, on a runner on a PC, both versions side by side. The runner has no MicroPython, so every number is the PPL engine's. R's double integration: P(Q ≥ 60; 20, 3) = 0.000371 and P(Q ≥ 100; 20, 3) = 0.000080; q crit (100, 3, 0.01) = 25.986, (3, 12, 0.05) = 3.7729, (4, 28, 0.05) = 3.8612.
- `verify/round105/test/sweep_StudRange_ppl.py` (output beside it): the PPL engine against a finer integration at 385 settings (α 0.001, 0.005, 0.01, 0.02 and 0.05; k 2 to 100; df 3 to 30). From α = 0.005 up, the largest miss is 0.66 % (k 87, df 3, α 0.01); for k from 20 to 40 it is 0.11 %, and for k up to 10 it is 0.002 %.
- `ppl2.py`, six students who press everything, with and without lists: no error, nothing off the screen.
- `case_scan_v3 --strict`, `lint_ppl`, `screen_text_v1`: no complaint that beta ver02 does not have.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Distribution plot, q obs 100: refused with "q obs must be from 0 to 60".
2. Critical value, the defaults: "q crit = 3.7729" and "(method checked: Harter 1959 tables)", whole.
3. Tukey HSD with df −5: refused. With k = 8: the yardstick's form is titled "First 6 of 8 group means".
4. Where Python does not answer: Distribution plot, the defaults, then k+, then Esc while the red bar moves. The plot of k = 3 comes back.
5. In Home, 7 ▶ K, run the plot, leave, and look at K: still 7.

## Unresolved

- **A choice for Roger: Harter's year**, 1959 on the Critical value page and 1960 in Help. He decided to leave it (D13, beta 15d), so both are as they were.
- Below α = 0.005 the PPL engine's "a few %" is up to 6 % at k = 87, df = 3, α = 0.001 in the sweep. The words are left.
- The time of the PPL engine's plot. A coarser grid would change the curve.
