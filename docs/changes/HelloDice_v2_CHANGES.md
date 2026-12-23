# HelloDice v2: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. `python3 verify/round133/build.py HelloDice_v1` builds this version from v1.

## What changed

HelloDice has no opening page and no Help, so its three new sentences are in message boxes, which v1 did not have. The wording is ChatGPT's (`verify/round133/wording.json`). The dice, the counting and the picture are as they were.

- A box at the start, before the dice are rolled: "Run the example to roll two simulated dice 600 times. Each bar counts how often one sum appeared."
- After the picture and a key, two boxes say how to read the bars: "There are six ordered ways to total 7 and one way to total 2." and "Seven is usually more common, but the counts will change when you run another 600 rolls."

v2 is 33 lines long. **The book's Appendix F prints the 28 lines of v1 and names the file `HelloDice_v1.txt`**, so v1 stays in `templates/` as it is, beside v2, and the book's sentence stays true. When the book's listing takes the message boxes, v1 can go.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 3 checks of this program, 0 failed: the three boxes say ChatGPT's sentences, and each fits the five lines that a message box shows.
- `verify/standard/tests/test_Templates.py` runs v1 and v2: 40 runs of 600 rolls each, the counts against two fair dice, and the bars as high as the counts. `verify/round23/` holds the first checks of v1.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
