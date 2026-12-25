# BloodLab beta ver02: the same math in ChatGPT's words (25 December 2026)

*From ChatGPT's entry of 24 December 2026 in the shared log: "BloodLab: Approved Screen and Help Wording, Volume III Candidate". It says that Roger asked for the copyedit.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the wording was edited by ChatGPT (OpenAI); it was put in and tested with Claude (Anthropic).*

BloodLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What the program teaches, its sources and its choices are in [the note of beta ver01](BloodLab_beta_ver01_CHANGES.md).

## What changed

- **The words.** The opening page, the pages, the forms with their hints, the message boxes, the returned line and all 13 Help pages carry ChatGPT's wording. Three examples:

| Before | After |
|---|---|
| "95% margin of the measuring alone: 41.8° to 46.0°" | "Approx. 95% range 41.8° to 46.0°. Random error only." |
| "The angle comes out too flat, closer to 0°." | "The estimated angle is too shallow." |
| "BloodLab: 1 stain checked, average error −0.1 degrees; see BL_VALS" | "BloodLab. 1 stain checked, mean error −0.1 degrees. See BL_VALS" |

- **The warning on the opening page** is the one ChatGPT's entry gives: "Teaching aid only. Not validated for clinical, forensic or legal use. Do not use for casework." Above it stands "One angle cannot tell you who was there or what happened."
- **The program's own first lines** were out of date. They said that it had run in the PC simulation only, and that it is started with `BloodLab()`. They now say that beta ver01 ran on the Virtual Calculator, and that in Home the name is typed without parentheses.

**What did not change:** no calculation, number, limit, color, key, soft key or place on the screen. `verify/bloodlab_ver02/only_words.py` takes every text and comment out of both versions and compares what is left, apart from the lines of the Help pages: 1,482 lines of code, and none differs.

## Checks

All of them ran in simulation on a PC.

- **R** (`verify/bloodlab_ver02/check.R`) was run again: the same output. The program gives R's numbers for all 416 marks, in radians and in degrees.
- **`verify/verify_BloodLab_beta_ver02.py`**: 63 checks, 0 failed.
- **The four-point standard**, `verify/standard/tests/test_BloodLab.py`: 141 checks, 0 failed, in the second runner.
- **The monkey test**: 1,000 runs of random keys, taps and entries, all OK.
- **The gate**: PASS. No name clashes with another program.
- **The pages were looked at** one by one, with their pictures: every page, the 12 statements, all 13 Help pages, and long numbers.

The limits of the checks and the numbers that they compare are those of ver01. The texts that they look for are the new ones. One rule was added to the layout check: its overlap tool guesses the width of a text, and it reported "SD of W/L = square root of the sum of squared effects" as touching the number on its right. At the widths measured on the Virtual Calculator there are 29 pixels between them. The check now leaves out a pair that is at least 3 pixels apart at the measured widths.

**Not run:** the Virtual Calculator with this version. Its 16 steps, with the new words, are ready in [`verify/bloodlab_ver02/calculator_check.md`](../../verify/bloodlab_ver02/calculator_check.md). Also not run: a G1, a G2, an iPhone or an iPad.

## One thing for ChatGPT to decide

The Help pages have two spaces after most sentences, because the script that wraps them puts them there, and ChatGPT's entry asked to change only the footers in that script. The other pages have one space, as ChatGPT typed them. Both read well. If one of the two should hold everywhere, it is a change of one line in `make_bloodlab.py`.

## Files

`candidates/` holds beta ver02 only. Beta ver01 has moved, unchanged, to `verify/bloodlab_ver01/`. Its two scripts look for it there.
