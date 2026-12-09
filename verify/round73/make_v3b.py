#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3b.py -- round 73 (9 Dec 2026): the Prime Loader v3b, which is v3a with TTestLabG in Chapter 15, so that
Sample 5 (Chapters 13-15) carries it.

Why: the book's Chapter I.15 has the student run Welch's t-test in TTestLabG ("3. Welch's t-test (TTestLabG,
Chapter 11) on the same two lists ...", part1/ch15_integrated_reading_draft_v4.md, line 436 of reading pin v20), and
TTestLabG came only with Sample 4 (Chapters 10-12).  The check of the book against the main set found it
(statisticles-manuscript, editorial/integration/Claude_catalog_and_Samples_check_2026-12-09_v1.md, section 3), and
Roger chose to add it to Sample 5 (9 Dec 2026, 09:50: "I agree, please add it, good job").  TTestLabG is 111,331
characters, so Sample 5 grows from 978,835 to 1,090,166 characters, under the hard limit of 1,500,000.  The book's
table of the Statisticles gains I.15 in TTestLabG's row, which ChatGPT carries into the book.

What changes: in the build, TTestLabG joins CHAPTERS for chapter 15; in the template, only the first comment; in the
test, the page's name and TTestLabG's tag ("Ch. 9, 11, 15").  The starter pack (v35) does not change.

Run from the repository's top folder:  python3 verify/round73/make_v3b.py
Then:  python3 prime-loader/build_loader_v3b.py starter-pack/HP_Prime_Statistics_Starter_Pack_v35.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3b.js PrimeLoader_v3b.html ../starter-pack/..._v35.zip)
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
        raise SystemExit('make_v3b: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the build ----
s = rd('prime-loader/build_loader_v3a.py')
s = rep(s, '"""build_loader_v3a.py -- assembles PrimeLoader_v3a.html:', '"""build_loader_v3b.py -- assembles PrimeLoader_v3b.html:', 'build name')
s = rep(s, '    python3 build_loader_v3a.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3b.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3b (9 Dec 2026, round 73): v3a with TTestLabG in Chapter 15 (CHAPTERS), so that Sample 5 carries it, because the\n'
        'book\'s Chapter I.15 has the student run Welch\'s t-test in TTestLabG (Roger: "I agree, please add it, good job";\n'
        'verify/round73/make_v3b.py).\n', 'build usage and v3b')
s = rep(s, "  (15, 'Nonparametric Tests', ['RankLab', 'ResampLab']),\n",
        "  (15, 'Nonparametric Tests', ['RankLab', 'ResampLab', 'TTestLabG']),     # v3b: TTestLabG, for Welch's t-test in I.15\n",
        'build chapter 15')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3a.html')", "os.path.join(HERE, 'PrimeLoader_v3b.html')", 'build out')
s = rep(s, "  'loader': 'v3a',", "  'loader': 'v3b',", 'build version')
s = rep(s, "'loader_template_v3a.html'", "'loader_template_v3b.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3a.py:', '<!-- Written by build_loader_v3b.py:', 'build index note')
wr('prime-loader/build_loader_v3b.py', s)
os.remove('prime-loader/build_loader_v3a.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v3a.html')
s = rep(s, '/* PrimeLoader v3a (8 Dec 2026, round 72).',
        '/* PrimeLoader v3b (9 Dec 2026, round 73).  v3a\'s page, whose catalog has TTestLabG in Chapter 15, so that Sample 5\n'
        '   (Chapters 13-15) carries it: the book\'s Chapter I.15 has the student run Welch\'s t-test in TTestLabG. */\n'
        '/* PrimeLoader v3a (8 Dec 2026, round 72).', 'template comment')
wr('prime-loader/loader_template_v3b.html', s)
os.remove('prime-loader/loader_template_v3a.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v3a.js')
s = rep(s, '// test_loader_v3a.js -- drives PrimeLoader_v3a.html in Chromium', '// test_loader_v3b.js -- drives PrimeLoader_v3b.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3a.js PrimeLoader_v3a.html PACK.zip\n//\n',
        'node tests/test_loader_v3b.js PrimeLoader_v3b.html PACK.zip\n//\n'
        '// v3b (9 Dec 2026, round 73): test_loader_v3a.js with the page\'s new name, and TTestLabG\'s tag "Ch. 9, 11, 15",\n'
        '// because v3b puts TTestLabG in Chapter 15 too, so that Sample 5 carries it.  Every other check is v3a\'s.\n'
        '// verify/round73/make_v3b.py made this file.\n', 'test usage and v3b')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3a'", "CAT0.loader === 'v3b'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3a\\.html\\?data=1$', 'PrimeLoader_v3b\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3a\\.html"', 'url=PrimeLoader_v3b\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3a, straight down the cable\\. /', '/^HP Prime Loader, v3b, straight down the cable\\. /', 'test log')
b = rep(b, "TTestLabG: 'Ch. 9, 11',", "TTestLabG: 'Ch. 9, 11, 15',", 'test TTestLabG tag')
for gone in ("CAT0.loader === 'v3a'", 'PrimeLoader_v3a\\.html', "TTestLabG: 'Ch. 9, 11',"):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3b.js', head + b)
os.remove('prime-loader/tests/test_loader_v3a.js')
for f in ('prime-loader/tests/test_loader_v3a_output.txt', 'prime-loader/PrimeLoader_v3a.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v3b: wrote build_loader_v3b.py, loader_template_v3b.html, tests/test_loader_v3b.js; removed their v3a files and '
      'PrimeLoader_v3a.html')
