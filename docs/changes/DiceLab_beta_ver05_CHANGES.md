# DiceLab_beta_ver05: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `DiceLab_beta_ver04_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver04 with `verify/round107/patch/DiceLab.diff`.

## What changed

1. **The two sentences under Many.** "More rolls catch more loaded dice" is false for few rolls: at α = 0.05 and a die loaded 1 time in 4, 7.5% are caught with 6 rolls and 2.4% with 7 (exact, over every outcome). The sentence now belongs to "With 20 rolls or more", where it holds.
2. **Help 2/6** said "below 0.05 only 1 time in 20". The exact rate is 4.3% to 5.1% for 20 to 40 rolls, so it says "about 1 time in 20".
3. **At 1,000 rolls** the note gives the reason for the limit: "At most 1,000 rolls a die, so that the bars fit: time to decide."
4. **Help 4/6** says what Esc does on Many: "Esc stops early, once 20 dice of each kind have been rolled."

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No point, chi-square, p-value or random number changed.

## For the book and the pages

- Pictures of help 1/6, 3/6 and 4/6, of Many, of a wrong call and of the opening page need a new capture.
- A text that gives the dice of one seed must be worked out again. None was found in the repository.
- The version number `beta ver03` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `candidates/README.md` describes beta ver02. Those files were not edited here.

## Checks

- `verify/round105/test/test_DiceLab.py` (its output is beside it): 11 checks, 0 failed: each fault in the old and the new version; the worth of 30 rolls and the rates of false accusations are exact, over every outcome; 6,000 seeded cases are loaded about half the time (51.1%), with the six faces alike.
- `verify/standard/tests/test_DiceLab.py`: 114 checks, 0 failed, for the four-point standard: every number of the forms at its ends and one step past them, 0 to 1,000 rolls, every outcome of a call, the p-value at 4,000 values of chi-square against its closed form, and the rates over every outcome of 6 to 40 rolls.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- **A choice for Roger: the points.** The header gives the reason for a cost of 1 a roll ("so the detective weighs the evidence against its cost"), so the points stay. But at 1 time in 4 or in 5 the best play is to guess at once, which averages 0; only at 1 time in 3 can rolling pay a little. If a roll cost 1 point for every 10, or a call were worth 500, gathering evidence would pay, and the game would teach what the page used to say.
- Whether RANDSEED takes seeds up to 999,999 on a calculator as it does numbers up to 9,999 was not tried.
