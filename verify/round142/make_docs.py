#!/usr/bin/env python3
"""make_docs.py -- round 142 (28 Dec 2026): the documents that name the starter pack and the Prime Loader, changed by
exact replacement (each old text must stand exactly as often as this script says, or nothing is written), the entry
of verify/README.md, the rule of CLAUDE.md, and docs/changes/StarterPack_v55_NOTES.md.  The numbers of the tests are
read from this folder's saved outputs, the counts from loader_counts.json, and the sizes of the Samples from the
build's output.
    python3 verify/round142/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
The books speak of the two calls from Home too: that text is ChatGPT's and is not touched here.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round142/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip'
DRY = '--dry' in sys.argv
W = 'Teaching aid only. Not validated for clinical, forensic or legal use.'


def read(path):
    return io.open(path, encoding='utf-8').read()


def tally(path):
    if DRY and not os.path.exists(path):
        return 0
    last = [l for l in read(path).strip().split('\n') if re.fullmatch(r'\d+ PASS, \d+ FAIL', l.strip())][-1:]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last[0].strip()) if last else None
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


def ends(path, want):
    if want not in read(path).strip().split('\n')[-3:]:
        sys.exit('make_docs: %s does not end with %r' % (path, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v3z_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v15_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
ends(R + 'home_call_check_output.txt', '15 checks, 0 failed')
ends(R + 'opening_check_output.txt', '65 programs; the approved line in full on the first screen of 65, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
ends(R + 'static_checks_output.txt', '3 programs; 0 with a difference or a tool that did not run')
ends(R + 'read_pictures_output.txt', '9 checks, 0 failed')
ends(R + 'random_use_output.txt', '4 of them end all 60 sessions; in the others each stop is listed above with its reason.')
ends(R + 'fleet_names_output.txt', '65 files, 5073 routine names, 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
if '3 programs; 0 with a fault. Not tried on a G1 or a G2.' not in read(R + 'calculator_check.md'):
    sys.exit('make_docs: calculator_check.md does not say 0 with a fault')
CURRENT = read(R + 'current_check_output.txt').strip().split('\n')[-1].strip()
if CURRENT != '0 failed':
    sys.exit('make_docs: current_check_output.txt does not end with 0 failed: %r' % CURRENT)
if DRY and not os.path.exists(R + 'checks.json'):
    C = dict(suite_failed=0, suite_tests=0, suite_checks=0)
else:
    C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['suite_failed']:
    sys.exit('make_docs: round 142 has failed checks')
SUITE_TESTS, SUITE_CHECKS = C['suite_tests'], C['suite_checks']
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
if (N['loader'], N['programs'], N['chars'], N['g1'], N['g2'], N['room']) != ('v3z', 65, 7522801, 238912, 14742, 561):
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('programs', 'chars', 'g1', 'g2', 'room')})
MB = os.path.getsize('prime-loader/PrimeLoader_v3z.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', read(R + 'build_loader_v3z_output.txt'), re.M))
if len(sizes) != 10 or (sizes['1'], sizes['3'], sizes['10']) != ('1,398,251', '1,213,759', '323,544') or max(sizes, key=lambda k: int(sizes[k].replace(',', ''))) != '1':
    sys.exit('make_docs: the Samples of the build\'s output are not the ones this script writes: %r' % sizes)
EST = read(R + 'cable_time_estimate_output.txt')
if 'Sample 1  13 programs, 1,398,251 characters: 548 names off, 2 min 44 s' not in EST or 'The floors run from 2 min 53 s to 3 min 47 s.' not in EST:
    sys.exit('make_docs: cable_time_estimate_output.txt does not give the times this script writes')

ASKED = ('Gemini, in the BUS, 28 December 2026, among Roger\'s decisions: "Home-argument warnings (Norm3 & EpiStats2x2): Add the approved '
         'opening warning (\\"' + W + '\\") even when called directly from Home with arguments."').replace('\\"', '"')
TESTS = ('Every saved test: %d tests, %s checks, 0 failed. `home_call_check.py`, each new file beside the one it replaces: 15 checks, 0 '
         'failed. On the Virtual Calculator, each alone on a factory-clean calculator: "No errors in the program", 3 of 3; then both '
         'calls typed in Home, the box, the pictures and pages, Help before and after x₀ moved, and AnovaLab\'s preset and Dots, in 19 '
         'pictures (`calculator_check.md`). The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d '
         'PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL; the downloads against the repository\'s text %d PASS, 0 FAIL. Not tried '
         'on a G1 or a G2.' % (SUITE_TESTS, format(SUITE_CHECKS, ','), LOADER, CABLE, DATA, A11Y, COMPARE))

V3Y_HEAD = '### What v3y changes (25 December 2026; built again on 28 December): the programs of round 141\n'
V3Z = ('### What v3z changes (28 December 2026): the three programs of round 142\n\n'
       'v3z is v3y\'s page built from starter pack v55, in which three programs have their next version: Norm3 beta ver08 and EpiStats '
       'beta ver11 show the warning in a message box when they are called from Home with their numbers, Norm3\'s first page of Help '
       'has new words, and AnovaLab beta ver12 has a new third sentence on its first screen ([round 142](../verify/round142/README.md)). '
       'The ten Samples keep their numbers, their titles and their programs. The largest is still Sample 1, @S1@ characters '
       '(1,397,144 in v3y), and the limit is 1,500,000; Sample 3 is @S3@ (1,213,183). EpiStats is 323,544 characters by the cable '
       '(322,732 in v3y) and FinanceLab 324,929; each still goes in a Sample by itself.\n\n'
       'The 65 programs are 7,522,801 characters by the cable (7,520,306 in v3y): 238,912 reports of a G1 and 14,742 of a G2. They '
       'can stand on a calculator under 561 names now (558 in v3y), because the three programs\' labels of v3y became older names, '
       'so each Sample takes 0.9 seconds longer. `verify/round142/cable_time_estimate.py` adds up the page\'s own waits: no Sample '
       'can take less than 2 minutes 53 seconds, and Sample 1 on a G1 no less than 3 minutes 47, before the time a calculator takes '
       'to answer. The page\'s sentence, "three to five minutes", stays. Nothing the page does or says changed. '
       '`tests/test_loader_v3z.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. **Not tried on a real G1 or G2, and not '
       'timed on one.**\n\n' % (LOADER, CABLE))
TOP = '**The same warning on the first screen of all 65 programs: starter pack v54, the Prime Loader v3y, the Data Loader v15** '
ENTRY = ('**The warning on a call from Home, and two hand-overs of wording: starter pack v55, the Prime Loader v3z** (28 December 2026, '
         'round 142; `verify/round142/`, whose README is the round\'s account). ' + ASKED + ' (1) `Norm3(100,15,115)` and '
         '`EpiStats2x2(20,80,10,90)`, the only two ways to start a program with its numbers in Home, show no first screen. Once their '
         'numbers have been accepted they now open with a message box that says the line, one key closes it, and the picture or the '
         'results follow as before; a call that is refused shows its refusal alone, and a start that opens with the page "try this '
         'first" shows no box (Norm3 beta ver08, EpiStats beta ver11). (2) The first page of Norm3\'s Help has ChatGPT\'s nine approved '
         'lines of 25 December 2026; on the Virtual Calculator each ends within one dot of where the letter widths put it, and the page '
         'is the same after x₀ has moved. The page says "Red" for an area that the picture draws in pale pink beside a red line; that '
         'is flagged for ChatGPT. (3) AnovaLab beta ver12: the first screen\'s third sentence is ChatGPT\'s "When the table opens, tap '
         'Dots to compare the insect counts for the six sprays."; the preset does open at the table, and Dots is a soft key of that '
         'page. No calculation changed. (4) Starter pack v55 and the Prime Loader v3z are built from the files the Virtual Calculator '
         'wrote back after Check, with nothing run on them; the other 62 programs\' files and Sudoku\'s are v54\'s, byte for byte. The '
         'Loader counts 7,522,801 characters by cable, 238,912 reports of a G1 and 14,742 of a G2, and 561 names. ' + TESTS + '\n\n')
FOLDER141 = '**`round141/`** (25 to 28 December 2026): the same warning on the first screen of all 65 programs.'
FOLDER142 = ('**`round142/`** (28 December 2026): the warning on a call from Home, the first page of Norm3\'s Help and AnovaLab\'s third '
             'sentence. The changes as data (`edits.json`) and the script that builds the three programs from them; the round\'s check '
             'of each new file beside the one it replaces (`home_call_check.py`); round 141\'s check of the 65 first screens for today\'s '
             'files, which also wants the box at the two calls with numbers (`opening_check.py`); the gate, the case scan and the screen '
             'text beside the old files, and 60 sessions of random use from each of five starts, old and new; what was seen on the '
             'Virtual Calculator (`calculator_check.md`, 19 pictures in `calculator/`, and the script that measures them); the scripts '
             'that made the Loader\'s build, its test, the cable\'s test and the documents; the comparison of the downloads with the '
             'repository and with pack v54; and the saved outputs of every test.')
RULE_OLD = ('A program called from Home with its numbers (`Norm3(100,15,115)`, `EpiStats2x2(20,80,10,90)`) shows no first screen, and so '
            'no warning. `verify/round141/opening_check.py` runs every program of `programs/` to its first screen and looks for the '
            'words; a candidate takes the line before it joins `programs/`.')
RULE_NEW = ('A program called from Home with its numbers (`Norm3(100,15,115)`, `EpiStats2x2(20,80,10,90)`) shows no first screen, so it '
            'says the line in a message box once its numbers have been accepted, before its first picture or page (28 Dec 2026, round '
            '142; Roger\'s decision, recorded in the BUS by Gemini); a call that is refused shows its refusal alone. '
            '`verify/round142/opening_check.py` runs every program of `programs/` to its first screen and looks for the words, and '
            'wants that box at both calls; a candidate takes the line before it joins `programs/`, and a new way to start a program '
            'with its numbers takes the box.')
L = 'prime-loader/README.md'
T = 'docs/programmer-notes/TestingTools.md'
SITE = 'tools/make_site_pages_v1.py'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v54 --kit $HPKIT', 'make_starter_pack_v10.py v55 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3y since 25 Dec 2026, which is v3x\'s page built from starter pack v54, with the 65 programs of round 141 and '
                  'one sentence changed (a part of the course "takes three to five minutes" by the cable); ',
     '(`prime-loader/`, v3z since 28 Dec 2026, which is v3y\'s page built from starter pack v55, with the three programs of round 142; v3y, of '
     '25 Dec 2026, was v3x\'s page built from starter pack v54, with the 65 programs of round 141 and one sentence changed (a part of the '
     'course "takes three to five minutes" by the cable); ', 1),
    ('CLAUDE.md', RULE_OLD, RULE_NEW, 1),
    (L, 'The page is one file, `PrimeLoader_v3y.html`, and', 'The page is one file, `PrimeLoader_v3z.html`, and', 1),
    (L, V3Y_HEAD, V3Z + V3Y_HEAD, 1),
    (L, '| `PrimeLoader_v3y.html` | The page, built: open this one. About 4.7 MB, all 65 programs inside,',
     '| `PrimeLoader_v3z.html` | The page, built: open this one. About %.1f MB, all 65 programs inside,' % MB, 1),
    (L, '| `loader_template_v3y.html` | The page\'s source,', '| `loader_template_v3z.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3y.py` | `python3 build_loader_v3y.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip --kit',
     '| `build_loader_v3z.py` | `python3 build_loader_v3z.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip --kit', 1),
    (L, '| `tests/test_loader_v3y.js` | The Chromium test: `node tests/test_loader_v3y.js PrimeLoader_v3y.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip`',
     '| `tests/test_loader_v3z.js` | The Chromium test: `node tests/test_loader_v3z.js PrimeLoader_v3z.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v55.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v3y.js`)', '(`prime-loader/tests/test_loader_v3z.js`)', 1),
    (T, '132 tests and 12,243 checks in the saved run of 28 December 2026 (round 141).',
     '%d tests and %s checks in the saved run of 28 December 2026 (round 142).' % (SUITE_TESTS, format(SUITE_CHECKS, ',')), 1),
    (SITE, '# a program whose text is no longer in programs/.  The Loader v3y (round 141) holds today\'s programs, so every link goes',
     '# a program whose text is no longer in programs/.  The Loader v3z (round 142) holds today\'s programs, so every link goes', 1),
    (SITE, '# holds the programs of round 141.', '# holds the programs of round 142.', 1),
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
# the folder's line goes after round 141's, which is one whole line
s, crlf = load('verify/README.md')
lines = s.split('\n')
at = [i for i, l in enumerate(lines) if l.startswith(FOLDER141)]
if len(at) != 1:
    sys.exit('make_docs: verify/README.md: %d lines begin as round 141\'s folder line does, not 1' % len(at))
lines[at[0] + 1:at[0] + 1] = ['', FOLDER142]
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
a, b = labels(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v54.zip')), labels(new_zip)
assert set(a) == set(b) and len(b) == 66
changed = sorted((n for n in b if a[n][0] != b[n][0]), key=str.lower)
assert changed == ['AnovaLab', 'EpiStats', 'Norm3'] and all(int(b[n][0][3:]) == int(a[n][0][3:]) + 1 for n in changed), 'each of the three has the next version'
assert all(a[n][1] == b[n][1] for n in b if n not in changed), 'the other 63 files are v54\'s, byte for byte'
sha = dict(reversed(l.split('  ')) for l in read(R + 'checked_sha256.txt').split('\n') if l)
assert len(sha) == 3 and all(sha['%s_beta_%s.hpprgm' % (n, b[n][0])] == hashlib.sha256(b[n][1]).hexdigest() for n in changed), 'the pack holds the checked files'
rows = '\n'.join('| %s | %s | %s |' % (n, a[n][0], b[n][0]) for n in changed)
notes = '''# Starter pack v55: notes (28 December 2026)

Built by `tools/make_starter_pack_v10.py v55 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 142 gave three programs their next version. Norm3 and EpiStats show the warning "%s" in a message box when they are called from Home with their numbers (%s). Norm3's first page of Help and AnovaLab's first screen have words that ChatGPT handed over on 25 December 2026. `verify/round142/README.md` is the account of the programs and of the tests.

## What changed

- **Three programs' files**, in the table below, each in the place of the older one.
- **The other 62 programs' files and Sudoku's** are v54's, byte for byte.
- **`READ_ME_FIRST.txt`** names v55, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v54's, byte for byte.

| Program | In v54 | In v55 |
|---|---|---|
%s

## What has been tested

- The first pass built the pack without checked files (`verify/round142/pack_v55_pass1_output.txt`). Each of the three new files went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program", 3 of 3. Nothing was run on these files: the calculator was closed after Check and the file it wrote back was copied out (`verify/round142/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round142/pack_v55_pass2_output.txt`).
- `verify/round142/compare_downloads.py` opened the finished zip and compared it with the repository again, 66 of 66, with the SHA-256 of the three checked files, and with pack v54: three programs have a new file, and the other 62 and Sudoku did not change.

What was run on the Virtual Calculator, and what it showed (both calls typed in Home, Norm3's Help, AnovaLab's preset), is in `verify/round142/calculator_check.md`: that was a second pass, on files that were thrown away, not on the files in this pack.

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
io.open('docs/changes/StarterPack_v55_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d replacements in %d files, and docs/changes/StarterPack_v55_NOTES.md' % (len(EDITS) + 1, len(done)))
