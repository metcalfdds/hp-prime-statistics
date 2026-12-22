# DiceLab_beta_ver04: changes (22 December 2026)

Round 105 of 22 December 2026. Six faults found by reading are mended. The points, chi-square and the p-values are as they were. Line numbers are those of DiceLab_beta_ver04.

## What changed

1. **What rolling is worth** (help 1/6, line 674). The page said "So roll enough to be sure, but not more", as if rolling paid. With these points it does not: for a die loaded 1 time in 4, 30 rolls cost 30 points and win back 7.79 at best (exact, over every outcome of 30 rolls). The page now says "for 1 time in 4, 30 rolls cost 30 points and win back at most about 8 on average: you are right more often, but you score less." The points were not changed (see Unresolved).
2. **Help 3/6** (line 706) said "More rolls lower both" mistakes, while help 4/6 said that the false accusations stay at α. Now: "With one rule for every die, more rolls lower the misses; the rule sets the false accusations."
3. **How many fair dice are accused** (Many, line 831, and help 4/6, line 720): "whatever n is" and "however many rolls" are "With 20 rolls or more, about α of the fair dice are accused". Exact rates at α = 0.05: 5.9% at 6 rolls, 1.6% at 7, 3.3% at 12, 4.8% at 20, 30 and 60.
4. **A seed that holds** (`dzDeal`, line 427, `dzRedo`, line 441, `dzNew`, `dzGame`, `dzMany`, `dzManyRun`). With a seed, Again on the page of many dice gave the same numbers every time, and opening that page in the middle of a case changed the student's next rolls. Now Again rolls new dice, and each case of a seeded game starts from a seed of its own. Every student with that seed meets the same dice, however often each one rolls and whatever page each one opens. **A seed gives other dice than it gave in beta ver03.** A game with no seed (0) is as before.
5. **A wrong call names the rolls too** (line 599): "a miss, −50 points, less 10 rolls.", as a right call does. The points were already counted so.
6. **α as it was typed** (line 817): 0.0125 shows as 0.0125 (it was 0.013).
7. **The version**: the banner, the note on where it has run, the history (line 103) and the opening page (line 993).

The script `verify/round105/fix/fix_DiceLab.py` builds the file from DiceLab_beta_ver03 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- Pictures of help 1/6, 3/6 and 4/6, of Many, of a wrong call and of the opening page need a new capture.
- A text that gives the dice of one seed must be worked out again. None was found in the repository.
- The version number `beta ver03` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `candidates/README.md` describes beta ver02. Those files were not edited here.

## Checks

- `verify/round105/test/test_DiceLab.py` (its output is beside it): 11 checks, 0 failed: each fault in the old and the new version; the worth of 30 rolls and the rates of false accusations are exact, over every outcome; 6,000 seeded cases are loaded about half the time (51.1%), with the six faces alike.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Menu, 5, 1 time in 4, seed 42. Roll 10; Menu, 4, Many; Again: the numbers change; Back; Roll 10 again. Write down the six bars.
2. Menu, 5 again with seed 42, and Roll 10 twice without Many: the same six bars.
3. Call a die wrongly: "−50 points, less ... rolls."
4. Many, Set, α 0.0125: the title shows α = 0.0125.
5. Help, pages 1, 3 and 4: every line within the frame.

## Unresolved

- **A choice for Roger: the points.** The header gives the reason for a cost of 1 a roll ("so the detective weighs the evidence against its cost"), so the points stay. But at 1 time in 4 or in 5 the best play is to guess at once, which averages 0; only at 1 time in 3 can rolling pay a little. If a roll cost 1 point for every 10, or a call were worth 500, gathering evidence would pay, and the game would teach what the page used to say.
- Whether RANDSEED takes seeds up to 999,999 on a calculator as it does numbers up to 9,999 was not tried.
