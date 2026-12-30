#!/usr/bin/env python3
"""make_v4e.py -- round 148 (29 Dec 2026): the Prime Loader v4e, v4d's page built from starter pack v59, in which each of the 71 programs, Sudoku
and the twelve Math Labs have a new version (every instruction on a screen is a whole sentence).  Everything by exact replacements: each old text
must stand exactly as often as this script says, or the run stops.

    python3 verify/round148/make_v4e.py page        the build and the template: their names and the version note
    python3 prime-loader/build_loader_v4e.py starter-pack/HP_Prime_Statistics_Starter_Pack_v59.zip --kit KIT
    python3 verify/round144/loader_counts.py prime-loader/PrimeLoader_v4e.html PACK FinanceLab EpiStats DataLoad Norm3 ChiTable > verify/round148/loader_counts.json
    python3 verify/round148/make_v4e.py tests       the page's test and the cable's test, with the counts of loader_counts.json

Nothing the page does or says has changed.  Each program has one more older name, which the page takes off a calculator before a part of the
course goes down the cable.  What the tests must expect: the page's version (v4e); one more older name for each program that they name; and the
counts of characters, reports and names, read from the built page by loader_counts.py, which works them out apart from both tests.  No check is
dropped or loosened."""
import io, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(HERE, '..', '..')); WHAT = sys.argv[1] if len(sys.argv) == 2 else ''
if WHAT not in ('page', 'tests'): sys.exit(__doc__)
BEFORE = '7f1f7edd'                                      # main after pull request 193: the last commit that holds v4d's files


def rd(p):
    "a file as main held it when the round began"
    s = subprocess.run(['git', 'show', BEFORE + ':' + p], capture_output=True, check=True).stdout.decode('utf-8'); return s.replace('\r\n', '\n'), '\r\n' in s


def edit(src, dst, pairs):
    s, crlf = rd(src)
    for a, b, n in pairs:
        c = s.count(a)
        if c != n: sys.exit('make_v4e: %s: the old text stands %d times, not %d: %r' % (src, c, n, a[:110]))
        s = s.replace(a, b)
    io.open(dst, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print('wrote', dst)


if WHAT == 'page':
    edit('prime-loader/build_loader_v4d.py', 'prime-loader/build_loader_v4e.py', [
        ('"""build_loader_v4d.py -- assembles PrimeLoader_v4d.html:', '"""build_loader_v4e.py -- assembles PrimeLoader_v4e.html:', 1),
        ('    python3 build_loader_v4d.py PACK.zip [OUT.html] [--kit PATH]\n', '    python3 build_loader_v4e.py PACK.zip [OUT.html] [--kit PATH]\n'
         'v4e (29 Dec 2026, round 148): v4d\'s page built from starter pack v59, in which every program and every Math Lab has a\n'
         'new version (every instruction on a screen is a whole sentence; verify/round148/make_v4e.py).\n', 1),
        ("os.path.join(HERE, 'PrimeLoader_v4d.html')", "os.path.join(HERE, 'PrimeLoader_v4e.html')", 1), ("  'loader': 'v4d',", "  'loader': 'v4e',", 1),
        ("'loader_template_v4d.html'", "'loader_template_v4e.html'", 1), ('<!-- Written by build_loader_v4d.py:', '<!-- Written by build_loader_v4e.py:', 1)])
    edit('prime-loader/loader_template_v4d.html', 'prime-loader/loader_template_v4e.html', [
        ('/* PrimeLoader v4d (29 Dec 2026):', '/* PrimeLoader v4e (29 Dec 2026): v4d\'s page built from starter pack v59, in which every program and every Math Lab has a\n'
         '   new version (round 148).  Nothing the page does or says changed.\n   PrimeLoader v4d (29 Dec 2026):', 1)])
    sys.exit()

N = json.load(io.open('verify/round148/loader_counts.json', encoding='utf-8')); O = json.loads(rd('verify/round146/loader_counts.json')[0]); c = lambda n: format(n, ',')
assert N['loader'] == 'v4e' and N['programs'] == O['programs'] == 71 and N['room'] == O['room'] + 71 and N['volumes'] == O['volumes'], (N['loader'], N['programs'], N['room'], O['room'])
F, E, D = N['FinanceLab'], N['EpiStats'], N['DataLoad']; assert len(N['Norm3']['older']) == 10 and len(N['ChiTable']['older']) == 8 and F['calc'] == 'FinanceLab_beta_ver20' and E['calc'] == 'EpiStats_beta_ver12' and D['calc'] == 'DataLoad_beta_ver08', (F['calc'], E['calc'], D['calc'])
w = lambda x: (c(x['chars']), c(x['g1']), c(x['g2'])); n = lambda x: (x['chars'], x['g1'], x['g2'])
WORDS = 'programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all'
NUM = 'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d &&'
CL = "'CentralLimit_beta_ver09', 'CentralLimit_beta_ver10'];"; PV = "'PowerViz_beta_ver05', 'PowerViz_beta_ver06'"; DS = "'DrugSampLab_beta_ver05', 'SeizureLab'"
LABS = {'CollatzLab_Claude': '1.02', 'EuclidLab_Claude': '1.03', 'FirstDigitLab_Claude': '1.05', 'GoldbachLab_Claude': '1.03', 'LogicLab_Claude': '1.05', 'PerfectNumberLab_Claude': '1.04',
        'PiDigitsLab_Claude': '1.04', 'PrimeRaceLab_Claude': '1.04', 'PrimeSpiralLab_Claude': '1.05', 'PvsNPLab_Claude': '1.02', 'RiemannLab_Claude': '1.02', 'TwinPrimeLab_Claude': '1.05'}
edit('prime-loader/tests/test_loader_v4d.js', 'prime-loader/tests/test_loader_v4e.js', [
    ('// test_loader_v4d.js -- drives PrimeLoader_v4d.html in Chromium', '// test_loader_v4e.js -- drives PrimeLoader_v4e.html in Chromium', 1),
    ('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4d.js PrimeLoader_v4d.html PACK.zip\n', '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4e.js PrimeLoader_v4e.html PACK.zip\n', 1),
    ('// v4d (29 Dec 2026, round 146):', '// v4e (29 Dec 2026, round 148): starter pack v59, with a new version of every program and Math Lab, and the counts of that day\n// (verify/round148/make_v4e.py)\n// v4d (29 Dec 2026, round 146):', 1),
    ("&& CAT0.loader === 'v4d' &&", "&& CAT0.loader === 'v4e' &&", 1), ('/PrimeLoader_v4d\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4e\\.html\\?data=1$/.test(ipg.url())', 1),
    ('content="0; url=PrimeLoader_v4d\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4e\\.html"><\\/noscript>', 1),
    ('/^HP Prime Loader, v4d, straight down the cable\\. /', '/^HP Prime Loader, v4e, straight down the cable\\. /', 1),
    # the programs that the test names
    (CL, "'CentralLimit_beta_ver09', 'CentralLimit_beta_ver10', 'CentralLimit_beta_ver11'];", 1),
    ('CentralLimit is a program, (v3y) beta ver11;', 'CentralLimit is a program, (v4e) beta ver12;', 1), ('(v3s) the program files beta ver05 to beta ver10, which', '(v3s) the program files beta ver05 to beta ver11, which', 1),
    ("F('CentralLimit') === 'CentralLimit_beta_ver11.hpprgm'", "F('CentralLimit') === 'CentralLimit_beta_ver12.hpprgm'", 2), ("LAST('CentralLimit') === 'CentralLimit_beta_ver10' &&", "LAST('CentralLimit') === 'CentralLimit_beta_ver11' &&", 1),
    ('CATALOG.programs.CentralLimit.older.length === 11 &&', 'CATALOG.programs.CentralLimit.older.length === 12 &&', 1), ("LAST('AnovaLab') === 'AnovaLab_beta_ver11' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver12' &&", 1),
    ('PowerViz and PowerViz_beta_ver01 to _ver06)', 'PowerViz and PowerViz_beta_ver01 to _ver07)', 2), ("CN('PowerViz') === 'PowerViz_beta_ver07' &&", "CN('PowerViz') === 'PowerViz_beta_ver08' &&", 1),
    (PV, PV + ", 'PowerViz_beta_ver07'", 2), ('(v2v: PowerViz under PowerViz_beta_ver07,', '(v2v: PowerViz under PowerViz_beta_ver08,', 1), ("['PowerViz_beta_ver07', 'PowerViz', ", "['PowerViz_beta_ver08', 'PowerViz', ", 1),
    ("CN('DrugSampLab') === 'DrugSampLab_beta_ver06' &&", "CN('DrugSampLab') === 'DrugSampLab_beta_ver07' &&", 1), (DS, "'DrugSampLab_beta_ver05', 'DrugSampLab_beta_ver06', 'SeizureLab'", 1),
    ('(sixteen deletes, because ChiTable has seven older names and Norm3 nine)', '(eighteen deletes, because ChiTable has eight older names and Norm3 ten)', 1),
    ("line.endsWith('if they are there (16): '", "line.endsWith('if they are there (18): '", 1), ('/\\(16\\): ChiTable, ChiTable_beta_ver01,', '/\\(18\\): ChiTable, ChiTable_beta_ver01,', 1),
    ('ChiTable_beta_ver06, Norm3, ', 'ChiTable_beta_ver06, ChiTable_beta_ver07, Norm3, ', 1), (', Norm3_beta_ver08\\.', ', Norm3_beta_ver08, Norm3_beta_ver09\\.', 1),
    # the versions of the Math Labs, each one hundredth higher
    ('FirstDigitLab_Claude 1.05 among them', 'FirstDigitLab_Claude 1.06 among them', 1), ("FD.version === '1.05' &&", "FD.version === '1.06' &&", 1), ('(v3u) those of round 133,', '(v4e) those of round 148,', 1),
    ('const R134 = {', 'const R148 = {', 1), ('Object.keys(R134)', 'Object.keys(R148)', 2), ("+ R134[n]).join(', ')", "+ R148[n]).join(', ')", 1), ('L[n].version === R134[n] &&', 'L[n].version === R148[n] &&', 1)] +
    [("%s: '%s'" % (l, v), "%s: '%s'" % (l, v[:2] + '%02d' % (int(v[2:]) + 1)), 1) for l, v in LABS.items()] + [
    (WORDS % (w(O) + (O['room'],)), WORDS % (w(N) + (N['room'],)), 1), (NUM % (n(O) + (O['room'],)), NUM % (n(N) + (N['room'],)), 1)])

# the cable's own test: the names of the three programs that it sends or counts, and the counts.  With --names-only (an environment variable, NAMES_ONLY=1)
# only the names change: that is the test as it was run first, whose failures print the new numbers.
U = 'prime-loader/usb/tests/test_usb_core_v3d.js'; s, crlf = rd(U); L = s.split('\n')
for a, b, k in (('EpiStats_beta_ver11', E['calc'], None), ('DataLoad_beta_ver07', D['calc'], None), ('FinanceLab_beta_ver19', F['calc'], 2)):
    code = [i for i, l in enumerate(L) if not l.lstrip().startswith('//')]; m = sum(L[i].count(a) for i in code); assert m and (k is None or m == k), (a, m)
    for i in code: L[i] = L[i].replace(a, b)
s = '\n'.join(L)
if not os.environ.get('NAMES_ONLY'):
    X = json.load(io.open('verify/round148/usb_numbers.json', encoding='utf-8'))          # each number that the first run printed, beside the old one
    ANCHOR = "// %s reports of a G1 and %s of a G2.  No check of the cable's own behaviour changed (verify/round146/make_v4d.py).\n" % (c(O['g1']), c(O['g2']))
    for a, b, k in [(ANCHOR, ANCHOR + X['note'], 1)] + X['pairs']:
        m = s.count(a)
        if m != k: sys.exit('make_v4e: the cable\'s test: the old text stands %d times, not %d: %r' % (m, k, a[:110]))
        s = s.replace(a, b)
io.open(U, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print('wrote', U)
