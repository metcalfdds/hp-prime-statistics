# Norm3_beta_ver06: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver05 still holds, except where a line here says otherwise. `python3 verify/round135/build.py Norm3` builds this version from beta ver05.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. Norm3 was weak on the second: it named its three numbers only by their symbols, μ, σ and x₀, and its first activity gave an example without saying what each number is. It also used words that it never said in full.

## What changed

**The page at the start** keeps its first activity and now also says what the numbers to enter are:

> Norm3(μ, σ, x₀) takes three numbers: the mean μ, the standard deviation σ, and the score x₀ that divides the area under the normal curve.

**The first page of Help** ("Help: reading the result") keeps ChatGPT's sentences as they were. Under them it now says what the short forms on this program's screens stand for:

> Words: μ = the mean. σ = the standard deviation. x₀ = the value that divides the area. pdf = probability density function: the height of the curve. S-curve = the area at or below each x.

The page now has 9 of the nine lines it can hold.

No calculation, key or other page was changed.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 12 checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.
- `verify/round105/test/test_Norm3.py`: 15 checks, 0 failed.
- `verify/standard/tests/test_Norm3.py`: 104 checks, 0 failed.
- The Virtual Calculator: Check, the page at the start with its new sentence, and the first page of Help with its new words (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.
