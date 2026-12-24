# HelloDice_v3: changes (23 December 2026)

Round 138: one comment. Everything in [the note of v2](HelloDice_v2_CHANGES.md) still holds. `templates/HelloDice_v3.txt` takes the place of `HelloDice_v2.txt`; `HelloDice_v1.txt`, the listing of the book's Appendix F, stays as it is.

## Why

The check of all the programs (22 December 2026) found a comment that says a wrong number. The program makes a list of 12 zeros so that a sum of two dice can be its own place in the list: place 2 counts the twos, place 12 the twelves, and place 1 is never used. The comment said "a list of 12 zeros, one for each sum". Two dice have 11 sums, not 12, and a reader who counts will stumble there.

## What changed

| Line | It read | It now reads |
|---|---|---|
| 11 | `// a list of 12 zeros, one for each sum` | `// a list of 12 zeros: places 2 to 12 count the eleven sums, and place 1 stays 0` |

Nothing the calculator runs changed: the line is a comment.

**The same comment stands in `HelloDice_v1.txt` and in the listing of Appendix F.** The book prints v1 line for line, and the book's text is ChatGPT's to change, so v1 was left alone and the point was put to ChatGPT in the BUS.

## Checks

- `verify/standard/tests/test_Templates.py`: 17 checks, 0 failed. It runs v1 and v3 and compares the bars and the list each returns.
- The Virtual Calculator: Check, and a run started (the first message box) (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
