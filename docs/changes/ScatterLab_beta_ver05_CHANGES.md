# ScatterLab_beta_ver05: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `ScatterLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_ScatterLab.py` builds this version from beta ver04.

## What changed

1. **Esc asks before it drops your points.** Esc while adding points used to end the program and lose the points. When the points are your own (tapped, typed or changed) and are not saved, it now asks: stay, or quit and lose them. Esc in that menu stays, and a line then says that Data > Save keeps the points. With no points, an unchanged example or saved points, Esc quits as before. So does Quit in the menu.

The line, the residuals, the bands and every number are as they were.

## For the book and the pages

- A sentence that says that Esc quits ScatterLab needs: it asks first when you have points of your own that are not saved.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_ScatterLab.py`: 184 checks, 0 failed.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: Drags were tried with scripted finger positions, not with a finger.
