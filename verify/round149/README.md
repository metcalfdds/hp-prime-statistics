# Round 149 (29 December 2026, night): no page says exactly how many programs we have

Roger, 10:41 PM: "there's several places on the website and book and PPTX and all over where we cite the number of our programs and that seems to be pretty fluid—maybe we need to rethink quoting the exact number". And at 10:46 PM: "Yes publish and take the exact number out".

On that evening the website said 71, the draft of Volume V said 65, the draft of Volume I and a chapter for Volume IV said 64, and a talk for programmers said 31. Each number was right on the day it was written.

**No program changed**, and no file that goes onto a calculator changed.

## The wording

- Where the size of the collection matters: "dozens of programs".
- Everywhere else: "all of our *Statisticles*", or "our *Statisticles*".
- An exact number stays in a dated record of what was true that day (a round's README, a change note, a list of tests). It also stays where a page counts for itself when it is built and shows the list beside the number: the Prime Loader's "Population", and the volumes in the Beta Bundle's directions.

## What changed

1. The front `README.md`, `START_HERE.md`, the site's front page, the program index (now "The Statistics Programs"), the list of the Math Labs, and the pages of `starter-pack/`, `beta-bundle/`, `prime-loader/` and `extras/`.
2. Three tools that write some of those pages, each under its next number: `tools/make_site_pages_v3.py`, `tools/make_starter_pack_v11.py` and `tools/make_beta_bundle_v2.py`, with `tools/beta_bundle_start_here_v2.html`.
3. **Beta Bundle 5.** Its 118 files are Beta Bundle 4's, and its page of directions no longer has the number in four places.
4. `docs/ppl-rules-for-any-assistant.md`: its first paragraph said that the example program is version 3, and it has been version 4 since round 148.
5. `CLAUDE.md`: the rule, under Conventions, and the check, under The checks.

**One place is left.** The file `READ_ME_FIRST.txt` inside starter pack v59 still says that Sudoku "is not one of the 71 Statisticles", because a pack gets a new number when anything in it changes, and the Prime Loader is built from the pack. The next pack is built by v11 of its tool, which leaves the number out.

## The checks

| Check | Result | File |
|---|---|---|
| `count_words.py`: the 23 pages that a reader opens | 0 exact numbers; 20 in the pages as they were | `count_words_output.txt` |
| `tools/make_beta_bundle_v2.py --check` | 119 files compared with their sources, 0 wrong | `beta_bundle_check_output.txt` |
| `tools/current_check_v3.py` | 0 failed | `current_check_output.txt` |
| `make_round149.py`, run on a clean copy of main | gives the files of this round | |
| `tools/make_starter_pack_v11.py`, run in a copy of the repository | builds a pack; neither of its texts has the number | |
| The front page, the program index and the bundle's directions, in Chromium at 390 and 1,100 pixels | no page is wider than its window | |

`verify/round148/icons_check.js` compares the front page with the page of round 147, character for character, so that one of its 71 checks now fails; the others pass.
