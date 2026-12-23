# Round 128 (22 December 2026): the student downloads, built again from today's programs

Roger, 22 December 2026, in the evening: "Rebuild the downloads". The programs on main had moved on (rounds 105 to 126), and the files students download still held the versions of 21 December. **No program changed in this round.**

| Download | Before | Now |
|---|---|---|
| Starter pack | v47 | **v48**: the 64 programs and Sudoku, all 65 in a newer version (`docs/changes/StarterPack_v48_NOTES.md` lists them) |
| Prime Loader | v3r | **v3s**: the same 65 and the twelve Math Labs; ten Samples (below) |
| Math Labs' zip | versions of 21 December | CollatzLab, PvsNPLab and RiemannLab 1.01; EuclidLab, GoldbachLab and PiDigitsLab 1.02; FirstDigitLab, LogicLab, PerfectNumberLab, PrimeRaceLab and TwinPrimeLab 1.03; **PrimeSpiralLab 1.04** |
| CipherLab's zip | versions of 21 December | Part 1 1.04, Part 2 1.06, Part 3 1.03, Part 4 1.04, Part 5 1.03 |
| Program index, Math Labs page | made from v3r | made from v3s |
| Data Loader | v11 | **v12**: it names DataLoad as the Program Catalog shows it, now `DataLoad_beta_ver04`; nothing else in it changed |

## The Virtual Calculator

Each of the 82 programs was Checked alone on a clean Virtual Calculator: **"No errors in the program", 82 of 82.** Nothing was run. The file each calculator wrote back is the one in the downloads. `vc/vc_record.txt` says how, gives each file's SHA-256, and tells of the 28 that had to be done twice because a calculator had opened another's folder. `vc/checks_82.png` shows the 82 screens. The checked files are not kept a second time here, as earlier rounds did: the pack and the two zips hold them, byte for byte.

## Ten Samples in the Prime Loader

A Sample may have 1,500,000 characters (Roger's limit for a G1). Volume III's fifteen programs have grown to 1,565,931, so `build_loader_v3s.py` stopped, as it should. Volume III is two Samples now (`LATER_SAMPLES`):

- **Sample 5, evidence and likelihood ratios** (768,730): DNAMixLR, GlassLab, IDLab, LineupLab, LRLab, NetLab, ProfileLab, TippettLab.
- **Sample 6, data, error rates, and risk** (797,201): BenfordLab, DrugSampLab, ErrorRate, MetaLab, RiskLab, SurvLab, TTestLab.

FDAES, FinanceLab, Volume IV and EpiStats are Samples 7, 8, 9 and 10; they were 6, 7, 8 and 9. Samples 1 to 4 have the programs they had. The largest is Sample 1, 1,362,225. **How Volume III is divided, and the two names, are this round's choice, for Roger to change if another suits the book better.**

## A load by the cable takes two or three minutes now

Before a part of the course goes on, the page takes the older copies of every program off, one name every 0.3 seconds, the pace both of Roger's calculators took in November. There were 22 names then; eight programs took 41 seconds on the G2 and 63 on the G1. With every new version a name is added, so there are about 345 now (207 in v3r), 104 seconds before the first program goes. The page counts them ("Making room on the calculator (12 of 345) ..."). Its sentence that a part of the course "takes a minute or so" was no longer true and says "two or three minutes". The test's own wait for a load ran out at two minutes for the same reason and is five now. 74 of the names are versions between v47's and v48's, which were on GitHub as text and in no download. Leaving them out would save about 22 seconds; that is a choice for a later round.

## Two smaller things in the page

It reads each Math Lab's version from the lab itself, where the build had a list to keep by hand; and its example of an old app folder is taken from folders only, because CentralLimit's list of older copies now has files in it too.

## Tests

| Test | Result |
|---|---|
| Every program in the five downloads against the repository's text (`compare_downloads.py`) | 8 PASS, 0 FAIL |
| The Prime Loader in Chromium (`prime-loader/tests/test_loader_v3s.js`) | 200 PASS, 0 FAIL |
| The cable's code with today's programs, against a pretend calculator (`prime-loader/usb/tests/test_usb_core_v3d.js`) | 95 PASS, 0 FAIL |
| The Data Loader's page (`data-loader/tests/page_check_v12.js`) and its core | 50 PASS, 0 FAIL; 34 PASS, 0 FAIL |
| Accessibility of the pages (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL |
| The repository's own check (`tools/current_check_v3.py`) | 0 failed |

The cable's test has new numbers where it counts the programs' characters and reports (`make_usbtest_r128.py`); with only the names changed it had 11 FAIL, all of them those counts or the waiting time that follows from them (`usbtest_before_output.txt`). The pretend calculator is not a calculator.

## Not done

- **Not tried on a real G1 or G2.** A first load by the cable of Sample 1, the largest, would be the one to try.
- **The website is not changed.** The download page of Statisticles.com names versions and is done again after this is merged.
- **The games and the showcase programs** (`extras/games/`, `extras/showcase/`) have newer texts than the checked zips beside them. They are in none of these five downloads.
- **Round 127**, small faults found in the check of all 91 programs, comes next and changes programs, so the downloads will be built once more after it.

## Files

`make_v3s.py`, `make_test_v3s.py`, `make_usbtest_r128.py`, `make_dl_v12.py` made the new pages' builds and tests from the last ones by exact replacements; `make_zips.py` wrote the two zips; `make_docs.py` changed the documents. Each `*_output.txt` is what the tool or the test of that name printed; folders outside the repository are left out of them.
