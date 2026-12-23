#!/usr/bin/env python3
"""make_docs.py -- round 128 (22 Dec 2026): the documents name starter pack v48, the Data Loader v12 and the Prime
Loader v3s, and the notes and READMEs of the Math Labs and of CipherLab no longer say that today's versions are not yet
Checked or that the zips and the Loader hold the earlier files.  Exact replacements, each old text found exactly as often
as the table says.  The counts come from the round's saved outputs; the script stops if a test did not end with 0 FAIL.
Run from the repository's top folder:  python3 verify/round128/make_docs.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
R = 'verify/round128/'


def tally(path):
    last = io.open(path, encoding='utf-8').read().strip().split('\n')[-1]
    m = re.fullmatch(r'(\d+) PASS, (\d+) FAIL', last.strip())
    if not m or m.group(2) != '0':
        sys.exit('make_docs: %s does not end "N PASS, 0 FAIL": %r' % (path, last))
    return int(m.group(1))


LOADER, CABLE, A11Y, DATA = (tally(R + f) for f in ('test_loader_v3s_output.txt', 'usbtest_after_output.txt',
                                                    'pages_a11y_v1_output.txt', 'page_check_v12_output.txt'))
MB = os.path.getsize('prime-loader/PrimeLoader_v3s.html') / 1e6

MATHS = ['CollatzLab', 'EuclidLab', 'FirstDigitLab', 'GoldbachLab', 'LogicLab', 'PerfectNumberLab', 'PiDigitsLab',
         'PrimeRaceLab', 'PvsNPLab', 'RiemannLab']
EDITS = []
for n in MATHS:
    p = 'math-theory-claude/%s_Claude_notes.txt' % n
    s = io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    far = 'program on a PC, not on a calculator (verify/standard' in s
    EDITS.append((p, 'Not yet Checked on the Virtual Calculator in this version. It was run in a test\n'
                     'program on a PC%s (verify/standard/README.md in the' % (', not on a calculator' if far else ''),
                  'Checked on the Virtual Calculator on December 22, 2026 ("No errors in the\nprogram"). It was run in a test\n'
                  'program on a PC (verify/standard/README.md in the', 1))
EDITS.append(('math-theory-claude/TwinPrimeLab_Claude_notes.txt',
              'listed. This version was not yet Checked there; it was run in a test program on\na PC.',
              'listed. This version was Checked there on December 22, 2026 ("No errors in the\nprogram"), and run in a test '
              'program on a PC.', 1))
for k in range(1, 6):
    EDITS.append(('cipherlab/CipherLab%d_Claude_notes.txt' % k,
                  '(verify/standard/README.md in the repository). Not yet Checked on the Virtual\nCalculator in this version: it '
                  'was run in a test program on a PC, not on a\ncalculator.',
                  '(verify/standard/README.md in the repository). Checked on the Virtual\nCalculator on December 22, 2026 ("No '
                  'errors in the program"), and run in a test\nprogram on a PC.', 1))
EDITS += [
    ('math-theory-claude/README.md',
     'were tested in a runner on a PC only and are **not yet Checked on the Virtual\nCalculator in these versions**, so '
     '`MathLabs_hpprgm.zip`, the Prime Loader v3r\nand the web pages still hold or describe the earlier ones (`verify/round104/`).',
     'were tested in a runner on a PC only (`verify/round104/`).', 1),
    ('math-theory-claude/README.md',
     'standard found (`verify/standard/README.md`, `verify/round107/`). The new\nversions are **not yet Checked on the Virtual '
     'Calculator**.',
     'standard found (`verify/standard/README.md`, `verify/round107/`).', 1),
    ('math-theory-claude/README.md',
     'They are **not yet Checked on the Virtual Calculator in these versions**, so\n`MathLabs_hpprgm.zip` and the Prime Loader '
     'still hold the earlier ones.',
     'TwinPrimeLab_Claude 1.03 and PrimeSpiralLab_Claude 1.04 followed that evening\n(`verify/round126/`, '
     '`verify/round126b/`).\n\nThe same night all twelve were Checked on the Virtual Calculator ("No errors in\nthe program"), and '
     '`MathLabs_hpprgm.zip` and the Prime Loader v3s hold those\nfiles (`verify/round128/`): CollatzLab_Claude, PvsNPLab_Claude '
     'and\nRiemannLab_Claude 1.01; EuclidLab_Claude, GoldbachLab_Claude and\nPiDigitsLab_Claude 1.02; FirstDigitLab_Claude, '
     'LogicLab_Claude,\nPerfectNumberLab_Claude, PrimeRaceLab_Claude and TwinPrimeLab_Claude 1.03; and\nPrimeSpiralLab_Claude '
     '1.04.', 1),
    ('math-theory-claude/README.md',
     '`MathLabs_hpprgm.zip` holds the checked files, and the Prime Loader v3r\ncarries them. The web pages of',
     '`MathLabs_hpprgm.zip` and the Prime Loader v3r held the checked files. The web pages of', 1),
    ('cipherlab/README.md',
     'could mislead; `verify/round122/README.md` lists them. **These versions were\nrun in a simulation on a PC only. They are '
     'not yet Checked on the Virtual\nCalculator**, and `CipherLab_hpprgm.zip` still holds the versions before them.\n',
     'could mislead; `verify/round122/README.md` lists them. The same day each was\nChecked on the Virtual Calculator ("No '
     'errors in the program"), and\n`CipherLab_hpprgm.zip` holds the checked files (`verify/round128/`).\n', 1),
]

# the pack, the Data Loader and the Prime Loader
V3S = ('### What v3s changes (22 December 2026): every program in its version of today, and ten Samples\n\n'
       'v3s is v3r\'s page built from starter pack v48. All 64 programs, Sudoku and the twelve Math Labs are in the versions of '
       '22 December 2026, each the file the Virtual Calculator wrote back after its Check (round 128, '
       '`verify/round128/README.md`). PrimeSpiralLab_Claude is 1.04. The page reads each Math Lab\'s version from the lab\'s own '
       'first version line now, not from a list in the build.\n\n'
       '**Volume III is two Samples now, so there are ten.** Its fifteen programs grew to 1,565,931 characters, past the limit '
       'of 1,500,000. Sample 5 has the eight on evidence and likelihood ratios, Sample 6 the seven on data, error rates, and '
       'risk. No Sample of Volume I or II changed its programs or its number.\n\n'
       '| Sample | Programs | Characters by cable |\n|---|---|---|\n'
       '| 1. Volume I: data, probability, and distributions | 13 | @S1@ |\n'
       '| 2. Volume I: sampling, estimates, and tests for means | 8 | @S2@ |\n'
       '| 3. Volume I: counts, relationships, and groups | 8 | @S3@ |\n'
       '| 4. Volume II: research methods | 12 | @S4@ |\n'
       '| 5. Volume III: evidence and likelihood ratios (DNAMixLR, GlassLab, IDLab, LineupLab, LRLab, NetLab, ProfileLab, '
       'TippettLab) | 8 | @S5@ |\n'
       '| 6. Volume III: data, error rates, and risk (BenfordLab, DrugSampLab, ErrorRate, MetaLab, RiskLab, SurvLab, TTestLab) '
       '| 7 | @S6@ |\n'
       '| 7. FDAES | 1 | @S7@ |\n| 8. FinanceLab | 1 | @S8@ |\n'
       '| 9. Volume IV: advanced statistics | 7 | @S9@ |\n| 10. EpiStats | 1 | @S10@ |\n\n'
       '**A load by the cable takes two or three minutes now**, and the page says so where it said "a minute or so": it takes about '
       '345 older names off first, 0.3 s apart (22 in November, 207 in v3r).\n\n'
       'The page\'s example of an old app folder names CentralLimit\'s folder again: with today\'s longer list of older copies it '
       'would have named a file. `verify/round128/make_v3s.py` made the build and the template from v3r\'s. '
       '`tests/test_loader_v3s.js`: %d PASS, 0 FAIL; the cable\'s test, with today\'s programs: %d PASS, 0 FAIL. **Not tried on a '
       'real G1 or G2.**\n\n' % (LOADER, CABLE))

ROUND128 = ('**The student downloads built again from today\'s programs: starter pack v48, the Data Loader v12, the Prime Loader '
            'v3s, the Math Labs\' and CipherLab\'s zips, and the program index** (22 December 2026, round 128; '
            '`verify/round128/`, whose README is the round\'s account; Roger: "Rebuild the downloads"): no program changed. All '
            '82 (the 64, Sudoku, twelve Math Labs, five parts of CipherLab) were Checked on the Virtual Calculator, "No errors '
            'in the program" each (`vc/vc_record.txt`). The Loader\'s test %d PASS, 0 FAIL; the cable\'s %d PASS, 0 FAIL; the Data '
            'Loader\'s page %d PASS, 0 FAIL; the accessibility check %d PASS, 0 FAIL.\n\n' % (LOADER, CABLE, DATA, A11Y))
FAULTS = '**Faults found by reading every program, mended in 26 of them, and one written standard**'

L = 'prime-loader/README.md'
D = 'data-loader/README.md'
EDITS += [
    ('CLAUDE.md', 'make_starter_pack_v10.py v47 --kit $HPKIT', 'make_starter_pack_v10.py v48 --kit $HPKIT', 1),
    ('CLAUDE.md', 'edit `page_template_v11.html` or', 'edit `page_template_v12.html` or', 1),
    ('CLAUDE.md', '`node tests/page_check_v11.js` (the page in Chromium', '`node tests/page_check_v12.js` (the page in Chromium', 1),
    ('CLAUDE.md', 'which `build_page_v11.py` reads from `programs/` (`DataLoad_beta_ver02` since v11, 20 Dec 2026, round 96)',
     'which `build_page_v12.py` reads from `programs/` (`DataLoad_beta_ver04` since v12, 22 Dec 2026, round 128)', 1),
    ('CLAUDE.md', 'and `tests/page_check_v11.js` reads the current Prime Loader', 'and `tests/page_check_v12.js` reads the current '
     'Prime Loader', 1),
    ('CLAUDE.md', '(`prime-loader/`, v3r since 21 Dec 2026, which is v3q\'s page with six Math Labs',
     '(`prime-loader/`, v3s since 22 Dec 2026, which is v3r\'s page built from starter pack v48, with every program and Math Lab '
     'in its version of that day, and with Volume III in two Samples (`LATER_SAMPLES`), ten in all, because its programs had '
     'grown past 1,500,000 characters (round 128); v3r, of 21 Dec 2026, was v3q\'s page with six Math Labs', 1),
    (L, '(Playwright; about twenty-five minutes, most of it the cable\'s waits)', '(Playwright; about forty-five minutes since v3s, most of it the cable\'s waits)', 1),
    (L, 'The page is one file, `PrimeLoader_v3r.html`, and', 'The page is one file, `PrimeLoader_v3s.html`, and', 1),
    (L, '**A Sample**, one of nine (since v3h; twelve from v3a to v3g, made from the old draft\'s chapters): Volume I in three, '
        'Volume II, Volume III, FDAES by itself,',
     '**A Sample**, one of ten (since v3s; nine from v3h to v3r; twelve from v3a to v3g, made from the old draft\'s chapters): '
     'Volume I in three, Volume II, Volume III in two, FDAES by itself,', 1),
    (L, 'Each later volume is one Sample ("By volume"): Sample 4, Volume II, research methods (12); Sample 5, Volume III, applied '
        'statistics (15); Sample 8, Volume IV, advanced statistics (7).',
     'The later volumes follow ("By volume"): Sample 4, Volume II, research methods (12); Samples 5 and 6, Volume III, applied '
     'statistics (8 and 7; one Sample until v3s, when its programs had grown past the limit); Sample 9, Volume IV, advanced '
     'statistics (7).', 1),
    (L, 'FDAES (Sample 6), FinanceLab (Sample 7) and EpiStats (Sample 9), which went alone first',
     'FDAES (Sample 7), FinanceLab (Sample 8) and EpiStats (Sample 10), which went alone first', 1),
    (L, 'The largest, Sample 5, is 1,457,021 characters by cable, under the hard limit of 1,500,000.',
     'The largest, Sample 1, is 1,362,225 characters by cable, under the hard limit of 1,500,000.', 1),
    (L, '### What v3r changes (21 December 2026)', V3S + '### What v3r changes (21 December 2026)', 1),
    (L, '| `PrimeLoader_v3r.html` | The page, built: open this one. About 4.1 MB,',
     '| `PrimeLoader_v3s.html` | The page, built: open this one. About %.1f MB,' % MB, 1),
    (L, '| `loader_template_v3r.html` | The page\'s source,', '| `loader_template_v3s.html` | The page\'s source,', 1),
    (L, '| `build_loader_v3r.py` | `python3 build_loader_v3r.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v47.zip --kit '
        'PATH_TO_hp-prime-kit`.',
     '| `build_loader_v3s.py` | `python3 build_loader_v3s.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v48.zip --kit '
     'PATH_TO_hp-prime-kit`. Since v3s a later volume can be more than one Sample (`LATER_SAMPLES`: Volume III), and each Math '
     'Lab\'s version is read from the lab.', 1),
    (L, '| `tests/test_loader_v3r.js` | The Chromium test: `node tests/test_loader_v3r.js PrimeLoader_v3r.html '
        '../starter-pack/HP_Prime_Statistics_Starter_Pack_v47.zip`',
     '| `tests/test_loader_v3s.js` | The Chromium test: `node tests/test_loader_v3s.js PrimeLoader_v3s.html '
     '../starter-pack/HP_Prime_Statistics_Starter_Pack_v48.zip`', 1),
    (D, 'Or download `DataLoader_v11.html`', 'Or download `DataLoader_v12.html`', 1),
    (D, '**20 December 2026, v11: DataLoad beta ver02 (round 96).**',
     '**22 December 2026, v12: DataLoad beta ver04 (round 128).** The page names DataLoad as the Program Catalog shows it, in step '
     '4 and in two lines of the note that goes into the zip, so those three lines say `DataLoad_beta_ver04`. The template is '
     'v11\'s word for word (`verify/round128/make_dl_v12.py`), and nothing the page computes or writes has changed. '
     '`tests/page_check_v12.js`: %d PASS, 0 FAIL ([round 128](../verify/round128/README.md)).\n\n'
     '**20 December 2026, v11: DataLoad beta ver02 (round 96).**' % DATA, 1),
    (D, '| `DataLoader_v11.html` | The page, built; open this one. |', '| `DataLoader_v12.html` | The page, built; open this one. |', 1),
    (D, '| `page_template_v11.html` |', '| `page_template_v12.html` |', 1),
    (D, '| `build_page_v11.py` |', '| `build_page_v12.py` |', 1),
    (D, 'together into `DataLoader_v11.html`', 'together into `DataLoader_v12.html`', 1),
    (D, '| `tests/page_check_v11.js` |', '| `tests/page_check_v12.js` |', 1),
    (D, '`node tests/page_check_v11.js`', '`node tests/page_check_v12.js`', 1),
    ('verify/README.md', FAULTS, ROUND128 + FAULTS, 1),
]

sizes = dict(re.findall(r'^Sample (\d+), .*?: \d+ programs?, ([\d,]+) characters', io.open(R + 'build_loader_v3s_output.txt', encoding='utf-8').read(), re.M))
if len(sizes) != 10:
    sys.exit('make_docs: %d Samples in the build\'s output, not 10' % len(sizes))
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
for path, s in done.items():          # nothing is written unless every text was found
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
print('make_docs: %d replacements in %d files' % (len(EDITS), len(done)))
