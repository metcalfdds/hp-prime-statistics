#!/usr/bin/env python3
"""make_docs.py -- round 134 (23 Dec 2026): the documents name starter pack v50, the Prime Loader v3u and the Data Loader
v13, and the READMEs of the Math Labs, the games, the showcase programs and Sudoku no longer say that the downloads hold
the earlier files.  Exact replacements, each old text found exactly as often as the table says; and
docs/changes/StarterPack_v50_NOTES.md is written, with its table of the programs read from the two packs (v49 from git).
The counts come from the round's saved outputs; the script stops if a test did not end with 0 FAIL.
Run from the repository's top folder, once:  python3 verify/round134/make_docs.py
"""
import hashlib, io, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round134/'
BASE = '36fc23150b0b99eabca63f8009e96ea785bc41ac'          # main when this round began: it holds pack v49
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip'


def tally(path):
    last = io.open(path, encoding='utf-8').read().strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v3u_output.txt', 'usbtest_after_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v13_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
MB = os.path.getsize('prime-loader/PrimeLoader_v3u.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', io.open(R + 'build_loader_v3u_output.txt', encoding='utf-8').read(), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
big = max(sizes, key=lambda k: int(sizes[k].replace(',', '')))
if big != '1':
    sys.exit('make_docs: the largest Sample is %s, not 1' % big)

V3U = ('### What v3u changes (23 December 2026): the programs of round 133\n\n'
       'v3u is v3t\'s page built from starter pack v50. All 64 programs, Sudoku and eleven of the twelve Math Labs have the '
       'next version: the opening page of each gives a first activity, and Help begins with a new page on how to read the '
       'result (round 133; the words are ChatGPT\'s, and no calculation was changed). Each is the file the Virtual Calculator '
       'wrote back after its Check (`verify/round134/README.md`). The ten Samples hold the programs they held. The largest is '
       'still Sample 1, @S1@ characters.\n\n'
       'The programs can stand on a calculator under 458 names now (394 in v3t), and the page takes the older ones off before a '
       'load, 0.3 seconds each, so making room before Sample 1 takes 2 minutes 14 seconds. The page said that a part of the '
       'course "takes two or three minutes"; it now says "three or four minutes". That is the one change in the page itself. '
       '`tests/test_loader_v3u.js`: %d PASS, 0 FAIL; the cable\'s test: %d PASS, 0 FAIL. **Not tried on a real G1 or G2.**\n\n'
       % (LOADER, CABLE))
FIRST = '**ChatGPT\'s words for the first screen and for Help, in 100 programs**'
ENTRY = ('**The student downloads built again with the programs of round 133: starter pack v50, the Prime Loader v3u, the Data '
         'Loader v13, the Math Labs\' zip, the program index, and a checked zip for each game and showcase program** (23 December '
         '2026, round 134; `verify/round134/`, whose README is the round\'s account): no program changed. The 85 programs (the 64, '
         'Sudoku, eleven Math Labs, three games, six showcase programs) were Checked on the Virtual Calculator, "No errors in the '
         'program" each (`vc/vc_record.txt`); nothing was run. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the '
         'Data Loader\'s page %d PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL; the downloads against the repository\'s text '
         '%d PASS, 0 FAIL.\n\n' % (LOADER, CABLE, DATA, A11Y, COMPARE))
FOLDER133 = ('The wording, the build scripts, the checks, and what was seen on the Virtual Calculator. The starter pack v49 and the '
             'Prime Loader v3t still hold the versions before these.')
FOLDER134 = ('The wording, the build scripts, the checks, and what was seen on the Virtual Calculator. The starter pack v50 and the '
             'Prime Loader v3u have them (round 134).\n\n'
             '**`round134/`** (23 December 2026): the student downloads built again with the programs of round 133. The scripts '
             'that made the Loader\'s build and tests, the zips and the documents; the record of the 85 Checks on the Virtual '
             'Calculator (`vc/`); and the saved outputs of every test.')
L = 'prime-loader/README.md'
D = 'data-loader/README.md'
SH = 'extras/showcase/README.md'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v49 --kit $HPKIT', 'make_starter_pack_v10.py v50 --kit $HPKIT', 1),
    ('CLAUDE.md', 'edit `page_template_v12.html` or `dl_core_v2.js`', 'edit `page_template_v13.html` or `dl_core_v2.js`', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3t since 23 Dec 2026, which is v3s\'s page built from starter pack v49, with the programs and Math '
                  'Labs of rounds 127 and 129 (round 130);',
     '(`prime-loader/`, v3u since 23 Dec 2026, which is v3t\'s page built from starter pack v50, with the programs and Math Labs of '
     'round 133 (round 134); v3t, of the same day, was v3s\'s page built from starter pack v49, with the programs and Math Labs of '
     'rounds 127 and 129 (round 130);', 1),
    (L, 'The page is one file, `PrimeLoader_v3t.html`, and', 'The page is one file, `PrimeLoader_v3u.html`, and', 1),
    (L, 'The largest, Sample 1, is 1,364,072 characters by cable,', 'The largest, Sample 1, is @S1@ characters by cable,', 1),
    (L, '### What v3t changes (23 December 2026)', V3U + '### What v3t changes (23 December 2026)', 1),
    (L, '| `PrimeLoader_v3t.html` | The page, built: open this one. About 4.5 MB,', '| `PrimeLoader_v3u.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v3t.html` | The page\'s source,', '| `loader_template_v3u.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3t.py` | `python3 build_loader_v3t.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip --kit',
     '| `build_loader_v3u.py` | `python3 build_loader_v3u.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip --kit', 1),
    (L, '| `tests/test_loader_v3t.js` | The Chromium test: `node tests/test_loader_v3t.js PrimeLoader_v3t.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip` (Playwright; about forty-five minutes since v3s, most of it the cable\'s waits).',
     '| `tests/test_loader_v3u.js` | The Chromium test: `node tests/test_loader_v3u.js PrimeLoader_v3u.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip` (Playwright; @MIN@, most of it the cable\'s waits: the page takes more older names off before each load).', 1),
    (D, '(`programs/DataLoad_beta_ver02.txt`, in the starter pack; `DataLoad_beta_ver02` in the calculator\'s Program Catalog)',
     '(`programs/DataLoad_beta_ver05.txt`, in the starter pack; `DataLoad_beta_ver05` in the calculator\'s Program Catalog)', 1),
    (D, '`DataLoader_v12.html`', '`DataLoader_v13.html`', 3),
    (D, '**22 December 2026, v12: DataLoad beta ver04 (round 128).**',
     '**23 December 2026, v13: DataLoad beta ver05 (round 134).** DataLoad took beta ver05 in round 133 (a first activity on its '
     'opening page, and a new first page of Help), and the page names DataLoad as the Program Catalog shows it, so its three lines '
     'now say `DataLoad_beta_ver05`. The template is v12\'s word for word (`verify/round134/make_dl_v13.py`), and nothing the page '
     'computes or writes has changed. `tests/page_check_v13.js`: %d PASS, 0 FAIL; `tests/test_core_v2.js`: %d PASS, 0 FAIL '
     '([round 134](../verify/round134/README.md)).\n\n'
     '**22 December 2026, v12: DataLoad beta ver04 (round 128).**' % (DATA, CORE), 1),
    (D, '| `page_template_v12.html` |', '| `page_template_v13.html` |', 1),
    (D, '| `build_page_v12.py` |', '| `build_page_v13.py` |', 1),
    (D, '| `tests/page_check_v12.js` |', '| `tests/page_check_v13.js` |', 1),
    ('math-theory-claude/README.md',
     'PvsNPLab_Claude is as it was (1.02). `MathLabs_hpprgm.zip`, the Prime Loader, the\nweb pages and the PDF of the notes hold the versions before these.',
     'PvsNPLab_Claude is as it was (1.02). Each of the eleven was Checked on the Virtual\nCalculator on 23 December 2026 ("No errors '
     'in the program"), and\n`MathLabs_hpprgm.zip` and the Prime Loader v3u hold the checked files\n(`verify/round134/`). The web pages '
     'and the PDF of the notes hold the versions\nbefore these.', 1),
    ('extras/games/README.md',
     '| `Roulette_beta_ver04.txt`, `Blackjack_beta_ver05.txt`, `Keno_beta_ver06.txt` | The programs: paste each into a new program in HP\'s Connectivity Kit, named as the file is. |\n',
     '| `Roulette_beta_ver04.txt`, `Blackjack_beta_ver05.txt`, `Keno_beta_ver06.txt` | The programs: paste each into a new program in HP\'s Connectivity Kit, named as the file is. |\n'
     '| `Roulette_beta_ver04_checked.zip`, `Blackjack_beta_ver05_checked.zip`, `Keno_beta_ver06_checked.zip` | Each program as the Virtual '
     'Calculator wrote it back after Check on 23 December 2026, collected before anything ran, with a note on how to load it '
     '(round 134). It runs with no Check. |\n', 1),
    (SH, 'The words are ChatGPT\'s, and no calculation was changed (`verify/round133/README.md`). The `_checked.zip` files hold older versions.',
     'The words are ChatGPT\'s, and no calculation was changed (`verify/round133/README.md`). Each `_checked.zip` holds that version, '
     'Checked on the Virtual Calculator on 23 December 2026 (round 134).', 1),
    ('extras/sudoku/README.md',
     'drag `Sudoku_beta_ver01.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver03.txt` into a new '
     'program named Sudoku_beta_ver03 and Check it. (The Prime Loader and the starter pack hold an older version until they are built '
     'again; `verify/round133/calculator_check.md` says what was seen of beta ver03 on the Virtual Calculator.)',
     'drag `Sudoku_beta_ver03.hpprgm` from the starter pack onto the calculator\'s name, or paste `Sudoku_beta_ver03.txt` into a new '
     'program named Sudoku_beta_ver03 and Check it. (Starter pack v50 and the Prime Loader v3u hold beta ver03, Checked on the Virtual '
     'Calculator; `verify/round133/calculator_check.md` says what was seen of it there.)', 1),
    ('verify/README.md', FIRST, ENTRY + FIRST, 1),
    ('verify/README.md', 'not tried on a G1 or a G2. The starter pack v49 and the Prime Loader v3t still hold the versions before these.',
     'not tried on a G1 or a G2. The starter pack v50 and the Prime Loader v3u have them (round 134).', 1),
    ('verify/README.md', FOLDER133, FOLDER134, 1),
]
# the six showcase programs: each row said which older version its zip still held
NOW = {os.path.basename(p)[:-4].split('_beta_ver')[0]: os.path.basename(p)[:-4].split('_beta_ver')[1]
       for p in __import__('glob').glob('extras/showcase/*_beta_ver[0-9][0-9].txt')}
if len(NOW) != 6:
    sys.exit('make_docs: %d showcase programs, not 6' % len(NOW))
STALE = re.compile(r'beta ver\d\d \(22 December 2026, round \d+\) has not been there yet, and `([A-Za-z]+)_beta_ver\d\d_checked\.zip` still holds beta ver\d\d\.')


def fresh(m):
    n = m.group(1)
    return ('what was seen of the later versions there is in `verify/standard/RESULTS.md`. `%s_beta_ver%s_checked.zip` holds beta ver%s, '
            'the file the calculator wrote back after Check on 23 December 2026 (round 134).' % (n, NOW[n], NOW[n]))


minutes = 'about an hour since v3u'    # 58 minutes on 23 Dec 2026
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
    new = re.sub(r'@S(\d+)@', lambda m: sizes[m.group(1)], new).replace('@MIN@', minutes)
    s = s.replace(old, new)
    done[path] = s.replace('\n', '\r\n') if crlf else s
s = done[SH]
if len(STALE.findall(s)) != 6:
    sys.exit('make_docs: %s: %d rows name an older zip, not 6' % (SH, len(STALE.findall(s))))
done[SH] = STALE.sub(fresh, s)


# the pack's notes
def labels(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n).split('_')[0]: (os.path.basename(n)[-12:-7], z.read(n)) for n in z.namelist() if n.endswith('.hpprgm')}


new_zip = open(PACK, 'rb').read()
old_zip = subprocess.run(['git', 'show', BASE + ':starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip'], capture_output=True, check=True).stdout
a, b = labels(old_zip), labels(new_zip)
assert set(a) == set(b) and len(b) == 65
changed = sorted((n for n in b if a[n][0] != b[n][0]), key=str.lower)
assert len(changed) == 65 and all(int(b[n][0][3:]) == int(a[n][0][3:]) + 1 for n in b)
rows = '\n'.join('| %s | %s | %s |' % (n, a[n][0], b[n][0]) for n in changed)
notes = '''# Starter pack v50: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v50 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Round 133 gave every program the next version after v49 was built: the opening page gives a first activity, one thing to try with the keys to press, and Help begins with a new page on how to read the result. The words are ChatGPT's, and no calculation was changed. `verify/round134/README.md` is the account of this build.

## What changed

- **All 64 programs' files and Sudoku's**, in the table below, each in the place of the older one. What round 133 changed is in `verify/round133/README.md`.
- **`READ_ME_FIRST.txt`** names v50, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v49's, byte for byte.

| Program | In v49 | In v50 |
|---|---|---|
%s

## What has been tested

- The first pass built the pack without checked files (`verify/round134/pack_v50_pass1_output.txt`). Each of the 65 files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 65 of 65. The calculator was closed and the file copied back before anything ran (`verify/round134/vc/vc_record.txt`, with every file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round134/pack_v50_pass2_output.txt`).
- `verify/round134/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

**This round Checked the programs and did not run them.** What was run on the Virtual Calculator in round 133, and what it showed, is in `verify/round133/calculator_check.md`.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], rows)
assert io.open(PACK[:PACK.rindex('/')] + '/../' + 'starter-pack/README.md', encoding='utf-8').read().count('v50') > 0
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v50_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
print('make_docs: %d replacements in %d files, six rows of %s, and docs/changes/StarterPack_v50_NOTES.md' % (len(EDITS), len(done), SH))

# After the run, four more names were brought up to date by hand, in these words: in CLAUDE.md, `node tests/page_check_v12.js`
# (twice) became page_check_v13.js, and "`build_page_v12.py` reads from `programs/` (`DataLoad_beta_ver04` since v12, 22 Dec 2026,
# round 128)" became "`build_page_v13.py` ... (`DataLoad_beta_ver05` since v13, 23 Dec 2026, round 134)"; in data-loader/README.md
# the last row of the table names `node tests/page_check_v13.js`.
