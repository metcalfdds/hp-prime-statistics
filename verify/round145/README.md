# Round 145: the icon on every page of the site, the Prime Loader v4c and the Data Loader v16 (29 December 2026)

## Why

Roger asked on 28 December 2026: "You made an icon for the Statisticles website shortcut for windows—is there one to make for Safari or Firefox or iOS or Mac or anything?" and then: "Of course, please add all the icons everywhere they are needed". The icon went onto statisticles.com the same evening, and Roger looked at it on his iPhone and on his iPad. This round puts it on the web pages of this repository, which had no icon: a browser showed its own blank sign in the page's tab, and a phone made a small picture of the page for its Home Screen.

The icon and its files are in [`icons/`](../../icons/README.md). They come into the repository with this round.

## What was done

All 25 web pages have the icon now.

| Pages | How the icon gets there |
|---|---|
| The front page, and the 17 web pages of the Math Labs and of CipherLab | They are written by hand. Three lines were put after the title of each: the 32-pixel picture for a browser's tab, the 192-pixel picture for the Home screen of an Android phone, and the 180-pixel picture for the Home Screen of an iPhone or iPad. Nothing else in them changed, but for one comment of the front page, which names the tool that writes two other pages by its new name. |
| The Prime Loader, now v4c, and the Data Loader, now v16 | Each is built by a script. The build writes the 32-pixel picture into the page itself, because a student may download the page and open it with nothing beside it. One more line names the 180-pixel picture. |
| The three fixed addresses (`prime-loader/`, `data-loader/`, `starter-pack/`) | The first two are written by the builds of their pages, the third by `tools/make_pack_index_v2.py`. Each has the three lines. |
| The program index and the list of the Math Labs | Both are written by `tools/make_site_pages_v2.py`. Each has the three lines. |

**No program, no candidate and no starter pack changed.** There are 71 programs, in starter pack v57, as round 144 left them. No page says or does anything new. The two loader pages have new version names because a page that changes gets a new name.

## The order of the steps

1. `make_icons_on_pages.py` changed the pages that are written by hand, and wrote the new builds, templates, tests and tools from the ones before them. Every change is an exact replacement that is counted: when an old text does not stand as often as the script says, nothing is written.
2. The builds, in this order, because the Prime Loader names the Data Loader's page and the last tool reads the Prime Loader's catalog: `data-loader/build_page_v16.py`; `prime-loader/build_loader_v4c.py` with starter pack v57; `tools/make_pack_index_v2.py`; `tools/make_site_pages_v2.py`.
3. The older files of each pair were removed. Git keeps them.
4. The checks below, and then `make_docs.py`, which changed the documents.

## The results

| Check | Result | Saved output |
|---|---|---|
| Every page in Chromium, served as GitHub Pages serves it: each picture that a page names is drawn, at the size its line gives; the page opens with no error; and each of the 18 pages written by hand is, without its three lines, the page of before, character for character (the tool's new name aside) (`icons_check.js`) | 69 PASS, 0 FAIL | `icons_check_output.txt` |
| The built pages against the ones before them: the same catalog, the same 85 embedded files, byte for byte, and the same text but for the icon lines and the names of pages and tools (`compare_pages.py`) | 10 PASS, 0 FAIL | `compare_pages_output.txt` |
| The Prime Loader's page (`prime-loader/tests/test_loader_v4c.js`; three new checks for the icon) | 203 PASS, 0 FAIL | `test_loader_v4c_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder, and its page (`page_check_v16.js`; three new checks for the icon) | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v16_output.txt` |
| Both loader pages against WCAG 2.1 AA (`tools/pages_a11y_v1.js`) | 32 PASS, 0 FAIL | `pages_a11y_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_v3_output.txt` |

The saved tests of the programs (`verify/standard/run_all.py`) were not run again, because no program changed and none of those tests reads a web page. Nothing was loaded on the Virtual Calculator, because the pages carry the same files as before.

**Not checked: none of these pages has been opened on an iPhone, an iPad, an Android phone or a Mac since it got the icon.** What was seen on Roger's iPhone and iPad is the icon of statisticles.com, whose pictures are the same files.
