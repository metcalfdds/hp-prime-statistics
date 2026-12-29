#!/usr/bin/env python3
"""make_test_v3y.py -- round 141 (25 Dec 2026): prime-loader/tests/test_loader_v3y.js from test_loader_v3x.js, by exact
replacements, each old text found exactly as often as this script says.

What the page v3y changes, and so what its test must expect:
  - the page's version: v3y (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - every one of the 65 programs has the next version, so each has one more older name: the programs the test names
    (CentralLimit, AnovaLab, PowerViz, DrugSampLab, ChiTable and Norm3) are named as they are today;
  - the counts: 7,520,306 characters, 238,832 reports of a G1 and 14,738 of a G2, under 558 names (493 and 65 more).
No check is dropped or loosened.

Run from the repository's top folder:  python3 verify/round141/make_test_v3y.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3x.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3y.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3y: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3x.js -- drives PrimeLoader_v3x.html in Chromium', '// test_loader_v3y.js -- drives PrimeLoader_v3y.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3x.js PrimeLoader_v3x.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3y.js PrimeLoader_v3y.html PACK.zip\n', 'the usage')
rep('// III and in Sample 5: 65 programs, and the counts of that day (verify/round139/make_test_v3x.py)\n',
    '// III and in Sample 5: 65 programs, and the counts of that day (verify/round139/make_test_v3x.py)\n'
    '// v3y (25 Dec 2026, round 141): starter pack v54, all 65 programs with a new version (the same warning on every first\n'
    '// screen), and the counts of that day (verify/round141/make_test_v3y.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3x' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3y' &&", 'the version')
rep('/PrimeLoader_v3x\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3y\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3x\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3y\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3x, straight down the cable\\. /', '/^HP Prime Loader, v3y, straight down the cable\\. /', 'the details')

# ---- the programs the test names ----
rep("const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07', 'CentralLimit_beta_ver08', 'CentralLimit_beta_ver09'];",
    "const CLPROG = ['CentralLimit_beta_ver05', 'CentralLimit_beta_ver06', 'CentralLimit_beta_ver07', 'CentralLimit_beta_ver08', 'CentralLimit_beta_ver09', 'CentralLimit_beta_ver10'];", 'CentralLimit, older programs')
rep("CentralLimit is a program, (v3v) beta ver10;", "CentralLimit is a program, (v3y) beta ver11;", 'CentralLimit, words 1')
rep("(v3s) the program files beta ver05 to beta ver09, which", "(v3s) the program files beta ver05 to beta ver10, which", 'CentralLimit, words 2')
rep("F('CentralLimit') === 'CentralLimit_beta_ver10.hpprgm'", "F('CentralLimit') === 'CentralLimit_beta_ver11.hpprgm'", 'CentralLimit, its file', 2)
rep("LAST('CentralLimit') === 'CentralLimit_beta_ver09' &&", "LAST('CentralLimit') === 'CentralLimit_beta_ver10' &&", 'CentralLimit, newest older copy')
rep("CATALOG.programs.CentralLimit.older.length === 10 &&", "CATALOG.programs.CentralLimit.older.length === 11 &&", 'CentralLimit, older names')
rep("LAST('AnovaLab') === 'AnovaLab_beta_ver09' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver10' &&", "the page's example")
rep("PowerViz and PowerViz_beta_ver01 to _ver05)", "PowerViz and PowerViz_beta_ver01 to _ver06)", 'PowerViz, words', 2)
rep("CN('PowerViz') === 'PowerViz_beta_ver06' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05']) &&",
    "CN('PowerViz') === 'PowerViz_beta_ver07' && JSON.stringify(CAT0.programs.PowerViz.older) === JSON.stringify(['PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05', 'PowerViz_beta_ver06']) &&", 'PowerViz, older names')
rep("(v2v: PowerViz under PowerViz_beta_ver06,", "(v2v: PowerViz under PowerViz_beta_ver07,", 'PowerViz, making room, words')
rep("['PowerViz_beta_ver06', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05'].every(x => room.includes(x))",
    "['PowerViz_beta_ver07', 'PowerViz', 'PowerViz_beta_ver01', 'PowerViz_beta_ver02', 'PowerViz_beta_ver03', 'PowerViz_beta_ver04', 'PowerViz_beta_ver05', 'PowerViz_beta_ver06'].every(x => room.includes(x))", 'PowerViz, making room')
rep("CN('DrugSampLab') === 'DrugSampLab_beta_ver05' &&", "CN('DrugSampLab') === 'DrugSampLab_beta_ver06' &&", 'DrugSampLab, its name')
rep("JSON.stringify(['DrugSampLab', 'DrugSampLab_beta_ver01', 'DrugSampLab_beta_ver02', 'DrugSampLab_beta_ver03', 'DrugSampLab_beta_ver04', 'SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']) &&",
    "JSON.stringify(['DrugSampLab', 'DrugSampLab_beta_ver01', 'DrugSampLab_beta_ver02', 'DrugSampLab_beta_ver03', 'DrugSampLab_beta_ver04', 'DrugSampLab_beta_ver05', 'SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01']) &&", 'DrugSampLab, older names')
rep("(twelve deletes, because ChiTable and Norm3 have six older names each)", "(fourteen deletes, because ChiTable and Norm3 have seven older names each)", 'two programs, words')
rep("line.endsWith('if they are there (12): '", "line.endsWith('if they are there (14): '", 'two programs, the number')
rep("/\\(12\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, ChiTable_beta_ver05, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04, Norm3_beta_ver05\\.$/",
    "/\\(14\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, ChiTable_beta_ver05, ChiTable_beta_ver06, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04, Norm3_beta_ver05, Norm3_beta_ver06\\.$/", 'two programs, the names')

# ---- the counts ----
rep("the 65 programs that travel by cable are 7,489,698 characters, which would be 237,856 reports of a G1 and 14,672 of a G2, and they can stand on a calculator under 493 names in all",
    "the 65 programs that travel by cable are 7,520,306 characters, which would be 238,832 reports of a G1 and 14,738 of a G2, and they can stand on a calculator under 558 names in all", 'counts, words')
rep("charsCable === 7489698 && reportsOf(namesCable, 55, 63) === 237856 && reportsOf(namesCable, 1015, 1023) === 14672 && ROOM === 493 &&",
    "charsCable === 7520306 && reportsOf(namesCable, 55, 63) === 238832 && reportsOf(namesCable, 1015, 1023) === 14738 && ROOM === 558 &&", 'counts, numbers')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
left = [l for l in s.split('\n') if 'v3x' in l and not l.lstrip().startswith('//')]
print('make_test_v3y: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'), '; lines of code that still say v3x:', len(left))
for l in left: print('   ', l.strip()[:200])
