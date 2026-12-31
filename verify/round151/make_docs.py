#!/usr/bin/env python3
"""make_docs.py -- round 151 (30 Dec 2026): the documents that name the two Loader pages, the bundle, or the tools, by exact replacements (each old
text must stand exactly as often as this script says, or nothing is written), and the entries of the READMEs.  Every number is read from the saved
outputs of this folder, and a failed check stops the script.   python3 verify/round151/make_docs.py     Run once, after every test of the round."""
import io, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); R = 'verify/round151/'
read = lambda p: io.open(p, encoding='utf-8', newline='').read()


def tally(p):
    m = re.findall(r'^(\d+) PASS, (\d+) FAIL', read(R + p), re.M)
    if not m or m[-1][1] != '0': sys.exit('make_docs: %s has failed checks or no count' % p)
    return int(m[-1][0])


LOADER, CABLE, A11Y, DATA, CORE, ICONS, COMPARE, SAME = (tally(f) for f in ('test_loader_v4g_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v19_output.txt', 'test_core_v2_output.txt',
                                                                            'icons_check_output.txt', 'compare_pages_output.txt', 'disclaimer_check_output.txt'))
for f, want in (('current_check_output.txt', '0 failed'), ('oxford_comma_output.txt', ': 0 new'), ('count_words_output.txt', ' 0 '), ('beta_bundle_check_output.txt', '0 wrong')):
    if want not in read(R + f): sys.exit('make_docs: %s does not hold %r' % (f, want))
P = lambda n: '%d PASS, 0 FAIL' % n
SAID = 'Roger, 30 December 2026: "Your wording is great—please use this disclaimer throughout all", and "Yes, everywhere"'
K, L, D, V, T = 'CLAUDE.md', 'prime-loader/README.md', 'data-loader/README.md', 'verify/README.md', 'tools/README.md'
F_HEAD, D_HEAD, V_HEAD = '### What v4f changes (30 December 2026): the serial comma, and Back and Home\n', '**30 December 2026, v18: the serial comma, Back and Home, and DataLoad beta ver09 (round 150).**', '**The serial comma: 97 programs, starter pack v60, the Prime Loader v4f,'
RULE = ('- **One disclaimer, word for word, everywhere** (30 December 2026, round 151; ' + SAID + '). The wording is in `tools/disclaimer_v1.txt`: our works are independent, and HP Inc., Royal, Moravia, NumWorks, and the authors and publishers of textbooks do not sponsor or endorse them. Only its first words change with the place: "This page, our books, and our *Statisticles*" on a web page, '
        '"This repository, ..." in a README, "This bundle, ..." in the directions of the Beta Bundle; the books, the website, the slides, and the handouts have the same paragraph with first words of their own. A new web page gets it, and `python3 tools/disclaimer_check_v1.py` must end with 0 FAIL. "Teaching aid only. Not validated for clinical, forensic, or legal use." is a different line, and it stays where it is.\n')
EDITS = [
    (K, '`python3 tools/make_beta_bundle_v3.py N "D Month YYYY"`', '`python3 tools/make_beta_bundle_v4.py N "D Month YYYY"`', 1), (K, '`tools/beta_bundle_start_here_v3.html`', '`tools/beta_bundle_start_here_v4.html`', 1),
    (K, 'and 6 (round 150) holds pack v60, the Loader v4f, and the Data Loader v18.', '6 (round 150) holds pack v60, the Loader v4f, and the Data Loader v18, and 7 (round 151) holds the same pack with the Loader v4g and the Data Loader v19.', 1),
    (K, 'edit `page_template_v18.html` or', 'edit `page_template_v19.html` or', 1), (K, '`node tests/page_check_v18.js` (the page in Chromium; Playwright)', '`node tests/page_check_v19.js` (the page in Chromium; Playwright)', 1),
    (K, 'which `build_page_v18.py` reads from `programs/`', 'which `build_page_v19.py` reads from `programs/`', 1), (K, 'and `tests/page_check_v18.js` reads the current Prime Loader', 'and `tests/page_check_v19.js` reads the current Prime Loader', 1),
    (K, '(`prime-loader/`, v4f since 30 Dec 2026, which is v4e\'s page built from starter pack v60,', '(`prime-loader/`, v4g since 30 Dec 2026, which is v4f\'s page with the disclaimer of round 151 at its foot; v4f, of the same day, was v4e\'s page built from starter pack v60,', 1),
    (K, 'and `node verify/round150/icons_check.js` (its next version', 'and `node verify/round151/icons_check.js` (its next version', 1),
    (K, '- **A list of three or more things has a comma before its last "and" or "or"** (the serial comma,', RULE + '- **A list of three or more things has a comma before its last "and" or "or"** (the serial comma,', 1),
    ('README.md', 'written by `tools/make_site_pages_v4.py`', 'written by `tools/make_site_pages_v5.py`', 1),
    (L, 'The page is one file, `PrimeLoader_v4f.html`, and', 'The page is one file, `PrimeLoader_v4g.html`, and', 1),
    (L, F_HEAD, '### What v4g changes (30 December 2026): the disclaimer\n\nv4g is v4f\'s page, from the same starter pack v60, with a disclaimer at its foot: this page, our books, and our *Statisticles* are independent works, which HP Inc., Royal, Moravia, NumWorks, and the authors and publishers of textbooks do not sponsor or endorse ([round 151](../verify/round151/README.md); ' + SAID + '). '
     'Nothing that the page does changed, and its programs are v4f\'s, byte for byte. `tests/test_loader_v4g.js`: ' + P(LOADER) + '; the cable\'s test: ' + P(CABLE) + '. **Not tried on a real calculator\'s cable, and not opened on a phone or a tablet.**\n\n' + F_HEAD, 1),
    (L, '| `PrimeLoader_v4f.html` | The page, built: open this one.', '| `PrimeLoader_v4g.html` | The page, built: open this one.', 1), (L, '| `loader_template_v4f.html` | The page\'s source,', '| `loader_template_v4g.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4f.py` | `python3 build_loader_v4f.py ', '| `build_loader_v4g.py` | `python3 build_loader_v4g.py ', 1), (L, '| `tests/test_loader_v4f.js` | The Chromium test: `node tests/test_loader_v4f.js PrimeLoader_v4f.html', '| `tests/test_loader_v4g.js` | The Chromium test: `node tests/test_loader_v4g.js PrimeLoader_v4g.html', 1),
    (L, '`node tests/run_in_parts_v1.js tests/test_loader_v4f.js PrimeLoader_v4f.html', '`node tests/run_in_parts_v1.js tests/test_loader_v4g.js PrimeLoader_v4g.html', 1), (L, '203 for v4c to v4e, and 203 for v4f', '203 for v4c to v4f, and %d for v4g' % LOADER, 1),
    (D, 'Or download `DataLoader_v18.html` (on GitHub', 'Or download `DataLoader_v19.html` (on GitHub', 1), (D, '| `DataLoader_v18.html` | The page, built; open this one. |', '| `DataLoader_v19.html` | The page, built; open this one. |', 1),
    (D, '| `page_template_v18.html` |', '| `page_template_v19.html` |', 1), (D, '| `build_page_v18.py` |', '| `build_page_v19.py` |', 1), (D, 'together into `DataLoader_v18.html`,', 'together into `DataLoader_v19.html`,', 1), (D, '| `tests/page_check_v18.js` |', '| `tests/page_check_v19.js` |', 1),
    (D, D_HEAD, '**30 December 2026, v19: the disclaimer (round 151).** The foot of the page says that the page, our books, and our *Statisticles* are independent works, which HP Inc., Royal, Moravia, NumWorks, and the authors and publishers of textbooks do not sponsor or endorse. Nothing the page computes or writes has changed. `tests/page_check_v19.js`: ' + P(DATA) + '; `tests/test_core_v2.js`: ' + P(CORE) + '.\n\n' + D_HEAD, 1),
    (T, '| `make_beta_bundle_v3.py`, `beta_bundle_start_here_v3.html` | **The Beta Bundle**', '| `disclaimer_v1.txt`, `disclaimer_check_v1.py` | **The disclaimer** (30 December 2026, round 151): the wording that every page, README, book, slide deck, and handout has, and the check that it stands word for word on every web page of the site, in the two READMEs, and in the directions of the Beta Bundle. |\n| `make_beta_bundle_v4.py`, `beta_bundle_start_here_v4.html` | **The Beta Bundle**', 1),
    (T, 'v3, 30 December 2026, round 150, whose lists have the serial comma): everything', 'v3, 30 December 2026, round 150, whose lists have the serial comma; v4, the same day, round 151, with the disclaimer): everything', 1), (T, '`python3 tools/make_beta_bundle_v1.py 3 "29 December 2026"` makes it', '`python3 tools/make_beta_bundle_v4.py 7 "30 December 2026"` makes it', 1),
    ('docs/programmer-notes/TestingTools.md', '(`prime-loader/tests/test_loader_v4f.js`)', '(`prime-loader/tests/test_loader_v4g.js`)', 1),
    (V, V_HEAD, '**One disclaimer on every page: the Prime Loader v4g, the Data Loader v19, and Beta Bundle 7** (30 December 2026, round 151; `verify/round151/`, whose README is the round\'s account). ' + SAID + '. No program, candidate, or starter pack changed. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d and page %d; the accessibility check %d; the icon, Back, and Home %d; the new pages against the old ones %d; the disclaimer %d.\n\n' % (LOADER, CABLE, CORE, DATA, A11Y, ICONS, COMPARE, SAME) + V_HEAD, 1),
    (V, '**`round150/`** (30 December 2026):', '**`round151/`** (30 December 2026): one disclaimer on every page of the site. The script that put it in (`make_round151.py`), the checks of the pages (`icons_check.js`, `compare_pages.py`), the script that wrote the documents, and the saved outputs.\n\n**`round150/`** (30 December 2026):', 1)]
done = {}; bad = []
for p, a, b, n in EDITS:
    s = done.get(p) or read(p)
    if '\r\n' in s: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    if s.count(a) != n: bad.append('%s: stands %d times, not %d: %s' % (p, s.count(a), n, a[:100]))
    done[p] = s.replace(a, b)
README = '''# Round 151: one disclaimer everywhere (30 December 2026)

## Why

Roger asked on 30 December 2026, "whats our HP disclaimer?". The books, the website, and the pages here each said it in a different way, and most of them did not name Royal Consumer Information Products, which sells HP's calculators in the Americas under a license, or Moravia Consulting, which sells them in the other markets. He read one wording for all of them, and said: "Your wording is great—please use this disclaimer throughout all", and "Yes, everywhere".

## The wording

It is in `tools/disclaimer_v1.txt`. Only the first words change with the place.

> %s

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
| The paragraph stands once, word for word, on each of the 22 pages that stay open, in the two READMEs, and in the bundle's directions (`tools/disclaimer_check_v1.py`) | %s | `disclaimer_check_output.txt` |
| The new pages are the old ones but for the paragraph and the names of files, and the Loader's 85 embedded files are the same, byte for byte (`compare_pages.py`) | %s | `compare_pages_output.txt` |
| Every page in Chromium: the icon, Back, and Home, no error, and the pages written by hand against the ones before (`icons_check.js`) | %s | `icons_check_output.txt` |
| The Prime Loader's page (`test_loader_v4g.js`) | %s | `test_loader_v4g_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | %s | `usbtest_output.txt` |
| The Data Loader's encoder and page | %s; %s | `test_core_v2_output.txt`, `page_check_v19_output.txt` |
| Both loader pages against WCAG 2.1 AA | %s | `pages_a11y_v1_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 7 (`tools/make_beta_bundle_v4.py --check`) | 119 files, 0 wrong | `beta_bundle_check_output.txt` |
| The serial comma, and no exact number of our programs | 0 new; 0 found | `oxford_comma_output.txt`, `count_words_output.txt` |

The saved tests of the programs were not run again, because no program changed. Seven of the pages were looked at in Chromium at 1280 and at 390 pixels. **None was opened on an iPhone, an iPad, or an Android phone, and the Prime Loader v4g was not tried on a real calculator's cable.**
''' % (' '.join(read('tools/disclaimer_v1.txt').split()).replace('@@FIRST@@', 'This page, our books, and our *Statisticles*'), P(SAME), P(COMPARE), P(ICONS), P(LOADER), P(CABLE), P(CORE), P(DATA), P(A11Y))
if bad: sys.exit('make_docs: nothing written\n' + '\n'.join(bad))
for p, s in done.items(): io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(README); print('wrote', len(done) + 1, 'documents')
