# LRLab_beta_ver05: changes (22 December 2026)

Round 113: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `LRLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round113/fix_LRLab.py` builds this version from beta ver04.

## What changed

1. **The clavicle's odds stay with the clavicle.** That example sets the odds before the evidence to 231 to 113, and no other example set them back. After it, the cashier's page gave P(Hp | E) = 0.7992 where a fresh start gives 0.0191. The other examples now start from 1 to 100 again; odds that the student typed stay.
2. **Your own numbers take the example's words away.** With 1 of 1,000 typed into the blood example the page still said "the blood on the glass is type O". Now it says "the prosecution's account, with your counts".
3. **"x is more than 4 SDs from both means: it fits neither account."** At a height of 120 cm the page said only "extremely strong support for Hd". The LR is right; it says which account fits less badly.
4. **"This LR is too far from 1 to draw"** where it said "too large" of an LR of 1E−241. The hint no longer speaks of a gray line that is not there.
5. **The refusal of a small SD names the smallest one,** for example 0.001816 beside a mean of 181.6. The form says 0.0001 to 1,000.
6. **Less waiting.** A drag past the strip's scale draws the strip alone, where the two curves were drawn again (1.5 s each time on a G1). The two evidence pages keep their pictures. "Working ..." shows when a chart is worked out.
7. **log₁₀ LR is on the page of every number,** and help page 9 says what it and z are. Until now it stood on both evidence pages and was explained on none.
8. **Help opens at the page of the screen,** and has its own key on the counted evidence and on the odds. A key without a job draws nothing.

No LR, height, probability or odds changed for the same numbers.

## For the book and the pages

- log₁₀ LR no longer stands on the two evidence pages. If the text reads it off there, it is on Every number now.
- Help has nine pages, not eight.
- A picture of an evidence page, the odds page or the help needs a new capture.
- The version number `beta ver04` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_LRLab.py`: 118 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round113/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round113/calculator_check.md` has the steps.
- Limits: Lucy's book, the ENFSI guideline and the Handbook were not opened again for this round. How long a chart takes was worked out from the number of steps, not measured.

## Choices that the screen explains

- The words follow Aitken and Taroni's form of the ENFSI scale, and DNAMixLR follows ENFSI's own table: help page 6 says so.
- A count of 0 for Hd is refused: the refusal gives the reason: the LR would be infinite.
