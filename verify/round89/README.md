# Round 89 (15 December 2026): a fixed address for the newest starter pack, for Statisticles.com/download

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

At 09:55 on 15 December 2026 Roger wrote: "I'm wondering about telling them to use GitHub--I don't think they will do so---I think we need to concentrate on letting them download the programs from Statisticles.com and list GitHub as a backup and the site that programmers will probably like better".

So the book (Draft 201 v7) now sends students to **Statisticles.com/download**, a page with three buttons, **Open the Prime Loader**, **Open the Data Loader** and **Download the starter pack**, and names this repository once, at the end of its Appendix A, as the backup and the place for programmers. The page is written as a block of HTML for the website's builder, who puts it into Linkably (it is kept in the book's repository, `editorial/restart_d150/website/Statisticles_com_download_page_v1.html`, because the website is not in this repository). Its buttons open fixed addresses on this repository's web pages, so that the page never needs to change when a program is improved:

- `https://metcalfdds.github.io/hp-prime-statistics/prime-loader/` and `.../data-loader/`, whose `index.html`, written by each page's build, already sent the browser on to the current page;
- `https://metcalfdds.github.io/hp-prime-statistics/starter-pack/`, which is new in this round. The starter pack had no fixed address, because its file's name carries its version (`HP_Prime_Statistics_Starter_Pack_v42.zip`). `tools/make_pack_index_v1.py` writes `starter-pack/index.html`, which sends the browser on to the one pack in `starter-pack/` (a refresh in the page's head, so that it works with no script), and says in a sentence that the download should start by itself, with the pack's name as a link and a link to the Prime Loader.

`tools/current_check_v2.py` is `current_check_v1.py` with one more check, C6: `starter-pack/index.html` sends the browser to the pack that C2 finds, and names no other. So a pack that is made again without its address written again fails the check that every pull request that changes `programs/` must pass.

## The files

| File | What it is |
|---|---|
| `../../tools/make_pack_index_v1.py` | writes `starter-pack/index.html` from the one pack in `starter-pack/`; it stops unless there is exactly one |
| `../../tools/current_check_v2.py` | the check that what a student gets is the newest version, with C6 for the pack's fixed address |
| `current_check_test_v2.py`, `current_check_test_v2_output.txt` | round 23's test of the check, made for v2: a copy of the repository is broken in one way at a time, and each case looks for the FAIL in the check that should see it; T11 and T12 are C6's (the address names an older pack; the address is not there), and the programs that the cases change are found by their names of today (AnovaLab_beta_ver02, where round 23's test named AnovaLab_beta_ver01): 13 cases, 0 failed |
| `pack_index_test.js`, `pack_index_test_output.txt` | the address in Chromium, served the way GitHub Pages serves the folder: opening it downloads the pack by itself, with nothing clicked, and the file is the pack, byte for byte; and without the refresh, the page still links the pack by its name and the Prime Loader by its folder: 6 PASS, 0 FAIL |
| `current_check_output.txt` | the check v2 on the repository: 0 failed |
| `make_docs_r89.py` | the documents: CLAUDE.md, the front README, `verify/README.md` and the dated record of tests |

## Not yet tried

- The address on the real site: GitHub Pages publishes `main`, so `.../starter-pack/` works once the pull request of 15 December 2026 is merged. After the merge, open https://metcalfdds.github.io/hp-prime-statistics/starter-pack/ and see that the newest pack downloads.
- Statisticles.com/download itself, which waits for the website's builder.
- The starter pack's own builder (`tools/make_starter_pack_v9.py`) does not write the address; it is written by its own tool after each pack, and C6 fails when that step is left out. Folding it into the builder can wait for the builder's next version.
