#!/usr/bin/env python3
"""make_docs.py -- round 153 (31 Dec 2026): the documents that name CICatcher's version, the starter pack, the Prime Loader,
or the Beta Bundle, by exact replacements (each old text must stand exactly as often as this script says, or nothing is
written); the guide to CICatcher, which quotes its screens; the entry of verify/README.md; docs/changes/
CICatcher_beta_ver10_CHANGES.md and StarterPack_v61_NOTES.md; and the results in this folder's README.md.  Every number
is read from the saved outputs of this folder, and a failed check stops the script.
    python3 verify/round153/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
Run once, after every test of the round.  The books, the slides, and the website are not touched here.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round153/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v61.zip'
DRY = '--dry' in sys.argv
read = lambda p: io.open(p, encoding='utf-8').read()
there = lambda p: os.path.exists(R + p)


def tally(path):
    if DRY and not there(path): return 0
    m = re.findall(r'^(\d+) PASS, (\d+) FAIL', read(R + path), re.M)
    if not m or m[-1][1] != '0': sys.exit('make_docs: %s has failed checks or no count' % path)
    return int(m[-1][0])


def holds(path, want):
    if DRY and not there(path): return
    if want not in read(R + path): sys.exit('make_docs: %s does not hold %r' % (path, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE, ICONS, SAME = (tally(f) for f in (
    'test_loader_v4i_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v20_output.txt', 'test_core_v2_output.txt',
    'compare_downloads_output.txt', 'icons_check_output.txt', 'disclaimer_check_output.txt'))
if not DRY and LOADER != 203: sys.exit('make_docs: the Loader test has %d checks, and v4h\'s had 203' % LOADER)
holds('same_keys_output.txt', '11 checks, 0 failed')
holds('read_pictures_output.txt', '7 checks, 0 failed')
holds('opening_check_output.txt', '71 programs; the approved line in full on the first screen of 71, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
holds('fleet_names_output.txt', '72 files, 5534 routine names, 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
holds('static_checks_output.txt', '1 programs; 0 with a difference')
holds('random_use_output.txt', '1 of 1 programs: the new file and the old one end their 20 sessions the same way.'); holds('random_use_output.txt', '1 of them end all 20 sessions')
holds('clear_words_output.txt', '; 0 texts in the short form'); holds('oxford_comma_output.txt', ': 0 new'); holds('count_words_output.txt', ' 0 ')
holds('current_check_output.txt', '0 failed'); holds('beta_bundle_check_output.txt', 'Beta Bundle 9: 119 files compared with their sources, 0 wrong')
C = json.load(io.open(R + 'checks.json', encoding='utf-8')) if there('checks.json') or not DRY else dict(suite_failed=0, suite_tests=0, suite_checks=0, tests={'verify/standard/tests/test_CICatcher.py': 0})
if C['suite_failed']: sys.exit('make_docs: the suite has failed checks')
c = lambda n: format(n, ',')
SUITE = '%d tests, %s checks, 0 failed' % (C['suite_tests'], c(C['suite_checks']))
CITEST = C['tests']['verify/standard/tests/test_CICatcher.py']
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
O = json.loads(read('verify/round150/loader_counts.json'))                 # v4f's counts, which v4g and v4h kept
if (N['loader'], N['programs'], N['room'], O['room']) != ('v4i', 71, 729, 728) or N['volumes'] != O['volumes']:
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('loader', 'programs', 'room')})
moved = [(a[0][1:], a[1], b[3], a[3]) for a, b in zip(N['groups'], O['groups']) if a != b]      # the Samples whose size changed: number, title, then, now
if len(moved) != 1 or any(a[:3] != b[:3] for a, b in zip(N['groups'], O['groups'])):
    sys.exit('make_docs: one Sample should have another size than in v4h, and none another number, title, or count of programs')
top = max(N['groups'], key=lambda g: g[3])
if top[3] >= 1500000: sys.exit('make_docs: a Sample is over the limit')
MB = len(open('prime-loader/PrimeLoader_v4i.html', 'rb').read().replace(b'\r\n', b'\n')) / 1e6          # as git holds it
FLOOR = re.search(r'The floors run from (\d+) min (\d+) s to (\d+) min (\d+) s\.', read(R + 'cable_time_estimate_output.txt'))
if not FLOOR or not 2 <= int(FLOOR.group(1)) or int(FLOOR.group(3)) > 4:
    sys.exit('make_docs: the page\'s sentence "three to five minutes" has to be looked at again: %s' % (FLOOR and FLOOR.group(0)))
FLOORS = 'no Sample can take less than %s minutes %s seconds, and the longest on a G1 no less than %s minutes %s' % FLOOR.groups()
SAMPLES = '; '.join('Sample %s, %s, is %s characters (%s before)' % (n, t, c(now), c(then)) for n, t, then, now in moved)
P = lambda n: '%d PASS, 0 FAIL' % n

YES = 'Roger, 31 December 2026, when he was asked whether this wording should go into the program while the programs are held: "Yes change Disparity Lab footer and CICatcher wording"'
LINE = 'Batting average: in the long run, about 95 hits (blue) in 100.'
K, L, T, V, G, TR = 'CLAUDE.md', 'prime-loader/README.md', 'docs/programmer-notes/TestingTools.md', 'verify/README.md', 'docs/cicatcher-guide.md', 'tools/README.md'
SITE = 'tools/make_site_pages_v6.py'
V4H_HEAD = '### What v4h changes (31 December 2026): bigger and brighter Back and Home buttons\n'
V4I = ('### What v4i changes (31 December 2026): CICatcher beta ver10\n\n'
       'v4i is v4h\'s page built from starter pack v61, in which CICatcher has its next version: the line under its chart says "' + LINE + '", where it said "Promise", and a blue line is a hit '
       '([round 153](../verify/round153/README.md); ' + YES + '). The ten Samples keep their numbers, their titles, and their programs. ' + SAMPLES + '. The largest is still Sample ' + top[0][1:] + ', '
       + c(top[3]) + ' characters, and the limit is 1,500,000.\n\n'
       'The 71 programs are ' + c(N['chars']) + ' characters by the cable (' + c(O['chars']) + ' in v4h): ' + c(N['g1']) + ' reports of a G1 and ' + c(N['g2']) + ' of a G2. They can stand on a calculator under 729 '
       'names now (728 in v4h), because CICatcher\'s label of v4h became an older name. `verify/round153/cable_time_estimate.py` adds up the page\'s own waits: ' + FLOORS + ', before the time a calculator takes to '
       'answer. The page\'s sentence, "three to five minutes", stays. CICatcher\'s line in the list of programs asks "how many capture the true value?", where it asked "how many catch the truth?". Nothing else that the page does or says changed. `tests/test_loader_v4i.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. '
       '**Not tried on a real calculator\'s cable, and not opened on a phone or a tablet.**\n\n' % (LOADER, CABLE))
TOP = '**Bigger and brighter Back and Home buttons, and the words of three older notes: the Prime Loader v4h, the Data Loader v20, Beta Bundle 8, and Lessons Learned v7zzzzd** '
ENTRY = ('**CICatcher says "batting average" where it said "Promise": starter pack v61, the Prime Loader v4i, and Beta Bundle 9** (31 December 2026, round 153; `verify/round153/`, whose README is the round\'s '
         'account). The project decided on 25 December 2026 to say "batting average" where it said "promise" of a confidence level, and the slides of the CICatcher lesson have said so since 26 December. '
         + YES + '. (1) CICatcher beta ver10: the line under the chart begins "Batting average:", a blue line is a hit and a red line is a miss, the line that comes back to Home says "lines were hits", and Help '
         'says that an interval captures the true value. No calculation and no key was changed. (2) Starter pack v61: CICatcher\'s file is new; the other 70 programs\' files and Sudoku\'s are v60\'s, byte for '
         'byte. (3) The Prime Loader v4i is v4h\'s page built from that pack, and CICatcher\'s line in its list and in the index of programs asks "how many capture the true value?": ' + c(N['chars']) + ' characters, ' + c(N['g1']) + ' reports of a G1 and ' + c(N['g2']) + ' of a G2, 729 names. (4) Beta Bundle 9 '
         'holds the new pack and the new page. On the Virtual Calculator: "No errors in the program", and every screen whose words changed, in 49 photographs. Every saved test: ' + SUITE + '. The Loader\'s test '
         '%d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d and page %d; the accessibility check %d; the icon, Back, and Home %d; the downloads against the repository\'s text, against pack v60, and '
         'against Beta Bundle 8 %d. Not tried on a G1, a G2, an iPhone, or an iPad.\n\n' % (LOADER, CABLE, CORE, DATA, A11Y, ICONS, COMPARE))
FOLDER152 = '**`round152/`** (31 December 2026):'
FOLDER153 = ('**`round153/`** (31 December 2026): CICatcher\'s batting average. The script that builds CICatcher beta ver10 by exact replacements and measures every new text (`build.py`, `lines.json`); the check of the '
             'new file beside the old one with the same keys (`same_keys.py`); the gate and random use beside the old file; what was seen on the Virtual Calculator (`calculator_check.md`, the pictures in '
             '`calculator/`, and the script that measures them); the script that made the Loader\'s build, its test, and the cable\'s test, and that changed CICatcher\'s line in the Loader\'s list (`make_round153.py`); the comparison of the downloads with the repository, '
             'with pack v60, and with Beta Bundle 8; the script that changed the documents; and the saved outputs of every test.\n\n')
EDITS = [
    (K, 'make_starter_pack_v12.py v60 --kit $HPKIT', 'make_starter_pack_v12.py v61 --kit $HPKIT', 1),
    (K, ', and 8 (round 152) holds it with the Loader v4h and the Data Loader v20.', ', 8 (round 152) holds it with the Loader v4h and the Data Loader v20, and 9 (round 153) holds pack v61 with the Loader v4i and the Data Loader v20.', 1),
    (K, '(`prime-loader/`, v4h since 31 Dec 2026, which is v4g\'s page with the bigger and brighter Back and Home buttons of round 152; ',
     '(`prime-loader/`, v4i since 31 Dec 2026, which is v4h\'s page built from starter pack v61, with CICatcher beta ver10 (round 153); v4h, of the same day, was v4g\'s page with the bigger and brighter Back and Home buttons of round 152; ', 1),
    (L, 'The page is one file, `PrimeLoader_v4h.html`, and', 'The page is one file, `PrimeLoader_v4i.html`, and', 1),
    (L, V4H_HEAD, V4I + V4H_HEAD, 1),
    (L, '| `PrimeLoader_v4h.html` | The page, built: open this one. About 4.9 MB,', '| `PrimeLoader_v4i.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v4h.html` | The page\'s source,', '| `loader_template_v4i.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4h.py` | `python3 build_loader_v4h.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip --kit', '| `build_loader_v4i.py` | `python3 build_loader_v4i.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v61.zip --kit', 1),
    (L, '| `tests/test_loader_v4h.js` | The Chromium test: `node tests/test_loader_v4h.js PrimeLoader_v4h.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip`',
     '| `tests/test_loader_v4i.js` | The Chromium test: `node tests/test_loader_v4i.js PrimeLoader_v4i.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v61.zip`', 1),
    (L, '`node tests/run_in_parts_v1.js tests/test_loader_v4h.js PrimeLoader_v4h.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip`',
     '`node tests/run_in_parts_v1.js tests/test_loader_v4i.js PrimeLoader_v4i.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v61.zip`', 1),
    (L, '203 for v4c to v4h', '203 for v4c to v4i', 1),
    (T, '(`prime-loader/tests/test_loader_v4h.js`)', '(`prime-loader/tests/test_loader_v4i.js`)', 1),
    (T, '132 tests and 12,263 checks in the saved run of 30 December 2026 (round 150).', '%d tests and %s checks in the saved run of 31 December 2026 (round 153).' % (C['suite_tests'], c(C['suite_checks'])), 1),
    (TR, '`python3 tools/make_beta_bundle_v4.py 8 "31 December 2026"` makes it', '`python3 tools/make_beta_bundle_v4.py 9 "31 December 2026"` makes it', 1),
    (SITE, 'The Loader v4h (round 152) holds today\'s programs,', 'The Loader v4i (round 153) holds today\'s programs,', 1),
    (SITE, '# holds the programs of round 150.', '# holds the programs of round 153.', 1),
    (V, TOP, ENTRY + TOP, 1),
    (V, FOLDER152, FOLDER153 + FOLDER152, 1),
    # the guide quotes the screens, so it says what they say now
    (G, '- beta ver03 (22 Dec 2026): a sentence under the lines', '- beta ver10 (31 Dec 2026): the level is the method\'s **batting average**. A blue line is a hit, and a red line is a miss. The screens no longer say "Promise" or '
     '"caught", and this guide quotes them as they are now. `docs/changes/CICatcher_beta_ver10_CHANGES.md` has the details. **Not run on a G1, a G2, an iPhone, or an iPad.**\n- beta ver03 (22 Dec 2026): a sentence under the lines', 1),
    (G, 'A confidence level is a promise about a **method**, not about one interval. CICatcher knows the truth: the population mean', 'A confidence level is the batting average of a **method**, not a statement about one interval. CICatcher knows the true value: the population mean', 1),
    (G, 'and counts how many intervals catch the truth. At 95 %, about 95 of every 100 do. Any *one* interval either caught μ or did not; the 95 % is the method\'s long-run catch rate.',
     'and counts how many intervals capture the true value. At 95 %, about 95 of every 100 do. Any *one* interval is a hit or a miss; the 95 % is the method\'s batting average in the long run.', 1),
    (G, 'Some methods keep their promise (z and t, Wilson mostly). The textbook Wald interval for a small-sample proportion does not. The exact interval over-keeps it: its coverage',
     'Some methods bat at their level (z and t, Wilson mostly). The textbook Wald interval for a small-sample proportion falls short of it. The exact interval bats above it: its coverage', 1),
    (G, 'of the *population*, not to catch the mean.', 'of the *population*, not to capture the mean.', 1),
    (G, '| Green vertical line | the truth (μ or p), which the method never sees |', '| Green vertical line | the true value (μ or p), which the method never sees |', 1),
    (G, '| **Blue** line | this interval caught the truth |\n| **Red** line | this interval missed |', '| **Blue** line | a hit: this interval captured the true value |\n| **Red** line | a miss: this interval missed it |', 1),
    (G, '| Header, line 1 | "caught 47 of 50 (94.0 %), all 237: 95.4 %":', '| Header, line 1 | "hits: 47 of 50 (94.0 %), all 237: 95.4 %":', 1),
    (G, '| Bottom panel | "Promise: in the long run about 95 of 100 lines catch μ (blue).", which follows the level,', '| Bottom panel | "' + LINE + '", which follows the level,', 1),
    (G, '(the truth ± 6.5 standard errors)', '(the true value ± 6.5 standard errors)', 1),
    (G, 'the lowest level at which it would have caught the truth, so', 'the lowest level at which it would have captured the true value, so', 1),
    (G, 'the green truth tick, the interval and x̄ beneath them,', 'the green tick of the true value, the interval with x̄ beneath them,', 1),
    (G, '`proportion 3/20 = 0.15: -0.01 to 0.31, caught` (Wald)', '`proportion 3/20 = 0.15: -0.01 to 0.31, a hit` (Wald)', 1),
    (G, '1. **95 % of WHAT?** The method\'s long-run catch rate. Say "we are 95 % confident", meaning the method catches the truth 95 % of the time,',
     '1. **95 % of WHAT?** The method\'s batting average in the long run. Say "we are 95 % confident", meaning the method captures the true value 95 % of the time,', 1),
    (G, 'Using z with s at n = 10 would catch only **91.8 %**.', 'Using z with s at n = 10 would capture only **91.8 %**.', 1),
    (G, 'At p = 0.10, n = 20, Wald catches only **87.6 %**', 'At p = 0.10, n = 20, Wald captures only **87.6 %**', 1),
    (G, 'never has zero width, and catches **95.7 %**.', 'never has zero width, and captures **95.7 %**.', 1),
    (G, 'so no interval can catch exactly 95 % at every p.', 'so no interval can capture exactly 95 % at every p.', 1),
    (G, 'At p = 0.10, n = 20 it catches **98.9 %** (Wilson 95.7 %, Wald 87.6 %). At 80 % or 90 % it still catches **95.7 %**.', 'At p = 0.10, n = 20 it captures **98.9 %** (Wilson 95.7 %, Wald 87.6 %). At 80 % or 90 % it still captures **95.7 %**.', 1),
    (G, '- Wald at 99 % *still* catches under 88 %, because the p̂ = 0 samples can never be caught.', '- Wald at 99 % *still* captures under 88 %, because a sample with p̂ = 0 can never be a hit.', 1),
    (G, '- `CQ_HITS`: how many caught the truth at the final level.\n- `CQ_COVER`: their ratio, the long-run catch rate.', '- `CQ_HITS`: how many captured the true value at the final level.\n- `CQ_COVER`: their ratio, the run\'s batting average.', 1),
    (G, '`CICatcher: 49 of 50 caught the truth (98.0 %) at 99.5 %, Exact, p = 0.10, n = 20; see CQ_COVER`', '`CICatcher: 49 of 50 lines were hits (98.0 %) at 99.5 %, Exact, p = 0.10, n = 20; see CQ_COVER`', 1),
    (G, 'the rate settles near 99 %, above the promise.', 'the rate settles near 99 %, above the level.', 1),
    (G, 'Ask why a method that "promises 80 %" catches 96 %, and', 'Ask why a method whose level is 80 % captures 96 %, and', 1),
]
done = {}


def load(path):
    if path not in done: done[path] = io.open(path, encoding='utf-8', newline='').read()
    return done[path].replace('\r\n', '\n'), '\r\n' in done[path]


bad = []
for path, old, new, n in EDITS:
    s, crlf = load(path); k = s.count(old)
    if k != n: bad.append('%s: the old text stands %d times, not %d: %r' % (path, k, n, old[:100]))
    s = s.replace(old, new); done[path] = s.replace('\n', '\r\n') if crlf else s
left = re.findall(r'(?i)[^.|\n]*\b(?:caught|catch(?:es)?|promis\w*)\b[^.|\n]*', load(G)[0])
KEEP = ('beta ver03 (22 Dec 2026)', '"catch level"', 'the catch-level bookkeeping', 'The screens no longer say')          # what an older version did, and the name of a number in the program's own notes
left = [x.strip()[:110] for x in left if not any(k in x for k in KEEP)]
if left: bad.append('docs/cicatcher-guide.md still has the old words: %r' % left)

# the note of the program
B = json.load(io.open(R + 'built.json', encoding='utf-8'))['CICatcher']
note = '''# CICatcher_beta_ver10: changes (31 December 2026)

Round 153: the batting average. Everything in the note of beta ver09 still holds, except where a line here says otherwise. `python3 verify/round153/build.py` builds this version from beta ver09, and `verify/round153/lines.json` holds every changed text.

## Why

The project decided on 25 December 2026 to "Use "batting average" throughout the series in place of "promise" when explaining confidence levels." Roger, 26 December 2026: "I don't like the 'promise' in the CICatcher... we're supposed to change that to the batting average analogy instead", and: "I don't care for "catches the truth" even though it's called CICatcher....say "capture" or something else." The slides of the lesson have had the new words since then. %s.

## What changed

A blue line is a hit, and a red line is a miss. The level is the method's batting average: the proportion of its intervals that capture the true value in the long run. No calculation and no key was changed.

| Where | What the screen said | What it says now |
|---|---|---|
| First line of the screen | `caught 47 of 50 (94.0 %%),` | `hits: 47 of 50 (94.0 %%),` |
| Under the chart, a mean | `Promise: in the long run about 95 of 100 lines catch μ (blue).` | `Batting average: in the long run, about 95 hits (blue) in 100.` |
| Under the chart, Wald | `Promise: about 95 of 100 lines catch p; Wald often catches fewer.` | `Target batting average: 95 hits in 100, but Wald often falls short.` |
| Under the chart, Wilson | `Promise: about 95 of 100 lines catch p, on average over p.` | `Batting average: about 95 hits in 100, averaged over every p.` |
| Under the chart, Exact | `Promise: 95 of 100 lines catch p, or more (Exact).` | `Batting average: at least 95 hits (blue) in 100, whatever p is.` |
| Under the chart, a tolerance interval | `Promise: in the long run about 95 of 100 lines hold 90 %% (blue).` | `Batting average: about 95 hits in 100. A hit holds 90 %% or more.` |
| A line that was tapped | `..., caught` | `..., a hit` |
| The line that comes back to Home | `CICatcher: 47 of 50 caught the truth (94.0 %%) at 95 %%, ...` | `CICatcher: 47 of 50 lines were hits (94.0 %%) at 95 %%, ...` |
| Help 1/8 | `The green line is the truth (μ or p): the method never sees it. A blue line caught it (the interval contains it); a red line missed it.` | `The green line is the true value (μ or p). The method never sees it. A blue line captured it. A red line missed it.` |
| Help 1/8 | `The 95 %% is the proportion of intervals the METHOD catches in the long run, not a property of any one interval.` | `The 95 %% is the METHOD's batting average: the proportion of its intervals that capture the true value in the long run. It is not a property of any one interval.` |
| Help 1/8 | `Keep adding samples: the 'all' rate at the top of the screen settles near the confidence level.` | `Keep adding samples: the 'all' rate at the top of the screen is the batting average so far. It settles near the confidence level.` |
| Help 1/8 | `Any one interval either caught μ or missed it.` | `Any one interval is a hit or a miss: it captured μ, or it missed it.` |
| Help 2/8 | `red lines turn blue, and the proportion caught rises. 99 %% catches more,` | `red lines turn blue, and the batting average rises. 99 %% captures more,` |
| Help 5/8 | `The level is the proportion of samples whose line holds its 90 %%: the 'all' rate at the top settles near it.` | `The level is the batting average: the proportion of samples whose line holds its 90 %%. The 'all' rate at the top settles near it.` |
| Help 1/8 to 6/8, every other place | `the truth`, `catch`, `catches`, `caught` | `the true value`, `capture`, `captures`, `captured` |

A tolerance interval's first line ("47 of 50 hold it") and its line that comes back to Home did not change, and neither did a tapped line that missed ("missed by 2.0").

The line that comes back to Home says "lines were hits", and not "captured the true value", because the Program Catalog shows it in a box of five rows, and the longer words would need more (`verify/round153/README.md`).

## Checks

- `verify/standard/tests/test_CICatcher.py`, with eleven of its lines changed to the new words (`verify/round153/update_tests.py`): %d checks, 0 failed.
- Every saved test: %s (`verify/round153/all_tests_output.txt`).
- `verify/round153/build.py` measured every new text in the calculator's letter widths, with its widest numbers: each fits its place.
- `verify/round153/same_keys.py` ran this file beside beta ver09 in the PC runner with the same keys, taps, and random numbers, in 308 sessions: the two show and return the same, but for the new words (11 checks, 0 failed).
- The gate, the case scan, and the screen-text check give this file what they gave beta ver09 (`verify/round153/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver09 end every session the same way (`verify/round153/random_use_output.txt`).
- The Virtual Calculator, on a factory-clean calculator: Check says "No errors in the program". On a second clean calculator the program was taken through every screen whose words changed, in 201 steps, and 49 photographs were looked at. The 22 that show a changed text are in `verify/round153/calculator/`, and `verify/round153/read_pictures.py` measured where the new lines end in them: 7 checks, 0 failed (`verify/round153/calculator_check.md`).

**Not run on a G1, a G2, an iPhone, or an iPad.**

## To try on a calculator

1. Start CICatcher from the Program Catalog, keep the example numbers, and tap +50. The first line should begin "hits:", and the line under the chart should begin "Batting average:".
2. Tap a blue line and then a red one. The panel should end ", a hit" for the blue line and ", missed by" with a number for the red one.
3. Open Menu, then Help, and read pages 1 to 6. No line should run past the frame, and no word should stand alone on a line.
4. Quit from the menu. The box in the Program Catalog should end `see CQ_COVER"`.
''' % (YES, CITEST, SUITE)


# the note of the pack
def files(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}


def from_git(path):
    for k in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', k + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK': return r.stdout
    sys.exit('make_docs: %s cannot be read from git' % path)


new_zip = open(PACK, 'rb').read()
a, b = files(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v60.zip')), files(new_zip)
if set(a) - set(b) != {'CICatcher_beta_ver09'} or set(b) - set(a) != {'CICatcher_beta_ver10'} or len(b) != 72 or any(a[n] != b[n] for n in b if n in a):
    sys.exit('make_docs: pack v61 is not v60 with one new file')
if read(R + 'checked_sha256.txt').split() != [hashlib.sha256(b['CICatcher_beta_ver10']).hexdigest(), 'CICatcher_beta_ver10.hpprgm']:
    sys.exit('make_docs: the pack does not hold the checked file')
notes = '''# Starter pack v61: notes (31 December 2026)

Built by `tools/make_starter_pack_v12.py v61 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 153 gave CICatcher its next version. The line under its chart says "%s", where it said "Promise", and a blue line is a hit. `verify/round153/README.md` is the account of the program and of the tests.

## What changed

- **One program's file**: `CICatcher_beta_ver10.hpprgm` is in the place of `CICatcher_beta_ver09.hpprgm`.
- **The other 70 programs' files and Sudoku's** are v60's, byte for byte.
- **`READ_ME_FIRST.txt`** names v61, and its table gives the new label.
- **The sample data** (`M1.hpmat`) is v60's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round153/pack_v61_pass1_output.txt`). CICatcher's new file went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program". Nothing was run on that file: the calculator was closed after Check, and the file that it wrote back was copied out (`verify/round153/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round153/pack_v61_pass2_output.txt`).
- `verify/round153/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v60.

What was run on the Virtual Calculator, and what it showed, is in `verify/round153/calculator_check.md`: that was a second pass, on a file that was thrown away, not on the file in this pack.

The zip is a little larger than v60 (3.30 MB, where v60 was 3.26 MB), because it was built on Windows, where Python's zip writer packs a little less tightly. What is inside is the same, file for file.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], LINE)

# this round's README: the results
NUMBERS = ('| | v4h | v4i |\n|---|---|---|\n| Characters of the 71 programs by the cable | %s | %s |\n| Reports of a G1 | %s | %s |\n| Reports of a G2 | %s | %s |\n'
           '| Names, today\'s and the older ones | 728 | 729 |\n\n%s. The largest Sample is still Sample %s, %s characters; the limit is 1,500,000. By the '
           'page\'s own waits %s, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page\'s "three to five minutes" stays.'
           % (c(O['chars']), c(N['chars']), c(O['g1']), c(N['g1']), c(O['g2']), c(N['g2']), SAMPLES, top[0][1:], c(top[3]), FLOORS))
RM = read(R + 'README.md')
for mark, text in (('@SUITE@', SUITE), ('@CITEST@', str(CITEST)), ('@LOADER@', P(LOADER)), ('@CABLE@', P(CABLE)), ('@CORE@', P(CORE)), ('@DATA@', P(DATA)), ('@A11Y@', P(A11Y)), ('@ICONS@', P(ICONS)),
                   ('@COMPARE@', P(COMPARE)), ('@SAME@', P(SAME)), ('@NUMBERS@', NUMBERS)):
    if RM.count(mark) != 1 and not (RM.count(mark) == 0 and '@' not in RM): bad.append('README.md has %s %d times' % (mark, RM.count(mark)))
    RM = RM.replace(mark, text)
if DRY: sys.exit('\n'.join(bad) or 'make_docs --dry: every old text was found (%d changes in %d files); nothing written' % (len(EDITS), len(done)))
if bad: sys.exit('make_docs: nothing written\n' + '\n'.join(bad))
for path, s in done.items(): io.open(path, 'w', encoding='utf-8', newline='').write(s)          # nothing is written unless every text was found
io.open('docs/changes/CICatcher_beta_ver10_CHANGES.md', 'w', encoding='utf-8', newline='\n').write(note)
io.open('docs/changes/StarterPack_v61_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d changes in %d files, two notes in docs/changes/, and the results in %sREADME.md' % (len(EDITS), len(done), R))
