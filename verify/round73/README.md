# Round 73: TTestLabG in Sample 5 (9 December 2026, morning)

The book's Chapter I.15 has the student run Welch's *t*-test in TTestLabG ("3. Welch's *t*-test (TTestLabG, Chapter 11) on the same two lists tells a very different story ...", `part1/ch15_integrated_reading_draft_v4.md`, line 436, in the book's reading pin v20). TTestLabG came only with Sample 4 (Chapters 10–12), so a student who had loaded Sample 5 for Chapters 13–15 onto a real HP Prime did not have it. The check of the book against the main set after round 72 found it (`editorial/integration/Claude_catalog_and_Samples_check_2026-12-09_v1.md` in the book's private repository, section 3). Asked whether adding it to Sample 5 had a downside, and told that Sample 5 would grow from 978,835 to 1,090,166 characters, under the hard limit of 1,500,000, Roger chose to add it (9 December 2026, 09:50: "I agree, please add it, good job").

## What the round made

| File | What it is |
|---|---|
| `make_v3b.py` | The Prime Loader v3b (`prime-loader/build_loader_v3b.py`, `loader_template_v3b.html`, `tests/test_loader_v3b.js`) from v3a's, by exact replacements: TTestLabG joins the build's `CHAPTERS` for Chapter 15; the template gains only a first comment; the test takes the page's new name and TTestLabG's tag, "Ch. 9, 11, 15". |
| `build_loader_v3b_output.txt` | The build: 64 of 64 files checked, and Sample 5, Chapters 13–15, nine programs, 1,090,166 characters by cable. |
| `make_docs_r73.py` | The documents that name the Loader's version or Sample 5: the front `README.md`, `CLAUDE.md`, `prime-loader/README.md`, `docs/test-status.md` and `verify/README.md`. |
| `pages_a11y_r73_output.txt`, `data_loader_page_check_v9_output.txt`, `current_check_output.txt` | The two pages' checks with the new page, and the check that what a student would get is the newest version of everything. |

No program, no starter pack and no cable code changed. The book's table of the *Statisticles* is to add I.15 to TTestLabG's row ("In this book": I.9; I.11; I.15), which ChatGPT carries into the book, so that the book's table and the Loader agree again.

## The checks

- **The Prime Loader v3b:** `tests/test_loader_v3b.js`, **190 PASS, 0 FAIL** (`prime-loader/tests/test_loader_v3b_output.txt`), on the first run; the page is v3a's byte for byte but for its first comment and its catalog.
- **The two pages:** `tools/pages_a11y_v1.js` 32 PASS, 0 FAIL; the Data Loader's `tests/page_check_v9.js` 50 PASS, 0 FAIL; `tools/current_check_v1.py` 0 failed.
- The cable's own test (`prime-loader/usb/tests/test_usb_core_v3d.js`) did not run again, because neither the cable's code nor any program changed.

## Not yet seen on a calculator

Sample 5 as v3b makes it, by the cable or by the Kit.
