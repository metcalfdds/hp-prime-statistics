#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_v3e.py -- round 81 (13 Dec 2026): the Prime Loader v3e, which is v3d's page built from starter pack v38, in which 48
programs have the next version.

Why: round 81 changed the words on the screens of 48 programs ("probability" and "proportion" where they said "chance" and
"share"; Roger, 13 Dec 2026: "Well,change the wording in the programs"), and the Loader carries the programs inside it, so a
new pack means a new page.  Each of the 48 gains one older name, its version before, which the cable takes off a calculator
and the Virtual Calculator's route moves into the backup; the build reads the versions from programs/ and makes those names.
What changes: in the build and the template, only the names and the first comment; in the test, the page's name and the
counts that the new sources change: the 63 programs that travel by cable are 6,513,278 characters (6,476,427 in v3d),
206,859 reports of a G1 (205,692) and 12,769 of a G2 (12,698), under 206 names (159: 47 of the 48 travel by cable, and
CentralLimit, the app, does not).  The counts were worked out beforehand from the sources by the test's own rule, which
gave v3d's four numbers for main's sources.  One more check changes: Firefox's steps give an example of an older copy, and
the page takes the newest of a program's older names for it; AnovaLab and CentralLimit had one older name each, the plain
name, which v3d's test expected as a fixed text, and they have two now, so the test reads the name from the catalog and
says which name it must be today.  And where two programs are ticked and sent by cable, ChiTable and Norm3, the page
sends a delete for each older name of the two: three now (ChiTable, ChiTable_beta_ver01, Norm3), where v3d's test
expected two.  The first run of the test, with v3d's two expectations, ended 188 PASS, 2 FAIL at those two checks
(verify/round81/test_loader_v3e_first_run_output.txt); the page did what it should, and the test now expects it.

Run from the repository's top folder:  python3 verify/round81/make_v3e.py
Then:  python3 prime-loader/build_loader_v3e.py starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip --kit KIT
       (cd prime-loader && node tests/test_loader_v3e.js PrimeLoader_v3e.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v38.zip)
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
        raise SystemExit('make_v3e: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


# ---- the build ----
s = rd('prime-loader/build_loader_v3d.py')
s = rep(s, '"""build_loader_v3d.py -- assembles PrimeLoader_v3d.html:', '"""build_loader_v3e.py -- assembles PrimeLoader_v3e.html:', 'build name')
s = rep(s, '    python3 build_loader_v3d.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3e.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3e (13 Dec 2026, round 81): v3d\'s build, for starter pack v38, in which 48 programs have the next version, with the book\'s\n'
        'words on their screens (verify/round81/make_v3e.py).\n',
        'build usage and v3e')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3d.html')", "os.path.join(HERE, 'PrimeLoader_v3e.html')", 'build out')
s = rep(s, "  'loader': 'v3d',", "  'loader': 'v3e',", 'build version')
s = rep(s, "'loader_template_v3d.html'", "'loader_template_v3e.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3d.py:', '<!-- Written by build_loader_v3e.py:', 'build index note')
wr('prime-loader/build_loader_v3e.py', s)
os.remove('prime-loader/build_loader_v3d.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v3d.html')
s = rep(s, '/* PrimeLoader v3d (9 Dec 2026, round 79).',
        '/* PrimeLoader v3e (13 Dec 2026, round 81).  v3d\'s page built from starter pack v38, in which 48 programs have the next\n'
        '   version, with the book\'s words on their screens; each has its version before among its older names. */\n'
        '/* PrimeLoader v3d (9 Dec 2026, round 79).', 'template comment')
wr('prime-loader/loader_template_v3e.html', s)
os.remove('prime-loader/loader_template_v3d.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v3d.js')
s = rep(s, '// test_loader_v3d.js -- drives PrimeLoader_v3d.html in Chromium', '// test_loader_v3e.js -- drives PrimeLoader_v3e.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v3d.js PrimeLoader_v3d.html PACK.zip\n//\n',
        'node tests/test_loader_v3e.js PrimeLoader_v3e.html PACK.zip\n//\n'
        '// v3e (13 Dec 2026, round 81): test_loader_v3d.js with the page\'s new name and the counts that the 48 new versions change:\n'
        '// the 63 programs that travel by cable are 6,513,278 characters, 206,859 reports of a G1 and 12,769 of a G2, under 206\n'
        '// names; and the example of an older copy in Firefox\'s steps is the newest of a program\'s older names, as the page gives it\n'
        '// (AnovaLab_beta_ver01.hpprgm beside the new AnovaLab_beta_ver02.hpprgm), where v3d\'s test expected the plain name, which was\n'
        '// the only older name that AnovaLab and CentralLimit had.  Every other check is v3d\'s.  verify/round81/make_v3e.py made this file.\n', 'test usage and v3e')
head_end = s.index('\nconst ')
head, b = s[:head_end], s[head_end:]
b = rep(b, "CAT0.loader === 'v3d'", "CAT0.loader === 'v3e'", 'test catalog version')
b = rep(b, 'PrimeLoader_v3d\\.html\\?data=1$', 'PrimeLoader_v3e\\.html\\?data=1$', 'test data link')
b = rep(b, 'url=PrimeLoader_v3d\\.html"', 'url=PrimeLoader_v3e\\.html"', 'test noscript')
b = rep(b, '/^HP Prime Loader, v3d, straight down the cable\\. /', '/^HP Prime Loader, v3e, straight down the cable\\. /', 'test log')
b = rep(b, 'the 63 programs that travel by cable are 6,476,427 characters, which would be 205,692 reports of a G1 and 12,698 of a G2, '
        'and they can stand on a calculator under 159 names',
        'the 63 programs that travel by cable are 6,513,278 characters, which would be 206,859 reports of a G1 and 12,769 of a G2, '
        'and they can stand on a calculator under 206 names', 'test counts, words')
b = rep(b, 'charsCable === 6476427 && reportsOf(namesCable, 55, 63) === 205692 && reportsOf(namesCable, 1015, 1023) === 12698 && ROOM === 159',
        'charsCable === 6513278 && reportsOf(namesCable, 55, 63) === 206859 && reportsOf(namesCable, 1015, 1023) === 12769 && ROOM === 206',
        'test counts')
# the example of an older copy: the page names the LAST of a program's older names, and AnovaLab and CentralLimit have two now
b = rep(b, "+ ': AnovaLab.hpprgm beside the new ' + F('AnovaLab') +\n        ', for example, or the folder CentralLimit.hpappdir beside the new ' + F('CentralLimit') + '. Delete each older copy",
        "+ ': ' + LAST('AnovaLab') + '.hpprgm beside the new ' + F('AnovaLab') +\n        ', for example, or the folder ' + LAST('CentralLimit') + '.hpappdir beside the new ' + F('CentralLimit') + '. Delete each older copy",
        'test older example')
b = rep(b, "WHYOLD + '.' && await p2.isVisible('#manualolder'),\n        await p2.textContent('#manualolder'));",
        "WHYOLD + '.' && await p2.isVisible('#manualolder') &&\n        LAST('AnovaLab') === 'AnovaLab_beta_ver01' && LAST('CentralLimit') === 'CentralLimit_beta_ver01',\n        await p2.textContent('#manualolder'));",
        'test older example, today\'s names')
b = rep(b, "  const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';\n",
        "  const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';\n"
        "  const LAST = n => CAT0.programs[n].older[CAT0.programs[n].older.length - 1];     // v3e: the newest of a program's older names, which the page gives as its example\n",
        'test LAST')
# the programs ticked one by one: ChiTable has two older names now, so three deletes go out where two did
b = rep(b, "'two deletes were sent, for the two older names; and the page says what stayed and what it asked the calculator to take off',",
        "'a delete was sent for each older name of the two (three deletes, because ChiTable has two older names since round 81); and the page says what stayed and what it asked the calculator to take off',",
        'test ticked programs, words')
b = rep(b, "/if they are there \\(2\\): ChiTable, Norm3\\.$/.test(line) &&",
        "line.endsWith('if they are there (3): ' + ['ChiTable', 'Norm3'].reduce((a, n) => a.concat(CATALOG.programs[n].older), []).join(', ') + '.') && "
        "/\\(3\\): ChiTable, ChiTable_beta_ver01, Norm3\\.$/.test(line) &&", 'test ticked programs, deletes')
for gone in ("CAT0.loader === 'v3d'", 'PrimeLoader_v3d\\.html', '6476427', 'ROOM === 159'):
    assert gone not in b, gone
wr('prime-loader/tests/test_loader_v3e.js', head + b)
os.remove('prime-loader/tests/test_loader_v3d.js')
for f in ('prime-loader/tests/test_loader_v3d_output.txt', 'prime-loader/PrimeLoader_v3d.html'):
    if os.path.exists(f):
        os.remove(f)
print('make_v3e: wrote build_loader_v3e.py, loader_template_v3e.html, tests/test_loader_v3e.js; removed their v3d files and '
      'PrimeLoader_v3d.html')
