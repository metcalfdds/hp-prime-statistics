# Round 147: Beta Bundle 3, everything a student downloads in one zip (29 December 2026)

## Why

Roger, 29 December 2026: "just increment each time for a new bundle...next up would be Beta Bundle 3...and the bundle should contain EVERYTHING a student needs to download". Work on the programs has been paused since that morning, so he was asked, and he answered: "yes please build Beta Bundle 3 now, that type of thing would be an exception to the temporary freeze".

Until now a student had to fetch the starter pack, the Math Labs, CipherLab, the games and the other calculators' programs from different places. Beta Bundles 1 and 2 were only names for a pair: pack v57 with Prime Loader v4b, and pack v58 with Prime Loader v4d.

## What was done

1. **`beta-bundle/Statisticles_Beta_Bundle_3.zip`**: 119 files, 7.6 MB. It holds the 71 *Statisticles*, the 12 Math Labs, the 5 parts of CipherLab, the 6 showcase programs, Sudoku, Roulette, Blackjack, Keno and RetroRPN (99 HP Prime programs), the practice data set, the Prime Loader, the Data Loader, the six HP 50g programs, the seven NumWorks files, the licence, and `START_HERE.html`, one page of directions. `beta-bundle/README.md` says what is in each folder and what was left out.
2. **`tools/make_beta_bundle_v1.py`** makes it from the files that are already in the repository. `--check` compares every file with its source.
3. **A fixed address**, `.../beta-bundle/`, that always gives the newest bundle.
4. `README.md`, `START_HERE.md`, the site's front page, `CLAUDE.md` and `tools/README.md` name the bundle.

Nothing in `programs/`, `candidates/`, `starter-pack/`, `prime-loader/` or `data-loader/` was changed. The download page of the website still gives the starter pack.

## What was checked

| Check | Result |
|---|---|
| Building twice gives the same zip, byte for byte | Yes |
| `make_beta_bundle_v1.py --check`: every file against its source | 119 files, 0 wrong |
| Unzipped by Windows itself, from a zip marked as a web download | 119 files; the longest path inside the folder is 63 characters |
| The directions page, opened from the folder with no internet (`start_here_check.js`) | 11 PASS: no error, axe's WCAG A and AA rules in light and dark, every link to a file, a mark at every Tab stop, nothing off the side and no word alone on a last line at 96 widths from 320 to 1460 pixels |
| The Loader pages, opened from the folder with no internet (`loaders_from_folder.js`) | 4 PASS: all 71 programs, then the Math Labs and Sudoku, into a stand-in for the calculator's folder, each byte for byte; GaltonBoard to the pretend calculator by cable; the Data Loader's example into `M1.hpmat` |
| All 99 programs and the data set together on two clean Virtual Calculators (2.4.2) | All there. GaltonBoard, DataLoad, Roulette, Sudoku, EuclidLab, CipherLab1, the six showcase programs and RetroRPN were run, and each started with no Check and no Syntax Error (`calculator/`) |
| Routine names in common, all 99 programs (`tools/fleet_names_v2.py`) | 6,928 names; two are in two programs, as below |

**Two names in two programs.** TippettLab beta ver07 and TwinPrimeLab 1.05 both have routines called `tpFrHelp` and `tpFrNote` (the Prime does not tell capitals from small letters). Both programs were put on two clean calculators, and Help was opened in both orders, and in TippettLab once more after a Check of TwinPrimeLab. Each time the program showed its own Help (`calculator/same_names_*.png`). (TwinPrimeLab after a Check of TippettLab was not seen: the list of keys lost its place there.) So no harm was seen, and nothing was changed. The next version of either program should rename them.

**Not checked:** a real HP Prime by cable from the unzipped folder, a Mac, and the browser's own folder window, which the test stands in for. In Chromium the page has the same access from a folder as from the web: the window for choosing a folder and the one for choosing a calculator both open.
