#!/usr/bin/env python3
"""make_docs.py -- round 136 (23 Dec 2026): the documents name starter pack v51, the Prime Loader v3v and the Data Loader
v14, and say what rounds 135 and 136 did.  Exact replacements, each old text found exactly as often as the table says;
and docs/changes/StarterPack_v51_NOTES.md is written, with its table of the programs read from the two packs (v50 from
git).  The counts come from the two rounds' saved outputs; the script stops if a test did not end with 0 FAIL.
Run from the repository's top folder, once:  python3 verify/round136/make_docs.py
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round136/'
R5 = 'verify/round135/'
BASE = '00ef8f2873c27f6e9c6e2ab13133bb971b5560a4'          # round 134's commit: it holds pack v50
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip'


def tally(path):
    last = io.open(path, encoding='utf-8').read().strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v3v_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v14_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
C5 = json.load(io.open(R5 + 'checks.json', encoding='utf-8'))          # round 135's counts
FIRSTRUN, SUITE_TESTS, SUITE_CHECKS = C5['firstrun_checks'], C5['suite_tests'], C5['suite_checks']
if C5['firstrun_failed'] or C5['suite_failed']:
    sys.exit('make_docs: round 135 has failed checks')
MB = os.path.getsize('prime-loader/PrimeLoader_v3v.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', io.open(R + 'build_loader_v3v_output.txt', encoding='utf-8').read(), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
big = max(sizes, key=lambda k: int(sizes[k].replace(',', '')))
if big != '1':
    sys.exit('make_docs: the largest Sample is %s, not 1' % big)

V3V = ('### What v3v changes (23 December 2026): the programs of round 135\n\n'
       'v3v is v3u\'s page built from starter pack v51. 27 programs have the next version: each says its short forms in words '
       '(round 135; no calculation was changed). Each of the 27 is the file the Virtual Calculator wrote back after its Check '
       '(`verify/round136/README.md`); the other files are v3u\'s. The ten Samples hold the programs they held. The largest is '
       'still Sample 1, @S1@ characters.\n\n'
       '**A program of more than 260,000 characters goes in a Sample by itself now; the number was 250,000.** StatDist, a '
       'program of Sample 1, is 250,368 characters by the cable since round 135 (249,561 before). The number was chosen, not '
       'measured, and a Sample of its own for StatDist would have changed the page and the ten Samples; so the number moved, '
       'and StatDist stays in Sample 1. The same three programs go alone: FDAES (294,002 characters), EpiStats (322,182) and '
       'FinanceLab (323,372).\n\n'
       'The programs can stand on a calculator under 485 names now (458 in v3u), and the page takes the older ones off before a '
       'load, 0.3 seconds each, so making room before Sample 1 takes 2 minutes 22 seconds (2 minutes 14 in v3u). The page still '
       'says that a part of the course "takes three or four minutes". No sentence of the page changed. '
       '`tests/test_loader_v3v.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. **Not tried on a real G1 or G2.**\n\n'
       % (LOADER, CABLE))
ALONE_OLD = ('- **A program of more than 250,000 characters goes in a Sample by itself** (`ALONE_AT`): EpiStats, as before, and FDAES '
             '(275,392 characters) and FinanceLab (310,124). The number is chosen, not measured: EpiStats is the only long program that '
             'a calculator has been seen to refuse with programs sent behind it.')
ALONE_NEW = ('- **A program of more than 250,000 characters goes in a Sample by itself** (`ALONE_AT`; 260,000 since v3v, see "What '
             'v3v changes"): EpiStats, as before, and FDAES (275,392 characters) and FinanceLab (310,124). The number is chosen, not '
             'measured: EpiStats is the only long program that a calculator has been seen to refuse with programs sent behind it.')
R134 = '**The student downloads built again with the programs of round 133:'
ENTRY = ('**The student downloads built again with the programs of round 135: starter pack v51, the Prime Loader v3v, the Data '
         'Loader v14 and the program index** (23 December 2026, round 136; `verify/round136/`, whose README is the round\'s '
         'account): no program changed. The 27 programs of round 135 were Checked on the Virtual Calculator, "No errors in the '
         'program" each (`vc/vc_record.txt`); the other 38 files of the pack are round 134\'s checked files. A program of more than '
         '260,000 characters goes in a Sample by itself now (250,000 before), because StatDist has grown to 250,368; the ten Samples '
         'are as they were. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d PASS, 0 '
         'FAIL; the accessibility check %d PASS, 0 FAIL; the downloads against the repository\'s text %d PASS, 0 FAIL.\n\n'
         '**Every screen of Volumes I to III read for clarity, and the short forms said in words in 27 programs** (23 December '
         '2026, round 135; `verify/round135/`, whose README is the round\'s account). Roger asked that every program say clearly '
         'what it does, what to enter, what comes out and how to read it. All 56 programs of the three volumes were read, screen '
         'by screen. Nearly all of it answered the four questions already. What was missing was words: short forms such as SD, '
         'df, CI, CDF or PPV that a program used and never said in full. 27 programs took the next version: a part that begins '
         '"Words:" under ChatGPT\'s sentences on the first Help page of 22 of them, a changed or added line in six (BayesTree, '
         'CentralLimit, DataLoad, DiceLab, FinanceLab, TDist3D), and a sentence on Norm3\'s opening page that says what its three '
         'numbers are. No calculation, key or menu changed. `standard/tests/test_FirstRun.py` looks for every new sentence on '
         'the page that shows it: %s checks, 0 failed; every saved test: %d tests, %s checks, 0 failed. On the Virtual '
         'Calculator each of the 27 was Checked and its changed page was opened and read (`round135/calculator_check.md`). Not '
         'tried on a G1 or a G2. Volume IV, where Roger asked for write-ups for programmers, is not in this round.\n\n'
         % (LOADER, CABLE, DATA, A11Y, COMPARE, format(FIRSTRUN, ','), SUITE_TESTS, format(SUITE_CHECKS, ',')))
FOLDER134 = ('**`round134/`** (23 December 2026): the student downloads built again with the programs of round 133. The scripts '
             'that made the Loader\'s build and tests, the zips and the documents; the record of the 85 Checks on the Virtual '
             'Calculator (`vc/`); and the saved outputs of every test.')
FOLDER135 = (FOLDER134 + '\n\n'
             '**`round135/`** (23 December 2026): every screen of Volumes I to III read for clarity, and the short forms said in '
             'words in 27 programs. The words (`words.json`), the script that put them in (`build.py`), the changes to the tests, '
             'what was seen on the Virtual Calculator, and the saved outputs.\n\n'
             '**`round136/`** (23 December 2026): the student downloads built again with the programs of round 135. The scripts '
             'that made the Loader\'s build and tests and the documents; the record of the 27 Checks on the Virtual Calculator '
             '(`vc/`); and the saved outputs of every test.')
L = 'prime-loader/README.md'
D = 'data-loader/README.md'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v50 --kit $HPKIT', 'make_starter_pack_v10.py v51 --kit $HPKIT', 1),
    ('CLAUDE.md', 'edit `page_template_v13.html` or `dl_core_v2.js`', 'edit `page_template_v14.html` or `dl_core_v2.js`', 1),
    ('CLAUDE.md', 'node tests/page_check_v13.js', 'node tests/page_check_v14.js', 1),
    ('CLAUDE.md', '`tests/page_check_v13.js` reads the current Prime Loader', '`tests/page_check_v14.js` reads the current Prime Loader', 1),
    ('CLAUDE.md', '`build_page_v13.py` reads from `programs/` (`DataLoad_beta_ver05` since v13, 23 Dec 2026, round 134)',
     '`build_page_v14.py` reads from `programs/` (`DataLoad_beta_ver06` since v14, 23 Dec 2026, round 136)', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3u since 23 Dec 2026, which is v3t\'s page built from starter pack v50, with the programs and Math '
                  'Labs of round 133 (round 134);',
     '(`prime-loader/`, v3v since 23 Dec 2026, which is v3u\'s page built from starter pack v51, with the 27 programs of round 135 '
     '(round 136; a program of more than 260,000 characters goes in a Sample by itself since v3v, 250,000 before); v3u, of the same '
     'day, was v3t\'s page built from starter pack v50, with the programs and Math Labs of round 133 (round 134);', 1),
    (L, 'The page is one file, `PrimeLoader_v3u.html`, and', 'The page is one file, `PrimeLoader_v3v.html`, and', 1),
    (L, 'The largest, Sample 1, is 1,384,684 characters by cable,', 'The largest, Sample 1, is @S1@ characters by cable,', 1),
    (L, '### What v3u changes (23 December 2026)', V3V + '### What v3u changes (23 December 2026)', 1),
    (L, ALONE_OLD, ALONE_NEW, 1),
    (L, '| `PrimeLoader_v3u.html` | The page, built: open this one. About 4.6 MB,', '| `PrimeLoader_v3v.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v3u.html` | The page\'s source,', '| `loader_template_v3v.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3u.py` | `python3 build_loader_v3u.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip --kit',
     '| `build_loader_v3v.py` | `python3 build_loader_v3v.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip --kit', 1),
    (L, '| `tests/test_loader_v3u.js` | The Chromium test: `node tests/test_loader_v3u.js PrimeLoader_v3u.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip`',
     '| `tests/test_loader_v3v.js` | The Chromium test: `node tests/test_loader_v3v.js PrimeLoader_v3v.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip`', 1),
    (D, '(`programs/DataLoad_beta_ver05.txt`, in the starter pack; `DataLoad_beta_ver05` in the calculator\'s Program Catalog)',
     '(`programs/DataLoad_beta_ver06.txt`, in the starter pack; `DataLoad_beta_ver06` in the calculator\'s Program Catalog)', 1),
    (D, '`DataLoader_v13.html`', '`DataLoader_v14.html`', 3),
    (D, '**23 December 2026, v13: DataLoad beta ver05 (round 134).**',
     '**23 December 2026, v14: DataLoad beta ver06 (round 136).** DataLoad took beta ver06 in round 135 (one line of its Help '
     'says "Standard deviation s" where it said "The SD s"), and the page names DataLoad as the Program Catalog shows it, so its '
     'three lines now say `DataLoad_beta_ver06`. The template is v13\'s word for word (`verify/round136/make_dl_v14.py`), and '
     'nothing the page computes or writes has changed. `tests/page_check_v14.js`: %d PASS, 0 FAIL; `tests/test_core_v2.js`: %d '
     'PASS, 0 FAIL ([round 136](../verify/round136/README.md)).\n\n'
     '**23 December 2026, v13: DataLoad beta ver05 (round 134).**' % (DATA, CORE), 1),
    (D, '| `page_template_v13.html` |', '| `page_template_v14.html` |', 1),
    (D, '| `build_page_v13.py` |', '| `build_page_v14.py` |', 1),
    (D, '| `tests/page_check_v13.js` |', '| `tests/page_check_v14.js` |', 1),
    (D, 'node tests/page_check_v13.js', 'node tests/page_check_v14.js', 1),
    ('math-theory-claude/README.md', '`MathLabs_hpprgm.zip` and the Prime Loader v3u hold the checked files',
     '`MathLabs_hpprgm.zip` and the Prime Loader (v3u and later) hold the checked files', 1),
    ('extras/sudoku/README.md', '(Starter pack v50 and the Prime Loader v3u hold beta ver03, Checked on the Virtual',
     '(The starter pack since v50 and the Prime Loader since v3u hold beta ver03, Checked on the Virtual', 1),
    ('verify/README.md', R134, ENTRY + R134, 1),
    ('verify/README.md', FOLDER134, FOLDER135, 1),
]

done = {}
for path, old, new, n in EDITS:
    if path not in done:
        done[path] = io.open(path, encoding='utf-8', newline='').read()
    raw = done[path]
    crlf = '\r\n' in raw
    s = raw.replace('\r\n', '\n')
    c = s.count(old)
    if c != n:
        sys.exit('make_docs: %s: the old text stands %d times, not %d: %r' % (path, c, n, old[:90]))
    new = re.sub(r'@S(\d+)@', lambda m: sizes[m.group(1)], new)
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s


# the pack's notes
def labels(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n).split('_')[0]: (os.path.basename(n)[-12:-7], z.read(n)) for n in z.namelist() if n.endswith('.hpprgm')}


new_zip = open(PACK, 'rb').read()
old_zip = subprocess.run(['git', 'show', BASE + ':starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip'], capture_output=True, check=True).stdout
a, b = labels(old_zip), labels(new_zip)
assert set(a) == set(b) and len(b) == 65
changed = sorted((n for n in b if a[n][0] != b[n][0]), key=str.lower)
same = [n for n in b if a[n][0] == b[n][0]]
assert len(changed) == 27 and all(int(b[n][0][3:]) == int(a[n][0][3:]) + 1 for n in changed)
assert len(same) == 38 and all(a[n][1] == b[n][1] for n in same), 'the 38 other files are v50\'s, byte for byte'
rows = '\n'.join('| %s | %s | %s |' % (n, a[n][0], b[n][0]) for n in changed)
notes = '''# Starter pack v51: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v51 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 135 gave 27 programs the next version after v50 was built: each says in words the short forms it uses (SD, df, CI and the like), most of them in a "Words:" block on the first Help page. No calculation was changed. `verify/round136/README.md` is the account of this build, and `verify/round135/README.md` of the programs.

## What changed

- **27 programs' files**, in the table below, each in the place of the older one.
- **The other 38 files** (37 programs and Sudoku) are v50's, byte for byte.
- **`READ_ME_FIRST.txt`** names v51, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v50's, byte for byte.

| Program | In v50 | In v51 |
|---|---|---|
%s

## What has been tested

- The first pass built the pack without checked files (`verify/round136/pack_v51_pass1_output.txt`). Each of the 27 new files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 27 of 27. The calculator was closed and the file copied back before anything ran (`verify/round136/vc/vc_record.txt`).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round136/pack_v51_pass2_output.txt`).
- `verify/round136/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

What was run on the Virtual Calculator of the 27 programs, and what it showed, is in `verify/round135/calculator_check.md`: that was done on calculators whose files were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], rows)
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v51_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
print('make_docs: %d replacements in %d files, and docs/changes/StarterPack_v51_NOTES.md' % (len(EDITS), len(done)))
