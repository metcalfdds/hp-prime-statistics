#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3f.py -- round 85 (14 Dec 2026): the Prime Loader v3f, which is v3e's page built from starter pack v39, in which
CentralLimit is beta ver03 (no pragma line; the dashboard's two plots have Pop, Means and Back buttons; the forms' fields
take a number only).

Why: the Loader carries the programs inside it, so a new pack means a new page.  CentralLimit gains one older name, beta
ver02, which the Virtual Calculator's route moves into the backup.  CentralLimit, the app, does not travel by the cable, so
the cable's counts (the 63 programs that travel by cable: 6,513,278 characters, 206,859 reports of a G1, 12,769 of a G2,
under 206 names) do not change.  What changes: in the build and the template, only the names and the first comment; in the
test, the page's name, and the newest older name of CentralLimit that the example in Firefox's steps gives
(CentralLimit_beta_ver02 where it was CentralLimit_beta_ver01).

Run from the repository's top folder:  python3 verify/round85/make_v3f.py
Then:  python3 prime-loader/build_loader_v3f.py starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3f.js PrimeLoader_v3f.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v39.zip)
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
        raise SystemExit('make_v3f: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the build ----
s = rd('prime-loader/build_loader_v3e.py')
s = rep(s, '"""build_loader_v3e.py -- assembles PrimeLoader_v3e.html:', '"""build_loader_v3f.py -- assembles PrimeLoader_v3f.html:', 'build name')
s = rep(s, '    python3 build_loader_v3e.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3f.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3f (14 Dec 2026, round 85): v3e\'s build, for starter pack v39, in which CentralLimit is beta ver03\n'
        '(verify/round85/make_v3f.py).\n', 'build usage and v3f')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3e.html')", "os.path.join(HERE, 'PrimeLoader_v3f.html')", 'build out')
s = rep(s, "  'loader': 'v3e',", "  'loader': 'v3f',", 'build version')
s = rep(s, "'loader_template_v3e.html'", "'loader_template_v3f.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3e.py:', '<!-- Written by build_loader_v3f.py:', 'build index note')
wr('prime-loader/build_loader_v3f.py', s)
os.remove('prime-loader/build_loader_v3e.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v3e.html')
s = rep(s, '/* PrimeLoader v3e (13 Dec 2026, round 81).',
        '/* PrimeLoader v3f (14 Dec 2026, round 85).  v3e\'s page built from starter pack v39, in which CentralLimit is beta ver03;\n'
        '   it has beta ver02 among its older names. */\n'
        '/* PrimeLoader v3e (13 Dec 2026, round 81).', 'template comment')
wr('prime-loader/loader_template_v3f.html', s)
os.remove('prime-loader/loader_template_v3e.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v3e.js')
s = rep(s, '// test_loader_v3e.js -- drives PrimeLoader_v3e.html in Chromium', '// test_loader_v3f.js -- drives PrimeLoader_v3f.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3e.js PrimeLoader_v3e.html PACK.zip\n//\n',
        'node tests/test_loader_v3f.js PrimeLoader_v3f.html PACK.zip\n//\n'
        '// v3f (14 Dec 2026, round 85): test_loader_v3e.js with the page\'s new name, and CentralLimit\'s newest older name,\n'
        '// beta ver02, in the example of an older copy that Firefox\'s steps give.  The cable\'s counts do not change, because\n'
        '// CentralLimit, the app, does not travel by the cable.  verify/round85/make_v3f.py made this file.\n', 'test usage and v3f')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3e'", "CAT0.loader === 'v3f'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3e\\.html\\?data=1$', 'PrimeLoader_v3f\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3e\\.html"', 'url=PrimeLoader_v3f\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3e, straight down the cable\\. /', '/^HP Prime Loader, v3f, straight down the cable\\. /', 'test log')
b = rep(b, "LAST('CentralLimit') === 'CentralLimit_beta_ver01'", "LAST('CentralLimit') === 'CentralLimit_beta_ver02'", 'test older example, today\'s names')
for gone in ("CAT0.loader === 'v3e'", 'PrimeLoader_v3e\\.html', "'CentralLimit_beta_ver01'"):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3f.js', head + b)
os.remove('prime-loader/tests/test_loader_v3e.js')
for f in ('prime-loader/tests/test_loader_v3e_output.txt', 'prime-loader/PrimeLoader_v3e.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v3f: wrote build_loader_v3f.py, loader_template_v3f.html, tests/test_loader_v3f.js; removed their v3e files and '
      'PrimeLoader_v3e.html')
