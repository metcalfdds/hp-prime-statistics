#!/usr/bin/env python3
"""make_docs.py -- round 145 (29 Dec 2026): the documents that name the Prime Loader, the Data Loader or the two tools that
write pages, by exact replacements (each old text must stand exactly as often as this script says, or nothing is written).
Run once, after every test of the round: it reads the counts from their saved outputs and stops at a failed check."""
import io, os, re, sys
os.chdir(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')))
R = 'verify/round145/'


def passes(name):
    m = re.search(r'^(\d+) PASS, (\d+) FAIL', io.open(R + name, encoding='utf-8').read(), re.M)
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s has failed checks or no count' % name)
    return int(m.group(1))


LOADER, CABLE, PAGE, CORE, A11Y, ICONS, SAME = (passes(n) for n in ('test_loader_v4c_output.txt', 'usbtest_output.txt', 'page_check_v16_output.txt',
                                                'test_core_v2_output.txt', 'pages_a11y_output.txt', 'icons_check_output.txt', 'compare_pages_output.txt'))
if '0 failed' not in io.open(R + 'current_check_v3_output.txt', encoding='utf-8').read():
    sys.exit('make_docs: current_check_v3 has failed checks')
SAID = ('Roger, 28 December 2026, after he had asked whether there is an icon "to make for Safari or Firefox or iOS or Mac or anything": "Of '
        'course, please add all the icons everywhere they are needed"')
V4B_HEAD = '### What v4b changes (28 December 2026, late night): DisparityLab out again, 71 in all\n'
V4C = ('### What v4c changes (29 December 2026): the icon\n\n'
       'v4c is v4b\'s page with the icon of the *Statisticles* ([icons/](../icons/README.md)), built from the same starter pack, v57 '
       '([round 145](../verify/round145/README.md); ' + SAID + '). A browser shows the icon in the page\'s tab and beside its bookmark. The '
       '32-pixel picture is written into the page itself, because a student may download the page and open it with nothing beside it. One more '
       'line names `../icons/apple-touch-icon.png`, which an iPhone or iPad asks for when the page is added to the Home Screen; the downloaded '
       'copy has no such file beside it, and the page works the same without it. Nothing that the page says or does changed: its catalog is '
       'v4b\'s, and its 85 embedded files are v4b\'s, byte for byte (`verify/round145/compare_pages.py`). `tests/test_loader_v4c.js`: %d PASS, '
       '0 FAIL, three of them for the icon; the cable\'s test: %d PASS, 0 FAIL. **Not opened on a phone or a tablet, and not tried on a real '
       'calculator\'s cable.**\n\n' % (LOADER, CABLE))
TOP = '**DisparityLab back to the candidates: 71 programs, starter pack v57 and the Prime Loader v4b** '
ENTRY = ('**The icon on every page of the site: the Prime Loader v4c and the Data Loader v16** (29 December 2026, round 145; `verify/round145/`, '
         'whose README is the round\'s account). ' + SAID + '. All 25 web pages of this repository have the icon now: the front page, the two '
         'loader pages, the three fixed addresses, the program index, the list of the Math Labs, and the 17 web pages of the Math Labs and of '
         'CipherLab. No program, candidate or starter pack changed, and no page says or does anything new. `icons_check.js` opens every page in '
         'Chromium and draws each picture that it names: %d PASS, 0 FAIL. `compare_pages.py` compares the new pages with the old ones: %d PASS, '
         '0 FAIL. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d and page %d; the accessibility check %d; '
         '`current_check_v3.py` 0 failed. Not opened on a phone or a tablet.\n\n' % (ICONS, SAME, LOADER, CABLE, CORE, PAGE, A11Y))
FOLDER144 = '**`round144/`** (28 December 2026, late night): DisparityLab back to the candidates.'
FOLDER145 = ('**`round145/`** (29 December 2026): the icon on every page of the site. The script that put the icon lines into the pages and into '
             'the scripts and tools that write pages (`make_icons_on_pages.py`); the check that opens all 25 pages (`icons_check.js`); the '
             'comparison of the new pages with the old ones (`compare_pages.py`); the script that changed the documents; and the saved outputs.')
P, D, C, V = 'prime-loader/README.md', 'data-loader/README.md', 'CLAUDE.md', 'verify/README.md'
EDITS = [
    ('README.md', 'Website pages, written by `tools/make_site_pages_v1.py` |\n',
     'Website pages, written by `tools/make_site_pages_v2.py` |\n| [icons/](icons/) | The *Statisticles* icon, in the sizes that browsers, phones and tablets ask for |\n', 1),
    (C, '(`prime-loader/`, v4b since 28 Dec 2026, late night, which is v4a\'s page built',
     '(`prime-loader/`, v4c since 29 Dec 2026, which is v4b\'s page with the icon of the *Statisticles* in the browser\'s tab (round 145); v4b, of 28 Dec 2026, late night, was v4a\'s page built', 1),
    (C, 'edit `page_template_v15.html` or `dl_core_v2.js`', 'edit `page_template_v16.html` or `dl_core_v2.js`', 1),
    (C, 'and `node tests/page_check_v15.js` (the page in Chromium; Playwright)', 'and `node tests/page_check_v16.js` (the page in Chromium; Playwright)', 1),
    (C, 'which `build_page_v15.py` reads from `programs/`', 'which `build_page_v16.py` reads from `programs/`', 1),
    (C, 'and `tests/page_check_v15.js` reads the current Prime Loader', 'and `tests/page_check_v16.js` reads the current Prime Loader', 1),
    (C, 'write the pack\'s fixed address again (`python3 tools/make_pack_index_v1.py`, since round 89)', 'write the pack\'s fixed address again (`python3 tools/make_pack_index_v2.py`, since round 89)', 1),
    (C, '`starter-pack/index.html`, written by `tools/make_pack_index_v1.py`, sends the browser on to the newest pack', '`starter-pack/index.html`, written by `tools/make_pack_index_v2.py`, sends the browser on to the newest pack', 1),
    (C, 'A pack that lags `programs/` gives students old versions.\n',
     'A pack that lags `programs/` gives students old versions. **Every page carries the icon of the *Statisticles*** (`icons/`; round 145, 29 Dec 2026): '
     'three lines after its `<title>` name `favicon-32.png`, `android-icon-192.png` and `apple-touch-icon.png`; the Prime Loader and the Data Loader, which '
     'must work as one downloaded file, have the 32-pixel picture written into the page and one line for `apple-touch-icon.png`. A new page gets the same '
     'lines, and `node verify/round145/icons_check.js` (its next version, when the number of pages changes) opens every page and draws each picture.\n', 1),
    (P, 'The page is one file, `PrimeLoader_v4b.html`, and', 'The page is one file, `PrimeLoader_v4c.html`, and', 1),
    (P, V4B_HEAD, V4C + V4B_HEAD, 1),
    (P, '| `PrimeLoader_v4b.html` | The page, built:', '| `PrimeLoader_v4c.html` | The page, built:', 1),
    (P, '| `loader_template_v4b.html` | The page\'s source, with slots for the three cores, the catalog, the files and', '| `loader_template_v4c.html` | The page\'s source, with slots for the icon, the three cores, the catalog, the files and', 1),
    (P, '| `build_loader_v4b.py` | `python3 build_loader_v4b.py ', '| `build_loader_v4c.py` | `python3 build_loader_v4c.py ', 1),
    (P, '| `tests/test_loader_v4b.js` | The Chromium test: `node tests/test_loader_v4b.js PrimeLoader_v4b.html ', '| `tests/test_loader_v4c.js` | The Chromium test: `node tests/test_loader_v4c.js PrimeLoader_v4c.html ', 1),
    (D, 'Or download `DataLoader_v15.html` (on GitHub:', 'Or download `DataLoader_v16.html` (on GitHub:', 1),
    (D, '**25 December 2026, v15: DataLoad beta ver07 (round 141).**',
     '**29 December 2026, v16: the icon (round 145).** The page has the icon of the *Statisticles* ([icons/](../icons/README.md)), so a browser shows it in the '
     'page\'s tab and beside its bookmark. The 32-pixel picture is written into the page, because the page must also work as one downloaded file, and one more line '
     'names the picture for the Home Screen of an iPhone or iPad. Nothing the page says, computes or writes has changed (`verify/round145/compare_pages.py`). '
     '`tests/page_check_v16.js`: %d PASS, 0 FAIL, three of them for the icon; `tests/test_core_v2.js`: %d PASS, 0 FAIL ([round 145](../verify/round145/README.md)). '
     'Not opened on a phone or a tablet.\n\n'
     '**25 December 2026, v15: DataLoad beta ver07 (round 141).**' % (PAGE, CORE), 1),
    (D, '| `DataLoader_v15.html` | The page, built;', '| `DataLoader_v16.html` | The page, built;', 1),
    (D, '| `page_template_v15.html` | The page\'s source, with slots for the encoder,', '| `page_template_v16.html` | The page\'s source, with slots for the icon, the encoder,', 1),
    (D, '| `build_page_v15.py` | Puts the template, the encoder, `examples/rossi.csv` and DataLoad\'s labeled name (read from `programs/`) together into `DataLoader_v15.html`,',
     '| `build_page_v16.py` | Puts the template, the icon, the encoder, `examples/rossi.csv` and DataLoad\'s labeled name (read from `programs/`) together into `DataLoader_v16.html`,', 1),
    (D, '| `tests/page_check_v15.js` |', '| `tests/page_check_v16.js` |', 1),
    ('docs/programmer-notes/TestingTools.md', '(`prime-loader/tests/test_loader_v4b.js`)', '(`prime-loader/tests/test_loader_v4c.js`)', 1),
    ('tools/current_check_v3.py', 'tools/make_pack_index_v1.py', 'tools/make_pack_index_v2.py', 2),
    (V, TOP, ENTRY + TOP, 1),
    ('icons/README.md', 'were done with Claude Fable 5.2 (Anthropic) in December 2026.*', 'were done with Claude Fable 5.2 and Claude Opus 5.6 (Anthropic) in December 2026.*', 1),
    ('icons/README.md', '- **The pages of this repository** (the front page, the Prime Loader, the Data Loader and the starter-pack address): not yet. They are built by scripts and have '
     'tests of their own, so the icon lines go in with a round that builds those pages.\n',
     '- **The 25 web pages of this repository** (since 29 December 2026, [round 145](../verify/round145/README.md)): three lines after the title of each page name `favicon-32.png`, '
     '`android-icon-192.png` and `apple-touch-icon.png` in this folder. The Prime Loader and the Data Loader have the 32-pixel picture written into the page itself, because each must also '
     'work as one downloaded file, and name only `apple-touch-icon.png` here. When a picture here changes, build those two pages again.\n', 1),
    ('icons/README.md', 'Not checked: no file here has been seen on a real Android phone or Mac yet.',
     'Checked in Chromium on 29 December 2026: `verify/round145/icons_check.js` opened all 25 web pages of this repository and drew each picture that they name at the size its line gives. '
     'Not checked: no file here has been seen on a real Android phone or Mac yet, and the pages of this repository have not been opened on a phone or a tablet since they got the icon.', 1),
]
done = {}


def load(p):
    if p not in done:
        done[p] = io.open(p, encoding='utf-8', newline='').read()
    return done[p].replace('\r\n', '\n'), '\r\n' in done[p]


for p, old, new, n in EDITS:
    s, crlf = load(p)
    k = s.count(old)
    if k != n:
        sys.exit('make_docs: %s: the old text stands %d times, not %d: %r' % (p, k, n, old[:100]))
    s = s.replace(old, new)
    done[p] = s.replace('\n', '\r\n') if crlf else s
s, crlf = load(V)
rows = s.split('\n')
at = [i for i, l in enumerate(rows) if l.startswith(FOLDER144)]
if len(at) != 1:
    sys.exit('make_docs: verify/README.md: %d lines begin as round 144\'s folder line does' % len(at))
rows[at[0] + 1:at[0] + 1] = ['', FOLDER145]
s = '\n'.join(rows)
done[V] = s.replace('\n', '\r\n') if crlf else s
if '--try' in sys.argv:
    sys.exit(print('every old text stands as often as it should:', len(EDITS), 'edits in', len(done), 'files'))
for p, s in done.items():
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', p)
