#!/usr/bin/env python3
"""make_test_v3u.py -- round 134 (23 Dec 2026): prime-loader/tests/test_loader_v3u.js from test_loader_v3t.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3u changes, and so what its test must expect:
  - the page's version: v3u (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - the programs that the test names, all of which have a new version since round 133: AnovaLab beta ver09 (its newest
    older copy is ver08, the page's example), CentralLimit beta ver09 (four older copies that were programs, nine older
    names in all), PowerViz beta ver05 and DrugSampLab beta ver05 (one older name more each), ChiTable and Norm3 beta
    ver05 (five older names each, so ten deletes for the two, not eight);
  - the counts: 7,327,015 characters, 232,690 reports of a G1 and 14,356 of a G2, under 458 names;
  - the eleven Math Labs that have a new version.
No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round134/make_test_v3u.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3t.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3u.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3u: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3t.js -- drives PrimeLoader_v3t.html in Chromium', '// test_loader_v3u.js -- drives PrimeLoader_v3u.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3t.js PrimeLoader_v3t.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3u.js PrimeLoader_v3u.html PACK.zip\n', 'the usage')
rep('// that day (verify/round130/make_test_v3t.py)\n',
    '// that day (verify/round130/make_test_v3t.py)\n'
    '// v3u (23 Dec 2026, round 134): starter pack v50, the programs and Math Labs of round 133, each with a new version, and\n'
    '// the counts of that day (verify/round134/make_test_v3u.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3t' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3u' &&", 'the version')
rep('/PrimeLoader_v3t\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3u\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3t\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3u\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3t, straight down the cable\\. /', '/^HP Prime Loader, v3u, straight down the cable\\. /', 'the details')

# ---- the programs the test names ----
rep("const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07'];",
    "const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07', 'CentralLimit_beta_ver08'];", 'CentralLimit, older programs')
rep("CentralLimit is a program, (v3s) beta ver08; its older copies are the app\\'s five folders, the plain name and beta ver01 to beta ver04, which the cable is sent no delete for, and (v3s) the program files beta ver05 to beta ver07, which it is;",
    "CentralLimit is a program, (v3u) beta ver09; its older copies are the app\\'s five folders, the plain name and beta ver01 to beta ver04, which the cable is sent no delete for, and (v3s) the program files beta ver05 to beta ver08, which it is;", 'CentralLimit, words')
rep("F('CentralLimit') === 'CentralLimit_beta_ver08.hpprgm'", "F('CentralLimit') === 'CentralLimit_beta_ver09.hpprgm'", 'CentralLimit, its file', 2)
rep("LAST('CentralLimit') === 'CentralLimit_beta_ver07' &&", "LAST('CentralLimit') === 'CentralLimit_beta_ver08' &&", 'CentralLimit, newest older copy')
rep("CATALOG.programs.CentralLimit.older.length === 8 &&", "CATALOG.programs.CentralLimit.older.length === 9 &&", 'CentralLimit, older names')
rep("LAST('AnovaLab') === 'AnovaLab_beta_ver07' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver08' &&", "the page's example")
rep("PowerViz and PowerViz_beta_ver01 to _ver03)", "PowerViz and PowerViz_beta_ver01 to _ver04)", 'PowerViz, words', 2)
rep("CN('PowerViz') === 'PowerViz_beta_ver04' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03']) &&",
    "CN('PowerViz') === 'PowerViz_beta_ver05' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04']) &&", 'PowerViz, older names')
rep("(v2v: PowerViz under PowerViz_beta_ver04,", "(v2v: PowerViz under PowerViz_beta_ver05,", 'PowerViz, making room, words')
rep("['PowerViz_beta_ver04', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03'].every(x => room.includes(x))",
    "['PowerViz_beta_ver05', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04'].every(x => room.includes(x))", 'PowerViz, making room')
rep("CN('DrugSampLab') === 'DrugSampLab_beta_ver04' &&", "CN('DrugSampLab') === 'DrugSampLab_beta_ver05' &&", 'DrugSampLab')
rep("'DrugSampLab_beta_ver03', 'SeizureLab',", "'DrugSampLab_beta_ver03', 'DrugSampLab_beta_ver04', 'SeizureLab',", 'its older names')
rep("(eight deletes, because ChiTable and Norm3 have four older names each)", "(ten deletes, because ChiTable and Norm3 have five older names each)", 'two programs, words')
rep("line.endsWith('if they are there (8): '", "line.endsWith('if they are there (10): '", 'two programs, the number')
rep("/\\(8\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03\\.$/",
    "/\\(10\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04\\.$/", 'two programs, the names')

# ---- the counts ----
rep("the 64 programs that travel by cable are 7,237,718 characters, which would be 229,857 reports of a G1 and 14,187 of a G2, and they can stand on a calculator under 394 names in all",
    "the 64 programs that travel by cable are 7,327,015 characters, which would be 232,690 reports of a G1 and 14,356 of a G2, and they can stand on a calculator under 458 names in all", 'counts, words')
rep("charsCable === 7237718 && reportsOf(namesCable, 55, 63) === 229857 && reportsOf(namesCable, 1015, 1023) === 14187 && ROOM === 394 &&",
    "charsCable === 7327015 && reportsOf(namesCable, 55, 63) === 232690 && reportsOf(namesCable, 1015, 1023) === 14356 && ROOM === 458 &&", 'counts, numbers')

# ---- the Math Labs ----
rep("twelve, FirstDigitLab_Claude 1.04 among them,", "twelve, FirstDigitLab_Claude 1.05 among them,", 'part 15, the words')
rep("!('BenfordLab_Claude' in L) && FD.version === '1.04' &&", "!('BenfordLab_Claude' in L) && FD.version === '1.05' &&", 'part 15, the version')
rep("R130", "R134", 'the table, its name', 5)
rep("{ CollatzLab_Claude: '1.01', EuclidLab_Claude: '1.02', FirstDigitLab_Claude: '1.04', GoldbachLab_Claude: '1.02', LogicLab_Claude: '1.04',",
    "{ CollatzLab_Claude: '1.02', EuclidLab_Claude: '1.03', FirstDigitLab_Claude: '1.05', GoldbachLab_Claude: '1.03', LogicLab_Claude: '1.05',", 'the table 1')
rep("PerfectNumberLab_Claude: '1.03', PiDigitsLab_Claude: '1.03', PrimeRaceLab_Claude: '1.03', PrimeSpiralLab_Claude: '1.04',",
    "PerfectNumberLab_Claude: '1.04', PiDigitsLab_Claude: '1.04', PrimeRaceLab_Claude: '1.04', PrimeSpiralLab_Claude: '1.05',", 'the table 2')
rep("PvsNPLab_Claude: '1.02', RiemannLab_Claude: '1.01', TwinPrimeLab_Claude: '1.04' };", "PvsNPLab_Claude: '1.02', RiemannLab_Claude: '1.02', TwinPrimeLab_Claude: '1.05' };", 'the table 3')
rep("(v3t) those of round 127, and all twelve", "(v3u) those of round 133, and all twelve", 'the table, words')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3u: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'))
