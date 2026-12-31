# Round 151: one disclaimer everywhere (30 December 2026)

## Why

Roger asked on 30 December 2026, "whats our HP disclaimer?". The books, the website, and the pages here each said it in a different way, and most of them did not name Royal Consumer Information Products, which sells HP's calculators in the Americas under a license, or Moravia Consulting, which sells them in the other markets. He read one wording for all of them, and said: "Your wording is great—please use this disclaimer throughout all", and "Yes, everywhere".

## The wording

It is in `tools/disclaimer_v1.txt`. Only the first words change with the place.

> This page, our books, and our *Statisticles* are independent works. HP Inc. (formerly Hewlett-Packard Company), Royal Consumer Information Products, Inc., Moravia Consulting spol. s r.o., NumWorks, their affiliates and licensees, and textbook authors and publishers have no affiliation with these works and do not sponsor or endorse them. HP, Hewlett-Packard, and HP Prime are trademarks of HP Development Company, L.P. NumWorks, SPSS, R, Excel, and other product names belong to their respective owners. We use them only to identify the products.

## What was done

| Where | How |
|---|---|
| The front page, the five pages of CipherLab, and the twelve of the Math Labs | The paragraph stands at the foot of each page. The CipherLab pages and LogicLab's had no foot, so they have one now. |
| The program index and the list of the Math Labs | `tools/make_site_pages_v5.py` writes it. |
| The Prime Loader, now v4g, and the Data Loader, now v19 | The paragraph is in their templates. A page that changes gets a new name. |
| The directions of the Beta Bundle, now number 7 | It takes the place of the sentence "Not affiliated with or endorsed by HP Inc., its calculator licensees, or NumWorks." |
| `README.md` and `other-calculators/README.md` | "This repository, our books, and our *Statisticles* are independent works. ..." |

**No program, no candidate, and no starter pack changed**, and nothing that a page does changed. Each program keeps its own line, "Teaching aid only. Not validated for clinical, forensic, or legal use."

The books, the slides, and the handouts got the same paragraph the same evening. They are not in this repository.

## The results

| Check | Result | Saved output |
|---|---|---|
| The paragraph stands once, word for word, on each of the 22 pages that stay open, in the two READMEs, and in the bundle's directions (`tools/disclaimer_check_v1.py`) | 25 PASS, 0 FAIL | `disclaimer_check_output.txt` |
| The new pages are the old ones but for the paragraph and the names of files, and the Loader's 85 embedded files are the same, byte for byte (`compare_pages.py`) | 9 PASS, 0 FAIL | `compare_pages_output.txt` |
| Every page in Chromium: the icon, Back, and Home, no error, and the pages written by hand against the ones before (`icons_check.js`) | 115 PASS, 0 FAIL | `icons_check_output.txt` |
| The Prime Loader's page (`test_loader_v4g.js`) | 203 PASS, 0 FAIL | `test_loader_v4g_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | 95 PASS, 0 FAIL | `usbtest_output.txt` |
| The Data Loader's encoder and page | 34 PASS, 0 FAIL; 53 PASS, 0 FAIL | `test_core_v2_output.txt`, `page_check_v19_output.txt` |
| Both loader pages against WCAG 2.1 AA | 32 PASS, 0 FAIL | `pages_a11y_v1_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 7 (`tools/make_beta_bundle_v4.py --check`) | 119 files, 0 wrong | `beta_bundle_check_output.txt` |
| The serial comma, and no exact number of our programs | 0 new; 0 found | `oxford_comma_output.txt`, `count_words_output.txt` |

The saved tests of the programs were not run again, because no program changed. Seven of the pages were looked at in Chromium at 1280 and at 390 pixels. **None was opened on an iPhone, an iPad, or an Android phone, and the Prime Loader v4g was not tried on a real calculator's cable.**
