#!/usr/bin/env python3
"""make_docs.py -- round 139 (23 Dec 2026): the documents that count the programs or name the starter pack and the
Prime Loader, changed by exact replacement (each old text must stand exactly as often as this script says, or nothing
is written), and docs/changes/StarterPack_v53_NOTES.md.  The numbers of the tests are read from this folder's saved
outputs, and the sizes of the Samples from the build's output.
    python3 verify/round139/make_docs.py [--dry]      (--dry: look for every old text, write nothing)
The book counts the programs too ("64"): that text is ChatGPT's and is not touched here.
"""
import hashlib, io, json, os, re, subprocess, sys, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round139/'
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip'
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


LOADER, CABLE, A11Y, DATA, CORE, COMPARE = (tally(R + f) for f in (
    'test_loader_v3x_output.txt', 'usbtest_output.txt', 'pages_a11y_v1_output.txt', 'page_check_v14_output.txt',
    'test_core_v2_output.txt', 'compare_downloads_output.txt'))
C = json.load(io.open(R + 'checks.json', encoding='utf-8'))
if C['firstrun_failed'] or C['suite_failed']:
    sys.exit('make_docs: round 139 has failed checks')
SUITE_TESTS, SUITE_CHECKS = C['suite_tests'], C['suite_checks']
N = json.load(io.open(R + 'loader_counts.json', encoding='utf-8'))
if (N['programs'], N['chars'], N['g1'], N['g2'], N['room']) != (65, 7489698, 237856, 14672, 493) or N['PhotoGramLab']['chars'] != 144479:
    sys.exit('make_docs: the counts of the built page are not the ones this script writes: %r' % {k: N[k] for k in ('programs', 'chars', 'g1', 'g2', 'room')})
MB = os.path.getsize('prime-loader/PrimeLoader_v3x.html') / 1e6
sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', io.open(R + 'build_loader_v3x_output.txt', encoding='utf-8').read(), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
big = max(sizes, key=lambda k: int(sizes[k].replace(',', '')))
if big != '1' or sizes['5'] != '925,080':
    sys.exit('make_docs: the largest Sample is %s and Sample 5 is %s' % (big, sizes['5']))

LINE = "Estimate a person's height from a security camera photo, and map a scene to scale, each with a margin of error"
SAID = ('Roger, to another Claude session, of PhotoGramLab: "Put it in downloads and on website"; and, asked there whether it should '
        'go live before it has been tried on a real Prime: "Yes, go live now"')

V3W_HEAD = '### What v3w changes (23 December 2026): the programs of round 138\n'
V3X = ('### What v3x changes (23 December 2026, night): PhotoGramLab, the 65th program\n\n'
       'v3x is v3w\'s page built from starter pack v53, which holds one more program: PhotoGramLab beta ver02, for Volume III (round '
       '139; ' + SAID + '). The page lists it in Volume III, between NetLab and ProfileLab, with the line "' + LINE + '", and a real '
       'HP Prime gets it in Sample 5, Volume III: evidence and likelihood ratios, which has nine programs now and @S5@ characters '
       '(eight and 780,601 in v3w). The ten Samples keep their numbers and their titles, and no other Sample changed. The largest is '
       'still Sample 1, @S1@ characters, and the limit is 1,500,000. PhotoGramLab is 144,479 characters by the cable, 4,588 reports of '
       'a G1 and 283 of a G2, and stays under the 260,000 from which a program goes in a Sample by itself. Its file is the one the '
       'Virtual Calculator wrote back after its Check in round 132; the other 77 files are v3w\'s, byte for byte.\n\n'
       'The 65 programs are 7,489,698 characters by the cable (64 and 7,345,219 in v3w). They can stand on a calculator under 493 '
       'names now (490 in v3w): PhotoGramLab brings its name of today, its plain name and beta ver01, which was never in a download '
       '(the page takes every earlier label off). So making room before Sample 1 takes 2 minutes 24 seconds (2 minutes 23 in v3w). '
       'No sentence of the page changed: every count it shows is worked out from the catalog. `tests/test_loader_v3x.js`: %d PASS, '
       '0 FAIL; the cable\'s test: %d PASS, 0 FAIL. **PhotoGramLab has run only on the Virtual Calculator, and v3x was not tried on a '
       'real G1 or G2.**\n\n' % (LOADER, CABLE))
R138 = '**A mending round: the PC runner\'s `POS`, five short forms in programs of Volumes I to III,'
ENTRY = ('**PhotoGramLab into the student downloads: the 65th program, starter pack v53 and the Prime Loader v3x** (23 December 2026, '
         'night, round 139; `verify/round139/`, whose README is the round\'s account). ' + SAID + '. (1) '
         '`candidates/PhotoGramLab_beta_ver02.txt` moved to `programs/` unchanged, and its checked file\'s zip to '
         '`verify/round132/checked/`; `candidates/` holds no program now. It has run only on the Virtual Calculator, so this is the '
         'author\'s exception to the rule of `candidates/README.md`, as rounds 30 and 72 were. (2) Starter pack v53: 65 programs and '
         'Sudoku; PhotoGramLab\'s file is the checked file of round 132, and the other 65 files are v52\'s, byte for byte. (3) The Prime '
         'Loader v3x lists it in Volume III and carries it in Sample 5 (nine programs, 925,080 characters by cable); the ten Samples '
         'keep their numbers and their titles. (4) The Loader\'s test and the cable\'s test count the new numbers (65 programs, '
         '7,489,698 characters, 237,856 reports of a G1 and 14,672 of a G2, 493 names), and "64" became "65" in the repository\'s own '
         'documents and pages; the book\'s count is ChatGPT\'s text and was not touched. No program was changed. Every saved test: %d '
         'tests, %s checks, 0 failed. The gate passes the moved file with the findings it had, and PhotoGramLab\'s own verify script '
         'has 108 checks, 0 failed. The pack\'s file went onto a factory-clean Virtual Calculator and ran from the Program Catalog '
         'with no Check: the opening page, the photo, the menu, Near and far, and the scene map (`vc/`). The Loader\'s test %d PASS, '
         '0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data Loader\'s page %d PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL; '
         'the downloads against the repository\'s text %d PASS, 0 FAIL. Not tried on a G1 or a G2.\n\n'
         % (SUITE_TESTS, format(SUITE_CHECKS, ','), LOADER, CABLE, DATA, A11Y, COMPARE))
FOLDER138 = ('**`round138/`** (23 December 2026): the mending round. The probe of `POS` and its answers (`probe/`), the scripts that '
             'built the five programs and mended the seven labs, the check of the gate, what was seen on the Virtual Calculator '
             '(31 pages in one picture), the scripts and the record of the downloads (`vc/`), and the saved outputs of every test.')
FOLDER139 = (FOLDER138 + '\n\n'
             '**`round139/`** (23 December 2026, night): PhotoGramLab into the student downloads. The scripts that made the Loader\'s '
             'build, its test, the cable\'s test and the documents; the counts read from the built page (`loader_counts.json`); the '
             'comparison of the downloads with the repository and with pack v52; two pictures of the pack\'s file running on a clean '
             'Virtual Calculator (`vc/`); and the saved outputs of every test.')
CAND_OLD = ('**Since round 131 (23 December 2026) the folder holds PhotoGramLab**, for Volume III (Roger: "yes, build it now, for Volume '
            'III"). Round 132, on the same day, gave it a scene map (Roger: "yes, add the scene-mapping page to PhotoGramLab"). It is '
            'not in the starter pack, the Prime Loader or the website.')
CAND_NEW = ('**Round 139 (23 December 2026, night) took PhotoGramLab into `programs/`** (' + SAID + '), so this folder holds no '
            'candidate now. The file moved unchanged; its checked file\'s zip is in `verify/round132/checked/`; the starter pack (v53) '
            'and the Prime Loader (v3x) carry it, the Loader in Volume III and in Sample 5. It has run only on the Virtual Calculator, '
            'so this is the author\'s exception to the rule below, as rounds 30 and 72 were ([round 139](../verify/round139/README.md)). '
            'The folder had held it since round 131 (23 December 2026; Roger: "yes, build it now, for Volume III"); round 132, on the '
            'same day, gave it a scene map (Roger: "yes, add the scene-mapping page to PhotoGramLab"). The table below says what it is.')
CLAUDE_ANCHOR = 'programmers will probably like better"). Say "the main set" for `programs/`'
CLAUDE_NEW = ('programmers will probably like better"). Round 139 (23 Dec 2026, night) took PhotoGramLab beta ver02, which '
              '`candidates/` had held since round 131, into `programs/` for Volume III before a real calculator had run it (' + SAID +
              '), with starter pack v53 and the Prime Loader v3x, so there are 65 and `candidates/` waits for the next one. '
              'Say "the main set" for `programs/`')
L = 'prime-loader/README.md'
T = 'docs/programmer-notes/TestingTools.md'
SITE = 'tools/make_site_pages_v1.py'
EDITS = [
    ('README.md', '**64 teaching programs for the HP Prime**', '**65 teaching programs for the HP Prime**', 1),
    ('README.md', '| [programs/](programs/) | The 64 programs, as plain text (PPL source) |', '| [programs/](programs/) | The 65 programs, as plain text (PPL source) |', 1),
    ('README.md', '| [starter-pack/](starter-pack/) | All 64 as ready-to-run calculator files, in one zip |',
     '| [starter-pack/](starter-pack/) | All 65 as ready-to-run calculator files, in one zip |', 1),
    ('README.md', '| [candidates/](candidates/) | Where a new program waits before it joins the 64 (now PhotoGramLab, for Volume III) |',
     '| [candidates/](candidates/) | Where a new program waits before it joins the 65 (none waits now) |', 1),
    ('START_HERE.md', 'This repository holds **64 teaching programs** for the HP Prime,', 'This repository holds **65 teaching programs** for the HP Prime,', 1),
    ('START_HERE.md', 'puts all 64 on HP\'s free Virtual Calculator for Windows', 'puts all 65 on HP\'s free Virtual Calculator for Windows', 1),
    ('programs/README.md', '# programs/: the 64 Statisticles, as text', '# programs/: the 65 Statisticles, as text', 1),
    ('extras/README.md', 'but are not among the sixty-four *Statisticles* the book teaches with.', 'but are not among the sixty-five *Statisticles* the book teaches with.', 1),
    ('extras/games/README.md', 'they are **not among the sixty-four *Statisticles***', 'they are **not among the sixty-five *Statisticles***', 1),
    ('extras/showcase/README.md', 'they are kept apart from the 64 programs in `programs/`', 'they are kept apart from the 65 programs in `programs/`', 1),
    ('other-calculators/README.md', 'The 64 *Statisticles* in `programs/` are for the HP Prime', 'The 65 *Statisticles* in `programs/` are for the HP Prime', 1),
    ('index.html', '<span class="t">The 64 statistics programs, volume by volume</span>', '<span class="t">The 65 statistics programs, volume by volume</span>', 1),
    ('candidates/README.md', CAND_OLD, CAND_NEW, 1),
    ('candidates/README.md', '| Candidate now | What it does | Its notes |', '| Candidate (in `programs/` since round 139) | What it does | Its notes |', 1),
    ('CLAUDE.md', 'Sixty-four teaching programs for the HP Prime calculator in PPL', 'Sixty-five teaching programs for the HP Prime calculator in PPL', 1),
    ('CLAUDE.md', CLAUDE_ANCHOR, CLAUDE_NEW, 1),
    ('CLAUDE.md', 'is not one of the 64 *Statisticles*.', 'is not one of the 65 *Statisticles*.', 1),
    ('CLAUDE.md', '"The Population: all 64 *Statisticles*" (31 until round 30, 36 until round 72)',
     '"The Population: all 65 *Statisticles*" (31 until round 30, 36 until round 72, 64 until round 139)', 1),
    ('CLAUDE.md', 'make_starter_pack_v10.py v52 --kit $HPKIT', 'make_starter_pack_v10.py v53 --kit $HPKIT', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3w since 23 Dec 2026, which is v3v\'s page built from starter pack v52, with the five programs of round 138; ',
     '(`prime-loader/`, v3x since 23 Dec 2026, which is v3w\'s page built from starter pack v53, with PhotoGramLab, the 65th program, in '
     'Volume III and in Sample 5 (round 139); v3w, of the same day, was v3v\'s page built from starter pack v52, with the five programs '
     'of round 138; ', 1),
    (L, 'The page is one file, `PrimeLoader_v3w.html`, and', 'The page is one file, `PrimeLoader_v3x.html`, and', 1),
    (L, '| Virtual Calculator | **All 64 programs**; there is nothing to choose |', '| Virtual Calculator | **All 65 programs**; there is nothing to choose |', 1),
    (L, 'The programs ticked in a list of all 64. |', 'The programs ticked in a list of all 65. |', 1),
    (L, V3W_HEAD, V3X + V3W_HEAD, 1),
    (L, '| `PrimeLoader_v3w.html` | The page, built: open this one. About 4.6 MB, all 64 programs inside,',
     '| `PrimeLoader_v3x.html` | The page, built: open this one. About %.1f MB, all 65 programs inside,' % MB, 1),
    (L, '| `loader_template_v3w.html` | The page\'s source,', '| `loader_template_v3x.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3w.py` | `python3 build_loader_v3w.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip --kit',
     '| `build_loader_v3x.py` | `python3 build_loader_v3x.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip --kit', 1),
    (L, '| `tests/test_loader_v3w.js` | The Chromium test: `node tests/test_loader_v3w.js PrimeLoader_v3w.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip`',
     '| `tests/test_loader_v3x.js` | The Chromium test: `node tests/test_loader_v3x.js PrimeLoader_v3x.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v53.zip`', 1),
    (T, '(`prime-loader/tests/test_loader_v3w.js`)', '(`prime-loader/tests/test_loader_v3x.js`)', 1),
    (T, '125 tests and 11,489 checks in the saved run of 23 December 2026 (round 138).',
     '%d tests and %s checks in the saved run of 23 December 2026 (round 139).' % (SUITE_TESTS, format(SUITE_CHECKS, ',')), 1),
    (SITE, '  program-index/index.html   the 64 Statisticles as the book groups them:', '  program-index/index.html   the Statisticles as the book groups them:', 1),
    (SITE, '# a program whose text is no longer in programs/.  The Loader v3w (round 138) holds today\'s programs, so every link goes',
     '# a program whose text is no longer in programs/.  The Loader v3x (round 139) holds today\'s programs, so every link goes', 1),
    (SITE, '# holds the programs of round 138.', '# holds the programs of round 139.', 1),
    (SITE, 'The Math Labs are not among the book\'s 64 statistics programs;', 'The Math Labs are not among the book\'s %d statistics programs;', 1),
    (SITE, "''' % (n, REPO, LD, LD))", "''' % (n, len(CAT['programs']), REPO, LD, LD))      # round 139: the count is read, not typed", 1),
    (SITE, '# ---------------------------------------------------------------- the 64 programs', '# ---------------------------------------------------------------- the programs', 1),
    ('verify/README.md', R138, ENTRY + R138, 1),
    ('verify/README.md', FOLDER138, FOLDER139, 1),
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
def files(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    return {os.path.basename(n): z.read(n) for n in z.namelist() if not n.endswith('/')}


def from_git(path):
    for c in subprocess.run(['git', 'log', '--format=%H', '--', path], capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', c + ':' + path], capture_output=True)
        if r.returncode == 0 and r.stdout[:2] == b'PK':
            return r.stdout
    sys.exit('make_docs: %s cannot be read from git' % path)


new_zip = open(PACK, 'rb').read()
a, b = files(from_git('starter-pack/HP_Prime_Statistics_Starter_Pack_v52.zip')), files(new_zip)
PG = 'PhotoGramLab_beta_ver02.hpprgm'
assert sorted(set(b) - set(a)) == [PG] and not set(a) - set(b), 'one new file'
assert sorted(n for n in a if a[n] != b[n]) == ['READ_ME_FIRST.txt'], 'the other files are v52\'s, but for the note'
assert sum(n.endswith('.hpprgm') for n in b) == 66
cz = zipfile.ZipFile('verify/round132/checked/PhotoGramLab_beta_ver02_checked.zip')
assert cz.read(PG) == b[PG], 'the pack\'s file is the checked file of round 132'
notes = '''# Starter pack v53: notes (23 December 2026, night)

Built by `tools/make_starter_pack_v10.py v53 --kit KIT --checked FOLDER`. SHA-256 of the zip begins `%s`.

## Why

Round 139 took PhotoGramLab beta ver02 from `candidates/` into `programs/` (%s). The pack is built from `programs/`, so it holds one program more: 65 programs and the bonus, Sudoku. `verify/round139/README.md` is the account.

## What changed

- **One new file, `PhotoGramLab_beta_ver02.hpprgm`** (%s bytes). It is the checked file of round 132, byte for byte: the file the Virtual Calculator wrote back after Check, collected before anything was run (`verify/round132/checked/PhotoGramLab_beta_ver02_checked.zip`). The program's text did not change when it moved.
- **The other 65 program files** (64 programs and Sudoku) are v52's, byte for byte.
- **`READ_ME_FIRST.txt`** names v53, and its table has a row for PhotoGramLab.
- **The sample data** (`M1.hpmat`) is v52's, byte for byte.

## What has been tested

- **One pass, with `--checked`.** Earlier packs took two passes because their new files had to be Checked first. Here every checked file was at hand: the 65 of pack v52 and round 132's file for PhotoGramLab. The build read each checked file's source back, found each equal to its text in the repository, and found the calculator's compiled block in each: "read back: same  checked", 66 of 66 (`verify/round139/pack_v53_output.txt`).
- `verify/round139/compare_downloads.py` opened the finished zip and compared it with the repository again, 66 of 66, and with pack v52: PhotoGramLab is the one new file, and no other program file changed.
- **The pack's own PhotoGramLab file on a factory-clean Virtual Calculator, with no Check.** The file was taken out of the finished zip (its SHA-256 begins `%s`), copied alone into a clean calculator folder, and run from the Program Catalog: the opening page, the photo, the menu with its eight entries, Near and far, and the scene map with its example markers (`verify/round139/vc/`). Afterwards the calculator folders were put back as they were, file for file.

**PhotoGramLab has run only on the Virtual Calculator. Not tried on a G1 or a G2**, as a program or as this pack.
''' % (hashlib.sha256(new_zip).hexdigest()[:12], SAID, format(len(b[PG]), ','), hashlib.sha256(b[PG]).hexdigest()[:12])
if DRY:
    sys.exit('make_docs --dry: every old text was found (%d replacements in %d files); nothing written' % (len(EDITS), len(done)))
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
io.open('docs/changes/StarterPack_v53_NOTES.md', 'w', encoding='utf-8', newline='\n').write(notes)
print('make_docs: %d replacements in %d files, and docs/changes/StarterPack_v53_NOTES.md' % (len(EDITS), len(done)))
