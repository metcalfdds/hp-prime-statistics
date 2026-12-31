#!/usr/bin/env python3
"""make_docs.py -- round 152 (31 Dec 2026): the documents that name the two Loader pages, the bundle, or the tools, by exact replacements (each old
text must stand exactly as often as this script says, or nothing is written), and the entries of the READMEs.  Every number is read from the saved
outputs of this folder, and a failed check stops the script.   python3 verify/round152/make_docs.py     Run once, after every test of the round."""
import io, os, re, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); R = 'verify/round152/'
read = lambda p: io.open(p, encoding='utf-8', newline='').read()


def tally(p):
    m = re.findall(r'^(\d+) PASS, (\d+) FAIL', read(R + p), re.M)
    if not m or m[-1][1] != '0': sys.exit('make_docs: %s has failed checks or no count' % p)
    return int(m[-1][0])


LOADER, CABLE, A11Y, DATA, CORE, ICONS, COMPARE, SAME = (tally(f) for f in ('test_loader_v4h_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v20_output.txt', 'test_core_v2_output.txt',
                                                                            'icons_check_output.txt', 'compare_pages_output.txt', 'disclaimer_check_output.txt'))
for f, want in (('current_check_output.txt', '0 failed'), ('oxford_comma_output.txt', ': 0 new'), ('count_words_output.txt', ' 0 '), ('beta_bundle_check_output.txt', '0 wrong')):
    if want not in read(R + f): sys.exit('make_docs: %s does not hold %r' % (f, want))
if LOADER != 203: sys.exit('make_docs: the Loader test has %d checks, and v4g\'s had 203' % LOADER)
P = lambda n: '%d PASS, 0 FAIL' % n
SAID = 'Roger, 31 December 2026: "change the color and size of the "Home" and "Back" buttons so they are easrier to see"'
K, L, D, V, T = 'CLAUDE.md', 'prime-loader/README.md', 'data-loader/README.md', 'verify/README.md', 'tools/README.md'
G_HEAD, D_HEAD, V_HEAD = '### What v4g changes (30 December 2026): the disclaimer\n', '**30 December 2026, v19: the disclaimer (round 151).**', '**One disclaimer on every page: the Prime Loader v4g, the Data Loader v19, and Beta Bundle 7**'
EDITS = [
    (K, 'and 7 (round 151) holds the same pack with the Loader v4g and the Data Loader v19.', '7 (round 151) holds the same pack with the Loader v4g and the Data Loader v19, and 8 (round 152) holds it with the Loader v4h and the Data Loader v20.', 1),
    (K, 'edit `page_template_v19.html` or', 'edit `page_template_v20.html` or', 1), (K, '`node tests/page_check_v19.js` (the page in Chromium; Playwright)', '`node tests/page_check_v20.js` (the page in Chromium; Playwright)', 1),
    (K, 'which `build_page_v19.py` reads from `programs/`', 'which `build_page_v20.py` reads from `programs/`', 1), (K, 'and `tests/page_check_v19.js` reads the current Prime Loader', 'and `tests/page_check_v20.js` reads the current Prime Loader', 1),
    (K, '(`prime-loader/`, v4g since 30 Dec 2026, which is v4f\'s page with the disclaimer of round 151 at its foot;', '(`prime-loader/`, v4h since 31 Dec 2026, which is v4g\'s page with the bigger and brighter Back and Home buttons of round 152; v4g, of 30 Dec 2026, was v4f\'s page with the disclaimer of round 151 at its foot;', 1),
    (K, 'and `node verify/round151/icons_check.js` (its next version', 'and `node verify/round152/icons_check.js` (its next version', 1),
    (K, '(`tools/back_home_v1.html`; round 150;', '(`tools/back_home_v2.html`; round 150, and since round 152, 31 Dec 2026, 58 pixels high, Back in yellow and Home in magenta, as on Statisticles.com, because Roger asked for buttons that are easier to see;', 1),
    ('README.md', 'written by `tools/make_site_pages_v5.py`', 'written by `tools/make_site_pages_v6.py`', 1),
    (L, 'The page is one file, `PrimeLoader_v4g.html`, and', 'The page is one file, `PrimeLoader_v4h.html`, and', 1),
    (L, G_HEAD, '### What v4h changes (31 December 2026): bigger and brighter Back and Home buttons\n\nv4h is v4g\'s page, from the same starter pack v60. Its Back button and its Home button are 58 pixels high, where they were 44, with bigger letters, Back in yellow and Home in magenta, as on Statisticles.com ([round 152](../verify/round152/README.md); ' + SAID + '). '
     'Nothing else changed, and its programs are v4g\'s, byte for byte. `tests/test_loader_v4h.js`: ' + P(LOADER) + '; the cable\'s test: ' + P(CABLE) + '. **Not tried on a real calculator\'s cable, and not opened on a phone or a tablet.**\n\n' + G_HEAD, 1),
    (L, '| `PrimeLoader_v4g.html` | The page, built: open this one.', '| `PrimeLoader_v4h.html` | The page, built: open this one.', 1), (L, '| `loader_template_v4g.html` | The page\'s source,', '| `loader_template_v4h.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4g.py` | `python3 build_loader_v4g.py ', '| `build_loader_v4h.py` | `python3 build_loader_v4h.py ', 1), (L, '| `tests/test_loader_v4g.js` | The Chromium test: `node tests/test_loader_v4g.js PrimeLoader_v4g.html', '| `tests/test_loader_v4h.js` | The Chromium test: `node tests/test_loader_v4h.js PrimeLoader_v4h.html', 1),
    (L, '`node tests/run_in_parts_v1.js tests/test_loader_v4g.js PrimeLoader_v4g.html', '`node tests/run_in_parts_v1.js tests/test_loader_v4h.js PrimeLoader_v4h.html', 1), (L, '203 for v4c to v4f, and 203 for v4g', '203 for v4c to v4h', 1),
    (D, 'Or download `DataLoader_v19.html` (on GitHub', 'Or download `DataLoader_v20.html` (on GitHub', 1), (D, '| `DataLoader_v19.html` | The page, built; open this one. |', '| `DataLoader_v20.html` | The page, built; open this one. |', 1),
    (D, '| `page_template_v19.html` |', '| `page_template_v20.html` |', 1), (D, '| `build_page_v19.py` |', '| `build_page_v20.py` |', 1), (D, 'together into `DataLoader_v19.html`,', 'together into `DataLoader_v20.html`,', 1), (D, '| `tests/page_check_v19.js` |', '| `tests/page_check_v20.js` |', 1),
    (D, D_HEAD, '**31 December 2026, v20: bigger and brighter Back and Home buttons (round 152).** They are 58 pixels high, where they were 44, Back in yellow and Home in magenta, as on Statisticles.com. Nothing the page computes or writes has changed. `tests/page_check_v20.js`: ' + P(DATA) + '; `tests/test_core_v2.js`: ' + P(CORE) + '.\n\n' + D_HEAD, 1),
    (T, '| `disclaimer_v1.txt`, `disclaimer_check_v1.py` |', '| `back_home_v2.html` | **The Back button and the Home button** (31 December 2026, round 152; v1 was round 150\'s): the code that every page of the site that stays open has, once, word for word. |\n| `disclaimer_v1.txt`, `disclaimer_check_v1.py` |', 1),
    (T, '`python3 tools/make_beta_bundle_v4.py 7 "30 December 2026"` makes it', '`python3 tools/make_beta_bundle_v4.py 8 "31 December 2026"` makes it', 1),
    ('docs/programmer-notes/TestingTools.md', '(`prime-loader/tests/test_loader_v4g.js`)', '(`prime-loader/tests/test_loader_v4h.js`)', 1),
    (V, V_HEAD, '**Bigger and brighter Back and Home buttons, and the words of three older notes: the Prime Loader v4h, the Data Loader v20, Beta Bundle 8, and Lessons Learned v7zzzzd** (31 December 2026, round 152; `verify/round152/`, whose README is the round\'s account). ' + SAID + '. No program, candidate, or starter pack changed. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d and page %d; the accessibility check %d; the icon, Back, and Home %d; the new pages against the old ones %d; the disclaimer %d.\n\n' % (LOADER, CABLE, CORE, DATA, A11Y, ICONS, COMPARE, SAME) + V_HEAD, 1),
    (V, '**`round151/`** (30 December 2026):', '**`round152/`** (31 December 2026): bigger and brighter Back and Home buttons on every page of the site, and the words of three older notes. The script that put the buttons in (`make_round152.py`), the checks of the pages (`icons_check.js`, `compare_pages.py`), the script that wrote the documents, and the saved outputs.\n\n**`round151/`** (30 December 2026):', 1)]
done = {}; bad = []
for p, a, b, n in EDITS:
    s = done.get(p) or read(p)
    if '\r\n' in s: a, b = a.replace('\n', '\r\n'), b.replace('\n', '\r\n')
    if s.count(a) != n: bad.append('%s: stands %d times, not %d: %s' % (p, s.count(a), n, a[:100]))
    done[p] = s.replace(a, b)
README = '''# Round 152: bigger Back and Home buttons, and the words of three older notes (31 December 2026)

## Why

Roger, 31 December 2026, of the two buttons that float at the foot of every page: "change the color and size of the "Home" and "Back" buttons so they are easrier to see". The pages of Statisticles.com and bitemark.us got them that morning, and he said yes to the pages here.

The same day he asked for other words where our notes speak of recent books on calculators in which we found errors.

## The buttons

`tools/back_home_v2.html` takes the place of `tools/back_home_v1.html`. What the buttons do has not changed.

| | Before | Now |
|---|---|---|
| Height | 44 pixels | 58 pixels |
| Letters | 15 pixels | 20 pixels, heavier |
| Back | dark letters on cream | dark purple letters on yellow, a contrast of 10.8 to 1 |
| Home | dark letters on teal | white letters on magenta, a contrast of 5.4 to 1 |
| Around each | a dark shadow | a white ring and a soft shadow, so that it stands out on a light page and on a dark one |

| Where | How |
|---|---|
| The front page, the five pages of CipherLab, and the twelve of the Math Labs | The new code takes the place of the old code. |
| The program index and the list of the Math Labs | `tools/make_site_pages_v6.py` writes it. |
| The Prime Loader, now v4h, and the Data Loader, now v20 | The code is in their templates. A page that changes gets a new name. |
| The Beta Bundle, now number 8 | It holds the two new loader pages. |

**No program, no candidate, and no starter pack changed.**

## The words of the older notes

The notes of rounds 71 and 80 tell what the Virtual Calculator did with programs that were printed in two recent books. They keep every fact about the calculator, because a programmer can use it, and they no longer name the books. The note of round 80 now says: "We hesitate to recommend the manual, because we found a number of errors in it: the reader is advised to check its computations carefully, and to run Check on its programs to make sure that they really work, before trying to use them." The files are `CLAUDE.md` (with the rule for later notes), `docs/test-status.md`, `tools/prime_facts_v1.py` (a comment), `verify/README.md`, `verify/round71/`, `verify/round80/`, and Lessons Learned, which takes its next letter, v7zzzzd. The words were changed by exact replacements, each counted. `verify/round71/make_round71.py` has the new words too, so its text is not the one that ran on 8 December 2026.

## The front README

Roger changed the front README himself on 31 December 2026: it speaks of five volumes now. This round added three commas and took out one colon.

## The results

| Check | Result | Saved output |
|---|---|---|
| The new pages are the old ones but for the buttons and the names of files, and the Loader's 85 embedded files are the same, byte for byte (`compare_pages.py`) | %s | `compare_pages_output.txt` |
| Every page in Chromium: the icon, no error, Back and Home in the new size and colors and in sight at 1280 and at 390 pixels, where each of them leads, and the pages written by hand against the ones before (`icons_check.js`) | %s | `icons_check_output.txt` |
| The Prime Loader's page (`test_loader_v4h.js`) | %s | `test_loader_v4h_output.txt` |
| The cable's code (`test_usb_core_v3d.js`) | %s | `usbtest_output.txt` |
| The Data Loader's encoder and page | %s; %s | `test_core_v2_output.txt`, `page_check_v20_output.txt` |
| Both loader pages against WCAG 2.1 AA | %s | `pages_a11y_v1_output.txt` |
| The disclaimer on every page (`tools/disclaimer_check_v1.py`) | %s | `disclaimer_check_output.txt` |
| What a student gets is the newest version (`tools/current_check_v3.py`) | 0 failed | `current_check_output.txt` |
| Beta Bundle 8 (`tools/make_beta_bundle_v4.py --check`) | 119 files, 0 wrong | `beta_bundle_check_output.txt` |
| The serial comma, and no exact number of our programs | 0 new; 0 found | `oxford_comma_output.txt`, `count_words_output.txt` |

The saved tests of the programs were not run again, because no program changed. Nine of the pages were looked at in Chromium at 1280 and at 390 pixels, at the top and at the foot. **None was opened on an iPhone, an iPad, or an Android phone, and the Prime Loader v4h was not tried on a real calculator's cable.**
''' % tuple(P(n) for n in (COMPARE, ICONS, LOADER, CABLE, CORE, DATA, A11Y, SAME))
if '--dry' in sys.argv: sys.exit('\n'.join(bad) or 'dry run: every text was found')
if bad: sys.exit('make_docs: nothing written\n' + '\n'.join(bad))
for p, s in done.items(): io.open(p, 'w', encoding='utf-8', newline='').write(s)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(README); print('wrote', len(done) + 1, 'documents')
