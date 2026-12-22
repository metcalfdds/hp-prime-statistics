# Blackjack_beta_ver04: changes (22 December 2026)

Round 123: the choices of this program that were Roger's. He was asked about eleven of them on 22 December 2026 and answered "Make all 11". Everything in `Blackjack_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round123/fix_Blackjack.py` builds this version from beta ver03.

## What changed

1. **Many players starts with 100.** The page started with 200 players of 50 hands, about 16 seconds on a G1. It now starts with 100, as Keno does, which halves the wait. The form still takes 20 to 500 players.

The hands, the hint, the strategies and their exact numbers are as they were.

## For the book and the pages

- A sentence that says that Many players starts with 200 players now needs 100.
- The checked zip in `extras/games/` is still beta ver01's.

## Checks

- `verify/standard/tests/test_Blackjack.py`: 103 checks, 0 failed.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round123/calculator_check.md` has the steps.
- Limits: True speed was not measured.
