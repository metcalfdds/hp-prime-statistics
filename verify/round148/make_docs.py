#!/usr/bin/env python3
"""make_docs.py -- round 148 (29 Dec 2026): the documents that name the versions, the starter pack, the two Loader pages or the way a student
works a screen, by exact replacements (each old text must stand exactly as often as this script says, or nothing is written); the entries of the
READMEs; docs/changes/StarterPack_v59_NOTES.md; and the results in this folder's README.md. Every number is read from the saved outputs of this
folder, and a failed check stops the script.   python3 verify/round148/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
Run once, after every test of the round. The books and the website are not touched here."""
import hashlib, io, json, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT)
R = 'verify/round148/'; DRY = '--dry' in sys.argv; PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip'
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


LOADER, CABLE, A11Y, DATA, CORE, COMPARE, ICONS = (tally(f) for f in ('test_loader_v4e_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v17_output.txt',
                                                                     'test_core_v2_output.txt', 'compare_downloads_output.txt', 'icons_check_output.txt'))
holds('opening_check_output.txt', '71 programs; the approved line in full on the first screen of 71, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
holds('fleet_names_output.txt', '100 files, 6994 routine names, 0 collisions'); holds('fleet_names_output.txt', '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
holds('clear_words_output.txt', '100 files; 0 texts in the short form')
holds('current_check_output.txt', '0 failed')
B = json.load(open(R + 'built.json', encoding='utf-8')); T = json.load(open(R + 'lines.json', encoding='utf-8')); TEXTS = sum(len(v) for v in T.values())
C = json.load(open(R + 'checks.json')) if there('checks.json') else dict(suite_failed=0, suite_tests=0, suite_checks=0)
if C['suite_failed']: sys.exit('make_docs: the suite has failed checks')
SUITE = '%d tests, %s checks, 0 failed' % (C['suite_tests'], c(C['suite_checks']))
N = json.load(open(R + 'loader_counts.json')); O = json.load(open('verify/round146/loader_counts.json')); U = json.load(open(R + 'usb_numbers.json'))
if (N['loader'], N['programs']) != ('v4e', 71) or N['volumes'] != O['volumes'] or any(a[:3] != b[:3] for a, b in zip(N['groups'], O['groups'])): sys.exit('make_docs: the counts of the built page are not the ones this script writes')
top = max(N['groups'], key=lambda g: g[3])
if top[3] >= 1500000: sys.exit('make_docs: a Sample is over the limit')
MB = len(open('prime-loader/PrimeLoader_v4e.html', 'rb').read().replace(b'\r\n', b'\n')) / 1e6
EST = read(R + 'cable_time_estimate_output.txt') if there('cable_time_estimate_output.txt') else 'The floors run from 3 min 01 s to 4 min 00 s.'
FL = re.search(r'The floors run from (\d+) min (\d+) s to (\d+) min (\d+) s\.', EST)
if not FL or not 2 <= int(FL[1]) or int(FL[3]) > 4: sys.exit('make_docs: the page\'s sentence "three to five minutes" has to be looked at again: %s' % (FL and FL[0]))
FLOORS = 'no Sample can take less than %s minutes %s seconds, and the longest on a G1 no less than %s minutes %s' % FL.groups()
CAL = json.load(open(R + 'calculator.json', encoding='utf-8')) if there('calculator.json') else dict(programs={}, seen='')
if there('calculator.json') and (len(CAL['programs']) != 100 or any(p['check'] != 'No errors in the program' for p in CAL['programs'].values())): sys.exit('make_docs: calculator.json does not have 100 checked programs')
P = lambda n: '%d PASS, 0 FAIL' % n
ver = lambda n: B[n]['version']; file = lambda n: os.path.basename(B[n]['file']); old = lambda n: os.path.basename(B[n]['old'])
YES = 'Roger, 29 December 2026: "you need to fix ALL the ... screens so it is CLEAR what to do---"'
V4D_HEAD = '### What v4d changes (29 December 2026): Norm3 beta ver09\n'
V4E = ('### What v4e changes (29 December 2026): clear instructions on every screen of the programs\n\n'
       'v4e is v4d\'s page built from starter pack v59, in which each of the 71 programs has its next version, with whole sentences that say what to press, tap, drag or type ([round 148](../verify/round148/README.md); ' + YES + '). It holds the twelve Math Labs in their next versions too, and names DataLoad as the '
       'Program Catalog shows it (' + file('DataLoad')[:-4] + '). The ten Samples keep their numbers, their titles and their programs. The largest is Sample ' + top[0][1:] + ', ' + c(top[3]) + ' characters, and the limit is 1,500,000.\n\n'
       'The 71 programs are ' + c(N['chars']) + ' characters by the cable (' + c(O['chars']) + ' in v4d): ' + c(N['g1']) + ' reports of a G1 and ' + c(N['g2']) + ' of a G2. They can stand on a calculator under ' + c(N['room']) + ' names now (' + c(O['room']) + ' in v4d), because each label of v4d became an older name. '
       '`verify/round148/cable_time_estimate.py` adds up the page\'s own waits: ' + FLOORS + ', before the time a calculator takes to answer. The page\'s sentence, "three to five minutes", stays. `tests/test_loader_v4e.js`: ' + P(LOADER) + '; the cable\'s test: ' + P(CABLE) + '. **Not tried on a real calculator\'s cable, and not opened on a phone or a tablet.**\n\n')
TOP = '**Beta Bundle 3: everything a student downloads, in one zip** (29 December 2026, round 147;'
ENTRY = ('**Clear instructions on every screen: 100 programs, starter pack v59, the Prime Loader v4e, the Data Loader v17 and Beta Bundle 4** (29 December 2026, round 148; `verify/round148/`, whose README is the round\'s account). ' + YES + '. ' + c(TEXTS) + ' texts of the 71 programs, DisparityLab, the showcase programs, the games, Sudoku, RetroRPN, the Math Labs and CipherLab '
         'became whole sentences that begin with what to do, name the thing as a student sees it and say what happens, and the first activity on 64 opening pages names the button to tap or the line of the menu to choose. No calculation and no key was changed. `tools/clear_words_v1.py` finds the short forms, 0 in 100 files. On the Virtual Calculator: "No errors in the program" for 100 of 100. '
         'Every saved test: ' + SUITE + '. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d and page %d; the accessibility check %d; the icon on the web pages %d; the downloads against the repository\'s text and against pack v58 %d. Not tried on a G1, a G2, an iPhone or an iPad.\n\n' % (LOADER, CABLE, CORE, DATA, A11Y, ICONS, COMPARE))
FOLDER147 = '**`round147/`** (29 December 2026): Beta Bundle 3.'
FOLDER148 = ('**`round148/`** (29 December 2026): clear instructions on every screen. The changes as data (`words_*.py`, `rules.py`, `first.py`, `extra_*.py`) and the script that puts them into 100 programs (`build.py`); every text as it was and as it is (`lines.json`); the static checks and random use beside the old files; the checks of the opening pages; what was seen on the Virtual Calculator '
             '(`calculator_check.md`, `calculator/`); the scripts that made the pages, the zips, the notes and the documents; and the saved outputs of every test.')
RULE = ('- **An instruction on a screen is a whole sentence that says exactly what to do** (29 December 2026, round 148; Roger, of the Tippett plot\'s "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic ... you need to fix ALL the ... screens so it is CLEAR what to do"). It begins with what to do (Press, Tap, Drag, Type, Choose), names the thing as a student sees it ("the left or right arrow key", "the Menu button", '
        '"the red line"), and says what happens; where a number is typed, the screen says that it is typed. Not "any key = back", "Ent = menu", "+/- = n", "tap = next" or "soft key", which is a programmer\'s word: a student sees a button. The line at the bottom of a form says what to type ("From 0 to 10,000", "People with the disease who test positive", never "0 < p < 1" or "TP: Disease+ & Test+"), and a refusal says what to type instead ("p must be between 0 and 1.", never "Error: 0 < p < 1"). The first activity on an opening page names the button to tap or the line of the menu to choose, in the program\'s own words, and `test_FirstRun.py` looks for each of those names in the program. '
        '`python3 tools/clear_words_v1.py` finds the short forms and must find none; whether a sentence is clear takes a reader who does what the screen says, step by step. To say what the touchscreen is for, use Roger\'s words of the same day: "with your mouse or finger you can drag a point or line on a graph ... and see statistics change right before your eyes", never "move a graph with your finger".\n')
L, D, V, K = 'prime-loader/README.md', 'data-loader/README.md', 'verify/README.md', 'CLAUDE.md'
LABS = [n for n in B if n.endswith('Lab_Claude') and 'Cipher' not in n]; CI = ['CipherLab%d_Claude' % i for i in range(1, 6)]
V16 = '**29 December 2026, v16: the icon (round 145).**'
EDITS = [
    (K, 'make_starter_pack_v10.py v58 --kit $HPKIT', 'make_starter_pack_v10.py v59 --kit $HPKIT', 1),
    (K, 'edit `page_template_v16.html` or', 'edit `page_template_v17.html` or', 1), (K, '`node tests/page_check_v16.js` (the page in Chromium; Playwright)', '`node tests/page_check_v17.js` (the page in Chromium; Playwright)', 1),
    (K, 'which `build_page_v16.py` reads from `programs/` (`DataLoad_beta_ver07` since v15, 25 Dec 2026, round 141)', 'which `build_page_v17.py` reads from `programs/` (`' + file('DataLoad')[:-4] + '` since v17, 29 Dec 2026, round 148)', 1),
    (K, 'and `tests/page_check_v16.js` reads the current Prime Loader', 'and `tests/page_check_v17.js` reads the current Prime Loader', 1),
    (K, '(`prime-loader/`, v4d since 29 Dec 2026, which is v4c\'s page built from starter pack v58, with Norm3 beta ver09 (round 146); ', '(`prime-loader/`, v4e since 29 Dec 2026, which is v4d\'s page built from starter pack v59, in which every program has the clear instructions of round 148; v4d, of the same day, was v4c\'s page built from starter pack v58, with Norm3 beta ver09 (round 146); ', 1),
    (K, 'and pack v58 with Loader v4d; 3 is the first that is one file.', 'and pack v58 with Loader v4d; 3 is the first that is one file, and 4 (round 148) holds pack v59, the Loader v4e and the Data Loader v17.', 1),
    (K, '- **"Probability" and "proportion" on a screen** (13 Dec 2026, round 81;', RULE + '- **"Probability" and "proportion" on a screen** (13 Dec 2026, round 81;', 1),
    (K, '- **Screen text** (since 17 Nov 2026): ', '- **Clear instructions** (since 29 Dec 2026, round 148): `python3 tools/clear_words_v1.py` reads the texts of every program for an instruction in a short form ("Ent = menu", "any key = back", "soft key"); it must find none (Conventions, below).\n- **Screen text** (since 17 Nov 2026): ', 1),
    (L, 'The page is one file, `PrimeLoader_v4d.html`, and', 'The page is one file, `PrimeLoader_v4e.html`, and', 1), (L, V4D_HEAD, V4E + V4D_HEAD, 1),
    (L, '| `PrimeLoader_v4d.html` | The page, built: open this one. About 4.9 MB,', '| `PrimeLoader_v4e.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v4d.html` | The page\'s source,', '| `loader_template_v4e.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4d.py` | `python3 build_loader_v4d.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip --kit', '| `build_loader_v4e.py` | `python3 build_loader_v4e.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip --kit', 1),
    (L, '| `tests/test_loader_v4d.js` | The Chromium test: `node tests/test_loader_v4d.js PrimeLoader_v4d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip`', '| `tests/test_loader_v4e.js` | The Chromium test: `node tests/test_loader_v4e.js PrimeLoader_v4e.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip`', 1),
    (L, '`node tests/run_in_parts_v1.js tests/test_loader_v4d.js PrimeLoader_v4d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip`', '`node tests/run_in_parts_v1.js tests/test_loader_v4e.js PrimeLoader_v4e.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip`', 1),
    (L, 'the count must be the one of the whole test, 203 for v4c and v4d', 'the count must be the one of the whole test, 203 for v4c and v4d, and %d for v4e' % LOADER, 1),
    (D, 'Or download `DataLoader_v16.html` (on GitHub', 'Or download `DataLoader_v17.html` (on GitHub', 1), (D, '| `DataLoader_v16.html` | The page, built; open this one. |', '| `DataLoader_v17.html` | The page, built; open this one. |', 1),
    (D, '| `page_template_v16.html` |', '| `page_template_v17.html` |', 1), (D, '| `build_page_v16.py` |', '| `build_page_v17.py` |', 1), (D, 'together into `DataLoader_v16.html`,', 'together into `DataLoader_v17.html`,', 1), (D, '| `tests/page_check_v16.js` |', '| `tests/page_check_v17.js` |', 1),
    (D, V16, '**29 December 2026, v17: DataLoad ' + ver('DataLoad') + ' (round 148).** DataLoad took ' + ver('DataLoad') + ' in round 148 (its screens say in whole sentences what to press, tap or choose), and the page names DataLoad as the Program Catalog shows it, so its three lines now say `' + file('DataLoad')[:-4] + '`. The template is v16\'s word for word (`verify/round148/make_dl_v17.py`), and nothing the page computes or writes has changed. '
     '`tests/page_check_v17.js`: ' + P(DATA) + '; `tests/test_core_v2.js`: ' + P(CORE) + '.\n\n' + V16, 1),
    ('docs/programmer-notes/TestingTools.md', '(`prime-loader/tests/test_loader_v4d.js`)', '(`prime-loader/tests/test_loader_v4e.js`)', 1),
    ('docs/programmer-notes/TestingTools.md', '132 tests and 12,263 checks in the saved run of 29 December 2026 (round 146).', '%d tests and %s checks in the saved run of 29 December 2026 (round 148).' % (C['suite_tests'], c(C['suite_checks'])), 1),
    ('tools/make_site_pages_v2.py', 'The Loader v4d (round 146) holds today\'s programs,', 'The Loader v4e (round 148) holds today\'s programs,', 1), ('tools/make_site_pages_v2.py', '# holds the programs of round 146.', '# holds the programs of round 148.', 1),
    (V, TOP, ENTRY + TOP, 1),
    # Roger's words for what the touchscreen is for (29 Dec 2026, 4:41 PM)
    ('README.md', 'Most are built around the touch screen: drag a bound on a distribution curve and the shading follows, pour balls through a Galton board with a finger, rotate a 3-D normal surface, slide a cut-off along an ROC curve.',
     'Most are built around the HP\'s interactive touchscreen: with your mouse or finger, you can drag a point or a line on a graph and see the statistics change right before your eyes, which is something a static textbook just can\'t do. Drag a bound on a distribution curve, and the shading follows; hold the mouse button or a finger on the funnel of a Galton board, and balls pour through the pegs; drag a 3-D normal surface, and it turns; drag a cut-off along an ROC curve, and see who is flagged.', 1),
    ('START_HERE.md', '| **GaltonBoard** | Hold a finger on the funnel and pour balls through the pegs; drag sideways to change p. |', '| **GaltonBoard** | Hold the mouse button or a finger on the funnel, and balls pour through the pegs; drag sideways over the pegs to change p. |', 1),
    ('START_HERE.md', '| **BiNorm3D** | Turn the bivariate normal in 3-D with a finger, then slice it to see regression to the mean. |', '| **BiNorm3D** | Drag the picture to turn the bivariate normal surface in 3-D, then slice it to see regression to the mean. |', 1),
    ('docs/README.md', 'TDist3D: Student\'s t as a surface turned with a finger;', 'TDist3D: Student\'s t as a surface that turns when you drag it;', 1),
    ('docs/scatterlab-guide.md', 'A scatterplot you build with your finger on the HP Prime.', 'A scatterplot that you build on the HP Prime\'s touchscreen, with your mouse or finger.', 1),
    ('docs/binorm3d-guide.md', 'The bivariate normal surface on the HP Prime, turned with a finger, for teaching', 'The bivariate normal surface on the HP Prime, which turns when you drag it with your mouse or finger, for teaching', 1),
    ('docs/tdist3d-guide.md', 'Student\'s t distribution as one surface on the HP Prime, turned with a finger:', 'Student\'s t distribution as one surface on the HP Prime, which turns when you drag it with your mouse or finger:', 1),
    # the folders of the other programs
    ('candidates/README.md', '**Since round 144 (28 December 2026, late night) the folder holds DisparityLab again**, beta ver03, for Volume III.', '**Since round 144 (28 December 2026, late night) the folder holds DisparityLab again**, beta ver04 since round 148 (29 December 2026, whose clear instructions it has too; no calculation was changed), and beta ver03 then, for Volume III.', 1),
    ('candidates/README.md', 'and round 144 put it back here, with its checked file in `DisparityLab_beta_ver03_checked.zip` beside it. Both files are, byte for byte, what they were before round 143.', 'and round 144 put it back here, with its checked file in a zip beside it (`DisparityLab_beta_ver04_checked.zip` now). Both files were then, byte for byte, what they were before round 143.', 1),
    ('candidates/README.md', '| `DisparityLab_beta_ver03.txt` | Two groups', '| `DisparityLab_beta_ver04.txt` | Two groups', 1), ('candidates/README.md', '| the change notes of [ver03](../docs/changes/DisparityLab_beta_ver03_CHANGES.md), [ver02](../docs/changes/DisparityLab_beta_ver02_CHANGES.md) and [ver01]', '| the change notes of [ver04](../docs/changes/DisparityLab_beta_ver04_CHANGES.md), [ver03](../docs/changes/DisparityLab_beta_ver03_CHANGES.md), [ver02](../docs/changes/DisparityLab_beta_ver02_CHANGES.md) and [ver01]', 1),
    ('extras/sudoku/README.md', '- **Beta ver02**: `verify/standard/tests/test_Sudoku.py`', '- **' + ver('Sudoku').capitalize() + '** (29 December 2026, round 148): the screens say in whole sentences what to press, tap or type ([the change note](Sudoku_beta_ver04_CHANGES.md)); "No errors in the program" on the Virtual Calculator, and `verify/standard/tests/test_Sudoku.py` passes.\n- **Beta ver02**: `verify/standard/tests/test_Sudoku.py`', 1),
    ('extras/sudoku/README.md', 'drag `Sudoku_beta_ver03.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver03.txt` into a new program named Sudoku_beta_ver03 and Check it.', 'drag `Sudoku_beta_ver04.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver04.txt` into a new program named Sudoku_beta_ver04 and Check it.', 1),
    ('extras/sudoku/README.md', '(The starter pack since v50 and the Prime Loader since v3u hold beta ver03,', '(The starter pack since v59 and the Prime Loader since v4e hold beta ver04; packs v50 to v58 and the Loaders v3u to v4d held beta ver03,', 1),
    ('extras/sudoku/README.md', '| `Sudoku_beta_ver03.txt` | The program, made from beta ver02 by `verify/round133/build.py`', '| `Sudoku_beta_ver04.txt` | The program, made from beta ver03 by `verify/round148/build.py` (beta ver03 was made from beta ver02 by `verify/round133/build.py`', 1),
    ('extras/retro/README.md', '**RetroRPN** (`RetroRPN_beta_ver03.txt`, `RetroRPN()`)', '**RetroRPN** (`RetroRPN_beta_ver04.txt`, `RetroRPN()`)', 1), ('extras/retro/README.md', '| `RetroRPN_beta_ver03.txt` | The program. |', '| `RetroRPN_beta_ver04.txt` | The program. Beta ver04 (29 December 2026, round 148) says on its screens, in whole sentences, what to press, tap or type; no calculation was changed. |', 1),
    ('extras/retro/README.md', '| `RetroRPN_beta_ver03_checked.zip` |', '| `RetroRPN_beta_ver04_checked.zip` |', 1),
    ('math-theory-claude/README.md', 'before these.', 'before these.\n\nOn 29 December 2026 all twelve labs took their next versions (round 148,\n`verify/round148/README.md`): ' + 'every instruction on their screens is a whole\nsentence that says what to press, tap or type. No calculation was changed. The\nversions are in the table of `verify/standard/RESULTS.md` and in each lab\'s notes.\nEach was Checked on the Virtual Calculator that day ("No errors in the program"),\nand `MathLabs_hpprgm.zip` and the Prime Loader (v4e and later) hold the checked\nfiles. The web pages and the PDF of the notes hold the versions before.', None),
    ('cipherlab/README.md', 'holds the checked files (`verify/round130/`).', 'held the checked files (`verify/round130/`).\n\nOn 29 December 2026 all five parts took their next versions (' + ', '.join(B[n]['version'] for n in CI[:4]) + ' and\n' + B[CI[4]]['version'] + '; round 148, `verify/round148/README.md`): every instruction on their screens is\na whole sentence that says what to press, tap or type. No calculation was changed,\nand the web pages were not changed. Each was Checked on the Virtual Calculator\nthat day ("No errors in the program"), and `CipherLab_hpprgm.zip` holds the\nchecked files.', 1),
]
for n in ('Roulette', 'Blackjack', 'Keno'):
    EDITS += [('extras/games/README.md', old(n), file(n), 2), ('extras/games/README.md', old(n)[:-4] + '_checked.zip', file(n)[:-4] + '_checked.zip', 1)]
EDITS.append(('extras/games/README.md', 'as the Virtual Calculator wrote it back after Check on 23 December 2026, collected before anything ran, with a note on how to load it (round 134).', 'as the Virtual Calculator wrote it back after Check on 29 December 2026, collected before anything ran, with a note on how to load it (round 148).', 1))
for n in ('FieldLab', 'TrussLab', 'MandelLab', 'SpatterLab', 'ChaosLab', 'LorenzLab'): EDITS.append(('extras/showcase/README.md', '| `' + old(n) + '` |', '| `' + file(n) + '` |', 1))
for i, n in enumerate(CI): EDITS.append(('cipherlab/README.md', '| %d | %s | %s |' % (i + 1, n, '%s.%02d' % (B[n]['version'][0], int(B[n]['version'][2:]) - 1)), '| %d | %s | %s |' % (i + 1, n, B[n]['version']), 1))
done = {}; bad = []


def load(p):
    if p not in done: done[p] = io.open(p, encoding='utf-8', newline='').read()
    return done[p].replace('\r\n', '\n'), '\r\n' in done[p]


def put(p, s, crlf): done[p] = s.replace('\n', '\r\n') if crlf else s


for p, a, b, n in EDITS:
    s, crlf = load(p); k = s.count(a)
    if n is None:                                                            # the last one of several
        if not k: bad.append('%s: not found: %r' % (p, a[:90])); continue
        i = s.rindex(a); s = s[:i] + b + s[i + len(a):]
    elif k != n: bad.append('%s: stands %d times, not %d: %r' % (p, k, n, a[:90])); continue
    else: s = s.replace(a, b)
    put(p, s, crlf)
s, crlf = load(V); rows = s.split('\n'); at = [i for i, l in enumerate(rows) if l.startswith(FOLDER147)]
if len(at) != 1: bad.append('verify/README.md: %d lines begin as round 147\'s folder line does' % len(at))
else: rows[at[0] + 1:at[0] + 1] = ['', FOLDER148]; put(V, '\n'.join(rows), crlf)
if bad: sys.exit('make_docs:\n  ' + '\n  '.join(bad))
new_zip = open(PACK, 'rb').read()
notes = '''# Starter pack v59: notes (29 December 2026)

Built by `tools/make_starter_pack_v10.py v59 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 148 gave every program its next version: each instruction on a screen is a whole sentence that says what to press, tap, drag or type (%s). `verify/round148/README.md` is the account of the programs and of the tests, and `docs/changes/` has a note for each program.

## What changed

- **All 71 programs' files and Sudoku's** are new.
- **`READ_ME_FIRST.txt`** names v59, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v58's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round148/pack_v59_pass1_output.txt`). The files went onto a factory-clean Virtual Calculator and were Checked there: "No errors in the program", 72 of 72. Nothing was run on those files: the calculator was closed after Check, and the files it wrote back were copied out (`verify/round148/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round148/pack_v59_pass2_output.txt`).
- `verify/round148/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v58.

What was run on the Virtual Calculator, and what it showed, is in `verify/round148/calculator_check.md`: that was on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], YES)
NUMBERS = ('| | v4d | v4e |\n|---|---|---|\n| Characters of the 71 programs by the cable | %s | %s |\n| Reports of a G1 | %s | %s |\n| Reports of a G2 | %s | %s |\n| Names, today\'s and the older ones | %s | %s |\n\nThe largest Sample is Sample %s, %s characters; the limit is 1,500,000. By the page\'s own waits %s, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page\'s "three to five minutes" stays.'
           % (c(O['chars']), c(N['chars']), c(O['g1']), c(N['g1']), c(O['g2']), c(N['g2']), c(O['room']), c(N['room']), top[0][1:], c(top[3]), FLOORS))
RAND = (re.findall(r'(\d+) of (\d+) programs.*the same', read(R + 'random_use_output.txt')) or [('?', '?')])[-1] if there('random_use_output.txt') else ('?', '?')
RM = read(R + 'README.md')
for m, t in (('@TEXTS@', c(TEXTS)), ('@SUITE@', SUITE), ('@RANDOM@', 'the same in %s of %s' % RAND), ('@SEEN@', CAL['seen']), ('@LOADER@', P(LOADER)), ('@CABLE@', P(CABLE)), ('@CORE@', P(CORE)), ('@DATA@', P(DATA)), ('@A11Y@', P(A11Y)), ('@ICONS@', P(ICONS)), ('@COMPARE@', P(COMPARE)), ('@NUMBERS@', NUMBERS)): RM = RM.replace(m, t)
if DRY: sys.exit(print('make_docs --dry: every old text was found (%d changes in %d files); nothing written' % (len(EDITS) + 1, len(done))))
if '@' in re.sub(r'`[^`]*`', '', RM): sys.exit('make_docs: a mark is left in README.md')
for p, s in done.items(): io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v59_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes); io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d changes in %d files, and the pack\'s note' % (len(EDITS) + 1, len(done)))
