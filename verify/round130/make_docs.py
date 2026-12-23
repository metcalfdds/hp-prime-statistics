#!/usr/bin/env python3
"""make_docs.py -- round 130 (23 Dec 2026): the documents name starter pack v49 and the Prime Loader v3t, and the READMEs
of the Math Labs and of CipherLab no longer say that the zips hold the earlier files.  Exact replacements, each old text
found exactly as often as the table says; and docs/changes/StarterPack_v49_NOTES.md is written, with its table of the
programs that changed read from the two packs (v48 from git).  The counts come from the round's saved outputs; the script
stops if a test did not end with 0 FAIL.
Run from the repository's top folder, once:  python3 verify/round130/make_docs.py
"""
import hashlib, io, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round130/'
BASE = '82891e16e8536dc5018a4cdfde4cc5c4bc03eac6'          # main when this round began: it holds pack v48
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip'


def tally(path):
    last = io.open(path, encoding='utf-8').read().strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


LOADER, CABLE, A11Y, DATA, COMPARE = (tally(R + f) for f in (
    'test_loader_v3t_output.txt', 'usbtest_after_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v12_output.txt',
    'compare_downloads_output.txt'))
MB = os.path.getsize('prime-loader/PrimeLoader_v3t.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', io.open(R + 'build_loader_v3t_output.txt', encoding='utf-8').read(), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
big = max(sizes, key=lambda k: int(sizes[k].replace(',', '')))
if big != '1':
    sys.exit('make_docs: the largest Sample is %s, not 1' % big)

V3T = ('### What v3t changes (23 December 2026): the programs of rounds 127 and 129\n\n'
       'v3t is v3s\'s page built from starter pack v49. Thirty-one programs and five Math Labs (FirstDigitLab_Claude, '
       'LogicLab_Claude and TwinPrimeLab_Claude 1.04, PiDigitsLab_Claude 1.03, PvsNPLab_Claude 1.02) have new versions: the '
       'small faults that round 127 mended, and Hewlett-Packard\'s published examples, with credit, in twelve programs (round '
       '129). Each is the file the Virtual Calculator wrote back after its Check (`verify/round130/README.md`). Nothing the page '
       'does has changed, and the ten Samples hold the programs they held. The largest is still Sample 1, @S1@ characters.\n\n'
       'The programs can stand on a calculator under 394 names now (358 in v3s), and the page takes the older ones off before a '
       'load, 0.3 seconds each, so making room before Sample 1 takes just under two minutes. `tests/test_loader_v3t.js`: %d PASS, 0 FAIL; the cable\'s test: %d '
       'PASS, 0 FAIL. **Not tried on a real G1 or G2.**\n\n' % (LOADER, CABLE))
ENTRY = ('**The student downloads built again with the programs of rounds 127 and 129: starter pack v49, the Prime Loader v3t, the '
         'Math Labs\' and CipherLab\'s zips, and the program index** (23 December 2026, round 130; `verify/round130/`, whose README '
         'is the round\'s account): no program changed. The 41 programs with a new version (31 of the 64, five Math Labs, five parts '
         'of CipherLab) were Checked on the Virtual Calculator, "No errors in the program" each (`vc/vc_record.txt`); the other 41 '
         'files are those of round 128. The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d '
         'PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL.\n\n' % (LOADER, CABLE, DATA, A11Y))
SMALL = '**The small faults of the check, mended in 38 programs**'
L = 'prime-loader/README.md'
EDITS = [
    ('CLAUDE.md', 'make_starter_pack_v10.py v48 --kit $HPKIT', 'make_starter_pack_v10.py v49 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3s since 22 Dec 2026, which is v3r\'s page built from starter pack v48,',
     '(`prime-loader/`, v3t since 23 Dec 2026, which is v3s\'s page built from starter pack v49, with the programs and Math Labs of '
     'rounds 127 and 129 (round 130); v3s, of 22 Dec 2026, was v3r\'s page built from starter pack v48,', 1),
    (L, 'The page is one file, `PrimeLoader_v3s.html`, and', 'The page is one file, `PrimeLoader_v3t.html`, and', 1),
    (L, 'The largest, Sample 1, is 1,362,225 characters by cable,', 'The largest, Sample 1, is @S1@ characters by cable,', 1),
    (L, '### What v3s changes (22 December 2026)', V3T + '### What v3s changes (22 December 2026)', 1),
    (L, '| `PrimeLoader_v3s.html` | The page, built: open this one. About 4.5 MB,', '| `PrimeLoader_v3t.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v3s.html` | The page\'s source,', '| `loader_template_v3t.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3s.py` | `python3 build_loader_v3s.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v48.zip --kit',
     '| `build_loader_v3t.py` | `python3 build_loader_v3t.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip --kit', 1),
    (L, '| `tests/test_loader_v3s.js` | The Chromium test: `node tests/test_loader_v3s.js PrimeLoader_v3s.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v48.zip`',
     '| `tests/test_loader_v3t.js` | The Chromium test: `node tests/test_loader_v3t.js PrimeLoader_v3t.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v49.zip`', 1),
    ('math-theory-claude/README.md',
     '`MathLabs_hpprgm.zip` and the Prime Loader keep the versions before these until\nthe downloads are built again.',
     'Each was Checked on the Virtual Calculator on 23 December 2026 ("No errors in the\nprogram"), and `MathLabs_hpprgm.zip` '
     'and the Prime Loader v3t hold the checked\nfiles (`verify/round130/`).', 1),
    ('cipherlab/README.md',
     'web pages were not changed. `CipherLab_hpprgm.zip` keeps the versions before\nthese until the downloads are built again.',
     'web pages were not changed. Each was Checked on the Virtual Calculator on\n23 December 2026 ("No errors in the program"), '
     'and `CipherLab_hpprgm.zip`\nholds the checked files (`verify/round130/`).', 1),
    ('verify/README.md', SMALL, ENTRY + SMALL, 1),
    ('verify/README.md', 'The starter pack and the Prime Loader still hold the versions before these.',
     'The starter pack v49 and the Prime Loader v3t have them (round 130).', 2),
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
old_zip = subprocess.run(['git', 'show', BASE + ':starter-pack/HP_Prime_Statistics_Starter_Pack_v48.zip'], capture_output=True, check=True).stdout
a, b = labels(old_zip), labels(new_zip)
assert set(a) == set(b) and len(b) == 65
changed = sorted((n for n in b if a[n][0] != b[n][0]), key=str.lower)
assert len(changed) == 31 and all(a[n][1] == b[n][1] for n in b if n not in changed)
hp = {'RegressLab', 'TTestLab', 'TTestLabG', 'RankLab', 'AnovaLab', 'TrendTest', 'BayesLab', 'OCLab', 'EpiStats', 'StudRange', 'BiNorm3D', 'BurrLab'}
rows = '\n'.join('| %s | %s | %s | %s |' % (n, a[n][0], b[n][0], 'yes' if n in hp else '') for n in changed)
notes = '''# Starter pack v49: notes (23 December 2026)

Built by `tools/make_starter_pack_v10.py v49 --kit KIT --checked FOLDER`, in two passes. SHA-256 of the zip begins `%s`.

## Why

Two rounds changed programs after v48 was built. Round 127 mended small faults that the check of all the programs on the Virtual Calculator had found. Round 129 put Hewlett-Packard's published examples, with credit, into twelve programs. `verify/round130/README.md` is the account of this build.

## What changed

- **31 programs' files**, in the table below, each in the place of the older one. What changed in a program is in its own note, `docs/changes/<Name>_beta_verNN_CHANGES.md`.
- **The other 33 programs and Sudoku** are v48's files, byte for byte.
- **`READ_ME_FIRST.txt`** names v49, and its table gives the new labels.
- **The sample data** (`M1.hpmat`) is v48's, byte for byte.

| Program | In v48 | In v49 | Has HP's examples |
|---|---|---|---|
%s

## What has been tested

- The first pass built the pack without checked files (`verify/round130/pack_v49_pass1_output.txt`). Each of the 31 new files went alone into a clean folder of the Virtual Calculator and was Checked there: "No errors in the program", 31 of 31. The calculator was closed and the file copied back before anything ran (`verify/round130/vc/vc_record.txt`, with every file's SHA-256).
- The second pass, with `--checked`, read every checked file's source back, found each equal to its file in the repository, and found the calculator's compiled block in each (`verify/round130/pack_v49_pass2_output.txt`).
- `verify/round130/compare_downloads.py` opened the finished zip and compared it with the repository again: 65 of 65.

**This round Checked the programs and did not run them.** What was run on the Virtual Calculator, and what it showed, is in each program's change note and in the accounts of rounds 127 and 129.

**Not tried on a G1 or a G2** as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], rows)
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v49_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
print('make_docs: %d replacements in %d files, and docs/changes/StarterPack_v49_NOTES.md' % (len(EDITS), len(done)))
