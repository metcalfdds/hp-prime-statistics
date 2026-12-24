#!/usr/bin/env python3
"""make_test_v3v.py -- round 136 (23 Dec 2026): prime-loader/tests/test_loader_v3v.js from test_loader_v3u.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3v changes, and so what its test must expect:
  - the page's version: v3v (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - the programs that the test names and that have a new version since round 135: AnovaLab beta ver10 (its newest
    older copy is ver09, the page's example), CentralLimit beta ver10 (five older copies that were programs, ten older
    names in all), PowerViz beta ver06 (one older name more), ChiTable and Norm3 beta ver06 (six older names each, so
    twelve deletes for the two, not ten);
  - the counts: 7,342,998 characters, 233,197 reports of a G1 and 14,384 of a G2, under 485 names;
  - the size from which a program goes in a Sample by itself: 260,000 characters (250,000 until v3u), with the same
    three programs over it (verify/round136/make_v3v.py says why).
No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round136/make_test_v3v.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3u.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3v.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3v: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3u.js -- drives PrimeLoader_v3u.html in Chromium', '// test_loader_v3v.js -- drives PrimeLoader_v3v.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3u.js PrimeLoader_v3u.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3v.js PrimeLoader_v3v.html PACK.zip\n', 'the usage')
rep('// the counts of that day (verify/round134/make_test_v3u.py)\n',
    '// the counts of that day (verify/round134/make_test_v3u.py)\n'
    '// v3v (23 Dec 2026, round 136): starter pack v51, the 27 programs of round 135, each with a new version, the counts of\n'
    '// that day, and 260,000 characters as the size from which a program goes alone (verify/round136/make_test_v3v.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3u' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3v' &&", 'the version')
rep('/PrimeLoader_v3u\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3v\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3u\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3v\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3u, straight down the cable\\. /', '/^HP Prime Loader, v3v, straight down the cable\\. /', 'the details')

# ---- the programs the test names ----
rep("const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07', 'CentralLimit_beta_ver08'];",
    "const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07', 'CentralLimit_beta_ver08', 'CentralLimit_beta_ver09'];", 'CentralLimit, older programs')
rep("CentralLimit is a program, (v3u) beta ver09;", "CentralLimit is a program, (v3v) beta ver10;", 'CentralLimit, words 1')
rep("(v3s) the program files beta ver05 to beta ver08, which", "(v3s) the program files beta ver05 to beta ver09, which", 'CentralLimit, words 2')
rep("F('CentralLimit') === 'CentralLimit_beta_ver09.hpprgm'", "F('CentralLimit') === 'CentralLimit_beta_ver10.hpprgm'", 'CentralLimit, its file', 2)
rep("LAST('CentralLimit') === 'CentralLimit_beta_ver08' &&", "LAST('CentralLimit') === 'CentralLimit_beta_ver09' &&", 'CentralLimit, newest older copy')
rep("CATALOG.programs.CentralLimit.older.length === 9 &&", "CATALOG.programs.CentralLimit.older.length === 10 &&", 'CentralLimit, older names')
rep("LAST('AnovaLab') === 'AnovaLab_beta_ver08' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver09' &&", "the page's example")
rep("PowerViz and PowerViz_beta_ver01 to _ver04)", "PowerViz and PowerViz_beta_ver01 to _ver05)", 'PowerViz, words', 2)
rep("CN('PowerViz') === 'PowerViz_beta_ver05' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04']) &&",
    "CN('PowerViz') === 'PowerViz_beta_ver06' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05']) &&", 'PowerViz, older names')
rep("(v2v: PowerViz under PowerViz_beta_ver05,", "(v2v: PowerViz under PowerViz_beta_ver06,", 'PowerViz, making room, words')
rep("['PowerViz_beta_ver05', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04'].every(x => room.includes(x))",
    "['PowerViz_beta_ver06', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05'].every(x => room.includes(x))", 'PowerViz, making room')
rep("(ten deletes, because ChiTable and Norm3 have five older names each)", "(twelve deletes, because ChiTable and Norm3 have six older names each)", 'two programs, words')
rep("line.endsWith('if they are there (10): '", "line.endsWith('if they are there (12): '", 'two programs, the number')
rep("/\\(10\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04\\.$/",
    "/\\(12\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, ChiTable_beta_ver05, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04, Norm3_beta_ver05\\.$/", 'two programs, the names')

# ---- the counts ----
rep("the 64 programs that travel by cable are 7,327,015 characters, which would be 232,690 reports of a G1 and 14,356 of a G2, and they can stand on a calculator under 458 names in all",
    "the 64 programs that travel by cable are 7,342,998 characters, which would be 233,197 reports of a G1 and 14,384 of a G2, and they can stand on a calculator under 485 names in all", 'counts, words')
rep("charsCable === 7327015 && reportsOf(namesCable, 55, 63) === 232690 && reportsOf(namesCable, 1015, 1023) === 14356 && ROOM === 458 &&",
    "charsCable === 7342998 && reportsOf(namesCable, 55, 63) === 233197 && reportsOf(namesCable, 1015, 1023) === 14384 && ROOM === 485 &&", 'counts, numbers')

# ---- the size from which a program goes alone ----
rep("(v3a) every program of more than 250,000 characters is in a Sample by itself (EpiStats, FDAES and FinanceLab)",
    "(v3a; 260,000 since v3v, 250,000 before) every program of more than 260,000 characters is in a Sample by itself (EpiStats, FDAES and FinanceLab)", 'alone, words')
rep("CATALOG.alone_at === 250000 &&", "CATALOG.alone_at === 260000 &&", 'alone, the number')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3v: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'))
