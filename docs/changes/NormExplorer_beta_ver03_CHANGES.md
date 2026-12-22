# NormExplorer_beta_ver03: changes (22 December 2026)

Round 126: found on the Virtual Calculator. Everything in the change notes of the older versions still holds, except where a line here says otherwise. `verify/round126/fix_NormExplorer.py` builds this version from beta ver02.

## What changed

1. **The power picture.** The red cut line ran through the first digit of "x₀ = 124.67", so it read 24.67, and three lines of numbers lay on the second curve. In a result picture with two curves the numbers now stand above the box, clear of every line.
2. **The first line of the numbers** has a white ground in the other pictures, because the S-curve ran through it; in the Explorer the first three lines have one.
3. **The normal probability plot.** The box said what to press in Statistics 1Var, but this program's menu came back over the app and no key reached it. The program now ends when it opens the app, and the box says so.
4. **The first sample was the same after every start of the calculator.** MicroPython's random numbers now start from the calculator's own RANDOM.

No probability changed.

## For the book and the pages

- A picture of the power page in the book or on the website shows the old place of the numbers.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NormExplorer.py`: 0 checks, 0 failed.
- 0 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: the saved tests are a simulation on a PC. Text widths are estimates.
