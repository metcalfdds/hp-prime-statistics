# CentralLimit_beta_ver06: changes (22 December 2026)

Round 105 of 22 December 2026. Six faults found by reading are mended. No sample, mean, SD or curve is worked out in another way. Line numbers are those of CentralLimit_beta_ver06.

## What changed

1. **Esc stops a run** (`cltSample`, line 1869). The usual run of 200 samples at n = 1 takes about 73 s on a G1, and no key was read while it ran. Now Esc stops it, within about one redraw, and the samples drawn so far are kept. While samples are drawn the dashboard says "Esc = stop" at the top right (line 1542; it said "Esc = quit") and "drawing sample 12 of 200 ...  Esc = stop" (line 1787). Afterwards the panel says "25 of 200 samples (stopped)" (line 1698). Help 2/3 says it too (line 2894).
2. **No run when n did not change** (`cltStepN`, line 2957). At n = 1 the n- button, the - key and Left drew 200 new samples (73 s) and left n at 1; at n = 100 so did n+, + and Right (51 s). Now a box says "n = 1 is the smallest sample size, so nothing was changed." (or "n = 100 is the largest ..."). To draw a fresh set at the same n: tap the top panel, or Menu, 1, as before.
3. **A page while D1 is read** (`cltBuildPg`, line 1965). "My own data, already in D1" showed nothing for about 3.6 s with 1,000 numbers and 33 s with 10,000; now it shows "Building the population ...", as the other shapes do.
4. **The square-root law with no population** (`cltLaw`, line 2385) drew a whole curve for "No population, σ = 1.00". Now the box of the two plots asks for a population first.
5. **One mean**: "1 'mean' of 1 member" (line 1701), "1 sample mean" and "1 mean, n = 1" (they had the plural).
6. **A finger still down when a menu, form or box closes** (`cltDashLoop`, line 3068) could start a run on the dashboard. The dashboard now waits for the finger to lift, up to one second, as every other page of the program does.
7. **The version**: the banner (line 3), the history (line 40), the header's line on the Program Catalog and its list of controls. No page of this program shows its version.

The script `verify/round105/fix/fix_CentralLimit.py` builds the file from CentralLimit_beta_ver05 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- A picture taken while samples are drawn, or of help 2/3, needs a new capture. The finished dashboard looks as it did.
- Text that says that n- at n = 1 draws samples must change; none was found.
- The version number `beta ver05` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `docs/book/Appendix_F_For_HP_programmers_Draft105.md` still calls CentralLimit an app (lines 72, 86 and 207), as it did before this round. Those files were not edited here.

## Checks

- `verify/round105/test/test_CentralLimit.py` (its output is beside it): 14 checks, 0 failed: each fault in the old and the new version; the mean and SD after a stopped run are those of the 25 samples kept; with the same random numbers both versions draw the same samples.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have (it has the same two pairs of names that differ by case as the old file). `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Run it, choose Uniform, tap the top panel, and press Esc while the pile grows: the run stops, and the panel says "... of 200 samples (stopped)".
2. Tap n-: the box says that n = 1 is the smallest. Tap n+: n = 4, and samples are drawn.
3. Put 1,000 numbers in D1 and choose item 6 of the shape menu: "Building the population ...".
4. Run it again, press Esc at the shape menu, then Menu, 8: the box asks for a population.
5. Menu, 5, with the finger left on the glass a moment: no run starts.

## Unresolved

- **A choice for Roger: the length of the usual run.** It stays at 200 samples with 55 redraws (about 73 s on a G1), because beta 2's change note (item 10) and the comment above `cltSample` give a reason: the first few means landing one by one is what teaches. Redrawing after samples 1 to 5 and then about 10 times would take about 15 s.
- The first frame at n = 9 to 49 with a uniform population still works out the exact curve before it shows anything. It was not one of the faults to mend.
