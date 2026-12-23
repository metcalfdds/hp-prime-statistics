# Roulette_beta_ver04: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver03 still holds, except where a line here says otherwise. `python3 verify/round133/build.py Roulette` builds this version from beta ver03.

## What changed

The opening page now gives a first activity where its explanation stood; Help opens with a new page that says how to read the result. The wording is ChatGPT's (verify/round133/wording.json). The lines on how to get about, the notices, the limits, the credits and every Help page that was there are kept, and no calculation was changed.

The first activity: "Choose a simulated bet and a stake, then spin the wheel. Watch both the pocket where the ball lands and the change in your chips."

The new first page of Help: "A pocket frequency counts how often the ball landed there. Your net gain or loss also depends on the payout rule and the stake. A short run can differ widely from the model's long-run average."

## Checks

- `verify/standard/tests/test_FirstRun.py`: 10 checks of this program, 0 failed. It runs the program with the new pages on.
- `verify/round105/test/test_Roulette.py`: 12 checks, 0 failed.
- `verify/standard/tests/test_Roulette.py`: 105 checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
