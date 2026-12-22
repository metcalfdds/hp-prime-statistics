# TankLab_beta_ver03: changes (22 December 2026)

Round 105 of 22 December 2026. Seven faults found by reading are mended. No estimate, point or formula changed. Line numbers are those of TankLab_beta_ver03.

## What changed

1. **Help 5/7 on spread** (from line 770). It said that the rule m + (m − k)/k "is unbiased and spreads the least". The largest number seen, m, spreads less, as the page Many shows: for N = 300 and k = 5 the exact SDs are 42.0 (largest), 50.4 (rule) and 76.9 (twice the average). Now: the largest "spreads the least, but nearly all of its estimates are below N", and the rule "is unbiased, and it spreads less than twice the average does."
2. **Help 5/7 on unbiased**: "its estimates are too high as much as too low" is now "A rule is unbiased if its estimates average out to N." For N = 300 and k = 5 the rule averages exactly 300, and 39.9% of its estimates are below N.
3. **A seed that holds** (`kqNew`, line 358, `kqGame`, `kqManyRun`). With a seed, Again on the page of many rounds gave the same picture every time, and opening that page changed the rounds that followed. Now Again plays new rounds, and each round of a seeded game has a seed of its own. A seed's first round is as it was in beta ver02; the rounds after it are others. Help 6/7 (line 790): "Enter plays new rounds" (it was "plays them again").
4. **The page of many rounds is drawn only when it changes** (`kqMany`, line 996, and `kqManyShow`, line 903). A key with no job, Help and back, and Set with Cancel each took about 6 s on a G1 at 1,000 rounds. The page is now kept in G2 and shown again.
5. **A box from the first round on** (line 826, and "Drawing the three charts ...", line 916). The screen was white until round 101; with N = 10, k = 10 and 100 rounds, for about 10 s.
6. **Menu, New round** (line 1086) says "The last round was skipped and not scored.", as the soft key New does.
7. **The opening page** (line 1138): "a rule like the one that they used" (it was "the rule that they used"). The paper that the header quotes shows the largest number plus the average gap for the tires; it is not shown that every estimate used exactly this formula.
8. **The version**: the banner, the note on where it has run, the history (line 93) and the opening page (line 1132).

The script `verify/round105/fix/fix_TankLab.py` builds the file from TankLab_beta_ver02 by exact, counted replacements. The old file is in the history of the repository.

## For the book and the pages

- Pictures of help 5/7, help 6/7 and the opening page need a new capture. The page Many looks as it did.
- A text that gives the rounds of one seed after the first must be worked out again. None was found in the repository.
- The version number `beta ver02` stands in `program-index/index.html`, `starter-pack/README.md` and the Prime Loader page; `candidates/README.md` describes beta ver01. Those files were not edited here.

## Checks

- `verify/round105/test/test_TankLab.py` (its output is beside it): 11 checks, 0 failed: each fault in the old and the new version; the SDs and the 39.9% are exact, over every possible largest number; with the same random numbers both versions give the same 1,000 rounds and the same averages, SDs and proportions.
- `ppl2.py` on the new file, a student who tries every key, menu and form (6 sessions, and 6 more with lists typed into forms): no error, no new layout complaint.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py` and `tools/screen_text_v1.py`: no complaint that the old file did not have. `tools/fleet_names_v2.py` over the current programs: 0 collisions.
- The runner is a program on a PC that reads the PPL and acts out keys, taps, forms and menus (`verify/round105/test/ppl2.py`). It is not the calculator: it checks logic, numbers and layout only.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.**

## On a G1 or a G2

1. Menu, 5, seed 42, and note the numbers of rounds 1 to 3 (New).
2. Menu, 5, seed 42 again; Many; Again; Back; New, New: the same rounds.
3. On Many, press + or a digit: nothing happens, at once. Help and Esc: the page is back at once.
4. Menu, 1 in the middle of a round: the orange note.
5. Help, page 5: every line within the frame.

## Unresolved

- With N = 10 and k = 10, many rounds are slow (about 10 s for 100), because repeated draws are drawn again. Esc is read every 100 rounds. The way of drawing was left as it is.
- The page Many now keeps its picture in G2, which this program did not use before (TippettLab does the same). To be seen on a calculator.
