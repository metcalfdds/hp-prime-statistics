#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v2y.py -- round 39 (30 Nov 2026): the Prime Loader v2y, v2x's page built from starter pack v33, whose BayesTree,
BurrLab, FitCheck and TrendTest are beta ver02 (their returned lines in five lines of the Program Catalog's box).  The page
needs no change for that: a program's older names (the plain name and each earlier label) come from its label, so the
four have two older names each, the plain name and _beta_ver01, and the page takes both off or moves both to the backup.

Makes, by exact replacements (each one counted, so a file that has changed stops the run):
  prime-loader/build_loader_v2y.py           v2x's, with a v2y paragraph and the new names
  prime-loader/loader_template_v2y.html      v2x's, with a first comment for v2y
  prime-loader/tests/test_loader_v2y.js      v2x's, with the new names and the cable's numbers counted from pack v33
and deletes the v2x files that these replace (git keeps them).  Then:
  python3 prime-loader/build_loader_v2y.py starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip --kit KIT
  (cd prime-loader && node tests/test_loader_v2y.js PrimeLoader_v2y.html ../starter-pack/..._v33.zip)
Run from the repository's top folder:  python3 verify/round39/make_v2y.py
"""
import io, math, os, sys, zipfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, KIT)
from hpkit import program as kitprog  # noqa: E402
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v33.zip'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v2y: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the cable's numbers, counted from pack v33 as the test counts them (the test counts them again) ----
z = zipfile.ZipFile(PACK)
cable = {}                                       # calculator name: the source that travels down the cable
for n in z.namelist():
    if n.startswith('Copy these into Prime/') and n.endswith('.hpprgm') and n.count('/') == 1:
        text = kitprog.read(z.read(n))[0]
        cable[n.split('/')[1][:-len('.hpprgm')]] = text.rstrip('\0')
older = {k: int(k.rsplit('_ver', 1)[1]) for k in cable}          # the plain name and each earlier label
CHARS = sum(len(t) for t in cable.values())
G1 = sum(1 + math.ceil((10 + 2 * len(k) + 2 * len(t) - 55) / 63) for k, t in cable.items())
G2 = sum(1 + math.ceil((10 + 2 * len(k) + 2 * len(t) - 1015) / 1023) for k, t in cable.items())
ROOM = sum(1 + older[k] for k in cable)
NCABLE = len(cable)
print('pack v33: %d programs by cable, %s characters, %s reports of a G1, %s of a G2, room %d'
      % (NCABLE, format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM))
assert NCABLE == 35, NCABLE
NEW4 = sorted(k for k in cable if k.endswith('_ver02') and k.split('_beta_')[0] in ('BayesTree', 'BurrLab', 'FitCheck', 'TrendTest'))
assert len(NEW4) == 4, NEW4

# ---- the build ----
s = rd('prime-loader/build_loader_v2x.py')
s = rep(s, '"""build_loader_v2x.py -- assembles PrimeLoader_v2x.html:', '"""build_loader_v2y.py -- assembles PrimeLoader_v2y.html:', 'build name')
s = rep(s, '    python3 build_loader_v2x.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v2y.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v2y (30 Nov 2026, round 39): v2x\'s page, word for word, built from starter pack v33, whose BayesTree, BurrLab, FitCheck\n'
        'and TrendTest are beta ver02: the line that each returns to the Program Catalog\'s box fits in its five lines.  Their\n'
        'older names are two each, the plain name and _beta_ver01, which _label() below gives (verify/round39/make_v2y.py).\n',
        'build usage and v2y')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2x.html')", "os.path.join(HERE, 'PrimeLoader_v2y.html')", 'build out')
s = rep(s, "  'loader': 'v2x',", "  'loader': 'v2y',", 'build version')
s = rep(s, "'loader_template_v2x.html'", "'loader_template_v2y.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2x.py:', '<!-- Written by build_loader_v2y.py:', 'build index note')
for gone in ("'PrimeLoader_v2x.html'", "'loader': 'v2x'", "'loader_template_v2x.html'", 'build_loader_v2x.py:'):
    assert gone not in s, 'a v2x name is left in the build: ' + gone
wr('prime-loader/build_loader_v2y.py', s)
os.remove('prime-loader/build_loader_v2x.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v2x.html')
i = s.find('/* PrimeLoader v2x ')
assert i > 0, 'the template\'s v2x comment'
s = s[:i] + ('/* PrimeLoader v2y (30 Nov 2026, round 39).  v2x\'s page, word for word, built from starter pack v33, whose BayesTree,\n'
             '   BurrLab, FitCheck and TrendTest are beta ver02, each with two older names, the plain name and _beta_ver01. */\n') + s[i:]
wr('prime-loader/loader_template_v2y.html', s)
os.remove('prime-loader/loader_template_v2x.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v2x.js')
s = rep(s, '// test_loader_v2x.js -- drives PrimeLoader_v2x.html in Chromium', '// test_loader_v2y.js -- drives PrimeLoader_v2y.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2x.js PrimeLoader_v2x.html PACK.zip\n//\n',
        'node tests/test_loader_v2y.js PrimeLoader_v2y.html PACK.zip\n//\n'
        '// v2y (30 Nov 2026, round 39): test_loader_v2x.js with the page\'s new name and starter pack v33, whose BayesTree,\n'
        '// BurrLab, FitCheck and TrendTest are beta ver02, each with two older names (the plain name and _beta_ver01).  Every\n'
        '// check is v2x\'s; the cable\'s counted numbers are new: the 35 programs that travel by cable are %s characters,\n'
        '// %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names (README, v2y).\n'
        '// verify/round39/make_v2y.py made this file.\n' % (format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM),
        'test usage and v2y')
s = rep(s, "CAT0.loader === 'v2x'", "CAT0.loader === 'v2y'", 'test catalog version')
s = rep(s, 'PrimeLoader_v2x\\.html\\?data=1$', 'PrimeLoader_v2y\\.html\\?data=1$', 'test data link')
s = rep(s, 'url=PrimeLoader_v2x\\.html"', 'url=PrimeLoader_v2y\\.html"', 'test noscript')
s = rep(s, '/^HP Prime Loader, v2x, straight down the cable\\. /', '/^HP Prime Loader, v2y, straight down the cable\\. /', 'test log')
s = rep(s, "check('... counted, because the page\\'s notes say it: the 35 programs that travel by cable are 4,554,915 characters, which would be 144,652 reports of a G1 and 8,925 of a G2, and they can stand on a calculator under 74 names in all,",
        "check('... counted, because the page\\'s notes say it: the 35 programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all,"
        % (format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM), 'test counted words')
s = rep(s, 'charsCable === 4554915 && reportsOf(namesCable, 55, 63) === 144652 && reportsOf(namesCable, 1015, 1023) === 8925 && ROOM === 74 && namesCable.length === 35',
        'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d && namesCable.length === %d'
        % (CHARS, G1, G2, ROOM, NCABLE), 'test counted numbers')
for gone in ("CAT0.loader === 'v2x'", 'PrimeLoader_v2x\\.html', 'charsCable === 4554915'):
    assert gone not in s, 'a v2x name or count is left in the test: ' + gone
wr('prime-loader/tests/test_loader_v2y.js', s)
os.remove('prime-loader/tests/test_loader_v2x.js')
for f in ('prime-loader/tests/test_loader_v2x_output.txt', 'prime-loader/PrimeLoader_v2x.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v2y: wrote build_loader_v2y.py, loader_template_v2y.html, tests/test_loader_v2y.js; removed their v2x files and '
      'PrimeLoader_v2x.html')
