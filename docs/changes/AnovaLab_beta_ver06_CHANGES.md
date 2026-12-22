# AnovaLab_beta_ver06: changes (22 December 2026)

Round 126: what the Virtual Calculator showed on 22 December 2026. Everything in `AnovaLab_beta_ver05_CHANGES.md` still holds, except where a line here says otherwise. `verify/round126/fix_a.py` builds this version from beta ver05.

## What changed

1. **"Tukey p for this pair" shows the Tukey p.** It was worked out, but the page came back with the method it had before, so the Holm p stood there: for Beautiful and Average it read 0.6601, and the Tukey p is 0.8985. The page now changes to Tukey, as "Tukey p for every pair" always did.

No formula and no other number changed.

## For the book and the pages

- A page of the book that shows the p of one pair after "Tukey p for this pair" may show the Holm p. Compare it with "Tukey p for every pair".
- The version number stands in `starter-pack/README.md` and the Prime Loader page, where the program is part of them. Those files were not edited here.

## Checks

- `verify/standard/tests/test_AnovaLab.py`: 83 checks, 0 failed. Each point above has its own check there now.
- `verify/standard/tests/test_AllPrograms.py`: 300 menus, forms, keys and taps at random: no stop, no form line past an edge, no two texts on each other.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round126/calculator_check.md` has the steps.
- Limits: R's ptukey gives the same three p-values for the example (0.8985, 0.1746, 0.0717).
