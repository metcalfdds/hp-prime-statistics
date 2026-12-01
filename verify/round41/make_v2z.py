#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v2z.py -- round 41 (1 Dec 2026): the Prime Loader v2z, v2y's page built from starter pack v34, whose FitCheck is
beta ver03 (a lineup of plots on its normality pages).  The page needs no change for that: a program's older names (the
plain name and each earlier label) come from its label, so FitCheck has three older names, the plain name, _beta_ver01
and _beta_ver02, and the page takes all three off or moves all three to the backup.  round 39's make_v2y.py was the model.

Makes, by exact replacements (each one counted, so a file that has changed stops the run):
  prime-loader/build_loader_v2z.py           v2y's, with a v2z paragraph and the new names
  prime-loader/loader_template_v2z.html      v2y's, with a first comment for v2z
  prime-loader/tests/test_loader_v2z.js      v2y's, with the new names and the cable's numbers counted from pack v34
and deletes the v2y files that these replace (git keeps them).  Then:
  python3 prime-loader/build_loader_v2z.py starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip --kit KIT
  (cd prime-loader && node tests/test_loader_v2z.js PrimeLoader_v2z.html ../starter-pack/..._v34.zip)
Run from the repository's top folder:  python3 verify/round41/make_v2z.py
"""
import io, math, os, sys, zipfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, KIT)
from hpkit import program as kitprog  # noqa: E402
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v34.zip'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v2z: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the cable's numbers, counted from pack v34 as the test counts them (the test counts them again) ----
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
print('pack v34: %d programs by cable, %s characters, %s reports of a G1, %s of a G2, room %d'
      % (NCABLE, format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM))
assert NCABLE == 35, NCABLE
NEW1 = sorted(k for k in cable if k == 'FitCheck_beta_ver03')
assert NEW1 == ['FitCheck_beta_ver03'], NEW1

# ---- the build ----
s = rd('prime-loader/build_loader_v2y.py')
s = rep(s, '"""build_loader_v2y.py -- assembles PrimeLoader_v2y.html:', '"""build_loader_v2z.py -- assembles PrimeLoader_v2z.html:', 'build name')
s = rep(s, '    python3 build_loader_v2y.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v2z.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v2z (1 Dec 2026, round 41): v2y\'s page, word for word, built from starter pack v34, whose FitCheck is beta ver03 (a\n'
        'lineup of plots on its normality pages).  Its older names are three, the plain name, _beta_ver01 and _beta_ver02, which\n'
        '_label() below gives (verify/round41/make_v2z.py).\n',
        'build usage and v2z')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2y.html')", "os.path.join(HERE, 'PrimeLoader_v2z.html')", 'build out')
s = rep(s, "  'loader': 'v2y',", "  'loader': 'v2z',", 'build version')
s = rep(s, "'loader_template_v2y.html'", "'loader_template_v2z.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2y.py:', '<!-- Written by build_loader_v2z.py:', 'build index note')
for gone in ("'PrimeLoader_v2y.html'", "'loader': 'v2y'", "'loader_template_v2y.html'", 'build_loader_v2y.py:'):
    assert gone not in s, 'a v2y name is left in the build: ' + gone
wr('prime-loader/build_loader_v2z.py', s)
os.remove('prime-loader/build_loader_v2y.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v2y.html')
i = s.find('/* PrimeLoader v2y ')
assert i > 0, 'the template\'s v2y comment'
s = s[:i] + ('/* PrimeLoader v2z (1 Dec 2026, round 41).  v2y\'s page, word for word, built from starter pack v34, whose FitCheck is\n'
             '   beta ver03, with three older names, the plain name, _beta_ver01 and _beta_ver02. */\n') + s[i:]
wr('prime-loader/loader_template_v2z.html', s)
os.remove('prime-loader/loader_template_v2y.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v2y.js')
s = rep(s, '// test_loader_v2y.js -- drives PrimeLoader_v2y.html in Chromium', '// test_loader_v2z.js -- drives PrimeLoader_v2z.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2y.js PrimeLoader_v2y.html PACK.zip\n//\n',
        'node tests/test_loader_v2z.js PrimeLoader_v2z.html PACK.zip\n//\n'
        '// v2z (1 Dec 2026, round 41): test_loader_v2y.js with the page\'s new name and starter pack v34, whose FitCheck is beta\n'
        '// ver03, with three older names (the plain name, _beta_ver01 and _beta_ver02).  Every check is v2y\'s; the cable\'s\n'
        '// counted numbers are new: the 35 programs that travel by cable are %s characters, %s reports of a G1 and %s of a\n'
        '// G2, and they can stand on a calculator under %d names (README, v2z).  verify/round41/make_v2z.py made this file.\n'
        % (format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM),
        'test usage and v2z')
s = rep(s, "CAT0.loader === 'v2y'", "CAT0.loader === 'v2z'", 'test catalog version')
s = rep(s, 'PrimeLoader_v2y\\.html\\?data=1$', 'PrimeLoader_v2z\\.html\\?data=1$', 'test data link')
s = rep(s, 'url=PrimeLoader_v2y\\.html"', 'url=PrimeLoader_v2z\\.html"', 'test noscript')
s = rep(s, '/^HP Prime Loader, v2y, straight down the cable\\. /', '/^HP Prime Loader, v2z, straight down the cable\\. /', 'test log')
s = rep(s, "check('... counted, because the page\\'s notes say it: the 35 programs that travel by cable are 4,562,653 characters, which would be 144,898 reports of a G1 and 8,940 of a G2, and they can stand on a calculator under 78 names in all,",
        "check('... counted, because the page\\'s notes say it: the 35 programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all,"
        % (format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM), 'test counted words')
s = rep(s, 'charsCable === 4562653 && reportsOf(namesCable, 55, 63) === 144898 && reportsOf(namesCable, 1015, 1023) === 8940 && ROOM === 78 && namesCable.length === 35',
        'charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d && namesCable.length === %d'
        % (CHARS, G1, G2, ROOM, NCABLE), 'test counted numbers')
for gone in ("CAT0.loader === 'v2y'", 'PrimeLoader_v2y\\.html', 'charsCable === 4562653'):
    assert gone not in s, 'a v2y name or count is left in the test: ' + gone
wr('prime-loader/tests/test_loader_v2z.js', s)
os.remove('prime-loader/tests/test_loader_v2y.js')
for f in ('prime-loader/tests/test_loader_v2y_output.txt', 'prime-loader/PrimeLoader_v2y.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v2z: wrote build_loader_v2z.py, loader_template_v2z.html, tests/test_loader_v2z.js; removed their v2y files and '
      'PrimeLoader_v2y.html')
