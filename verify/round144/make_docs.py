#!/usr/bin/env python3
"""make_docs.py -- round 144 (28 Dec 2026, night): the documents that count the programs or name the starter pack and the
Prime Loader, changed by exact replacement (each old text must stand exactly as often as this script says, or nothing
is written), the entry of verify/README.md, candidates/README.md, the sentence of CLAUDE.md, and
docs/changes/StarterPack_v57_NOTES.md.  The numbers of the tests are read from this folder's saved outputs, the counts
from loader_counts.json, and the sizes of the Samples from the build's output.
    python3 verify/round144/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
The books and the website count the programs too: those texts are ChatGPT's and the website chat's, and are not
touched here.  DisparityLab's own two notes are changed by move_paths.py.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round144/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip'
DRY = '--dry' in sys.argv
D = 'DisparityLab_beta_ver03'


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
    if DRY and not os.path.exists(path):
        return
    if want not in read(path).strip().split('\n')[-3:]:
        sys.exit('make_docs: %s does not end with %r' % (path, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v4b_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v15_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
ends(R + 'opening_check_output.txt', '71 programs; the approved line in full on the first screen of 71, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
ends(R + 'fleet_names_output.txt', '72 files, 5533 routine names, 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
ends(R + 'screen_text_output.txt', '71 programs, 37823 strings read; places against the rules: 0 in 0 programs; left alone: 1')
VER = {'DisparityLab_beta_ver03': 25, 'BetaDistLab_beta_ver02': 81, 'BloodLab_beta_ver03': 64, 'DamagesLab_beta_ver03': 23, 'EyewitnessLab_beta_ver03': 24,
       'JuryLab_beta_ver04': 31, 'MatchLab_beta_ver03': 26}
for n, k in VER.items():
    if DRY and not os.path.exists(R + 'verify_%s_output.txt' % n):
        continue
    last = read(R + 'verify_%s_output.txt' % n).strip().split('\n')[-1]
    if not re.match(r'%d checks, 0 failed\b' % k, last):
        sys.exit('make_docs: verify_%s_output.txt ends %r' % (n, last))
CURRENT = read(R + 'current_check_output.txt').strip().split('\n')[-1].strip()
if CURRENT != '0 failed':
    sys.exit('make_docs: current_check_output.txt does not end with 0 failed: %r' % CURRENT)
if DRY and not os.path.exists(R + 'checks.json'):
    C = dict(suite_failed=0, suite_tests=0, suite_checks=0)
else:
    C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['suite_failed']:
    sys.exit('make_docs: round 144 has failed checks')
SUITE_TESTS, SUITE_CHECKS = C['suite_tests'], C['suite_checks']
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
if (N['loader'], N['programs'], N['chars'], N['g1'], N['g2'], N['room']) != ('v4b', 71, 7908332, 251160, 15498, 585):
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('programs', 'chars', 'g1', 'g2', 'room')})
if N['volumes'] != [['I', 27], ['II', 12], ['III', 23], ['IV', 9]]:
    sys.exit('make_docs: the volumes of the built page are %r' % N['volumes'])
MB = os.path.getsize('prime-loader/PrimeLoader_v4b.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', read(R + 'build_loader_v4b_output.txt'), re.M))
if len(sizes) != 10 or (sizes['1'], sizes['5'], sizes['6'], sizes['9']) != ('1,398,251', '1,116,565', '940,206', '943,690') or max(sizes, key=lambda k: int(sizes[k].replace(',', ''))) != '1':
    sys.exit('make_docs: the Samples of the build\'s output are not the ones this script writes: %r' % sizes)
EST = read(R + 'cable_time_estimate_output.txt')
if 'Sample 1  13 programs, 1,398,251 characters: 572 names off, 2 min 52 s' not in EST or 'The floors run from 3 min 00 s to 3 min 54 s.' not in EST:
    sys.exit('make_docs: cable_time_estimate_output.txt does not give the times this script writes')

SAID = ('Roger, in words to his main Claude chat that notes in the BUS relay: "Hold DisparityLab back" (28 December 2026, 20:28) and, after '
        'round 143 had been merged with DisparityLab in it, "Take DisparityLab out" (22:13); and to another Claude chat, asked whether he still '
        'wanted it held back: "Hold it back" (22:53)')
WHY = 'the program\'s page on the four-fifths rule still has to be checked against the EEOC\'s final rule'
TESTS = ('Every saved test: %d tests, %s checks, 0 failed. DisparityLab\'s own verify script, from `candidates/`: 25 checks, 0 failed; the '
         'verify scripts of the six that stay: 81, 64, 23, 24, 31 and 26 checks, 0 failed. `opening_check.py`: the approved line on the '
         'first screen of all 71. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d PASS, 0 FAIL; '
         'the accessibility check %d PASS, 0 FAIL; the downloads against the repository\'s text and against pack v56 %d PASS, 0 FAIL. No '
         'program file changed, so nothing was Checked or run again on the Virtual Calculator. Not tried on a G1 or a G2.'
         % (SUITE_TESTS, format(SUITE_CHECKS, ','), LOADER, CABLE, DATA, A11Y, COMPARE))

V4A_HEAD = '### What v4a changes (28 December 2026, night): seven more programs, 72 in all\n'
V4B = ('### What v4b changes (28 December 2026, late night): DisparityLab out again, 71 in all\n\n'
       'v4b is v4a\'s page built from starter pack v57, which no longer holds DisparityLab ([round 144](../verify/round144/README.md); ' + SAID +
       '). Round 143 had been merged with all seven candidates at 21:46, so v4a and pack v56 were public with DisparityLab for a few hours; '
       'that is why the page and the pack have new names. DisparityLab is back in `candidates/`, unchanged, because ' + WHY + '. Volume III '
       'has 23 programs (24 in v4a), and Sample 6, Volume III: data, error rates, and risk, has nine programs and @S6@ characters (ten and '
       '996,362 in v4a). The other six programs of round 143 stay where v4a had them, the ten Samples keep their numbers and their titles, '
       'and no other Sample changed. The largest is still Sample 1, @S1@ characters, and the limit is 1,500,000.\n\n'
       'The 71 programs are 7,908,332 characters by the cable (72 and 7,964,488 in v4a): 251,160 reports of a G1 and 15,498 of a G2. They '
       'can stand on a calculator under 585 names (589 in v4a). **The page does not take DisparityLab off a calculator.** It takes off only '
       'the programs of its own catalog, and DisparityLab is no longer in it; a calculator that got DisparityLab from v4a or from pack v56 '
       'keeps it until its owner deletes it. `verify/round144/cable_time_estimate.py` adds up the page\'s own waits: no Sample can take less '
       'than 3 minutes, and Sample 1 on a G1 no less than 3 minutes 54 seconds, before the time a calculator takes to answer. The page\'s '
       'sentence, "three to five minutes", stays. No sentence of the page changed: every count it shows is worked out from the catalog. '
       '`tests/test_loader_v4b.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. **Not tried on a real calculator\'s cable.**\n\n'
       % (LOADER, CABLE))
TOP = '**All seven candidates into the main set: 72 programs, starter pack v56 and the Prime Loader v4a** '
ENTRY = ('**DisparityLab back to the candidates: 71 programs, starter pack v57 and the Prime Loader v4b** (28 December 2026, late night, round '
         '144; `verify/round144/`, whose README is the round\'s account). ' + SAID + '. The first of those words reached the chat that made '
         'round 143 one minute after it had opened that round\'s pull request with all seven programs; the pull request was marked "on hold", '
         'and it was merged at 21:46 as it stood, so DisparityLab was in `programs/` and in the public downloads. (1) '
         '`programs/DisparityLab_beta_ver03.txt` moved back to `candidates/`, and its checked file\'s zip from `verify/round143/checked/` back '
         'beside it; both are, byte for byte, what they were before round 143. The reason given: ' + WHY + '. (2) The other six programs of '
         'round 143 stay. (3) Starter pack v57: 71 programs and Sudoku, each file v56\'s, byte for byte; DisparityLab\'s is the one file that '
         'is gone. (4) The Prime Loader v4b: Volume III has 23 programs and Sample 6 has nine; nothing else changed. The pack and the page '
         'have new names because v56 and v4a were public. (5) The Loader\'s test and the cable\'s test count the new numbers (71 programs, '
         '7,908,332 characters, 251,160 reports of a G1 and 15,498 of a G2, 585 names), and "72" became "71" in the repository\'s own '
         'documents and pages. No program was changed. ' + TESTS + '\n\n')
FOLDER143 = '**`round143/`** (28 December 2026, night): all seven candidates into the main set.'
FOLDER144 = ('**`round144/`** (28 December 2026, late night): DisparityLab back to the candidates. The script that changed the two notes which '
             'named its place; the scripts that made the Loader\'s build, its test, the cable\'s test and the documents; the counts read from the '
             'built page (`loader_counts.json`) and the times by cable; the check of the 71 first screens; the comparison of the downloads with '
             'the repository, with pack v56 and with DisparityLab\'s files of before round 143; and the saved outputs of every test.')

# ---- candidates/README.md ----
CAND = read('candidates/README.md')
row = [l for l in CAND.split('\n') if l.startswith('| `DisparityLab_beta_ver03.txt` |')]
if len(row) != 1:
    sys.exit('make_docs: candidates/README.md has %d rows for DisparityLab, not 1' % len(row))
ROW = row[0] + '\n'
C_ANCHOR = '**Round 143 (28 December 2026, night) took all seven candidates into `programs/`**'
C_TOP = ('**Since round 144 (28 December 2026, late night) the folder holds DisparityLab again**, beta ver03, for Volume III. Round 143 had '
         'taken it into `programs/` with the other six candidates; Roger held it back (' + SAID + '), and round 144 put it back here, with its '
         'checked file in `DisparityLab_beta_ver03_checked.zip` beside it. Both files are, byte for byte, what they were before round 143. '
         'The reason that the notes in the BUS give is that ' + WHY + '. DisparityLab is not in the starter pack (v57) or the Prime Loader '
         '(v4b); it was in pack v56 and in the Loader v4a, which were public from 21:46 on 28 December until round 144 was merged. It has run '
         'on a PC and on the Virtual Calculator (beta ver03 on Roger\'s PC on 28 December, 10 of 10 steps as listed, '
         '`verify/disparitylab_ver03/calculator_check.md`), and not on a real Prime ([round 144](../verify/round144/README.md)).\n\n'
         '| Candidate now | What it does | Its notes |\n| --- | --- | --- |\n' + ROW + '\n')
C_OLD1 = 'so this folder holds no candidate now. The seven were '
C_NEW1 = 'so this folder held no candidate until round 144 put DisparityLab back, later the same night. The seven were '
C_OLD2 = 'The table below says what each of the seven is; where a line of it names this folder, the file stood here until round 143.'
C_NEW2 = ('The table below says what each of the other six is (DisparityLab\'s row is in the table above); where a line of it names this folder, '
          'the file stood here until round 143.')

CLAUDE_ANCHOR = 'so there are 72 and `candidates/` waits for the next one. Say "the main set" for `programs/`'
CLAUDE_NEW = ('so there are 72 and `candidates/` waits for the next one. Round 144 (28 Dec 2026, late night) put DisparityLab beta ver03 back in '
              '`candidates/`, unchanged (Roger, as notes in the BUS relay his words to his main Claude chat: "Hold DisparityLab back", and, after '
              'round 143 had been merged with it, "Take DisparityLab out"), until its page on the four-fifths rule has been checked against the '
              'EEOC\'s final rule, with starter pack v57 and the Prime Loader v4b, so there are 71. Say "the main set" for `programs/`')
L = 'prime-loader/README.md'
T = 'docs/programmer-notes/TestingTools.md'
SITE = 'tools/make_site_pages_v1.py'
EDITS = [
    ('README.md', '**72 teaching programs for the HP Prime**', '**71 teaching programs for the HP Prime**', 1),
    ('README.md', '| [programs/](programs/) | The 72 programs, as plain text (PPL source) |', '| [programs/](programs/) | The 71 programs, as plain text (PPL source) |', 1),
    ('README.md', '| [starter-pack/](starter-pack/) | All 72 as ready-to-run calculator files, in one zip |',
     '| [starter-pack/](starter-pack/) | All 71 as ready-to-run calculator files, in one zip |', 1),
    ('README.md', '| [candidates/](candidates/) | Where a new program waits before it joins the 72 (none waits now) |',
     '| [candidates/](candidates/) | Where a new program waits before it joins the 71 (now DisparityLab, for Volume III) |', 1),
    ('START_HERE.md', 'This repository holds **72 teaching programs** for the HP Prime,', 'This repository holds **71 teaching programs** for the HP Prime,', 1),
    ('START_HERE.md', 'puts all 72 on HP\'s free Virtual Calculator for Windows', 'puts all 71 on HP\'s free Virtual Calculator for Windows', 1),
    ('programs/README.md', '# programs/: the 72 Statisticles, as text', '# programs/: the 71 Statisticles, as text', 1),
    ('extras/README.md', 'but are not among the seventy-two *Statisticles* the book teaches with.', 'but are not among the seventy-one *Statisticles* the book teaches with.', 1),
    ('extras/games/README.md', 'they are **not among the seventy-two *Statisticles***', 'they are **not among the seventy-one *Statisticles***', 1),
    ('extras/showcase/README.md', 'they are kept apart from the 72 programs in `programs/`', 'they are kept apart from the 71 programs in `programs/`', 1),
    ('other-calculators/README.md', 'The 72 *Statisticles* in `programs/` are for the HP Prime', 'The 71 *Statisticles* in `programs/` are for the HP Prime', 1),
    ('index.html', '<span class="t">The 72 statistics programs, volume by volume</span>', '<span class="t">The 71 statistics programs, volume by volume</span>', 1),
    ('candidates/README.md', ROW, '', 1),                  # its row leaves the table of round 143 ...
    ('candidates/README.md', C_OLD1, C_NEW1, 1),
    ('candidates/README.md', C_OLD2, C_NEW2, 1),
    ('candidates/README.md', C_ANCHOR, C_TOP + C_ANCHOR, 1),  # ... and stands in a table of its own, above
    ('CLAUDE.md', 'Seventy-two teaching programs for the HP Prime calculator in PPL', 'Seventy-one teaching programs for the HP Prime calculator in PPL', 1),
    ('CLAUDE.md', CLAUDE_ANCHOR, CLAUDE_NEW, 1),
    ('CLAUDE.md', 'is not one of the 72 *Statisticles*.', 'is not one of the 71 *Statisticles*.', 1),
    ('CLAUDE.md', '"The Population: all 72 *Statisticles*" (31 until round 30, 36 until round 72, 64 until round 139, 65 until round 143)',
     '"The Population: all 71 *Statisticles*" (31 until round 30, 36 until round 72, 64 until round 139, 65 until round 143, 72 until round 144)', 1),
    ('CLAUDE.md', 'make_starter_pack_v10.py v56 --kit $HPKIT', 'make_starter_pack_v10.py v57 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v4a since 28 Dec 2026, night, which is v3z\'s page built from starter pack v56, with the seven programs that round 143 ',
     '(`prime-loader/`, v4b since 28 Dec 2026, late night, which is v4a\'s page built from starter pack v57, without DisparityLab, which round 144 put '
     'back among the candidates, so that Sample 6 has nine programs; v4a, of 28 Dec 2026, night, was v3z\'s page built from starter pack v56, with the '
     'seven programs that round 143 ', 1),
    (L, 'The page is one file, `PrimeLoader_v4a.html`, and', 'The page is one file, `PrimeLoader_v4b.html`, and', 1),
    (L, '| Virtual Calculator | **All 72 programs**; there is nothing to choose |', '| Virtual Calculator | **All 71 programs**; there is nothing to choose |', 1),
    (L, 'The programs ticked in a list of all 72. |', 'The programs ticked in a list of all 71. |', 1),
    (L, V4A_HEAD, V4B + V4A_HEAD, 1),
    (L, '| `PrimeLoader_v4a.html` | The page, built: open this one. About 4.9 MB, all 72 programs inside,',
     '| `PrimeLoader_v4b.html` | The page, built: open this one. About %.1f MB, all 71 programs inside,' % MB, 1),
    (L, '| `loader_template_v4a.html` | The page\'s source,', '| `loader_template_v4b.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4a.py` | `python3 build_loader_v4a.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip --kit',
     '| `build_loader_v4b.py` | `python3 build_loader_v4b.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip --kit', 1),
    (L, '| `tests/test_loader_v4a.js` | The Chromium test: `node tests/test_loader_v4a.js PrimeLoader_v4a.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip`',
     '| `tests/test_loader_v4b.js` | The Chromium test: `node tests/test_loader_v4b.js PrimeLoader_v4b.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v4a.js`)', '(`prime-loader/tests/test_loader_v4b.js`)', 1),
    (T, '132 tests and 12,264 checks in the saved run of 28 December 2026 (round 143).',
     '%d tests and %s checks in the saved run of 28 December 2026 (round 144).' % (SUITE_TESTS, format(SUITE_CHECKS, ',')), 1),
    (SITE, '# a program whose text is no longer in programs/.  The Loader v4a (round 143) holds today\'s programs, so every link goes',
     '# a program whose text is no longer in programs/.  The Loader v4b (round 144) holds today\'s programs, so every link goes', 1),
    (SITE, '# holds the programs of round 143.', '# holds the programs of round 144.', 1),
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
    c = s.count(old) if old else 0
    if c != n:
        sys.exit('make_docs: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:90]))
    new = re.sub(r'@S(\d+)@', lambda m: sizes[m.group(1)], new)
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
# the folder's line goes after round 143's, which is one whole line
s, crlf = load('verify/README.md')
lines = s.split('\n')
at = [i for i, l in enumerate(lines) if l.startswith(FOLDER143)]
if len(at) != 1:
    sys.exit('make_docs: verify/README.md: %d lines begin as round 143\'s folder line does, not 1' % len(at))
lines[at[0] + 1:at[0] + 1] = ['', FOLDER144]
s = '\n'.join(lines)
done['verify/README.md'] = s.replace('\n', '\r\n') if crlf else s


# the pack's notes
def labels(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}


def from_git(path):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', c + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    sys.exit('make_docs: %s cannot be read from git' % path)


new_zip = open(PACK, 'rb').read()
a, b = labels(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v56.zip')), labels(new_zip)
assert len(a) == 73 and len(b) == 72 and sorted(set(a) - set(b)) == [D] and not set(b) - set(a), 'v57 is v56 without DisparityLab'
assert all(a[n] == b[n] for n in b), 'the 72 files of v57 are v56\'s, byte for byte'
notes = '''# Starter pack v57: notes (28 December 2026, late night)

Built by `tools/make_starter_pack_v10.py v57 --kit KIT --checked FOLDER`. SHA-256 of the zip begins `%s`.

## Why

Round 144 took DisparityLab out of `programs/` again and put it back in `candidates/` (%s). The reason given is that %s. Pack v56 held DisparityLab and was public from 21:46 on 28 December 2026, when round 143 was merged, so this pack has a new number. `verify/round144/README.md` is the account of the round and of the tests.

## What changed

- **One program file is gone**: `DisparityLab_beta_ver03.hpprgm`. The pack holds 71 programs and the bonus, Sudoku.
- **The other 71 programs' files and Sudoku's** are v56's, byte for byte.
- **`READ_ME_FIRST.txt`** names v57, counts 71 programs, and its table no longer lists DisparityLab.
- **The sample data** (`M1.hpmat`) is v56's, byte for byte.

## A copy of DisparityLab that is already on a calculator

Neither this pack nor the Prime Loader v4b takes DisparityLab off a calculator. Whoever copied pack v56 into a Virtual Calculator, or loaded Sample 6 or the whole set from the Loader v4a, has `DisparityLab_beta_ver03` in the Program Catalog until it is deleted there. The pack's instructions name older copies of the programs that it carries, and DisparityLab is no longer one of those.

## What has been tested

- No program text changed in this round, so no file had to be Checked again, and nothing was run on a Virtual Calculator for this pack. Each of its 72 files was in pack v56 already.
- The build, with `--checked`, read every one of the 72 checked files' source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round144/pack_v57_output.txt`).
- `verify/round144/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v56: every file of v57 is v56's, and DisparityLab's is the one file that v57 no longer has. It also checks that DisparityLab's file and its checked zip in `candidates/` are what they were before round 143.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], SAID, WHY)
# this round's README: its table of results takes the tallies read above (each mark stands once, or not at all on a second run)
RM = read(R + 'README.md')
for mark, text in (('@SUITE@', '%d tests, %s checks, 0 failed' % (SUITE_TESTS, format(SUITE_CHECKS, ','))), ('@LOADER@', '%d PASS, 0 FAIL' % LOADER),
                   ('@CABLE@', '%d PASS, 0 FAIL' % CABLE), ('@CORE@', '%d PASS, 0 FAIL' % CORE), ('@DATA@', '%d PASS, 0 FAIL' % DATA),
                   ('@A11Y@', '%d PASS, 0 FAIL' % A11Y), ('@COMPARE@', '%d PASS, 0 FAIL' % COMPARE), ('@CURRENT@', CURRENT)):
    if RM.count(mark) > 1:
        sys.exit('make_docs: README.md has %s more than once' % mark)
    RM = RM.replace(mark, text)
if DRY:
    sys.exit('make_docs --dry: every old text was found (%d changes in %d files); nothing written' % (len(EDITS) + 1, len(done)))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v57_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d changes in %d files, and docs/changes/StarterPack_v57_NOTES.md' % (len(EDITS) + 1, len(done)))
