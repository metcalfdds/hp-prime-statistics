#!/usr/bin/env python3
"""make_docs.py -- round 146 (29 Dec 2026): the documents that name Norm3's version, the starter pack or the Prime Loader, by
exact replacements (each old text must stand exactly as often as this script says, or nothing is written); the entry of
verify/README.md; docs/changes/Norm3_beta_ver09_CHANGES.md and StarterPack_v58_NOTES.md; and the results in this folder's
README.md.  Every number is read from the saved outputs of this folder, and a failed check stops the script.
    python3 verify/round146/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
Run once, after every test of the round.  The books and the website are not touched here.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round146/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip'
DRY = '--dry' in sys.argv


def read(path):
    return io.open(path, encoding='utf-8').read()


def tally(path):
    if DRY and not os.path.exists(R + path):
        return 0
    m = re.findall(r'^(\d+) PASS, (\d+) FAIL', read(R + path), re.M)
    if not m or m[-1][1] != '0':
        sys.exit('make_docs: %s has failed checks or no count' % path)
    return int(m[-1][0])


def holds(path, want):
    if DRY and not os.path.exists(R + path):
        return
    if want not in read(R + path):
        sys.exit('make_docs: %s does not hold %r' % (path, want))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE, ICONS = (tally(f) for f in (
    'test_loader_v4d_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v16_output.txt', 'test_core_v2_output.txt',
    'compare_downloads_output.txt', 'icons_check_output.txt'))
holds('help_check_output.txt', '11 checks, 0 failed')
holds('opening_check_output.txt', '71 programs; the approved line in full on the first screen of 71, and in a message box at 2 of 2 calls with numbers; 0 with a fault')
holds('fleet_names_output.txt', '72 files, 5533 routine names, 0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches')
holds('screen_text_output.txt', 'places against the rules: 0 in 0 programs')
holds('current_check_output.txt', '0 failed')
holds('read_pictures_output.txt', ' checks, 0 failed')
T5 = [int(x) for x in re.findall(r'exit 0, (\d+) s', read(R + 'test_loader_v4d_times.txt'))] if not DRY or os.path.exists(R + 'test_loader_v4d_times.txt') else [0] * 5
if len(T5) != 5:
    sys.exit('make_docs: the five parts of the Loader\'s test did not all end well')
MIN = round(max(T5) / 60)
C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['suite_failed']:
    sys.exit('make_docs: the suite has failed checks')
SUITE = '%d tests, %s checks, 0 failed' % (C['suite_tests'], format(C['suite_checks'], ','))
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
O = json.loads(read('verify/round144/loader_counts.json'))
if (N['loader'], N['programs'], N['room'], O['room']) != ('v4d', 71, 586, 585) or N['volumes'] != O['volumes']:
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('loader', 'programs', 'room')})
moved = [(a[0][1:], a[1], b[3], a[3]) for a, b in zip(N['groups'], O['groups']) if a != b]      # the Samples whose size changed: number, title, then, now
if not moved or any(a[:3] != b[:3] for a, b in zip(N['groups'], O['groups'])):
    sys.exit('make_docs: a Sample has another number, title or count of programs than in v4b')
top = max(N['groups'], key=lambda g: g[3])
if top[3] >= 1500000:
    sys.exit('make_docs: a Sample is over the limit')
c = lambda n: format(n, ',')
MB = len(open('prime-loader/PrimeLoader_v4d.html', 'rb').read().replace(b'\r\n', b'\n')) / 1e6          # as git holds it
EST = read(R + 'cable_time_estimate_output.txt')
FLOOR = re.search(r'The floors run from (\d+) min (\d+) s to (\d+) min (\d+) s\.', EST)
if not FLOOR or not 2 <= int(FLOOR.group(1)) or int(FLOOR.group(3)) > 4:
    sys.exit('make_docs: the page\'s sentence "three to five minutes" has to be looked at again: %s' % (FLOOR and FLOOR.group(0)))
FLOORS = 'no Sample can take less than %s minutes %s seconds, and the longest on a G1 no less than %s minutes %s' % FLOOR.groups()
DOTS = [re.search(r'ends at dot +(\d+) on the calculator, +(\d+) by the PC runner\'s widths +' + t, read(R + 'read_pictures_output.txt'))
        for t in ('Light red shows the proportion', 'Blue shows the proportion', 'Change x₀ and the two proportions', 'curve height. The S-curve shows the proportion')]
if not all(DOTS):
    sys.exit('make_docs: read_pictures_output.txt does not measure the new lines')
DOT = DOTS[0]
SAMPLES = '; '.join('Sample %s, %s, is %s characters (%s before)' % (n, t, c(now), c(then)) for n, t, then, now in moved)

LINE = 'Light red shows the proportion of scores above x₀.'
RULE = 'Roger\'s rule for the screens since round 81'
YES = 'Roger, 29 December 2026, when asked whether this fix should be started: "Yes please do the fix"'
V4C_HEAD = '### What v4c changes (29 December 2026): the icon\n'
V4D = ('### What v4d changes (29 December 2026): Norm3 beta ver09\n\n'
       'v4d is v4c\'s page built from starter pack v58, in which Norm3 has its next version: the first line of the page "Help: reading the '
       'result" says "' + LINE + '", and the page says "proportion" where it said "share" ([round 146](../verify/round146/README.md); ' + YES + '). The ten Samples keep their numbers, their titles and '
       'their programs. ' + SAMPLES + '. The largest is still Sample ' + top[0][1:] + ', ' + c(top[3]) + ' characters, and the limit is 1,500,000.\n\n'
       'The 71 programs are ' + c(N['chars']) + ' characters by the cable (' + c(O['chars']) + ' in v4c): ' + c(N['g1']) + ' reports of a G1 and '
       + c(N['g2']) + ' of a G2. They can stand on a calculator under 586 names now (585 in v4c), because Norm3\'s label of v4c became an older name. '
       '`verify/round146/cable_time_estimate.py` adds up the page\'s own waits: ' + FLOORS + ', before the time a calculator takes to answer. The '
       'page\'s sentence, "three to five minutes", stays. Nothing the page does or says changed. `tests/test_loader_v4d.js`: %d PASS, 0 FAIL; the '
       'cable\'s test: %d PASS, 0 FAIL. `tests/run_in_parts_v1.js` ran the page\'s test as five processes at once, without leaving out a check. **Not tried on a real calculator\'s cable, and not opened on a phone or a tablet.**\n\n' % (LOADER, CABLE))
TOP = '**The icon on every page of the site: the Prime Loader v4c and the Data Loader v16** '
ENTRY = ('**The first page of Norm3\'s Help: starter pack v58 and the Prime Loader v4d** (29 December 2026, round 146; `verify/round146/`, whose README is '
         'the round\'s account). The first page of Norm3\'s Help said "Red" for an area that the picture draws in light red. Round 142 asked '
         'ChatGPT about it, and ChatGPT\'s answer was "Light red". ' + YES + '. The page also said "share" four times, where ' + RULE + ' is '
         '"proportion". (1) Norm3 beta ver09: the page begins "' + LINE + '", three more of its lines say "proportion", and nothing else changed. (2) '
         'Starter pack v58: Norm3\'s file is new; the other 70 programs\' files and Sudoku\'s are v57\'s, byte for byte. (3) The Prime Loader '
         'v4d is v4c\'s page built from that pack: ' + c(N['chars']) + ' characters, ' + c(N['g1']) + ' reports of a G1 and ' + c(N['g2']) + ' of a G2, '
         '586 names. On the Virtual Calculator: "No errors in the program", and the page of Help with its four new lines, the widest of which ends at dot ' + DOTS[3].group(1) +
         ' of a frame that is at 315. Every saved test: ' + SUITE + '. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d; the Data Loader\'s encoder %d '
         'and page %d; the accessibility check %d; the icon on the web pages %d; the downloads against the repository\'s text and against pack v57 '
         '%d. Not tried on a G1, a G2, an iPhone or an iPad.\n\n' % (LOADER, CABLE, CORE, DATA, A11Y, ICONS, COMPARE))
FOLDER145 = '**`round145/`** (29 December 2026): the icon on every page of the site.'
FOLDER146 = ('**`round146/`** (29 December 2026): the first page of Norm3\'s Help. The change as data (`edits.json`) and the script that builds Norm3 beta '
             'ver09 from it; the check of the new file beside the old one with the same keys, and of the words "share" and "chance" in all 71 programs (`help_check.py`); the gate and random use beside the '
             'old file; what was seen on the Virtual Calculator (`calculator_check.md`, the pictures in `calculator/`, and the script that measures '
             'them); the script that made the Loader\'s build, its test and the cable\'s test (`make_v4d.py`); the comparison of the downloads with '
             'the repository and with pack v57; the script that changed the documents; and the saved outputs of every test.')
L, T, V = 'prime-loader/README.md', 'docs/programmer-notes/TestingTools.md', 'verify/README.md'
SITE = 'tools/make_site_pages_v2.py'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v57 --kit $HPKIT', 'make_starter_pack_v10.py v58 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v4c since 29 Dec 2026, which is v4b\'s page with the icon of the *Statisticles* in the browser\'s tab (round 145); ',
     '(`prime-loader/`, v4d since 29 Dec 2026, which is v4c\'s page built from starter pack v58, with Norm3 beta ver09 (round 146); v4c, of the same '
     'day, was v4b\'s page with the icon of the *Statisticles* in the browser\'s tab (round 145); ', 1),
    (L, 'The page is one file, `PrimeLoader_v4c.html`, and', 'The page is one file, `PrimeLoader_v4d.html`, and', 1),
    (L, V4C_HEAD, V4D + V4C_HEAD, 1),
    (L, '| `PrimeLoader_v4c.html` | The page, built: open this one. About 4.9 MB,', '| `PrimeLoader_v4d.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v4c.html` | The page\'s source,', '| `loader_template_v4d.html` | The page\'s source,', 1),
    (L, '| `build_loader_v4c.py` | `python3 build_loader_v4c.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip --kit',
     '| `build_loader_v4d.py` | `python3 build_loader_v4d.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip --kit', 1),
    (L, '| `tests/test_loader_v4c.js` | The Chromium test: `node tests/test_loader_v4c.js PrimeLoader_v4c.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip`',
     '| `tests/test_loader_v4d.js` | The Chromium test: `node tests/test_loader_v4d.js PrimeLoader_v4d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v4c.js`)', '(`prime-loader/tests/test_loader_v4d.js`)', 1),
    (T, '132 tests and 12,263 checks in the saved run of 28 December 2026 (round 144).',
     '%d tests and %s checks in the saved run of 29 December 2026 (round 146).' % (C['suite_tests'], c(C['suite_checks'])), 1),
    (SITE, 'The Loader v4c (round 145) holds today\'s programs,', 'The Loader v4d (round 146) holds today\'s programs,', 1),
    (SITE, '# holds the programs of round 144.', '# holds the programs of round 146.', 1),
    (V, TOP, ENTRY + TOP, 1),
]
done = {}


def load(path):
    if path not in done:
        done[path] = io.open(path, encoding='utf-8', newline='').read()
    return done[path].replace('\r\n', '\n'), '\r\n' in done[path]


for path, old, new, n in EDITS:
    s, crlf = load(path)
    k = s.count(old)
    if k != n:
        sys.exit('make_docs: %s: the old text stands %d times, not %d: %r' % (path, k, n, old[:100]))
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
s, crlf = load(V)
rows = s.split('\n')
at = [i for i, l in enumerate(rows) if l.startswith(FOLDER145)]
if len(at) != 1:
    sys.exit('make_docs: verify/README.md: %d lines begin as round 145\'s folder line does' % len(at))
rows[at[0] + 1:at[0] + 1] = ['', FOLDER146]
s = '\n'.join(rows)
done[V] = s.replace('\n', '\r\n') if crlf else s
s, crlf = load(L)                     # the runner's row, under the row of the page's test
rows = s.split('\n')
at = [i for i, l in enumerate(rows) if l.startswith('| `tests/test_loader_v4d.js` |')]
if len(at) != 1:
    sys.exit('make_docs: prime-loader/README.md: %d rows for the page\'s test' % len(at))
rows[at[0] + 1:at[0] + 1] = ['| `tests/run_in_parts_v1.js` | Runs the page\'s test as five processes at the same time (about %s minutes): `node tests/run_in_parts_v1.js tests/test_loader_v4d.js PrimeLoader_v4d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip`. It cuts the test at its own headings, puts every block in exactly one part and prints one output with one count; the count must be the one of the whole test, 203 for v4c and v4d. |' % MIN]
s = '\n'.join(rows)
done[L] = s.replace('\n', '\r\n') if crlf else s

# the note of the program
norm = '''# Norm3_beta_ver09: changes (29 December 2026)

Round 146: the first page of Help. Everything in the note of beta ver08 still holds, except where a line here says otherwise. `python3 verify/round146/build.py` builds this version from beta ver08; `verify/round146/edits.json` holds every changed line.

## Why

The first page of Help ("Help: reading the result") began "Red shows the share of scores above x₀." In the picture that area is light red, RGB(255, 235, 235), beside a red line at x₀. The note of beta ver08 put the question to ChatGPT, who writes the project's prose, and ChatGPT answered on 28 December 2026 with "Light red". %s.

Four of the page's nine lines, ChatGPT's among them, said "share". %s is "proportion", and round 142 had missed it, so this version has it in all four.

## What changed

| Line | Beta ver08 | Beta ver09 | Pixels | Ends at |
|---|---|---|---|---|
| 1 | `Red shows the share of scores above x₀.` | `Light red shows the proportion of scores above x₀.` | 268 | 282 |
| 2 | `Blue shows the share at or below x₀.` | `Blue shows the proportion at or below x₀.` | 221 | 235 |
| 4 | `Change x₀ and the two shares change, too.` | `Change x₀ and the two proportions change, too.` | 254 | 268 |
| 9 | `curve height. The S-curve shows the share ≤ x.` | `curve height. The S-curve shows the proportion ≤ x.` | 277 | 291 |

The pixels are those of beta ver09 in the calculator's letter widths, as the PC runner has them; the page's frame is at 315. No calculation, key, picture, other line of text or value that comes back to Home was changed.

## Checks

- `verify/round146/help_check.py` (the PC runner, this file beside beta ver08): 11 checks, 0 failed. In 36 sessions that start with numbers, in a start with three zeros and in 7 refused calls the two files show and return the same, but for these four lines; the page shows its title, the nine lines in their order and its last line, and the area above x₀ is drawn in light red.
- `verify/round105/test/test_Norm3.py`: %d checks, 0 failed. `verify/standard/tests/test_Norm3.py`: %d checks, 0 failed.
- Every saved test: %s (`verify/round146/all_tests_output.txt`).
- The gate, the case scan and the screen-text check give this file what they gave beta ver08 (`verify/round146/static_checks_output.txt`).
- Random use, 60 sessions of 120 keys and taps from each of two starts, `Norm3(0,0,0)` and `Norm3(100,15,115)`: all 120 sessions end well, and this file and beta ver08 end every one the same way (`verify/round146/random_use_output.txt`).
- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "No errors in the program". Then `Norm3(100,15,115)` was typed in Home, and the picture and the first page of Help were photographed, again after x₀ had moved from 115 to 124. `verify/round146/read_pictures.py` measures the photographs: the four lines end at dots %s, and the page differs from the photograph of beta ver08 in that line alone (`verify/round146/calculator_check.md`).

**Not run on a G1, a G2, an iPhone or an iPad.**
''' % (YES, RULE, C['tests']['verify/round105/test/test_Norm3.py'], C['tests']['verify/standard/tests/test_Norm3.py'], SUITE, ', '.join(d.group(1) for d in DOTS))


# the note of the pack
def files(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n)[:-7]: z.read(n) for n in z.namelist() if n.endswith('.hpprgm')}


def from_git(path):
    for k in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', k + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    sys.exit('make_docs: %s cannot be read from git' % path)


new_zip = open(PACK, 'rb').read()
a, b = files(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v57.zip')), files(new_zip)
if set(a) - set(b) != {'Norm3_beta_ver08'} or set(b) - set(a) != {'Norm3_beta_ver09'} or len(b) != 72 or any(a[n] != b[n] for n in b if n in a):
    sys.exit('make_docs: pack v58 is not v57 with one new file')
sha = read(R + 'checked_sha256.txt').split()
if sha != [hashlib.sha256(b['Norm3_beta_ver09']).hexdigest(), 'Norm3_beta_ver09.hpprgm']:
    sys.exit('make_docs: the pack does not hold the checked file')
notes = '''# Starter pack v58: notes (29 December 2026)

Built by `tools/make_starter_pack_v10.py v58 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 146 gave Norm3 its next version. The first line of the page "Help: reading the result" says "%s"; it said "Red" before, and the picture draws that area in light red. The page says "proportion" in the four lines that said "share". `verify/round146/README.md` is the account of the program and of the tests.

## What changed

- **One program's file**: `Norm3_beta_ver09.hpprgm` is in the place of `Norm3_beta_ver08.hpprgm`.
- **The other 70 programs' files and Sudoku's** are v57's, byte for byte.
- **`READ_ME_FIRST.txt`** names v58, and its table gives the new label.
- **The sample data** (`M1.hpmat`) is v57's, byte for byte.

## What has been tested

- The first pass built the pack without checked files (`verify/round146/pack_v58_pass1_output.txt`). Norm3's new file went alone onto a factory-clean Virtual Calculator and was Checked there: "No errors in the program". Nothing was run on that file: the calculator was closed after Check, and the file it wrote back was copied out (`verify/round146/checked_sha256.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round146/pack_v58_pass2_output.txt`).
- `verify/round146/compare_downloads.py` opened the finished zip and compared it with the repository again, 72 of 72, and with pack v57.

What was run on the Virtual Calculator, and what it showed, is in `verify/round146/calculator_check.md`: that was a second pass, on a file that was thrown away, not on the file in this pack.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], LINE)

# this round's README: the results
NUMBERS = ('| | v4c | v4d |\n|---|---|---|\n| Characters of the 71 programs by the cable | %s | %s |\n| Reports of a G1 | %s | %s |\n| Reports of a G2 | %s | %s |\n'
           '| Names, today\'s and the older ones | 585 | 586 |\n\n%s. The largest Sample is still Sample %s, %s characters; the limit is 1,500,000. By the '
           'page\'s own waits %s, before the time a calculator takes to answer (`cable_time_estimate_output.txt`), so the page\'s "three to five minutes" stays.'
           % (c(O['chars']), c(N['chars']), c(O['g1']), c(N['g1']), c(O['g2']), c(N['g2']), SAMPLES, top[0][1:], c(top[3]), FLOORS))
P = lambda n: '%d PASS, 0 FAIL' % n
RM = read(R + 'README.md')
for mark, text in (('@SUITE@', SUITE), ('@LOADER@', P(LOADER)), ('@CABLE@', P(CABLE)), ('@CORE@', P(CORE)), ('@DATA@', P(DATA)), ('@A11Y@', P(A11Y)), ('@ICONS@', P(ICONS)),
                   ('@COMPARE@', P(COMPARE)), ('@CURRENT@', '0 failed'), ('@DOT@', DOT.group(1)), ('@DOT2@', DOTS[1].group(1)), ('@DOT4@', DOTS[2].group(1)), ('@DOT9@', DOTS[3].group(1)), ('@NUMBERS@', NUMBERS)):
    if RM.count(mark) > 1:
        sys.exit('make_docs: README.md has %s more than once' % mark)
    RM = RM.replace(mark, text)
if DRY:
    sys.exit(print('make_docs --dry: every old text was found (%d changes in %d files); nothing written' % (len(EDITS) + 1, len(done))))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/Norm3_beta_ver09_CHANGES.md', 'w', encoding='utf-8', newline='\n').write(norm)
io.open('docs/changes/StarterPack_v58_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
io.open(R + 'README.md', 'w', encoding='utf-8', newline='\n').write(RM)
print('make_docs: %d changes in %d files, and two notes in docs/changes/' % (len(EDITS) + 1, len(done)))
