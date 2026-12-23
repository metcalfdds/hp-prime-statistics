# NormExplorer_beta_ver04: changes (22 December 2026)

Pull request 133. Beta ver03 came with pull request 132 and mended the same faults in its own way. This version takes its place, because it has been played on the Virtual Calculator. It is built from beta ver02, by `fix_NormExplorer.py` and `fix2_NormExplorer.py` in `verify/round126b/`. The list below is everything that changed since beta ver02. The change notes up to beta ver02 still hold, except where a line here says otherwise.

## What changed since beta ver02

1. **The power picture.** The red cut line ran through the first digit of "x₀ = 124.67", so it read 24.67, and three lines of numbers lay on the second curve. In a result picture with two curves the numbers now stand above the box, clear of every line.
2. **With the S-curve on** the curve ran through the first line of numbers. The numbers now stand above the box here too, in a result picture and in the Explorer. A hint in the Explorer takes the place of the title while it shows. Without the S-curve the first line (in the Explorer the first three) has a white ground, because the cut line crosses it.
3. **The normal probability plot.** The box said what to press in Statistics 1Var, but this program's menu came back over the app and no key reached it. The program now ends when it opens the app, and the box says so. It also names the View key, where Autoscale is. The closing box, which lies over the app, says once more what to press.
4. **The first sample was the same after every start of the calculator.** MicroPython's random numbers begin at the same place each time the calculator is switched on, and PPL's own RANDOM begins at the same place on a calculator that is new or was reset. They now start from RANDOM and the clock (TICKS) together.

No probability changed.

## For the book and the pages

- A picture of the power page in the book or on the website shows the old place of the numbers.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NormExplorer.py`: 92 checks, 0 failed.
- 100 random sessions with up to 120 key presses, taps and entries each: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint.
- Played on the Virtual Calculator in this version, 22 December 2026: Check says "No errors in the program". Two factory-clean calculators gave different samples of 5,000 (mean 100.11 and SD 15.00, mean 100.06 and SD 14.92). The pictures and the normal probability plot were played the same day in the version this one is built from, which differs in one line, the random start. No G1 or G2 yet.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
