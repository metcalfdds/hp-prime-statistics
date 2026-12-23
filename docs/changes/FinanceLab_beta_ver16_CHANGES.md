# FinanceLab_beta_ver16: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver15 still holds, except where a line here says otherwise. `python3 verify/round133/build.py FinanceLab` builds this version from beta ver15.

## What changed

A new page after the opening page gives a first activity (the opening page itself is full); the small top line of each of the ten working pages now says what to try there; 27 paragraphs of the Help pages, one line of the opening page and the amortization page's message for a register that still shows ? have ChatGPT's new wording; where a Help paragraph became shorter, the lines below it on that page moved up; the top lines that named the HP calculators a page is adapted from moved to the last Help page of that activity (Bonds, Cash flows, Interest rates, Depreciation, Forecasting, Order size, Break-even), where Help did not say it already. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The new lines are in `verify/round133/wording.json`, under FinanceLab.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 11 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_FinanceLab.py`: 32 checks, 0 failed.
- `verify/standard/tests/test_FinanceLab.py`: 82 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
