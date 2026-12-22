# FDAES_beta_ver05: changes (22 December 2026)

Round 124: what the Virtual Calculator showed in beta ver04 (5 of 5 steps as listed, 22 Dec 2026). Everything in `FDAES_beta_ver04_CHANGES.md` still holds, except where a line here says otherwise. `verify/round124/fix_FDAES.py` builds this version from beta ver04.

## What changed

1. **17.96 years is not called 18.0.** A Johanson age of 17.96 was refused with "These scores give 18.0 yr. FDAES gives no Johanson age below 18". An age that rounds to 18.0 is now written with two decimals.
2. **A refused root no longer ends the person without a word.** A wrong X, or the same root twice, at the second or third Bang and Ramm root now brings a menu: "This root was not added": finish with the roots so far, or add another root.
3. **One tooth, one SE.** With one tooth the Liversidge page spoke of teeth that develop together. It now gives the one SE.
4. **What FDAES is not.** The help said that the version had run on a PC only. It now says: "FDAES is tested on a PC and on HP's Virtual Calculator, never on casework: it is not validated."

No mean, SD, weight, probability or cut-point changed.

## For the book and the pages

- Nothing that a reader could see in a picture of the usual path changed.
- The version number stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_FDAES.py`: 103 checks, 0 failed. Each point above has its own check there now.
- 4,812 random key presses, taps and entries: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2 in this version.** `verify/round124/calculator_check.md` has the steps.
- Limits: Text widths are estimates.
