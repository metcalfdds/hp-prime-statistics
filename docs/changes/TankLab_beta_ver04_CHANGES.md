# TankLab_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TankLab_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/TankLab.diff`.

## What changed

1. **Help 4/7 and 5/7** said that the largest number seen is almost always, or nearly always, below N. With N = 10 and 5 tanks it is N half of the time (exact). Both now say "for a large N", or "with a large N"; the words of 5/7 quoted in 1 above are now "it spreads the least, but with a large N nearly all of its estimates are too low."
2. **A guess or an estimate past the end of the number line** was drawn at its end without a word. The main page now says "A line past the end of the scale is drawn at its end."
3. **Help 6/7**: "On Rounds, an arrow at an end is an error above 50%."
4. **Help 1/7** says that points are rounded and never below 0, and **help 5/7** that the SD divides by the number of rounds minus 1.

Every unusual entry that `verify/standard/README.md` asks for was put in through the forms, menus, keys and taps, and the numbers and the sentences on the pages were compared with numbers worked out apart from the program.

No estimate, point or formula changed.

## For the book and the pages

- Pictures of help 5/7, help 6/7 and the opening page need a new capture. The page Many looks as it did.
- A text that gives the rounds of one seed after the first must be worked out again. None was found in the repository.
- The version number `beta ver02` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `candidates/README.md` describes beta ver01. Those files were not edited here.

## Checks

- `verify/round105/test/test_TankLab.py` (its output is beside it): 11 checks, 0 failed: each fault in the old and the new version; the SDs and the 39.9% are exact, over every possible largest number; with the same random numbers both versions give the same 1,000 rounds and the same averages, SDs and proportions.
- `verify/standard/tests/test_TankLab.py`: 127 checks, 0 failed, for the four-point standard: every form at its ends and one step past them, 155 rounds with every number on the page worked out again, 103 rounds on the page Rounds, and seven settings of Many beside the exact distribution of the largest number.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms), run again after the last change: no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## Unresolved

- With N = 10 and k = 10, many rounds are slow (about 10 s for 100), because repeated draws are drawn again. Esc is read every 100 rounds. The way of drawing was left as it is.
- The page Many now keeps its picture in G2, which this program did not use before (TippettLab does the same). To be seen on a calculator.
