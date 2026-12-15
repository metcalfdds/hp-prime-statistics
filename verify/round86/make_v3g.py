#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3g.py -- round 86 (14 Dec 2026): the Prime Loader v3g, which is v3f's page built from starter pack v40, in which
CentralLimit is beta ver04 (the fleet's limits on what a student types into its forms; a D1 that it cannot draw refused
with a sentence; room for long numbers on three of its pages).

Why: the Loader carries the programs inside it, so a new pack means a new page.  CentralLimit gains one older name, beta
ver03, which the Virtual Calculator's route moves into the backup.  CentralLimit, the app, does not travel by the cable, so
the cable's counts (the 63 programs that travel by cable: 6,513,278 characters, 206,859 reports of a G1, 12,769 of a G2,
under 206 names) do not change.  What changes: in the build and the template, only the names and the first comment; in the
test, the page's name, and the newest older name of CentralLimit that the example in Firefox's steps gives
(CentralLimit_beta_ver03 where it was CentralLimit_beta_ver02).

Run from the repository's top folder:  python3 verify/round86/make_v3g.py
Then:  python3 prime-loader/build_loader_v3g.py starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3g.js PrimeLoader_v3g.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v40.zip)
"""
import io, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3g: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the build ----
s = rd('prime-loader/build_loader_v3f.py')
s = rep(s, '"""build_loader_v3f.py -- assembles PrimeLoader_v3f.html:', '"""build_loader_v3g.py -- assembles PrimeLoader_v3g.html:', 'build name')
s = rep(s, '    python3 build_loader_v3f.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3g.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3g (14 Dec 2026, round 86): v3f\'s build, for starter pack v40, in which CentralLimit is beta ver04\n'
        '(verify/round86/make_v3g.py).\n', 'build usage and v3g')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3f.html')", "os.path.join(HERE, 'PrimeLoader_v3g.html')", 'build out')
s = rep(s, "  'loader': 'v3f',", "  'loader': 'v3g',", 'build version')
s = rep(s, "'loader_template_v3f.html'", "'loader_template_v3g.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3f.py:', '<!-- Written by build_loader_v3g.py:', 'build index note')
wr('prime-loader/build_loader_v3g.py', s)
os.remove('prime-loader/build_loader_v3f.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v3f.html')
s = rep(s, '/* PrimeLoader v3f (14 Dec 2026, round 85).',
        '/* PrimeLoader v3g (14 Dec 2026, round 86).  v3f\'s page built from starter pack v40, in which CentralLimit is beta ver04;\n'
        '   it has beta ver03 among its older names. */\n'
        '/* PrimeLoader v3f (14 Dec 2026, round 85).', 'template comment')
wr('prime-loader/loader_template_v3g.html', s)
os.remove('prime-loader/loader_template_v3f.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v3f.js')
s = rep(s, '// test_loader_v3f.js -- drives PrimeLoader_v3f.html in Chromium', '// test_loader_v3g.js -- drives PrimeLoader_v3g.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3f.js PrimeLoader_v3f.html PACK.zip\n//\n',
        'node tests/test_loader_v3g.js PrimeLoader_v3g.html PACK.zip\n//\n'
        '// v3g (14 Dec 2026, round 86): test_loader_v3f.js with the page\'s new name, and CentralLimit\'s newest older name,\n'
        '// beta ver03, in the example of an older copy that Firefox\'s steps give.  The cable\'s counts do not change, because\n'
        '// CentralLimit, the app, does not travel by the cable.  verify/round86/make_v3g.py made this file.\n', 'test usage and v3g')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3f'", "CAT0.loader === 'v3g'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3f\\.html\\?data=1$', 'PrimeLoader_v3g\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3f\\.html"', 'url=PrimeLoader_v3g\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3f, straight down the cable\\. /', '/^HP Prime Loader, v3g, straight down the cable\\. /', 'test log')
b = rep(b, "LAST('CentralLimit') === 'CentralLimit_beta_ver02'", "LAST('CentralLimit') === 'CentralLimit_beta_ver03'", 'test older example, today\'s names')
for gone in ("CAT0.loader === 'v3f'", 'PrimeLoader_v3f\\.html', "'CentralLimit_beta_ver02'"):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3g.js', head + b)
os.remove('prime-loader/tests/test_loader_v3f.js')
for f in ('prime-loader/tests/test_loader_v3f_output.txt', 'prime-loader/PrimeLoader_v3f.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v3g: wrote build_loader_v3g.py, loader_template_v3g.html, tests/test_loader_v3g.js; removed their v3f files and '
      'PrimeLoader_v3f.html')
