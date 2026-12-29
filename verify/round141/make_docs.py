#!/usr/bin/env python3
"""make_docs.py -- round 141 (25 to 28 Dec 2026): the documents that name the starter pack, the Prime Loader and the Data
Loader's page, changed by exact replacement (each old text must stand exactly as often as this script says, or nothing
is written), the entry of verify/README.md, the rule of CLAUDE.md, and docs/changes/StarterPack_v54_NOTES.md.  The
numbers of the tests are read from this folder's saved outputs, the counts from loader_counts.json, the sizes of the
Samples from the build's output, and the tally of the first screens from edits.json.
    python3 verify/round141/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
The books speak of the first screens too: that text is ChatGPT's and is not touched here.
"""
import collections, hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round141/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip'
DRY = '--dry' in sys.argv
W = 'Teaching aid only. Not validated for clinical, forensic or legal use.'


def read(path):
    return io.open(path, encoding='utf-8').read()


def tally(path):
    if DRY and not os.path.exists(path):
        return 0
    last = read(path).strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if DRY and not m:
        return 0
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


def ends(path, want):
    if DRY and not os.path.exists(path):
        return
    if want not in read(path).strip().split('\n')[-3:]:
        sys.exit('make_docs: %s does not end with %r' % (path, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v3y_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v15_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
ends(R + 'opening_check_output.txt', '65 programs; the approved line in full on the first screen of 65; 0 with a fault')
ends(R + 'static_checks_output.txt', '65 programs; 0 with a difference or a tool that did not run')
ends(R + 'message_check_output.txt', '26 rates; 0 where the new message does not fit')
ends(R + 'read_pictures_output.txt', '65 programs; 0 with a fault')
ends(R + 'random_use_output.txt', '51 of them end all 60 sessions; in the others each stop is listed above with its reason.')
if 'programs; 0 with a fault. Not tried on a G1 or a G2.' not in read(R + 'calculator_check.md'):
    sys.exit('make_docs: calculator_check.md does not say 0 with a fault')
CURRENT = '' if DRY and not os.path.exists(R + 'current_check_output.txt') else read(R + 'current_check_output.txt').strip().split('\n')[-1].strip()
if CURRENT and not re.fullmatch(r'\d+ checks?, 0 failed.*|.*\b0 failed\b.*', CURRENT):
    sys.exit('make_docs: current_check_output.txt does not end with 0 failed: %r' % CURRENT)
C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['suite_failed']:
    sys.exit('make_docs: round 141 has failed checks')
SUITE_TESTS, SUITE_CHECKS = C['suite_tests'], C['suite_checks']
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
if (N['loader'], N['programs'], N['chars'], N['g1'], N['g2'], N['room']) != ('v3y', 65, 7520306, 238832, 14738, 558):
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('programs', 'chars', 'g1', 'g2', 'room')})
MB = os.path.getsize('prime-loader/PrimeLoader_v3y.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', read(R + 'build_loader_v3y_output.txt'), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
big = max(sizes, key=lambda k: int(sizes[k].replace(',', '')))
if big != '1' or sizes['1'] != '1,397,144':
    sys.exit('make_docs: the largest Sample is %s, %s characters' % (big, sizes[big]))
E = json.load(io.open(R + 'edits.json', encoding='utf-8'))['programs']
KIND = collections.Counter(v['first_screen'] for v in E.values())
OLD_WORDS = {' / '.join(v['was']) if isinstance(v['was'], list) else v['was'] for v in E.values() if v['first_screen'] == 'replaced'}
if (len(E), KIND['replaced'], KIND['added'], KIND['page'], len(OLD_WORDS)) != (65, 40, 14, 11, 18):
    sys.exit('make_docs: edits.json does not give 40 replaced, 14 added, 11 on the page, 18 old wordings: %r %d' % (KIND, len(OLD_WORDS)))
EST = read(R + 'cable_time_estimate_output.txt')
if 'Sample 1  13 programs, 1,397,144 characters: 545 names off, 2 min 44 s' not in EST or 'The floors run from 2 min 52 s to 3 min 46 s.' not in EST:
    sys.exit('make_docs: cable_time_estimate_output.txt does not give the times this script writes')

ASKED = ('ChatGPT, in the BUS, 24 December 2026: "Roger approved the teaching-aid warning. Approved opening wording for all programs: '
         '“' + W + '” Please use the same wording across the set, wrap it as needed, and verify it fits on the opening screens."')
TESTS = ('Every saved test: %d tests, %s checks, 0 failed. On the Virtual Calculator, each alone on a factory-clean calculator: '
         '"No errors in the program", 65 of 65, and the line whole on all 65 first screens (`calculator_check.md`). The Loader\'s test '
         '%d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d PASS, 0 FAIL; the accessibility check %d PASS, '
         '0 FAIL; the downloads against the repository\'s text %d PASS, 0 FAIL. Not tried on a G1 or a G2.'
         % (SUITE_TESTS, format(SUITE_CHECKS, ','), LOADER, CABLE, DATA, A11Y, COMPARE))

V3X_HEAD = '### What v3x changes (23 December 2026, night): PhotoGramLab, the 65th program\n'
V3Y = ('### What v3y changes (25 December 2026; built again on 28 December): the programs of round 141\n\n'
       'v3y is v3x\'s page built from starter pack v54, in which each of the 65 programs has its next version: every first screen '
       'now says "' + W + '" ([round 141](../verify/round141/README.md)). The ten Samples keep their numbers, their titles and their '
       'programs. The largest is still Sample 1, @S1@ characters (1,390,516 in v3x), and the limit is 1,500,000. FinanceLab is '
       '324,929 characters by the cable and EpiStats 322,732; each still goes in a Sample by itself, and StatDist, 251,523, stays '
       'under the 260,000 from which a program does.\n\n'
       'The 65 programs are 7,520,306 characters by the cable (7,489,698 in v3x): 238,832 reports of a G1 and 14,738 of a G2. They '
       'can stand on a calculator under 558 names now (493 in v3x), because each program\'s label of v3x became an older name, and '
       'the page takes the older ones off before a load, 0.3 seconds each. So making room before Sample 1 takes 2 minutes 44 '
       'seconds (2 minutes 24 in v3x). **One sentence of the page changed:** it said that a part of the course "takes three or four '
       'minutes"; it says "three to five minutes" now. `verify/round141/cable_time_estimate.py` adds up the page\'s own waits: no '
       'Sample can take less than 2 minutes 52 seconds, and Sample 1 on a G1 no less than 3 minutes 46, before the time a calculator '
       'takes to answer, which only a real calculator shows. A round that gives all 65 programs a new version adds 65 names, 19.5 '
       'seconds, to every Sample: the time now goes mostly to names that are not on the calculator, and a later version of the page '
       'should take off fewer. Nothing else the page does or says changed. `tests/test_loader_v3y.js`: %d PASS, 0 FAIL; the cable\'s '
       'test: %d PASS, 0 FAIL. **Not tried on a real G1 or G2, and not timed on one.**\n\n' % (LOADER, CABLE))
DL14 = '**23 December 2026, v14: DataLoad beta ver06 (round 136).**'
DL15 = ('**25 December 2026, v15: DataLoad beta ver07 (round 141).** DataLoad took beta ver07 in round 141 (its first screen says "' +
        W + '"), and the page names DataLoad as the Program Catalog shows it, so its three lines now say `DataLoad_beta_ver07`. The '
        'template is v14\'s word for word (`verify/round141/make_dl_v15.py`), and nothing the page computes or writes has changed. '
        '`tests/page_check_v15.js`: %d PASS, 0 FAIL; `tests/test_core_v2.js`: %d PASS, 0 FAIL ([round 141](../verify/round141/README.md)).\n\n'
        % (DATA, CORE))
TOP = '**The testing story, for Volume IV and Lessons Learned** (24 December 2026;'
ENTRY = ('**The same warning on the first screen of all 65 programs: starter pack v54, the Prime Loader v3y, the Data Loader v15** '
         '(25 to 28 December 2026, round 141; `verify/round141/`, whose README is the round\'s account). ' + ASKED + ' (1) Each of the 65 '
         'programs has its next version, and its first screen says those words: in 40 programs they took the place of a line that '
         'said something like it in 18 different wordings, 14 programs got a new line, and in 11 the page "try this first" carries '
         'it. A program\'s own more specific caution stays beside it, and FinanceLab also says "Not financial advice.". Help pages '
         'keep their words. (2) Four small mends: FinanceLab\'s message for the case where no number of periods works says what is '
         'wrong and fits its box whole; SampleLab\'s page of one sample subtracts the same way round as its other pages; StatDist\'s '
         'first line is spaced as in the other 64; ResampLab no longer stops with "Error: Invalid input" at values as small as '
         '0.00000000000000000002 (its axis asked `ROUND` for 21 decimals and the Prime takes 12: seen on the Virtual Calculator in '
         'beta ver09, the version that was out, and gone in beta ver10). No other calculation or screen changed. (3) Starter pack v54, the Prime Loader '
         'v3y and the Data Loader\'s page v15 are built from the files the Virtual Calculator wrote back after Check, with nothing '
         'run on them. The Loader counts 7,520,306 characters by cable, 238,832 reports of a G1 and 14,738 of a G2, and 558 names; '
         'its sentence on how long a part of the course takes says "three to five minutes" now. (4) Lessons Learned v7zzzzb. ' +
         TESTS + '\n\n')
FOLDER140 = '**`round140/`** (24 December 2026): BetaDistLab beta ver01, a candidate for Volume IV.'
FOLDER141 = ('**`round141/`** (25 to 28 December 2026): the same warning on the first screen of all 65 programs. The changes as data '
             '(`edits.json`) and the script that builds the programs from them; the first screens before and after; the checks of the '
             'first screens, of FinanceLab\'s message, of the gate, the case scan and the screen text beside the old files, and of 60 '
             'sessions of random use of each program, old and new; what was seen on the Virtual Calculator (`calculator_check.md`, '
             'five pictures of the 65 first screens, three of the message box, three of ResampLab with very small values before and '
             'after its mend); the list of rounding calls whose decimals a program works out; the scripts that made the Loader\'s build, its test, '
             'the cable\'s test, the Data Loader\'s page and the documents; the comparison of the downloads with the repository and '
             'with pack v53; and the saved outputs of every test.')
RULE_ANCHOR = '- **A program is an ordinary program, not an app** (15 Dec 2026, round 88;'
RULE = ('- **Every program\'s first screen carries the same warning** (25 Dec 2026, round 141; the wording is ChatGPT\'s, posted in '
        'the BUS on 24 Dec 2026 as approved by Roger): "' + W + '" It is 300 pixels wide in font 1, so it stands on one line where '
        'the screen has room for it and is wrapped where it has not (BurrLab, FDAES, ResampLab). In the 11 programs whose first '
        'screen is the page "try this first", that page carries it, in red above its last line. A program\'s own more specific '
        'caution stays beside it (FinanceLab: "Not financial advice."), and Help pages keep their words. A program called from Home '
        'with its numbers (`Norm3(100,15,115)`, `EpiStats2x2(20,80,10,90)`) shows no first screen, and so no warning. '
        '`verify/round141/opening_check.py` runs every program of `programs/` to its first screen and looks for the words; a '
        'candidate takes the line before it joins `programs/`. Sudoku, the games, the showcase programs and the Math Labs were not '
        'part of round 141.\n')
L = 'prime-loader/README.md'
T = 'docs/programmer-notes/TestingTools.md'
D = 'data-loader/README.md'
SITE = 'tools/make_site_pages_v1.py'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v53 --kit $HPKIT', 'make_starter_pack_v10.py v54 --kit $HPKIT', 1),
    ('CLAUDE.md', 'edit `page_template_v14.html` or `dl_core_v2.js`', 'edit `page_template_v15.html` or `dl_core_v2.js`', 1),
    ('CLAUDE.md', '`node tests/page_check_v14.js` (the page in Chromium; Playwright)', '`node tests/page_check_v15.js` (the page in Chromium; Playwright)', 1),
    ('CLAUDE.md', 'which `build_page_v14.py` reads from `programs/` (`DataLoad_beta_ver06` since v14, 23 Dec 2026, round 136)',
     'which `build_page_v15.py` reads from `programs/` (`DataLoad_beta_ver07` since v15, 25 Dec 2026, round 141)', 1),
    ('CLAUDE.md', '`tests/page_check_v14.js` reads the current Prime Loader', '`tests/page_check_v15.js` reads the current Prime Loader', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3x since 23 Dec 2026, which is v3w\'s page built from starter pack v53, with PhotoGramLab, the 65th '
                  'program, in Volume III and in Sample 5 (round 139); ',
     '(`prime-loader/`, v3y since 25 Dec 2026, which is v3x\'s page built from starter pack v54, with the 65 programs of round 141 and '
     'one sentence changed (a part of the course "takes three to five minutes" by the cable); v3x, of 23 Dec 2026, was v3w\'s page '
     'built from starter pack v53, with PhotoGramLab, the 65th program, in Volume III and in Sample 5 (round 139); ', 1),
    ('CLAUDE.md', RULE_ANCHOR, RULE + RULE_ANCHOR, 1),
    (L, 'The page is one file, `PrimeLoader_v3x.html`, and', 'The page is one file, `PrimeLoader_v3y.html`, and', 1),
    (L, V3X_HEAD, V3Y + V3X_HEAD, 1),
    (L, '| `PrimeLoader_v3x.html` | The page, built: open this one. About 4.7 MB, all 65 programs inside,',
     '| `PrimeLoader_v3y.html` | The page, built: open this one. About %.1f MB, all 65 programs inside,' % MB, 1),
    (L, '| `loader_template_v3x.html` | The page\'s source,', '| `loader_template_v3y.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3x.py` | `python3 build_loader_v3x.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip --kit',
     '| `build_loader_v3y.py` | `python3 build_loader_v3y.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip --kit', 1),
    (L, '| `tests/test_loader_v3x.js` | The Chromium test: `node tests/test_loader_v3x.js PrimeLoader_v3x.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip`',
     '| `tests/test_loader_v3y.js` | The Chromium test: `node tests/test_loader_v3y.js PrimeLoader_v3y.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v3x.js`)', '(`prime-loader/tests/test_loader_v3y.js`)', 1),
    (T, '125 tests and 11,490 checks in the saved run of 23 December 2026 (round 139).',
     '%d tests and %s checks in the saved run of 28 December 2026 (round 141).' % (SUITE_TESTS, format(SUITE_CHECKS, ',')), 1),
    (D, '(`programs/DataLoad_beta_ver06.txt`, in the starter pack; `DataLoad_beta_ver06` in the calculator\'s Program Catalog)',
     '(`programs/DataLoad_beta_ver07.txt`, in the starter pack; `DataLoad_beta_ver07` in the calculator\'s Program Catalog)', 1),
    (D, 'Or download `DataLoader_v14.html` (on GitHub', 'Or download `DataLoader_v15.html` (on GitHub', 1),
    (D, DL14, DL15 + DL14, 1),
    (D, '| `DataLoader_v14.html` | The page, built; open this one. |', '| `DataLoader_v15.html` | The page, built; open this one. |', 1),
    (D, '| `page_template_v14.html` | The page\'s source,', '| `page_template_v15.html` | The page\'s source,', 1),
    (D, '| `build_page_v14.py` | Puts the template,', '| `build_page_v15.py` | Puts the template,', 1),
    (D, 'together into `DataLoader_v14.html`, and writes `index.html`. |', 'together into `DataLoader_v15.html`, and writes `index.html`. |', 1),
    (D, '| `tests/page_check_v14.js` | Opens the page in Chromium', '| `tests/page_check_v15.js` | Opens the page in Chromium', 1),
    (SITE, '# a program whose text is no longer in programs/.  The Loader v3x (round 139) holds today\'s programs, so every link goes',
     '# a program whose text is no longer in programs/.  The Loader v3y (round 141) holds today\'s programs, so every link goes', 1),
    (SITE, '# holds the programs of round 139.', '# holds the programs of round 141.', 1),
    ('verify/README.md', TOP, ENTRY + TOP, 1),
]

done = {}


def load(path):
    if path not in done:
        done[path] = io.open(path, encoding='utf-8', newline='').read()
    raw = done[path]
    return raw.replace('\r\n', '\n'), '\r\n' in raw


for path, old, new, n in EDITS:
    s, crlf = load(path)
    c = s.count(old)
    if c != n:
        sys.exit('make_docs: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:90]))
    new = re.sub(r'@S(\d+)@', lambda m: sizes[m.group(1)], new)
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
# the folder's line goes after round 140's, which is one whole line
s, crlf = load('verify/README.md')
lines = s.split('\n')
at = [i for i, l in enumerate(lines) if l.startswith(FOLDER140)]
if len(at) != 1:
    sys.exit('make_docs: verify/README.md: %d lines begin as round 140\'s folder line does, not 1' % len(at))
lines[at[0] + 1:at[0] + 1] = ['', FOLDER141]
s = '\n'.join(lines)
done['verify/README.md'] = s.replace('\n', '\r\n') if crlf else s


# the pack's notes
def labels(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n).split('_')[0]: (os.path.basename(n)[-12:-7], z.read(n)) for n in z.namelist() if n.endswith('.hpprgm')}


def from_git(path):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', c + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    sys.exit('make_docs: %s cannot be read from git' % path)


new_zip = open(PACK, 'rb').read()
a, b = labels(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip')), labels(new_zip)
assert set(a) == set(b) and len(b) == 66
changed = sorted((n for n in b if a[n][0] != b[n][0]), key=str.lower)
assert len(changed) == 65 and all(int(b[n][0][3:]) == int(a[n][0][3:]) + 1 for n in changed), 'each of the 65 has the next version'
assert [n for n in b if a[n][0] == b[n][0]] == ['Sudoku'] and a['Sudoku'][1] == b['Sudoku'][1], 'Sudoku\'s file is v53\'s'
sha = dict(reversed(l.split('  ')) for l in read(R + 'checked_sha256.txt').split('\n') if l)
assert len(sha) == 65 and all(sha['%s_beta_%s.hpprgm' % (n, b[n][0])] == hashlib.sha256(b[n][1]).hexdigest() for n in changed), 'the pack holds the checked files'
rows = '\n'.join('| %s | %s | %s |' % (n, a[n][0], b[n][0]) for n in changed)
notes = '''# Starter pack v54: notes (28 December 2026)

Built by `tools/make_starter_pack_v10.py v54 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 141 gave each of the 65 programs its next version: every first screen now says "%s" (%s). `verify/round141/README.md` is the account of the programs and of the tests.

## What changed

- **All 65 programs' files**, in the table below, each in the place of the older one.
- **Sudoku's file** is v53's, byte for byte.
- **`READ_ME_FIRST.txt`** names v54, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v53's, byte for byte.

| Program | In v53 | In v54 |
|---|---|---|
%s

## What has been tested

- The first pass built the pack without checked files (`verify/round141/pack_v54_pass1_output.txt`). Each of the 65 new files went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program", 65 of 65. Nothing was run on these files: the calculator was closed after Check and the file it wrote back was kept (`verify/round141/calculator_check.md`; `verify/round141/checked_sha256.txt` has each file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round141/pack_v54_pass2_output.txt`).
- ResampLab's file was mended on 28 December, after those passes (a stop with very small values; the round's README). It was Checked again that day, alone on a factory-clean calculator, "No errors in the program", and the pack was built again with that file. The other 64 files are the ones Checked on 25 December.
- `verify/round141/compare_downloads.py` opened the finished zip and compared it with the repository again, 66 of 66, with the SHA-256 of the checked files, and with pack v53: all 65 programs have a new file, and Sudoku's did not change.

What was run on the Virtual Calculator, and what it showed (the first screen of each of the 65), is in `verify/round141/calculator_check.md`: that was a second pass, on files that were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], W, ASKED, rows)
# this round's README: its table of results takes the tallies read above (each mark stands once, or not at all on a second run)
RM = read(R + 'README.md')
for mark, text in (('@SUITE@', '%d tests, %s checks, 0 failed' % (SUITE_TESTS, format(SUITE_CHECKS, ','))), ('@LOADER@', '%d PASS, 0 FAIL' % LOADER),
                   ('@CABLE@', '%d PASS, 0 FAIL' % CABLE), ('@CORE@', '%d PASS, 0 FAIL' % CORE), ('@DATA@', '%d PASS, 0 FAIL' % DATA),
                   ('@A11Y@', '%d PASS, 0 FAIL' % A11Y), ('@COMPARE@', '%d PASS, 0 FAIL' % COMPARE), ('@CURRENT@', CURRENT)):
    if RM.count(mark) > 1:
        sys.exit('make_docs: README.md has %s more than once' % mark)
    RM = RM.replace(mark, text)
if DRY:
    sys.exit('make_docs --dry: every old text was found (%d replacements in %d files); nothing written' % (len(EDITS) + 1, len(done)))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v54_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d replacements in %d files, and docs/changes/StarterPack_v54_NOTES.md' % (len(EDITS) + 1, len(done)))
