# FieldLab_beta_ver02: changes (22 December 2026)

Round 117: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `FieldLab_beta_ver01_CHANGES.md` still holds, its calculator steps too. `verify/round117/fix_FieldLab.py` builds this version from beta ver01.

## What changed

1. **A field line stops where the field is 0.** Between two + charges the lines along the middle ran past the point where the field is 0, up to 0.43 cm into the side of the other charge, and shook back and forth there for hundreds of steps. No field line does that. A line now ends where its direction turns around.
2. **A key or a tap without a job no longer stops the drawing.** Any key did, and the whole picture, about 20 s on a G1, started again.
3. **The volt rings are kept.** Hiding or showing the lines, or putting the probe down while the lines are drawn, no longer works the rings out again (about 11 s).
4. **The progress line counts:** "Volt rings: 57%", "Field lines: 5 of 12", and says that a charge can be dragged at any time.
5. **The probe says "about" where its numbers are rounded.** They have three digits, so 12,258 N/C stood as "E = 12,300 N/C".
6. **Help 1 says that a line can come in from far away.** It said that each line starts on a + charge, which a lone − charge denies.
7. **Help 3 says that rings above 750 volts are left out,** so there are none in the space nearest a charge, where the push is strongest.
8. **Help 4 says that FD_VALS holds how many charges there are,** and what the program does not do. Help opens at page 3 when a charge is picked, at page 2 with the probe, and otherwise at page 1; the left key goes back.
9. **The opening page says what to do first, and how long the first picture takes.** A key or a tap without a job draws nothing.

No field, voltage or ring is worked out in another way.

## For the book and the pages

- The programmers' section may show a picture of two + charges or quote "E = ... N/C" from the band: both read otherwise now.
- The version number stands in `extras/showcase/README.md`; the checked zip there is still beta ver01's.
- The checked zip in `extras/showcase/` is still beta ver01's.

## Checks

- `verify/standard/tests/test_FieldLab.py`: 70 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round117/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round117/calculator_check.md` has the steps.
- Limits: Whether an arrowhead points the right way in every case with 12 digits was seen in simulation only. The times were worked out from the number of steps, not measured. The sources were not opened again.

## Choices that the screen explains

- Rings only up to 750 volts: help page 3 says so.
- The number of lines is 12 for each nC: a picture's choice: the header says so, and the lines are not counted on the screen.
