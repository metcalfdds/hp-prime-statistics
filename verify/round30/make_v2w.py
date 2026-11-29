#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v2w.py -- round 30 (29 Nov 2026): the Prime Loader v2w, v2v's page built from starter pack v32, which holds
the five programs that round 30 took into programs/ (OCLab, BayesLab, RegressLab, SampleLab and DescribeLab), so
the Population is 36 Statisticles.  The page needs no change for that: it counts the programs of its catalog.

The five are advanced programs (the book's Appendix A): no chapter of the Loader's chapter list names them, so the
build deals them into Advanced 2 and Advanced 3 with the other advanced programs, largest first, each into the
lighter group, as it has since v2h.  With them Advanced 2 is 7 programs and Advanced 3 is 8, each under the
1,300,000 characters that the build allows a group; Advanced 1 is still EpiStats alone, and the chapter groups are
v2v's.  The chapter list's "still to come" names SampleLab for Chapter 1 and DescribeLab for Chapters 2 and 3; both
are written now, as advanced programs, so v2w names nothing there (ProbLab, for Chapter 4, is still to come).

Makes, by exact replacements (each one counted, so a file that has changed stops the run):
  prime-loader/build_loader_v2w.py           v2v's, with a v2w paragraph, the five in PROGRAMS, the chapter list's
                                             "still to come", and the new names
  prime-loader/loader_template_v2w.html      v2v's, with a first comment for v2w (and one count in a comment of its
                                             script, "the list of 31", written as "the list of programs")
  prime-loader/tests/test_loader_v2w.js      v2v's, with the new names and the counts of 36 programs (35 by the
                                             cable, 38 files on the Virtual Calculator, 39 with the bonus), the
                                             advanced groups of 7 and 8, and the cable's numbers counted from pack v32
and deletes the v2v files that these replace (git keeps them).  Then:
  python3 prime-loader/build_loader_v2w.py starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip --kit KIT
  node prime-loader/tests/test_loader_v2w.js prime-loader/PrimeLoader_v2w.html starter-pack/..._v32.zip
Run from the repository's top folder:  python3 verify/round30/make_v2w.py
"""
import io, math, os, sys, zipfile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, KIT)
from hpkit import program as kitprog  # noqa: E402
PACK = 'starter-pack/HP_Prime_Statistics_Starter_Pack_v32.zip'


def rd(p):
    return io.open(p, encoding='utf-8', newline='').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v2w: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the cable's numbers, counted from pack v32 as the test counts them (the test counts them again) ----
z = zipfile.ZipFile(PACK)
cable = {}                                       # calculator name: the source that travels down the cable
for n in z.namelist():
    if n.startswith('Copy these into Prime/') and n.endswith('.hpprgm') and n.count('/') == 1:
        text = kitprog.read(z.read(n))[0]
        cable[n.split('/')[1][:-len('.hpprgm')]] = text.rstrip('\0')
older = {k: (1 + int(k.rsplit('_ver', 1)[1]) - 1) for k in cable}    # plain name and each earlier label: ver - 1 + 1
CHARS = sum(len(t) for t in cable.values())
G1 = sum(1 + math.ceil((10 + 2 * len(k) + 2 * len(t) - 55) / 63) for k, t in cable.items())
G2 = sum(1 + math.ceil((10 + 2 * len(k) + 2 * len(t) - 1015) / 1023) for k, t in cable.items())
ROOM = sum(1 + older[k] for k in cable)
NCABLE = len(cable)
print('pack v32: %d programs by cable, %s characters, %s reports of a G1, %s of a G2, room %d'
      % (NCABLE, format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM))
assert NCABLE == 35, NCABLE

# ---- the build ----
s = rd('prime-loader/build_loader_v2v.py')
s = rep(s, '"""build_loader_v2v.py -- assembles PrimeLoader_v2v.html:', '"""build_loader_v2w.py -- assembles PrimeLoader_v2w.html:', 'build name')
s = rep(s, '    python3 build_loader_v2v.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v2w.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v2w (29 Nov 2026, round 30): v2v\'s page, word for word, built from starter pack v32, which holds five programs more:\n'
        'OCLab, BayesLab, RegressLab, SampleLab and DescribeLab, the advanced Statisticles of rounds 24 to 28, which round 30\n'
        'took from candidates/ into programs/ (Roger, 29 Nov 2026, 13:17: "Book and Loader now").  So the Population is 36.\n'
        'They are in PROGRAMS below; no chapter of CHAPTERS names them, so the build deals them into Advanced 2 and Advanced 3\n'
        'with the other advanced programs (7 and 8 programs now), and CHAPTERS no longer names SampleLab and DescribeLab as\n'
        'still to come (verify/round30/make_v2w.py).\n', 'build usage and v2w')
s = rep(s, "  'AnovaLab':     ('AnovaLab.hpprgm', 'beta 1f', 'ANOVA: one-way and two-way, and tests for variances', 'AnovaLab'),\n",
        "  'AnovaLab':     ('AnovaLab.hpprgm', 'beta 1f', 'ANOVA: one-way and two-way, and tests for variances', 'AnovaLab'),\n"
        "  'BayesLab':     ('BayesLab.hpprgm', 'beta ver01', 'A prior, the data and the posterior: Bayes for a proportion or a mean', 'BayesLab'),\n",
        'PROGRAMS, BayesLab')
s = rep(s, "  'DataLoad':     ('DataLoad.hpprgm', 'beta 1f', 'Puts a data file into the Statistics lists, with box plots', 'DATALOAD'),\n",
        "  'DataLoad':     ('DataLoad.hpprgm', 'beta 1f', 'Puts a data file into the Statistics lists, with box plots', 'DATALOAD'),\n"
        "  'DescribeLab':  ('DescribeLab.hpprgm', 'beta ver01', 'Grouped data: frequency tables, histograms and the ogive', 'DescribeLab'),\n",
        'PROGRAMS, DescribeLab')
s = rep(s, "  'NormExplorer': ('NormExplorer.hpprgm', 'beta 42j', 'The normal curve: areas, z scores, your own data', 'NormExp'),\n",
        "  'NormExplorer': ('NormExplorer.hpprgm', 'beta 42j', 'The normal curve: areas, z scores, your own data', 'NormExp'),\n"
        "  'OCLab':        ('OCLab.hpprgm', 'beta ver01', 'Operating characteristic and power curves, one for each sample size', 'OCLab'),\n",
        'PROGRAMS, OCLab')
s = rep(s, "  'RankLab':      ('RankLab.hpprgm', 'beta 1g', 'Rank tests: sign, Wilcoxon, Mann-Whitney, Kruskal-Wallis', 'RankLab'),\n",
        "  'RankLab':      ('RankLab.hpprgm', 'beta 1g', 'Rank tests: sign, Wilcoxon, Mann-Whitney, Kruskal-Wallis', 'RankLab'),\n"
        "  'RegressLab':   ('RegressLab.hpprgm', 'beta ver01', 'Multiple and polynomial regression, with a test for every coefficient', 'RegressLab'),\n",
        'PROGRAMS, RegressLab')
s = rep(s, "  'SampDist':     ('SampDist.hpprgm', 'v2.3j', 'The sampling distribution of the mean', 'SampDist'),\n",
        "  'SampDist':     ('SampDist.hpprgm', 'v2.3j', 'The sampling distribution of the mean', 'SampDist'),\n"
        "  'SampleLab':    ('SampleLab.hpprgm', 'beta ver01', 'Random samples, random assignment, and data made up from a model', 'SampleLab'),\n",
        'PROGRAMS, SampleLab')
s = rep(s, "# The book's chapters (Chapter Plan, 31 Oct 2026): (number, title, programs now, still to come)\n"
        "CHAPTERS = [\n"
        "  (1,  'Data, Sampling, and Study Design', [], 'SampleLab'),\n"
        "  (2,  'Graphs of Data', ['ScatterLab', 'DataLoad'], 'DescribeLab'),\n"
        "  (3,  'Describing Data with Numbers', ['DataLoad', 'NormExplorer'], 'DescribeLab'),\n",
        "# The book's chapters (Chapter Plan, 31 Oct 2026): (number, title, programs now, still to come).  v2w: SampleLab (for\n"
        "# Chapter 1) and DescribeLab (for Chapters 2 and 3) are written, as advanced programs of the book's Appendix A, which\n"
        "# its chapters point to, as they point to EpiStats, ErrorRate, RiskLab and TrendTest; so no chapter waits for them.\n"
        "CHAPTERS = [\n"
        "  (1,  'Data, Sampling, and Study Design', [], None),\n"
        "  (2,  'Graphs of Data', ['ScatterLab', 'DataLoad'], None),\n"
        "  (3,  'Describing Data with Numbers', ['DataLoad', 'NormExplorer'], None),\n", 'CHAPTERS, still to come')
s = rep(s, "    # (blank space after a program's last line does not count: make_starter_pack_v7.py compares the same way, and\n",
        "    # (blank space after a program's last line does not count: make_starter_pack_v8.py compares the same way, and\n",
        'build comment, the pack tool')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2v.html')", "os.path.join(HERE, 'PrimeLoader_v2w.html')", 'build out')
s = rep(s, "  'loader': 'v2v',", "  'loader': 'v2w',", 'build version')
s = rep(s, "'loader_template_v2v.html'", "'loader_template_v2w.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2v.py:', '<!-- Written by build_loader_v2w.py:', 'build index note')
for gone in ("'PrimeLoader_v2v.html'", "'loader': 'v2v'", "'loader_template_v2v.html'", 'build_loader_v2v.py:', "[], 'SampleLab')", "], 'DescribeLab')"):
    assert gone not in s, 'a v2v name is left in the build: ' + gone
wr('prime-loader/build_loader_v2w.py', s)
os.remove('prime-loader/build_loader_v2v.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v2v.html')
s = rep(s, '/* PrimeLoader v2v (29 Nov 2026, round 29).',
        '/* PrimeLoader v2w (29 Nov 2026, round 30).  v2v\'s page, word for word, built from starter pack v32, which holds five\n'
        '   programs more (OCLab, BayesLab, RegressLab, SampleLab and DescribeLab): the Population is 36, counted from the\n'
        '   catalog as before, and Advanced 2 and 3 are 7 and 8 programs.  One comment of the script below said "the list of\n'
        '   31"; it says "the list of programs" now. */\n'
        '/* PrimeLoader v2v (29 Nov 2026, round 29).', 'template note')
s = rep(s, 'the list of 31 stays folded until its circle is clicked', 'the list of programs stays folded until its circle is clicked',
        'template comment, the count')
wr('prime-loader/loader_template_v2w.html', s)
os.remove('prime-loader/loader_template_v2v.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v2v.js')
s = rep(s, '// test_loader_v2v.js -- drives PrimeLoader_v2v.html in Chromium', '// test_loader_v2w.js -- drives PrimeLoader_v2w.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2v.js PrimeLoader_v2v.html PACK.zip\n//\n',
        'node tests/test_loader_v2w.js PrimeLoader_v2w.html PACK.zip\n//\n'
        '// v2w (29 Nov 2026, round 30): test_loader_v2v.js with the page\'s new name and starter pack v32, which holds five\n'
        '// programs more (OCLab, BayesLab, RegressLab, SampleLab and DescribeLab), so the Population is 36: 35 programs that\n'
        '// travel by cable and the app, 38 files on the Virtual Calculator (39 with the bonus), and the advanced programs other\n'
        '// than EpiStats are fifteen, seven in Advanced 2 and eight in Advanced 3.  Every check is v2v\'s with those counts.\n'
        '// The cable\'s counted numbers are new: the 35 programs that travel by cable are CHARS35 characters, G1R35 reports of\n'
        '// a G1 and G2R35 of a G2, and they can stand on a calculator under ROOM74 names (README, v2w).\n'
        '// verify/round30/make_v2w.py made this file.\n', 'test usage and v2w')
s = rep(s, "CAT0.loader === 'v2v'", "CAT0.loader === 'v2w'", 'test catalog version')
s = rep(s, 'PrimeLoader_v2v\\.html\\?data=1$', 'PrimeLoader_v2w\\.html\\?data=1$', 'test data link')
s = rep(s, 'url=PrimeLoader_v2v\\.html"', 'url=PrimeLoader_v2w\\.html"', 'test noscript')
s = rep(s, '/^HP Prime Loader, v2v, straight down the cable\\. /', '/^HP Prime Loader, v2w, straight down the cable\\. /', 'test log')
# the counts of programs and files
s = rep(s, 'names.length === 31', 'names.length === 36', 'test names')
s = rep(s, 'The Population: all 31 Statisticles', 'The Population: all 36 Statisticles', 'test Population', n=8)
s = rep(s, 'count() === 31', 'count() === 36', 'test tick boxes counted', n=3)
s = rep(s, 'the 31 tick boxes', 'the 36 tick boxes', 'test tick boxes, words')
s = rep(s, 'all 31 are ADDED', 'all 36 are ADDED', 'test comment, added')
s = rep(s, 'the list of 31', 'the list of 36', 'test list', n=2)
s = rep(s, 'one of the 31 and in no Sample', 'one of the 36 and in no Sample', 'test bonus, not one of')
s = rep(s, 'Object.keys(CATALOG.programs).length === 31', 'Object.keys(CATALOG.programs).length === 36', 'test bonus, catalog count')
s = rep(s, 'the list to tick still has 31 programs, and the Population is still the 31',
        'the list to tick still has 36 programs, and the Population is still the 36', 'test bonus, the list')
s = rep(s, "names it after the 31'", "names it after the 36'", 'test bonus, after')
s = rep(s, 'packPrg.length === 30', 'packPrg.length === 35', 'test pack program files')
s = rep(s, 'cable.length === 30 &&', 'cable.length === %d &&' % NCABLE, 'test programs that travel by cable')
s = rep(s, "the pack\\'s 30 program files", "the pack\\'s 35 program files", 'test pack program files, words')
s = rep(s, '33 files', '38 files', 'test files on the calculator', n=5)
s = rep(s, 'the 30 and the app', 'the 35 and the app', 'test second time')
s = rep(s, 'holds all 30 programs and the app', 'holds all 35 programs and the app', 'test Firefox zip')
s = rep(s, '34 files', '39 files', 'test bonus files', n=3)
s = rep(s, 'and the 30 program files too', 'and the 35 program files too', 'test bonus program files')
s = rep(s, 'the other ten advanced programs are five in Advanced 2 and five in Advanced 3',
        'the other fifteen advanced programs are seven in Advanced 2 and eight in Advanced 3 (v2w)', 'test advanced groups, words')
s = rep(s, "programs.length === 5 && CATALOG.groups.find(g => g.id === 'a3').programs.length === 5",
        "programs.length === 7 && CATALOG.groups.find(g => g.id === 'a3').programs.length === 8", 'test advanced groups, counts')
# the cable's counted numbers
s = rep(s, "check('... counted, because the page\\'s notes say it: the 30 programs that travel by cable are 4,116,890 characters, which would be 130,738 reports of a G1 and 8,066 of a G2, and they can stand on a calculator under 64 names in all,",
        "check('... counted, because the page\\'s notes say it: the 35 programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, and they can stand on a calculator under %d names in all,"
        % (format(CHARS, ','), format(G1, ','), format(G2, ','), ROOM), 'test counted words')
s = rep(s, 'chars30 === 4116890 && reportsOf(names30, 55, 63) === 130738 && reportsOf(names30, 1015, 1023) === 8066 && ROOM === 64 && names30.length === 30',
        'chars30 === %d && reportsOf(names30, 55, 63) === %d && reportsOf(names30, 1015, 1023) === %d && ROOM === %d && names30.length === %d'
        % (CHARS, G1, G2, ROOM, NCABLE), 'test counted numbers')
n30 = s.count('names30')
s = s.replace('names30', 'namesCable').replace('chars30', 'charsCable')
s = (s.replace('CHARS35', format(CHARS, ',')).replace('G1R35', format(G1, ',')).replace('G2R35', format(G2, ','))
      .replace('ROOM74', str(ROOM)))
for gone in ("CAT0.loader === 'v2v'", 'PrimeLoader_v2v\\.html', '=== 31', 'all 31 Statisticles', 'names30', '33 files', '34 files', 'cable.length === 30'):
    assert gone not in s, 'a v2v name or count is left in the test: ' + gone
wr('prime-loader/tests/test_loader_v2w.js', s)
os.remove('prime-loader/tests/test_loader_v2v.js')
for f in ('prime-loader/tests/test_loader_v2v_output.txt', 'prime-loader/PrimeLoader_v2v.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v2w: wrote build_loader_v2w.py, loader_template_v2w.html, tests/test_loader_v2w.js (%d names30 renamed);'
      ' removed their v2v files and PrimeLoader_v2v.html' % n30)
