#!/usr/bin/env python3
"""make_v4d.py -- round 146 (29 Dec 2026): the Prime Loader v4d, v4c's page built from starter pack v58, in which Norm3
has a new version (beta ver09: the first line of its Help says "Light red").  Everything by exact replacements: each old
text must stand exactly as often as this script says, or the run stops.

    python3 verify/round146/make_v4d.py page        the build and the template: their names and the version note
    python3 prime-loader/build_loader_v4d.py starter-pack/HP_Prime_Statistics_Starter_Pack_v58.zip --kit KIT
    python3 verify/round144/loader_counts.py prime-loader/PrimeLoader_v4d.html PACK Norm3 > verify/round146/loader_counts.json
    python3 verify/round146/make_v4d.py tests       the page's test and the cable's test, with the counts of loader_counts.json

Nothing the page does or says has changed.  Norm3 has one more older name, which the page takes off a calculator before
a part of the course goes down the cable, so there is one name more than in v4c.  Not timed on a G1 or a G2.

What the tests must expect: the page's version (v4d); nine older names of Norm3, so sixteen deletes for ChiTable and
Norm3 (fifteen before); and the counts of characters, reports and names, read from the built page by loader_counts.py,
which works them out apart from both tests.  No check is dropped or loosened."""
import io, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(HERE, '..', '..'))
WHAT = sys.argv[1] if len(sys.argv) == 2 else ''
if WHAT not in ('page', 'tests'): sys.exit(__doc__)
BEFORE = 'd2ceb45'                                      # main after pull request 189: the last commit that holds v4b's counts


def rd(p):
    if os.path.exists(p): s = io.open(p, encoding='utf-8', newline='').read()
    else:                                               # v4c's files are gone after this round: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout: s = r.stdout.decode('utf-8'); break
        else: sys.exit('make_v4d: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s


def edit(src, dst, pairs):
    s, crlf = rd(src)
    for a, b, n in pairs:
        c = s.count(a)
        if c != n: sys.exit('make_v4d: %s: the old text stands %d times, not %d: %r' % (src, c, n, a[:100]))
        s = s.replace(a, b)
    io.open(dst, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print('wrote', dst)


if WHAT == 'page':
    edit('prime-loader/build_loader_v4c.py', 'prime-loader/build_loader_v4d.py', [
        ('"""build_loader_v4c.py -- assembles PrimeLoader_v4c.html:', '"""build_loader_v4d.py -- assembles PrimeLoader_v4d.html:', 1),
        ('    python3 build_loader_v4c.py PACK.zip [OUT.html] [--kit PATH]\n',
         '    python3 build_loader_v4d.py PACK.zip [OUT.html] [--kit PATH]\n'
         'v4d (29 Dec 2026, round 146): v4c\'s page built from starter pack v58, in which Norm3 has a new version: the first line of\n'
         'its Help says "Light red" (verify/round146/make_v4d.py).\n', 1),
        ("os.path.join(HERE, 'PrimeLoader_v4c.html')", "os.path.join(HERE, 'PrimeLoader_v4d.html')", 1),
        ("  'loader': 'v4c',", "  'loader': 'v4d',", 1),
        ("'loader_template_v4c.html'", "'loader_template_v4d.html'", 1),
        ('<!-- Written by build_loader_v4c.py:', '<!-- Written by build_loader_v4d.py:', 1)])
    edit('prime-loader/loader_template_v4c.html', 'prime-loader/loader_template_v4d.html', [
        ("/* PrimeLoader v4c (29 Dec 2026):", "/* PrimeLoader v4d (29 Dec 2026): v4c's page built from starter pack v58, in which Norm3 has a new version (round 146).\n"
         "   Nothing the page does or says changed; there is one more older name to take off.\n   PrimeLoader v4c (29 Dec 2026):", 1)])
    sys.exit()

N = json.load(io.open('verify/round146/loader_counts.json', encoding='utf-8'))
O = json.loads(subprocess.run(['git', 'show', BEFORE + ':verify/round144/loader_counts.json'], capture_output=True, check=True).stdout.decode('utf-8'))
assert N['loader'] == 'v4d' and N['programs'] == O['programs'] == 71 and N['room'] == O['room'] + 1 and N['volumes'] == O['volumes'], (N['loader'], N['programs'], N['room'])
assert N['Norm3']['calc'] == 'Norm3_beta_ver09' and len(N['Norm3']['older']) == 9, N['Norm3']
c = lambda n: format(n, ',')
WORDS = 'programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all'
NUM = 'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d &&'
A18 = 'programs are %s characters: %s reports of a G1 and %s of a G2,'
A18N = 'rawAll.length === 71 && chars === %d && g1Reports === %d && g2Reports === %d &&'
w = lambda x: (c(x['chars']), c(x['g1']), c(x['g2']))
n = lambda x: (x['chars'], x['g1'], x['g2'])
LIST = ', Norm3_beta_ver07\\.'
edit('prime-loader/tests/test_loader_v4c.js', 'prime-loader/tests/test_loader_v4d.js', [
    ('// test_loader_v4c.js -- drives PrimeLoader_v4c.html in Chromium', '// test_loader_v4d.js -- drives PrimeLoader_v4d.html in Chromium', 1),
    ('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4c.js PrimeLoader_v4c.html PACK.zip\n',
     '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4d.js PrimeLoader_v4d.html PACK.zip\n', 1),
    ('// v4c (29 Dec 2026, round 145):', '// v4d (29 Dec 2026, round 146): starter pack v58, with Norm3 beta ver09, and the counts of that day\n// (verify/round146/make_v4d.py)\n// v4c (29 Dec 2026, round 145):', 1),
    ("&& CAT0.loader === 'v4c' &&", "&& CAT0.loader === 'v4d' &&", 1),
    ('/PrimeLoader_v4c\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4d\\.html\\?data=1$/.test(ipg.url())', 1),
    ('content="0; url=PrimeLoader_v4c\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4d\\.html"><\\/noscript>', 1),
    ('/^HP Prime Loader, v4c, straight down the cable\\. /', '/^HP Prime Loader, v4d, straight down the cable\\. /', 1),
    ('(fifteen deletes, because ChiTable has seven older names and Norm3 eight)', '(sixteen deletes, because ChiTable has seven older names and Norm3 nine)', 1),
    ("line.endsWith('if they are there (15): '", "line.endsWith('if they are there (16): '", 1),
    ('/\\(15\\): ChiTable, ChiTable_beta_ver01,', '/\\(16\\): ChiTable, ChiTable_beta_ver01,', 1),
    (LIST, ', Norm3_beta_ver07, Norm3_beta_ver08\\.', 1),
    (WORDS % (w(O) + (O['room'],)), WORDS % (w(N) + (N['room'],)), 1),
    (NUM % (n(O) + (O['room'],)), NUM % (n(N) + (N['room'],)), 1)])
U = 'prime-loader/usb/tests/test_usb_core_v3d.js'; ANCHOR = '// cable\'s own behaviour changed (verify/round144/make_usbtest_r144.py).\n'
edit(U, U, [
    (ANCHOR, ANCHOR + '// 29 Dec 2026 (round 146): Norm3 has a new version, so A18, F1 and F2 count the new numbers: %s characters,\n// %s reports of a G1 and %s of a G2.  No check of the cable\'s own behaviour changed (verify/round146/make_v4d.py).\n' % w(N), 1),
    (A18 % w(O), A18 % w(N), 1), (A18N % n(O), A18N % n(N), 1),
    ('want = product === G1 ? %d : %d;' % (O['g1'], O['g2']), 'want = product === G1 ? %d : %d;' % (N['g1'], N['g2']), 1)])
