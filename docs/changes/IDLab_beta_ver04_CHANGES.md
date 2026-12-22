# IDLab_beta_ver04: changes (22 December 2026)

Round 116: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `IDLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round116/fix_IDLab.py` builds this version from beta ver03.

## What changed

1. **The screen says that sex and stature go together.** The LR of stature compares him with someone else who is a woman half of the time, though the LR of sex has already nearly ruled a woman out. Multiplied, as Steadman, Adams and Konigsberg (2006) did, the two give 2.13; taken together from the paper's own numbers they give 1.26, and the product is 1.87 million, not 3.16 million (N = 40,479: 97.9%, not 98.7%). The program still multiplies as the paper does. Help 9 told the student that independence matters and did not say this; it does now, with both numbers, and the stature page shows both for the femur in sight.
2. **A what-if no longer goes under the name of the case.** After another femur, another number of matching teeth or another fracture sample the chart's title says "Johnson's case, your numbers"; it still said "W. Johnson's case".
3. **Menu, W. Johnson's case brings back N = 40,479 as well.** With N = 1,000,000,000 left from the Prior page the case came back with 0.3% in place of 98.7%.
4. **The Prior page says what its two dashed lines are,** old standards for a guilty verdict (Blackstone's 10 to 1 and Starkie's 99 to 1), and its title says what the curve shows: "The more people it could be, the less sure".
5. **The chart has a sentence and a Help key.** "Likelihood ratios (LR): a longer bar to the right favors him more." The pages of stature, teeth, fracture and Prior have Help and Back keys. Help opens at the page about the screen in sight, and the left key goes back.
6. **The pages of sex, age and fracture explain their terms:** the Phenice traits, the pubic symphysis, the auricular surface, missing in action.
7. **Help 10 says how 40,479 and 32,628 differ:** adults of 18 to 99, and those of 20 or older whose ages were used for the LR of age.
8. **Help 11 says that only LRs of independent evidence may be multiplied,** and help 12 what the program does not do.
9. **The stature page draws faster.** Its two curves are worked out once, not at every key. A key or a tap without a job draws nothing.

No LR, product or probability is worked out in another way.

## For the book and the pages

- Volume 2, Chapter 5: where the text multiplies the LRs of sex and stature or gives 3.16 million and 98.7%, it may add that sex and height go together: 1.26, 1.87 million, 97.9%.
- Where the text says that a what-if keeps the title of the case, or that N is kept, it no longer does.
- The Prior page has another title and says what its dashed lines are.
- A picture of the chart, of any Detail page, of Prior or of help needs a new capture.
- The version number `beta ver03` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_IDLab.py`: 133 checks, 0 failed. Its numbers are worked out apart from the program, and a few of them were compared with R (`verify/round116/check.R`).
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round116/calculator_check.md` has the steps.
- Limits: The paper was not opened again; its numbers are those copied on 1 Dec 2026 in verify/round43/source_numbers.json. "Someone else" keeps the paper's two normal curves; only the way they are joined with sex differs in the 1.26.

## Choices that the screen explains

- The LRs of sex and stature are multiplied, as in the paper: the stature page and help page 9 say so and give the number of the two together.
- The frequency of the teeth is (matches + 1)/(29,152 + 1): help page 7 says why.
- Someone else is a man half of the time: help page 4 says why.
