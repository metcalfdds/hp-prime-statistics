#!/usr/bin/env python3
"""make_round153.py -- round 153 (31 Dec 2026): the Prime Loader v4i, which is v4h's page built from starter pack v61, in
which CICatcher has a new version (beta ver10: the level is the method's batting average).  Everything by exact
replacements: each old text must stand exactly as often as this script says, or the run stops.

    python3 verify/round153/make_round153.py page       the build, the template, and the page's test under their new names
    python3 verify/round153/make_round153.py words      CICatcher's line in the page's list of programs
    python3 prime-loader/build_loader_v4i.py starter-pack/HP_Prime_Statistics_Starter_Pack_v61.zip --kit KIT
    python3 verify/round144/loader_counts.py prime-loader/PrimeLoader_v4i.html PACK CICatcher FinanceLab EpiStats DataLoad > verify/round153/loader_counts.json
    python3 verify/round153/make_round153.py tests      the page's test and the cable's test, with the counts of loader_counts.json

Nothing the page does has changed, and one line of what it says: CICatcher's line in the list of programs asks "how many
capture the true value?", where it asked "how many catch the truth?" (Roger, 26 December 2026: "I don't care for "catches
the truth" even though it's called CICatcher....say "capture" or something else.").  The index of programs takes the line
from the page.  CICatcher has one more older name, which the page takes off a calculator before a part of the course goes
down the cable, so there is one name more than in v4h.  Not timed on a G1 or a G2.

What the tests must expect: the page's version (v4i), and the counts of characters, reports, and names, read from the
built page by loader_counts.py, which works them out apart from both tests.  No check is dropped or loosened."""
import io, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(HERE, '..', '..'))
WHAT = sys.argv[1] if len(sys.argv) == 2 else ''
if WHAT not in ('page', 'words', 'tests'): sys.exit(__doc__)
rd = lambda f: io.open(f, encoding='utf-8', newline='').read()


def rep(f, *pairs):
    s = rd(f); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    for a, b, n in pairs:
        if s.count(a) != n: sys.exit('make_round153: %s: the old text stands %d times, not %d: %r' % (f, s.count(a), n, a[:100]))
        s = s.replace(a, b)
    io.open(f, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s); print('%-46s %d' % (f, len(pairs)))


if WHAT == 'page':
    for a, b in (('prime-loader/build_loader_v4h.py', 'prime-loader/build_loader_v4i.py'), ('prime-loader/loader_template_v4h.html', 'prime-loader/loader_template_v4i.html'),
                 ('prime-loader/tests/test_loader_v4h.js', 'prime-loader/tests/test_loader_v4i.js')): subprocess.check_call(['git', 'mv', a, b])
    subprocess.check_call(['git', 'rm', '-q', '-f', 'prime-loader/PrimeLoader_v4h.html'])
    rep('prime-loader/build_loader_v4i.py',
        ('"""build_loader_v4h.py -- assembles PrimeLoader_v4h.html:', '"""build_loader_v4i.py -- assembles PrimeLoader_v4i.html:', 1),
        ('    python3 build_loader_v4h.py PACK.zip [OUT.html] [--kit PATH]\n', '    python3 build_loader_v4i.py PACK.zip [OUT.html] [--kit PATH]\n'
         'v4i (31 Dec 2026, round 153): v4h\'s page built from starter pack v61, in which CICatcher has a new version: the level is\n'
         'the method\'s batting average (verify/round153/make_round153.py).\n', 1),
        ("os.path.join(HERE, 'PrimeLoader_v4h.html')", "os.path.join(HERE, 'PrimeLoader_v4i.html')", 1), ("  'loader': 'v4h',", "  'loader': 'v4i',", 1),
        ("'loader_template_v4h.html'", "'loader_template_v4i.html'", 1), ('<!-- Written by build_loader_v4h.py:', '<!-- Written by build_loader_v4i.py:', 1))
    rep('prime-loader/loader_template_v4i.html',
        ('/* PrimeLoader v4h (31 Dec 2026):', '/* PrimeLoader v4i (31 Dec 2026): v4h\'s page built from starter pack v61, in which CICatcher has a new version (round 153).\n'
         '   Nothing the page does or says changed; there is one more older name to take off.\n   PrimeLoader v4h (31 Dec 2026):', 1))
    rep('prime-loader/tests/test_loader_v4i.js',
        ('// test_loader_v4h.js -- drives PrimeLoader_v4h.html in Chromium', '// test_loader_v4i.js -- drives PrimeLoader_v4i.html in Chromium', 1),
        ('node tests/test_loader_v4h.js PrimeLoader_v4h.html PACK.zip\n', 'node tests/test_loader_v4i.js PrimeLoader_v4i.html PACK.zip\n', 1),
        ('// v4h (31 Dec 2026, round 152):', '// v4i (31 Dec 2026, round 153): starter pack v61, with CICatcher beta ver10, and the counts of that day\n// (verify/round153/make_round153.py)\n// v4h (31 Dec 2026, round 152):', 1),
        ("&& CAT0.loader === 'v4h' &&", "&& CAT0.loader === 'v4i' &&", 1), ('/PrimeLoader_v4h\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4i\\.html\\?data=1$/.test(ipg.url())', 1),
        ('content="0; url=PrimeLoader_v4h\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4i\\.html"><\\/noscript>', 1),
        ('/^HP Prime Loader, v4h, straight down the cable\\. /', '/^HP Prime Loader, v4i, straight down the cable\\. /', 1))
    sys.exit()

if WHAT == 'words':
    rep('prime-loader/build_loader_v4i.py',
        ("'Fifty confidence intervals: how many catch the truth?'", "'Fifty confidence intervals: how many capture the true value?'", 1),
        ('the method\'s batting average (verify/round153/make_round153.py).\n', 'the method\'s batting average, and its line in the list of programs asks "how many capture the true value?"\n'
         '(verify/round153/make_round153.py).\n', 1))
    rep('prime-loader/loader_template_v4i.html',
        ('in which CICatcher has a new version (round 153).\n   Nothing the page does or says changed; there is one more older name to take off.\n',
         'in which CICatcher has a new version (round 153).\n   Nothing the page does changed.  CICatcher\'s line in the list of programs asks "how many capture the true value?",\n'
         '   where it asked "how many catch the truth?", and there is one more older name to take off.\n', 1))
    sys.exit()

N = json.load(io.open('verify/round153/loader_counts.json', encoding='utf-8')); O = json.load(io.open('verify/round150/loader_counts.json', encoding='utf-8'))        # v4f's counts, which v4g and v4h kept
assert N['loader'] == 'v4i' and N['programs'] == O['programs'] == 71 and N['room'] == O['room'] + 1 and N['volumes'] == O['volumes'], (N['loader'], N['programs'], N['room'])
assert N['CICatcher']['calc'] == 'CICatcher_beta_ver10' and len(N['CICatcher']['older']) == 10 and N['CICatcher']['older'][-1] == 'CICatcher_beta_ver09', N['CICatcher']
c = lambda n: format(n, ',')
WORDS = 'programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all'
NUM = 'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d &&'
A18 = 'programs are %s characters: %s reports of a G1 and %s of a G2,'
A18N = 'rawAll.length === 71 && chars === %d && g1Reports === %d && g2Reports === %d &&'
w = lambda x: (c(x['chars']), c(x['g1']), c(x['g2']))
n = lambda x: (x['chars'], x['g1'], x['g2'])
rep('prime-loader/tests/test_loader_v4i.js', (WORDS % (w(O) + (O['room'],)), WORDS % (w(N) + (N['room'],)), 1), (NUM % (n(O) + (O['room'],)), NUM % (n(N) + (N['room'],)), 1))
U = 'prime-loader/usb/tests/test_usb_core_v3d.js'; ANCHOR = '// is 326,836 characters.  No check of the cable\'s own behaviour changed (verify/round150/make_v4f.py).\n'
rep(U, (ANCHOR, ANCHOR + '// 31 Dec 2026 (round 153): CICatcher has a new version, so A18, F1, and F2 count the new numbers: %s characters,\n// %s reports of a G1 and %s of a G2.  No check of the cable\'s own behaviour changed (verify/round153/make_round153.py).\n' % w(N), 1),
    (A18 % w(O), A18 % w(N), 1), (A18N % n(O), A18N % n(N), 1),
    ('want = product === G1 ? %d : %d;' % (O['g1'], O['g2']), 'want = product === G1 ? %d : %d;' % (N['g1'], N['g2']), 1))
