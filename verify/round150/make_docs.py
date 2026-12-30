#!/usr/bin/env python3
"""make_docs.py -- round 150 (30 Dec 2026): the documents that name the versions, the starter pack, the two Loader pages, or the rule of the serial
comma, by exact replacements (each old text must stand exactly as often as this script says, or nothing is written); the entries of the READMEs;
docs/changes/StarterPack_v60_NOTES.md; and the results in this folder's README.md. Every number is read from the saved outputs of this folder, and a
failed check stops the script.   python3 verify/round150/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
Run once, after every test of the round. The books and the website are not touched here."""
import hashlib, io, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
R = 'verify/round150/'; DRY = '--dry' in sys.argv; PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip'
c = lambda n: format(n, ',')


def read(p): return io.open(p, encoding='utf-8').read()


def there(p): return os.path.exists(R + p) or not DRY


def tally(p):
    if not there(p): return 0
    m = re.findall(r'^(\d+) PASS, (\d+) FAIL', read(R + p), re.M)
    if DRY and (not m or m[-1][1] != '0'): return 0
    if not m or m[-1][1] != '0': sys.exit('make_docs: %s has failed checks or no count' % p)
    return int(m[-1][0])


def holds(p, want):
    if there(p) and want not in read(R + p) and not DRY: sys.exit('make_docs: %s does not hold %r' % (p, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE, ICONS = (tally(f) for f in ('test_loader_v4f_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v18_output.txt',
                                                                     'test_core_v2_output.txt', 'compare_downloads_output.txt', 'icons_check_output.txt'))
holds('opening_check_output.txt', '71 programs; the approved line in full on the first screen of 71, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
holds('fleet_names_output.txt', '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
holds('clear_words_output.txt', '; 0 texts in the short form'); holds('oxford_comma_output.txt', ': 0 new'); holds('count_words_output.txt', ' 0 '); holds('current_check_output.txt', '0 failed')
B = json.load(open(R + 'built.json', encoding='utf-8')); T = json.load(open(R + 'lines.json', encoding='utf-8')); TEXTS = sum(len(v) for v in T.values()); assert len(B) == 97
C = json.load(open(R + 'checks.json')) if there('checks.json') else dict(suite_failed=0, suite_tests=0, suite_checks=0)
if C['suite_failed']: sys.exit('make_docs: the suite has failed checks')
SUITE = '%d tests, %s checks, 0 failed' % (C['suite_tests'], c(C['suite_checks']))
if DRY and not os.path.exists(R + 'loader_counts.json'): N = json.load(open('verify/round148/loader_counts.json')); N['loader'] = 'v4f'
else: N = json.load(open(R + 'loader_counts.json'))
O = json.load(open('verify/round148/loader_counts.json'))
if (N['loader'], N['programs']) != ('v4f', 71) or N['volumes'] != O['volumes'] or any(a[:3] != b[:3] for a, b in zip(N['groups'], O['groups'])): sys.exit('make_docs: the counts of the built page are not the ones this script writes')
top = max(N['groups'], key=lambda g: g[3])
if top[3] >= 1500000: sys.exit('make_docs: a Sample is over the limit')
EST = read(R + 'cable_time_estimate_output.txt') if there('cable_time_estimate_output.txt') else 'The floors run from 3 min 01 s to 4 min 00 s.'
FL = re.search(r'The floors run from (\d+) min (\d+) s to (\d+) min (\d+) s\.', EST)
if not FL or not 2 <= int(FL[1]) or int(FL[3]) > 4: sys.exit('make_docs: the page\'s sentence "three to five minutes" has to be looked at again: %s' % (FL and FL[0]))
FLOORS = 'no Sample can take less than %s minutes %s seconds, and the longest on a G1 no less than %s minutes %s' % FL.groups()
CAL = json.load(open(R + 'calculator.json', encoding='utf-8')) if there('calculator.json') else dict(programs={}, seen='')
if there('calculator.json') and (len(CAL['programs']) != 97 or any(p['check'] != 'No errors in the program' for p in CAL['programs'].values())): sys.exit('make_docs: calculator.json does not have 97 checked programs')
P = lambda n: '%d PASS, 0 FAIL' % n
ver = lambda n: B[n]['version']; file = lambda n: os.path.basename(B[n]['file']); old = lambda n: os.path.basename(B[n]['old']); st = lambda n: file(n)[:-4]; ost = lambda n: old(n)[:-4]
YES = 'Roger, 30 December 2026: "House style is to use the Oxford comma--sweep everything for that"'
V4E_HEAD = '### What v4e changes (29 December 2026): clear instructions on every screen of the programs\n'
V4F = ('### What v4f changes (30 December 2026): the serial comma, and Back and Home\n\n'
       'v4f is v4e\'s page built from starter pack v60, in which each of the 71 programs has its next version, with a comma before the last "and" or "or" of a list ([round 150](../verify/round150/README.md); ' + YES + '). The page\'s own words have it too, eleven of the twelve Math Labs are in their next versions, and the page names DataLoad as the '
       'Program Catalog shows it (' + st('DataLoad') + '). It has the two floating buttons that the pages of Statisticles.com have, Back and Home. The ten Samples keep their numbers, their titles, and their programs. The largest is Sample ' + top[0][1:] + ', ' + c(top[3]) + ' characters, and the limit is 1,500,000.\n\n'
       'The 71 programs are ' + c(N['chars']) + ' characters by the cable (' + c(O['chars']) + ' in v4e): ' + c(N['g1']) + ' reports of a G1 and ' + c(N['g2']) + ' of a G2. They can stand on a calculator under ' + c(N['room']) + ' names now (' + c(O['room']) + ' in v4e), because each label of v4e became an older name. '
       '`verify/round150/cable_time_estimate.py` adds up the page\'s own waits: ' + FLOORS + ', before the time a calculator takes to answer. The page\'s sentence, "three to five minutes", stays. `tests/test_loader_v4f.js`: ' + P(LOADER) + '; the cable\'s test: ' + P(CABLE) + '. **Not tried on a real calculator\'s cable, and not opened on a phone or a tablet.**\n\n')
ENTRY = ('**The serial comma: 97 programs, starter pack v60, the Prime Loader v4f, the Data Loader v18, Beta Bundle 6, and Back and Home on the web pages** (30 December 2026, round 150; `verify/round150/`, whose README is the round\'s account). ' + YES + '. ' + c(TEXTS) + ' texts of the 71 programs, DisparityLab, four showcase programs, the games, Sudoku, RetroRPN, eleven Math Labs, and CipherLab '
         'have a comma before the last "and" or "or" of a list, and so have the web pages, the READMEs, and the guides. No calculation and no key was changed. `tools/oxford_comma_v1.py` finds a list without it. On the Virtual Calculator: "No errors in the program" for 97 of 97. '
         'Every saved test: ' + SUITE + '. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d and page %d; the accessibility check %d; the icon, Back, and Home on the web pages %d; the downloads against the repository\'s text and against pack v59 %d. Not tried on a G1, a G2, an iPhone, or an iPad.\n\n' % (LOADER, CABLE, CORE, DATA, A11Y, ICONS, COMPARE))
FOLDER150 = ('**`round150/`** (30 December 2026): the serial comma on every screen, page, and README. The places as data (`commas.json`) and the script that puts them into 97 programs (`build.py`); every text as it was and as it is (`lines.json`); the static checks and random use beside the old files; the checks of the opening pages; what was seen on the Virtual Calculator '
             '(`calculator_check.md`, `calculator/`); the scripts that made the pages, the zips, the notes, and the documents; and the saved outputs of every test.')
RULE = ('- **A list of three or more things has a comma before its last "and" or "or"** (the serial comma, also called the Oxford comma; 30 December 2026, round 150; ' + YES.split(': ', 1)[0] + ': "House style is to use the Oxford comma--sweep everything for that"). It holds for the screens, the help pages, the web pages, the READMEs, the notes, the slides, and the books: "red, white, and blue", "Fleiss, Cohen, & Everitt (1969)" on a screen, "1, 2, and 3". Two things take none ("Landis and Koch"), '
        'and neither does a pair inside a list ("the up and down arrow keys"). A quotation, the title of somebody else\'s work, and the name of a firm keep the commas that they have. `python3 tools/oxford_comma_v1.py` names each place where a list may lack it, and must end with 0 new; a place that is a pair goes into its list with `--looked-at`, after a person has read it. The comments of the programs, the Lessons Learned, and the dated records were not gone through; new ones are written with it.\n')
CHECK = '- **The serial comma** (since 30 Dec 2026, round 150): `python3 tools/oxford_comma_v1.py` reads the texts of every program, the web pages, and the READMEs for a list with no comma before its last "and" or "or"; it must end with 0 new (Conventions, below).\n'
L, D, V, K = 'prime-loader/README.md', 'data-loader/README.md', 'verify/README.md', 'CLAUDE.md'
CI = ['CipherLab%d_Claude' % i for i in range(1, 6)]
W0, W1 = 'Not validated for clinical, forensic or legal use."', 'Not validated for clinical, forensic, or legal use."'
EDITS = [
    (K, 'make_starter_pack_v11.py v60 --kit $HPKIT', 'make_starter_pack_v12.py v60 --kit $HPKIT', 1),
    (K, '`python3 tools/make_beta_bundle_v2.py N "D Month YYYY"`', '`python3 tools/make_beta_bundle_v3.py N "D Month YYYY"`', 1), (K, '`tools/beta_bundle_start_here_v2.html`', '`tools/beta_bundle_start_here_v3.html`', 1),
    (K, 'and 5 (round 149) holds the same files, with directions that no longer say how many programs there are.', '5 (round 149) holds the same files, with directions that no longer say how many programs there are, and 6 (round 150) holds pack v60, the Loader v4f, and the Data Loader v18.', 1),
    (K, 'edit `page_template_v17.html` or', 'edit `page_template_v18.html` or', 1), (K, '`node tests/page_check_v17.js` (the page in Chromium; Playwright)', '`node tests/page_check_v18.js` (the page in Chromium; Playwright)', 1),
    (K, 'which `build_page_v17.py` reads from `programs/` (`DataLoad_beta_ver08` since v17, 29 Dec 2026, round 148)', 'which `build_page_v18.py` reads from `programs/` (`' + st('DataLoad') + '` since v18, 30 Dec 2026, round 150)', 1),
    (K, 'and `tests/page_check_v17.js` reads the current Prime Loader', 'and `tests/page_check_v18.js` reads the current Prime Loader', 1),
    (K, '(`prime-loader/`, v4e since 29 Dec 2026, which is v4d\'s page built from starter pack v59, in which every program has the clear instructions of round 148; ', '(`prime-loader/`, v4f since 30 Dec 2026, which is v4e\'s page built from starter pack v60, whose lists have the serial comma, with a Back button and a Home button (round 150); v4e, of 29 Dec 2026, was v4d\'s page built from starter pack v59, in which every program has the clear instructions of round 148; ', 1),
    (K, '"Teaching aid only. ' + W0 + ' It is 300 pixels wide in font 1,', '"Teaching aid only. ' + W1 + ' (The comma after "forensic" came with round 150.) It is 303 pixels wide in font 1,', 1),
    (K, 'A new page gets the same lines, and `node verify/round145/icons_check.js` (its next version, when the number of pages changes) opens every page and draws each picture.', 'A new page gets the same lines, and `node verify/round150/icons_check.js` (its next version, when the number of pages changes) opens every page and draws each picture. **Every page that stays open has the two floating buttons of Statisticles.com, Back and Home** (`tools/back_home_v1.html`; round 150; Roger, 29 Dec 2026: "all our pages to have a "Back" button and a "Home" button"): Home leads to https://statisticles.com/, and the same check clicks Back.', 1),
    (K, '- **No page says exactly how many programs we have** (29 December 2026, round', RULE + '- **No page says exactly how many programs we have** (29 December 2026, round', 1),
    (K, '- **Clear instructions** (since 29 Dec 2026, round 148): ', CHECK + '- **Clear instructions** (since 29 Dec 2026, round 148): ', 1),
    ('tools/README.md', '| `make_starter_pack_v11.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v11 of the tool, 29 December 2026, for round 149:', '| `make_starter_pack_v12.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v12 of the tool, 30 December 2026, for round 150: v11\'s, whose lists have the serial comma; v11, 29 December 2026, for round 149:', 1),
    ('tools/README.md', '| `make_beta_bundle_v2.py`, `beta_bundle_start_here_v2.html` | **The Beta Bundle** (29 December 2026, round 147; v2 the same day, round 149, whose directions do not say how many programs there are):', '| `oxford_comma_v1.py`, `oxford_comma_looked_at_v1.json` | **The serial comma** (30 December 2026, round 150): names each place in the texts of the programs, the web pages, and the READMEs where a list of three or more things may have no comma before its last "and" or "or"; the JSON file has the places that a person has read and left. |\n| `make_beta_bundle_v3.py`, `beta_bundle_start_here_v3.html` | **The Beta Bundle** (29 December 2026, round 147; v2 the same day, round 149, whose directions do not say how many programs there are; v3, 30 December 2026, round 150, whose lists have the serial comma):', 1),
    ('README.md', 'written by `tools/make_site_pages_v3.py`', 'written by `tools/make_site_pages_v4.py`', 1),
    (L, 'The page is one file, `PrimeLoader_v4e.html`, and', 'The page is one file, `PrimeLoader_v4f.html`, and', 1), (L, V4E_HEAD, V4F + V4E_HEAD, 1),
    (L, '| `PrimeLoader_v4e.html` | The page, built: open this one.', '| `PrimeLoader_v4f.html` | The page, built: open this one.', 1),
    (L, '| `loader_template_v4e.html` | The page\'s source,', '| `loader_template_v4f.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4e.py` | `python3 build_loader_v4e.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip --kit', '| `build_loader_v4f.py` | `python3 build_loader_v4f.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip --kit', 1),
    (L, '| `tests/test_loader_v4e.js` | The Chromium test: `node tests/test_loader_v4e.js PrimeLoader_v4e.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip`', '| `tests/test_loader_v4f.js` | The Chromium test: `node tests/test_loader_v4f.js PrimeLoader_v4f.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip`', 1),
    (L, '`node tests/run_in_parts_v1.js tests/test_loader_v4e.js PrimeLoader_v4e.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip`', '`node tests/run_in_parts_v1.js tests/test_loader_v4f.js PrimeLoader_v4f.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip`', 1),
    (L, 'the count must be the one of the whole test, 203 for v4c and v4d, and 203 for v4e', 'the count must be the one of the whole test, 203 for v4c to v4e, and %d for v4f' % LOADER, 1),
    (D, 'Or download `DataLoader_v17.html` (on GitHub', 'Or download `DataLoader_v18.html` (on GitHub', 1), (D, '| `DataLoader_v17.html` | The page, built; open this one. |', '| `DataLoader_v18.html` | The page, built; open this one. |', 1),
    (D, '| `page_template_v17.html` |', '| `page_template_v18.html` |', 1), (D, '| `build_page_v17.py` |', '| `build_page_v18.py` |', 1), (D, 'together into `DataLoader_v17.html`,', 'together into `DataLoader_v18.html`,', 1), (D, '| `tests/page_check_v17.js` |', '| `tests/page_check_v18.js` |', 1),
    (D, '**29 December 2026, v17: DataLoad beta ver08 (round 148).**', '**30 December 2026, v18: the serial comma, Back and Home, and DataLoad ' + ver('DataLoad') + ' (round 150).** The lists on the page have a comma before their last "and" or "or", the page has the two floating buttons of Statisticles.com, and it names DataLoad as the Program Catalog shows it, `' + st('DataLoad') + '`. Nothing the page computes or writes has changed. '
     '`tests/page_check_v18.js`: ' + P(DATA) + '; `tests/test_core_v2.js`: ' + P(CORE) + '.\n\n**29 December 2026, v17: DataLoad beta ver08 (round 148).**', 1),
    ('docs/programmer-notes/TestingTools.md', '(`prime-loader/tests/test_loader_v4e.js`)', '(`prime-loader/tests/test_loader_v4f.js`)', 1),
    ('docs/programmer-notes/TestingTools.md', '132 tests and 12,263 checks in the saved run of 29 December 2026 (round 148).', '%d tests and %s checks in the saved run of 30 December 2026 (round 150).' % (C['suite_tests'], c(C['suite_checks'])), 1),
    ('tools/make_site_pages_v4.py', 'The Loader v4e (round 148) holds today\'s programs,', 'The Loader v4f (round 150) holds today\'s programs,', 1), ('tools/make_site_pages_v4.py', '# holds the programs of round 148.', '# holds the programs of round 150.', 1),
    (V, '**Clear instructions on every screen: 100 programs, starter pack v59,', ENTRY + '**Clear instructions on every screen: 100 programs, starter pack v59,', 1),
    # the folders of the other programs
    ('candidates/README.md', 'the folder holds DisparityLab again**, beta ver04 since round 148 (29 December 2026, whose clear instructions it has too; no calculation was changed), and beta ver03 then,', 'the folder holds DisparityLab again**, beta ver05 since round 150 (30 December 2026, with a comma before the last "and" or "or" of a list), beta ver04 since round 148 (29 December 2026, whose clear instructions it has too; no calculation was changed in either), and beta ver03 then,', 1),
    ('candidates/README.md', '(`DisparityLab_beta_ver04_checked.zip` now)', '(`DisparityLab_beta_ver05_checked.zip` now)', 1),
    ('candidates/README.md', '| `DisparityLab_beta_ver04.txt` | Two groups', '| `DisparityLab_beta_ver05.txt` | Two groups', 1), ('candidates/README.md', '| the change notes of [ver04](../docs/changes/DisparityLab_beta_ver04_CHANGES.md)', '| the change notes of [ver05](../docs/changes/DisparityLab_beta_ver05_CHANGES.md), [ver04](../docs/changes/DisparityLab_beta_ver04_CHANGES.md)', 1),
    ('extras/sudoku/README.md', '- **Beta ver04** (29 December 2026, round 148):', '- **' + ver('Sudoku').capitalize() + '** (30 December 2026, round 150): a comma before the last "and" or "or" of a list ([the change note](Sudoku_beta_ver05_CHANGES.md)); "No errors in the program" on the Virtual Calculator, and `verify/standard/tests/test_Sudoku.py` passes.\n- **Beta ver04** (29 December 2026, round 148):', 1),
    ('extras/sudoku/README.md', 'drag `Sudoku_beta_ver04.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver04.txt` into a new program named Sudoku_beta_ver04 and Check it.', 'drag `Sudoku_beta_ver05.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver05.txt` into a new program named Sudoku_beta_ver05 and Check it.', 1),
    ('extras/sudoku/README.md', '(The starter pack since v59 and the Prime Loader since v4e hold beta ver04;', '(The starter pack since v60 and the Prime Loader since v4f hold beta ver05; pack v59 and the Loader v4e held beta ver04;', 1),
    ('extras/sudoku/README.md', '| `Sudoku_beta_ver04.txt` | The program, made from beta ver03 by `verify/round148/build.py`', '| `Sudoku_beta_ver05.txt` | The program, made from beta ver04 by `verify/round150/build.py` (beta ver04 was made from beta ver03 by `verify/round148/build.py`)', 1),
    ('extras/retro/README.md', '**RetroRPN** (`RetroRPN_beta_ver04.txt`, `RetroRPN()`)', '**RetroRPN** (`RetroRPN_beta_ver05.txt`, `RetroRPN()`)', 1),
    ('extras/retro/README.md', '| `RetroRPN_beta_ver04.txt` | The program. Beta ver04 (29 December 2026, round 148) says', '| `RetroRPN_beta_ver05.txt` | The program. Beta ver05 (30 December 2026, round 150) has a comma before the last "and" or "or" of a list, and beta ver04 (29 December 2026, round 148) says', 1),
    ('extras/retro/README.md', '| `RetroRPN_beta_ver04_checked.zip` |', '| `RetroRPN_beta_ver05_checked.zip` |', 1),
    ('math-theory-claude/README.md', 'files. The web pages and the PDF of the notes hold the versions before.', 'files. The web pages and the PDF of the notes hold the versions before.\n\nOn 30 December 2026 eleven of the twelve labs took their next versions (round 150,\n`verify/round150/README.md`): a list on their screens has a comma before its last\n"and" or "or". CollatzLab_Claude has no such list and keeps version 1.03. No\ncalculation was changed. Each of the eleven was Checked on the Virtual Calculator\nthat day ("No errors in the program"), and `MathLabs_hpprgm.zip` and the Prime\nLoader (v4f and later) hold the checked files. The web pages have the comma too,\nand two floating buttons, Back and Home.', 1),
    ('cipherlab/README.md', 'that day ("No errors in the program"), and `CipherLab_hpprgm.zip` holds the\nchecked files.', 'that day ("No errors in the program"), and `CipherLab_hpprgm.zip` held the\nchecked files.\n\nOn 30 December 2026 all five parts took their next versions (' + ', '.join(ver(n) for n in CI[:4]) + ', and\n' + ver(CI[4]) + '; round 150, `verify/round150/README.md`): a list on their screens has a comma\nbefore its last "and" or "or". No calculation was changed. Each was Checked on the\nVirtual Calculator that day ("No errors in the program"), and\n`CipherLab_hpprgm.zip` holds the checked files. The web pages have the comma too,\nand two floating buttons, Back and Home.', 1),
    ('extras/games/README.md', 'after Check on 29 December 2026, collected before anything ran, with a note on how to load it (round 148).', 'after Check on 30 December 2026, collected before anything ran, with a note on how to load it (round 150).', 1),
]
for n in ('Roulette', 'Blackjack', 'Keno'): EDITS += [('extras/games/README.md', old(n), file(n), 2), ('extras/games/README.md', ost(n) + '_checked.zip', st(n) + '_checked.zip', 1)]
for n in ('FieldLab', 'MandelLab', 'ChaosLab', 'LorenzLab'): EDITS.append(('extras/showcase/README.md', '| `' + old(n) + '` |', '| `' + file(n) + '` |', 1))
for i, n in enumerate(CI): EDITS.append(('cipherlab/README.md', '| %d | %s | %s |' % (i + 1, n, '%s.%02d' % (ver(n)[0], int(ver(n)[2:]) - 1)), '| %d | %s | %s |' % (i + 1, n, ver(n)), 1))
done = {}; bad = []


def load(p):
    if p not in done: done[p] = io.open(p, encoding='utf-8', newline='').read()
    return done[p].replace('\r\n', '\n'), '\r\n' in done[p]


def put(p, s, crlf): done[p] = s.replace('\n', '\r\n') if crlf else s


for p, a, b, n in EDITS:
    s, crlf = load(p); k = s.count(a)
    if k != n: bad.append('%s: stands %d times, not %d: %r' % (p, k, n, a[:90])); continue
    put(p, s.replace(a, b), crlf)
s, crlf = load(V); rows = s.split('\n'); at = [i for i, l in enumerate(rows) if l.startswith('**`round149/`**')] or [i for i, l in enumerate(rows) if l.startswith('**`round148/`**')]
if len(at) != 1: bad.append('verify/README.md: %d lines begin as the last round\'s folder line does' % len(at))
else: rows[at[0] + 1:at[0] + 1] = ['', FOLDER150]; put(V, '\n'.join(rows), crlf)
if bad: sys.exit('make_docs:\n  ' + '\n  '.join(bad))
if DRY and not os.path.exists(PACK): sys.exit(print('make_docs --dry: every old text was found (%d changes in %d files); nothing was written' % (len(EDITS), len(done))))
notes = '''# Starter pack v60: notes (30 December 2026)

Built by `tools/make_starter_pack_v12.py v60 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 150 gave every program its next version: a list of three or more things has a comma before its last "and" or "or" (%s). `verify/round150/README.md` is the account of the programs and of the tests, and `docs/changes/` has a note for each program.

## What changed

- **All 71 programs' files and Sudoku's** are new.
- **`READ_ME_FIRST.txt`** names v60, its table gives the new labels, and its lists have the comma too.
- **The sample data** (`M1.hpmat`) is v59's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round150/pack_v60_pass1_output.txt`). The files went onto a factory-clean Virtual Calculator and were Checked there: "No errors in the program", 72 of 72. Nothing was run on those files: the calculator was closed after Check, and the files it wrote back were copied out (`verify/round150/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round150/pack_v60_pass2_output.txt`).
- `verify/round150/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v59.

What was run on the Virtual Calculator, and what it showed, is in `verify/round150/calculator_check.md`: that was on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(open(PACK, 'rb').read()).hexdigest()[:12], YES)
NUMBERS = ('| | v4e | v4f |\n|---|---|---|\n| Characters of the 71 programs by the cable | %s | %s |\n| Reports of a G1 | %s | %s |\n| Reports of a G2 | %s | %s |\n| Names, today\'s and the older ones | %s | %s |\n\nThe largest Sample is Sample %s, %s characters; the limit is 1,500,000. By the page\'s own waits %s, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page\'s "three to five minutes" stays.'
           % (c(O['chars']), c(N['chars']), c(O['g1']), c(N['g1']), c(O['g2']), c(N['g2']), c(O['room']), c(N['room']), top[0][1:], c(top[3]), FLOORS))
RAND = (re.findall(r'(\d+) of (\d+) programs.*the same', read(R + 'random_use_output.txt')) or [('?', '?')])[-1] if there('random_use_output.txt') else ('?', '?')
RM = read(R + 'README.md')
for m, t in (('@TEXTS@', c(TEXTS)), ('@SUITE@', SUITE), ('@RANDOM@', 'the same in %s of %s' % RAND), ('@SEEN@', CAL['seen']), ('@LOADER@', P(LOADER)), ('@CABLE@', P(CABLE)), ('@CORE@', P(CORE)), ('@DATA@', P(DATA)), ('@A11Y@', P(A11Y)), ('@ICONS@', P(ICONS)), ('@COMPARE@', P(COMPARE)), ('@NUMBERS@', NUMBERS)): RM = RM.replace(m, t)
if DRY: sys.exit(print('make_docs --dry: every old text was found (%d changes in %d files); nothing was written' % (len(EDITS), len(done))))
for p, s in done.items(): io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v60_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes); io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d changes in %d files, the notes of the pack, and the results in README.md' % (len(EDITS), len(done)))
