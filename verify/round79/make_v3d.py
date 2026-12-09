#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3d.py -- round 79 (9 Dec 2026): the Prime Loader v3d, which is v3c's page built from starter pack v37, whose
FinanceLab is beta ver11.

Why: round 79 made FinanceLab beta ver11 (two places of its help that said more than is true, and new names for the locals
of 16 routines), and the Loader carries the programs inside it, so a new pack means a new page.  FinanceLab gains one older
name, FinanceLab_beta_ver10, which the cable takes off a calculator and the Virtual Calculator's route moves into the backup.
What changes: in the build and the template, only the names and the first comment; in the test, the page's name and the
counts that FinanceLab's new source changes: the 63 programs that travel by cable are 6,476,427 characters (6,475,260 in
v3c), 205,692 reports of a G1 (205,655) and 12,698 of a G2 (12,696), under 159 names (158).

Run from the repository's top folder:  python3 verify/round79/make_v3d.py
Then:  python3 prime-loader/build_loader_v3d.py starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3d.js PrimeLoader_v3d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip)
"""
import io, os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3d: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the build ----
s = rd('prime-loader/build_loader_v3c.py')
s = rep(s, '"""build_loader_v3c.py -- assembles PrimeLoader_v3c.html:', '"""build_loader_v3d.py -- assembles PrimeLoader_v3d.html:', 'build name')
s = rep(s, '    python3 build_loader_v3c.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3d.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3d (9 Dec 2026, round 79): v3c\'s build, for starter pack v37, whose FinanceLab is beta ver11 (verify/round79/make_v3d.py).\n',
        'build usage and v3d')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3c.html')", "os.path.join(HERE, 'PrimeLoader_v3d.html')", 'build out')
s = rep(s, "  'loader': 'v3c',", "  'loader': 'v3d',", 'build version')
s = rep(s, "'loader_template_v3c.html'", "'loader_template_v3d.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3c.py:', '<!-- Written by build_loader_v3d.py:', 'build index note')
wr('prime-loader/build_loader_v3d.py', s)
os.remove('prime-loader/build_loader_v3c.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v3c.html')
s = rep(s, '/* PrimeLoader v3c (9 Dec 2026, round 76).',
        '/* PrimeLoader v3d (9 Dec 2026, round 79).  v3c\'s page built from starter pack v37, whose FinanceLab is beta ver11, with\n'
        '   FinanceLab_beta_ver10 among its older names. */\n'
        '/* PrimeLoader v3c (9 Dec 2026, round 76).', 'template comment')
wr('prime-loader/loader_template_v3d.html', s)
os.remove('prime-loader/loader_template_v3c.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v3c.js')
s = rep(s, '// test_loader_v3c.js -- drives PrimeLoader_v3c.html in Chromium', '// test_loader_v3d.js -- drives PrimeLoader_v3d.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3c.js PrimeLoader_v3c.html PACK.zip\n//\n',
        'node tests/test_loader_v3d.js PrimeLoader_v3d.html PACK.zip\n//\n'
        '// v3d (9 Dec 2026, round 79): test_loader_v3c.js with the page\'s new name and the counts that FinanceLab beta ver11 changes:\n'
        '// the 63 programs that travel by cable are 6,476,427 characters, 205,692 reports of a G1 and 12,698 of a G2, under 159\n'
        '// names.  Every other check is v3c\'s.  verify/round79/make_v3d.py made this file.\n', 'test usage and v3d')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3c'", "CAT0.loader === 'v3d'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3c\\.html\\?data=1$', 'PrimeLoader_v3d\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3c\\.html"', 'url=PrimeLoader_v3d\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3c, straight down the cable\\. /', '/^HP Prime Loader, v3d, straight down the cable\\. /', 'test log')
b = rep(b, 'the 63 programs that travel by cable are 6,475,260 characters, which would be 205,655 reports of a G1 and 12,696 of a G2, '
        'and they can stand on a calculator under 158 names',
        'the 63 programs that travel by cable are 6,476,427 characters, which would be 205,692 reports of a G1 and 12,698 of a G2, '
        'and they can stand on a calculator under 159 names', 'test counts, words')
b = rep(b, 'charsCable === 6475260 && reportsOf(namesCable, 55, 63) === 205655 && reportsOf(namesCable, 1015, 1023) === 12696 && ROOM === 158',
        'charsCable === 6476427 && reportsOf(namesCable, 55, 63) === 205692 && reportsOf(namesCable, 1015, 1023) === 12698 && ROOM === 159',
        'test counts')
for gone in ("CAT0.loader === 'v3c'", 'PrimeLoader_v3c\\.html', '6475260', 'ROOM === 158'):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3d.js', head + b)
os.remove('prime-loader/tests/test_loader_v3c.js')
for f in ('prime-loader/tests/test_loader_v3c_output.txt', 'prime-loader/PrimeLoader_v3c.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v3d: wrote build_loader_v3d.py, loader_template_v3d.html, tests/test_loader_v3d.js; removed their v3c files and '
      'PrimeLoader_v3c.html')
