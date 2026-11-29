#!/usr/bin/env python3
"""make_v2v.py -- round 29 (29 Nov 2026): the Prime Loader v2v, v2u's page built from starter pack v31, whose AgreeLab,
BiNorm3D, DNAMixLR and PowerViz are beta ver02, with their message boxes in five lines or fewer (a box wraps its own
words and shows five lines, and drops the rest without a mark: verify/round29/make_round29.py).

These are the first programs with a version before them, so they are the first whose older names on a calculator are
two, the plain name and _beta_ver01 (v2u's build has given each program every earlier label since round 23).  The page
needs no change for that: an older copy is moved into the backup, or taken off by the cable, under every name in the
catalog's `older`.  The test does change, because it counted on one older name a program: what the cable takes off
before a Sample goes on is (64 - c) names now, where it was (60 - c), and is read from the catalog (ROOM), and a check
is new, that a program's older copies under both of its older names are moved into the backup.

Makes, by exact replacements (each one asserted, so a file that has changed stops the run):
  prime-loader/build_loader_v2v.py           v2u's, with a v2v paragraph in its description and the new names
  prime-loader/loader_template_v2v.html      v2u's, with a first comment for v2v; no other change
  prime-loader/tests/test_loader_v2v.js      v2u's, with the new names, the cable's counted numbers for pack v31, the
                                             names taken off read from the catalog, and the check of two older names
and deletes the v2u files that these replace (git keeps them).  Then:
  python3 prime-loader/build_loader_v2v.py starter-pack/HP_Prime_Statistics_Starter_Pack_v31.zip --kit KIT
  node prime-loader/tests/test_loader_v2v.js prime-loader/PrimeLoader_v2v.html starter-pack/..._v31.zip
Run from the repository's top folder:  python3 verify/round29/make_v2v.py"""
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
        raise SystemExit('make_v2v: %s: the old text stands %d times, not %d' % (where, c, n))
    return s.replace(a, b)


# the cable's numbers, counted from pack v31 (verify/round29/README.md says how; the test counts them again):
# the 30 programs that travel by cable, their characters, and the reports of a G1 (64 bytes) and of a G2 (1,024)
C30, R1, R2, ROOM = 4116890, 130738, 8066, 64

# ---- the build ----
s = rd('prime-loader/build_loader_v2u.py')
s = rep(s, '"""build_loader_v2u.py -- assembles PrimeLoader_v2u.html:', '"""build_loader_v2v.py -- assembles PrimeLoader_v2v.html:', 'build name')
s = rep(s, '    python3 build_loader_v2u.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v2v.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v2v (29 Nov 2026, round 29): v2u\'s page, word for word, built from starter pack v31, whose AgreeLab, BiNorm3D, DNAMixLR\n'
        'and PowerViz are beta ver02, each with its message boxes in five lines or fewer.  They are the first programs with a\n'
        'version before them, so their older names are two, the plain name and _beta_ver01, which _label() below has given\n'
        'since v2u (verify/round29/make_v2v.py).\n', 'build usage and v2v')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2u.html')", "os.path.join(HERE, 'PrimeLoader_v2v.html')", 'build out')
s = rep(s, "  'loader': 'v2u',", "  'loader': 'v2v',", 'build version')
s = rep(s, "'loader_template_v2u.html'", "'loader_template_v2v.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v2u.py:', '<!-- Written by build_loader_v2v.py:', 'build index note')
for gone in ("'PrimeLoader_v2u.html'", "'loader': 'v2u'", "'loader_template_v2u.html'", 'build_loader_v2u.py:'):
    assert gone not in s, 'a v2u name is left in the build: ' + gone
wr('prime-loader/build_loader_v2v.py', s)
os.remove('prime-loader/build_loader_v2u.py')

# ---- the template ----
s = rd('prime-loader/loader_template_v2u.html')
s = rep(s, '/* PrimeLoader v2u (28 Nov 2026, round 23).',
        '/* PrimeLoader v2v (29 Nov 2026, round 29).  v2u\'s page, word for word, built from starter pack v31 (AgreeLab, BiNorm3D,\n'
        '   DNAMixLR and PowerViz beta ver02, whose older names are two: the plain name and _beta_ver01). */\n'
        '/* PrimeLoader v2u (28 Nov 2026, round 23).', 'template note')
wr('prime-loader/loader_template_v2v.html', s)
os.remove('prime-loader/loader_template_v2u.html')

# ---- the test ----
s = rd('prime-loader/tests/test_loader_v2u.js')
s = rep(s, '// test_loader_v2u.js -- drives PrimeLoader_v2u.html in Chromium', '// test_loader_v2v.js -- drives PrimeLoader_v2v.html in Chromium', 'test name')
s = rep(s, 'node tests/test_loader_v2u.js PrimeLoader_v2u.html PACK.zip\n//\n',
        'node tests/test_loader_v2v.js PrimeLoader_v2v.html PACK.zip\n//\n'
        '// v2v (29 Nov 2026, round 29): test_loader_v2u.js with the page\'s new name and starter pack v31, whose AgreeLab,\n'
        '// BiNorm3D, DNAMixLR and PowerViz are beta ver02: the first programs with a version before them, and so with two\n'
        '// older names, the plain name and _beta_ver01.  Every check is v2u\'s, but that what the cable takes off before a\n'
        '// Sample goes on is now read from the catalog\'s older names (ROOM: every name a program that travels by cable can\n'
        '// have on a calculator, 64 where it was 60), and one check is new (5c): a program\'s older copies under both of its\n'
        '// older names (PowerViz_beta_ver01.hpprgm, as starter pack v30 put it on a calculator, and PowerViz.hpprgm) are moved\n'
        '// into the backup.  The cable\'s counted numbers are new: the 30 programs that travel by cable are CHARS30\n'
        '// characters, G1R30 reports of a G1 and G2R30 of a G2 (README, v2v).  verify/round29/make_v2v.py made this file.\n',
        'test usage and v2v')
s = rep(s, "CAT0.loader === 'v2u'", "CAT0.loader === 'v2v'", 'test catalog version')
s = rep(s, 'PrimeLoader_v2u\\.html\\?data=1$', 'PrimeLoader_v2v\\.html\\?data=1$', 'test data link')
s = rep(s, 'url=PrimeLoader_v2u\\.html"', 'url=PrimeLoader_v2v\\.html"', 'test noscript')
s = rep(s, '/^HP Prime Loader, v2u, straight down the cable\\. /', '/^HP Prime Loader, v2v, straight down the cable\\. /', 'test log')
s = rep(s, "the 30 programs that travel by cable are 4,112,451 characters, which would be 130,597 reports of a G1 and 8,058 of a G2;",
        "the 30 programs that travel by cable are CHARS30 characters, which would be G1R30 reports of a G1 and G2R30 of a G2, and "
        "they can stand on a calculator under ROOM64 names in all, today\\'s and the older ones (v2v);", 'test counted words')
s = rep(s, "chars30 === 4112451 && reportsOf(names30, 55, 63) === 130597 && reportsOf(names30, 1015, 1023) === 8058",
        "chars30 === C30 && reportsOf(names30, 55, 63) === R1 && reportsOf(names30, 1015, 1023) === R2 && ROOM === RM", 'test counted numbers')
s = (s.replace('CHARS30', '{:,}'.format(C30)).replace('G1R30', '{:,}'.format(R1)).replace('G2R30', '{:,}'.format(R2)).replace('ROOM64', str(ROOM))
      .replace('=== C30 ', '=== %d ' % C30).replace('=== R1 ', '=== %d ' % R1).replace('=== R2 ', '=== %d ' % R2).replace('=== RM ', '=== %d ' % ROOM))
# the names that the cable takes off: from the catalog, where v2u counted on one older name a program
packsrc = "  const packSource = n => { const p = CATALOG.programs[n], f = packFile(p.files[0]); return f.subarray(p.src[0], p.src[1]).toString('utf16le').replace(/\\0+$/, ''); };\n"
s = rep(s, packsrc, packsrc +
        "  // v2v: every name that a program travelling by cable can have on a calculator, today's and the older ones, which is\n"
        "  // what the cable takes off before a Sample of c programs goes on, less the c names being sent (64 since round 29)\n"
        "  const ROOM = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src).reduce((t, n) => t + 1 + CATALOG.programs[n].older.length, 0);\n",
        'test ROOM')
s = rep(s, '60 - ch12.length', 'ROOM - ch12.length', 'test room, Chapters 1-3', n=7)
s = rep(s, '60 - ch5.length', 'ROOM - ch5.length', 'test room, Advanced 1')
s = rep(s, """    check('v2u, the cable, what is taken off before Chapters 1–3 goes on (' + room.length + ' names): each other program of the book under its name of today and its older name, the older copy of each program being sent, ' +
          'never the name being sent, never the app, the bonus or anything else',""",
        """    const OLD = n => CATALOG.programs[n].older;      // v2v: a program's older names, one or more
    check('v2u, the cable, what is taken off before Chapters 1–3 goes on (' + room.length + ' names): each other program of the book under its name of today and each of its older names ' +
          '(v2v: PowerViz under PowerViz_beta_ver02, PowerViz and PowerViz_beta_ver01), the older copies of each program being sent, never the name being sent, never the app, the bonus or anything else',""",
        'test room check, words')
s = rep(s, """          others.every(n => room.includes(CN(n)) && room.includes(n)) && ch12.every(n => room.includes(n) && !room.includes(CN(n))) &&
          room.every(x => cable.includes(x) || cable.map(CN).includes(x)) && new Set(room).size === room.length, line.slice(0, 400));""",
        """          others.every(n => room.includes(CN(n)) && OLD(n).every(o => room.includes(o))) && ch12.every(n => OLD(n).every(o => room.includes(o)) && !room.includes(CN(n))) &&
          others.includes('PowerViz') && ['PowerViz_beta_ver02', 'PowerViz', 'PowerViz_beta_ver01'].every(x => room.includes(x)) &&
          room.every(x => cable.some(n => x === CN(n) || OLD(n).includes(x))) && new Set(room).size === room.length, line.slice(0, 400));""",
        'test room check, conditions')
# 5c (v2v): a program with a version before it, whose older copies stand under both of its older names
s = rep(s, "  await strip(['NormExplorer.hpprgm']);\n", """  await strip(['NormExplorer.hpprgm']);

  // ---- 5c (v2v). a program with a version before it: its older copy under its earlier label (PowerViz_beta_ver01, as
  // starter pack v30 and Loader v2u put it on a calculator) and one under its plain name both go into the backup ----
  await page.reload();
  await seed('PowerViz_beta_ver01.hpprgm', [81, 82]);
  await seed('PowerViz.hpprgm', [83]);
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.check('#p_PowerViz');
  const nb5c = folders(t);
  await page.click('#load');
  t = await loaded();
  {
    const f5c = folders(t).filter(f => !nb5c.includes(f)), rep5c = await page.textContent('#report');
    check('v2v, a program with a version before it (' + CN('PowerViz') + ', whose older names are PowerViz and PowerViz_beta_ver01): both older copies are in a new backup folder byte for byte, ' +
          'with the file that was replaced, and neither is on the calculator; the new one is the pack\\'s',
          CN('PowerViz') === 'PowerViz_beta_ver02' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01']) &&
          f5c.length === 1 && JSON.stringify(inBackup(t, f5c[0])) === JSON.stringify(['PowerViz.hpprgm', 'PowerViz_beta_ver01.hpprgm', F('PowerViz')].sort()) &&
          small(t['HP Prime/Loader backups/' + f5c[0] + '/PowerViz_beta_ver01.hpprgm']) === '[81,82]' && small(t['HP Prime/Loader backups/' + f5c[0] + '/PowerViz.hpprgm']) === '[83]' &&
          !(C + 'PowerViz_beta_ver01.hpprgm' in t) && !(C + 'PowerViz.hpprgm' in t) && same(t[C + F('PowerViz')], packFile(F('PowerViz'))) &&
          JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC), f5c.length && inBackup(t, f5c[0]));
    check('... and the report says, in the plural, which files were the older copies and why they were moved',
          /except the older copies of what was just loaded \\((PowerViz\\.hpprgm, PowerViz_beta_ver01\\.hpprgm|PowerViz_beta_ver01\\.hpprgm, PowerViz\\.hpprgm)\\), which were moved into the backup, /.test(rep5c) &&
          rep5c.includes('which were moved into the backup, ' + WHYOLD + '.') && /The files that were replaced, and the older copies, are in Documents\\\\HP Prime\\\\Loader backups\\\\/.test(rep5c), rep5c);
  }
""", 'test 5c')
for gone in ("CAT0.loader === 'v2u'", 'PrimeLoader_v2u\\.html', '60 - ch'):
    assert gone not in s, 'a v2u name or count is left in the test: ' + gone
wr('prime-loader/tests/test_loader_v2v.js', s)
os.remove('prime-loader/tests/test_loader_v2u.js')
if os.path.exists('prime-loader/tests/test_loader_v2u_output.txt'):
    os.remove('prime-loader/tests/test_loader_v2u_output.txt')
print('make_v2v: wrote build_loader_v2v.py, loader_template_v2v.html, tests/test_loader_v2v.js; removed their v2u files')
