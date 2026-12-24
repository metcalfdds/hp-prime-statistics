#!/usr/bin/env python3
"""make_docs.py -- round 138 (23 Dec 2026): the documents that name the starter pack, the Prime Loader and the gate,
changed by exact replacement (each old text must stand exactly as often as this script says, or nothing is written),
and docs/changes/StarterPack_v52_NOTES.md.  The numbers of the tests are read from this folder's saved outputs.
    python3 verify/round138/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round138/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip'
DRY = '--dry' in sys.argv


def tally(path):
    if DRY and not os.path.exists(path):
        return 0
    last = io.open(path, encoding='utf-8').read().strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if DRY and not m:
        return 0
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE, RACE = (tally(R + f) for f in (
    'test_loader_v3w_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v14_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt', 'gate_race_output.txt'))
C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['firstrun_failed'] or C['suite_failed']:
    sys.exit('make_docs: round 138 has failed checks')
SUITE_TESTS, SUITE_CHECKS = C['suite_tests'], C['suite_checks']
SUITE_TIME = 'about %d minutes' % round(C['suite_seconds'] / 60.0)
MB = os.path.getsize('prime-loader/PrimeLoader_v3w.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', io.open(R + 'build_loader_v3w_output.txt', encoding='utf-8').read(), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
big = max(sizes, key=lambda k: int(sizes[k].replace(',', '')))
if big != '1':
    sys.exit('make_docs: the largest Sample is %s, not 1' % big)

V3V_HEAD = '### What v3v changes (23 December 2026): the programs of round 135\n'
V3W = ('### What v3w changes (23 December 2026): the programs of round 138\n\n'
       'v3w is v3v\'s page built from starter pack v52. Five programs have the next version (AgreeLab, BayesTree, FinanceLab, '
       'ScatterLab and StatDist): each says in words a short form that round 135 found too late (round 138; no calculation was '
       'changed). Each of the five is the file the Virtual Calculator wrote back after its Check (`verify/round138/README.md`); '
       'the other files are v3v\'s. The ten Samples hold the programs they held. The largest is still Sample 1, @S1@ characters. '
       'StatDist is 250,848 characters by the cable (250,368 in v3v) and stays under the 260,000 from which a program goes in a '
       'Sample by itself; FinanceLab, the longest program, is 323,900.\n\n'
       'The programs can stand on a calculator under 490 names now (485 in v3v), and the page takes the older ones off before a '
       'load, 0.3 seconds each, so making room before Sample 1 takes 2 minutes 23 seconds (2 minutes 22 in v3v). No sentence of '
       'the page changed. `tests/test_loader_v3w.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. **Not tried on a real '
       'G1 or G2.**\n\n' % (LOADER, CABLE))
R137 = '**Notes for programmers, for the programs of Volume IV** (23 December 2026, round 137;'
ENTRY = ('**A mending round: the PC runner\'s `POS`, five short forms in programs of Volumes I to III, the code faults of seven of '
         'ChatGPT\'s labs, the gate, and the downloads built again (starter pack v52, the Prime Loader v3w)** (23 December 2026, '
         'round 138; `verify/round138/`, whose README is the round\'s account). (1) `tools/ppl_run_v3e.py` treated `POS` on a list '
         'as on a string; a probe on the Virtual Calculator gave 18 answers, and the runner now gives the same 18, and a new saved test holds it to them (`test_RunnerPOS.py`). (2) AgreeLab, '
         'BayesTree, FinanceLab, ScatterLab and StatDist took the next version: each says a short form in words ("analysis of '
         'variance", "True positive rate", "the correlation coefficient", "least-sq", "std dev"); no calculation changed. (3) '
         'HelloDice v3: one comment. (4) Seven of ChatGPT\'s eight number-theory labs: the faults of code that the check of 22 '
         'December had listed (a number written "10.000E8", an empty screen during a long count, messages that named no limits, '
         'two labels cut, a color named wrongly); the pages that would explain their words are ChatGPT\'s to write and were not '
         'written. (5) The gate: two runs at the same time could print "tally: clean" for a checker that had stopped, and on '
         'Windows the checker stopped on three programs; a tool that stops now fails the gate, and the tools print UTF-8 '
         '(`gate_race.py`: %d PASS, 0 FAIL). Every saved test: %d tests, %s checks, 0 failed. All 13 changed files were Checked on '
         'the Virtual Calculator, and every changed page but one was seen there (`calculator_check.md`). The Loader\'s test %d PASS, '
         '0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL; '
         'the downloads against the repository\'s text %d PASS, 0 FAIL. Not tried on a G1 or a G2.\n\n'
         % (RACE, SUITE_TESTS, format(SUITE_CHECKS, ','), LOADER, CABLE, DATA, A11Y, COMPARE))
FOLDER136 = ('**`round136/`** (23 December 2026): the student downloads built again with the programs of round 135. The scripts '
             'that made the Loader\'s build and tests and the documents; the record of the 27 Checks on the Virtual Calculator '
             '(`vc/`); and the saved outputs of every test.')
FOLDER138 = (FOLDER136 + '\n\n'
             '**`round138/`** (23 December 2026): the mending round. The probe of `POS` and its answers (`probe/`), the scripts that '
             'built the five programs and mended the seven labs, the check of the gate, what was seen on the Virtual Calculator '
             '(31 pages in one picture), the scripts and the record of the downloads (`vc/`), and the saved outputs of every test.')
GATE_OLD = ('"PARSE FAIL" on the √ character, `#RRGGBB:24h` colours or forward declarations is the kit\'s limit, not an error; the kit '
            'linter\'s "0 errors" is the line that matters.')
GATE_NEW = (GATE_OLD + ' A tool of the gate that stops with an error of its own reads "DID NOT RUN" and fails the gate, and gates '
            'may run side by side (mended 23 Dec 2026, round 138: before, such a run could read as "clean").')
TOOLS_OLD = 'v1d (1 November 2026) runs `ppl_check_v5.py` and `lint_ppl.py` version 3, which read INPUT\'s typed fields (`{name,[0]}`). |'
TOOLS_NEW = ('v1d (1 November 2026) runs `ppl_check_v5.py` and `lint_ppl.py` version 3, which read INPUT\'s typed fields (`{name,[0]}`). '
             'Mended in place on 23 December 2026 (round 138; the name stays v1e): each run writes a list file of its own, so two runs '
             'at the same time no longer spoil each other; a tool that stops with an error of its own reads "DID NOT RUN" and fails '
             'the gate, where it could read as "clean"; and every tool is run with `-X utf8`, because on Windows the checker stopped '
             'at a √ or a ₀ in three programs and the gate counted only what came before (`verify/round138/gate_race.py`). |')
NOTES_OLD = ('`POS` takes a list only; a string, a vector or a matrix is an error there, and a string never equals a number.')
NOTES_NEW = (NOTES_OLD + ' A saved test holds the runner to the 18 answers (`verify/standard/tests/test_RunnerPOS.py`).'
             '\n- Two faults of the gate were found the same day, by running it twelve at a time. Every run wrote the same '
             'small file in the temp folder, and a checker that read it while another run was writing it stopped with an error; the '
             'gate found no error code in what the checker had printed and said "tally: clean". And on Windows the checker stopped by '
             'itself in three programs, at the first finding that quotes a character the console cannot print (a √ or a ₀), with the '
             'same result: the gate counted what came before. Neither hid a hard error in any program of today, but either could '
             'have. Each run now has a file of its own, a tool that stops is "DID NOT RUN" and fails the gate, and the tools print '
             'UTF-8 (`verify/round138/gate_race.py` and `verify/round138/gate_fleet_output.txt`). The lesson is the one of the first runner: a tool '
             'that says nothing must not count as a tool that found nothing.')
L = 'prime-loader/README.md'
T = 'docs/programmer-notes/TestingTools.md'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v51 --kit $HPKIT', 'make_starter_pack_v10.py v52 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3v since 23 Dec 2026, which is v3u\'s page built from starter pack v51, with the 27 programs of round 135 '
                  '(round 136; a program of more than 260,000 characters goes in a Sample by itself since v3v, 250,000 before);',
     '(`prime-loader/`, v3w since 23 Dec 2026, which is v3v\'s page built from starter pack v52, with the five programs of round 138; v3v, '
     'of the same day, was v3u\'s page built from starter pack v51, with the 27 programs of round 135 (round 136; a program of more than '
     '260,000 characters goes in a Sample by itself since v3v, 250,000 before);', 1),
    ('CLAUDE.md', GATE_OLD, GATE_NEW, 1),
    (L, 'The page is one file, `PrimeLoader_v3v.html`, and', 'The page is one file, `PrimeLoader_v3w.html`, and', 1),
    (L, 'The largest, Sample 1, is 1,389,532 characters by cable,', 'The largest, Sample 1, is @S1@ characters by cable,', 1),
    (L, V3V_HEAD, V3W + V3V_HEAD, 1),
    (L, '| `PrimeLoader_v3v.html` | The page, built: open this one. About 4.6 MB,', '| `PrimeLoader_v3w.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v3v.html` | The page\'s source,', '| `loader_template_v3w.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3v.py` | `python3 build_loader_v3v.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip --kit',
     '| `build_loader_v3w.py` | `python3 build_loader_v3w.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip --kit', 1),
    (L, '| `tests/test_loader_v3v.js` | The Chromium test: `node tests/test_loader_v3v.js PrimeLoader_v3v.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip`',
     '| `tests/test_loader_v3w.js` | The Chromium test: `node tests/test_loader_v3w.js PrimeLoader_v3w.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v3v.js`)', '(`prime-loader/tests/test_loader_v3w.js`)', 1),
    (T, NOTES_OLD, NOTES_NEW, 1),
    (T, '124 tests and 11,457 checks in the saved run of 23 December 2026.',
     '%d tests and %s checks in the saved run of 23 December 2026 (round 138).' % (SUITE_TESTS, format(SUITE_CHECKS, ',')), 1),
    (T, 'No time was written down for the 124 saved tests.',
     'The %d saved tests took %s, eight at a time (round 138).' % (SUITE_TESTS, SUITE_TIME), 1),
    ('tools/README.md', TOOLS_OLD, TOOLS_NEW, 1),
    ('tools/make_site_pages_v1.py', '# a program whose text is no longer in programs/.  The Loader v3v (round 136) holds today\'s programs, so every link goes',
     '# a program whose text is no longer in programs/.  The Loader v3w (round 138) holds today\'s programs, so every link goes', 1),
    ('tools/make_site_pages_v1.py', '# holds the programs of round 135.', '# holds the programs of round 138.', 1),
    ('verify/README.md', R137, ENTRY + R137, 1),
    ('verify/README.md', FOLDER136, FOLDER138, 1),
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
old_zip = None
for c in subprocess.run(['git', 'log', '--format=%H', '--', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip'], capture_output=True, text=True).stdout.split():
    r = subprocess.run(['git', 'show', c + ':starter-pack/HP_Prime_Statistics_Starter_Pack_v51.zip'], capture_output=True)
    if r.returncode == 0 and r.stdout[:2] == b'PK':
        old_zip = r.stdout; break
if old_zip is None:
    sys.exit('make_docs: pack v51 cannot be read from git')
a, b = labels(old_zip), labels(new_zip)
assert set(a) == set(b) and len(b) == 65
changed = sorted((n for n in b if a[n][0] != b[n][0]), key=str.lower)
same = [n for n in b if a[n][0] == b[n][0]]
assert changed == ['AgreeLab', 'BayesTree', 'FinanceLab', 'ScatterLab', 'StatDist'] and all(int(b[n][0][3:]) == int(a[n][0][3:]) + 1 for n in changed)
assert len(same) == 60 and all(a[n][1] == b[n][1] for n in same), 'the 60 other files are v51\'s, byte for byte'
rows = '\n'.join('| %s | %s | %s |' % (n, a[n][0], b[n][0]) for n in changed)
notes = '''# Starter pack v52: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v52 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 138 gave five programs the next version after v51 was built: each says in words a short form that round 135 had found too late ("analysis of variance", "True positive rate", "the correlation coefficient", "least-sq", "std dev"). No calculation was changed. `verify/round138/README.md` is the account of the programs and of this build.

## What changed

- **Five programs' files**, in the table below, each in the place of the older one.
- **The other 60 files** (59 programs and Sudoku) are v51's, byte for byte.
- **`READ_ME_FIRST.txt`** names v52, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v51's, byte for byte.

| Program | In v51 | In v52 |
|---|---|---|
%s

## What has been tested

- The first pass built the pack without checked files (`verify/round138/pack_v52_pass1_output.txt`). Each of the five new files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 5 of 5. The calculator was closed and the file copied back before anything ran (`verify/round138/vc/vc_record.txt`). BayesTree was done twice, because its first text of the round was mended; the file in the pack is the second.
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round138/pack_v52_pass2_output.txt`).
- `verify/round138/compare_downloads.py` opened the finished zip and compared it with the repository again, 65 of 65, and with pack v51: the five files changed and no other.

What was run on the Virtual Calculator of the five programs, and what it showed, is in `verify/round138/calculator_check.md`: that was done on calculators whose files were thrown away, not on the files in this pack.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], rows)
if DRY:
    sys.exit('make_docs --dry: every old text was found (%d replacements in %d files); nothing written' % (len(EDITS), len(done)))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v52_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
print('make_docs: %d replacements in %d files, and docs/changes/StarterPack_v52_NOTES.md' % (len(EDITS), len(done)))
