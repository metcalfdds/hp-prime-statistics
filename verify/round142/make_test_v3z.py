#!/usr/bin/env python3
"""make_test_v3z.py -- round 142 (28 Dec 2026): prime-loader/tests/test_loader_v3z.js from test_loader_v3y.js, by exact
replacements, each old text found exactly as often as this script says.

What the page v3z changes, and so what its test must expect:
  - the page's version: v3z (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - Norm3, EpiStats and AnovaLab have the next version, so each has one more older name: AnovaLab's newest older copy
    is beta ver11, and Norm3 has eight older names where ChiTable has seven (fifteen deletes for the two);
  - the counts: 7,522,801 characters, 238,912 reports of a G1 and 14,742 of a G2, under 561 names (558 and 3 more).
No check is dropped or loosened.

Run from the repository's top folder:  python3 verify/round142/make_test_v3z.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3y.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3z.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3z: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3y.js -- drives PrimeLoader_v3y.html in Chromium', '// test_loader_v3z.js -- drives PrimeLoader_v3z.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3y.js PrimeLoader_v3y.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3z.js PrimeLoader_v3z.html PACK.zip\n', 'the usage')
rep('// screen), and the counts of that day (verify/round141/make_test_v3y.py)\n',
    '// screen), and the counts of that day (verify/round141/make_test_v3y.py)\n'
    '// v3z (28 Dec 2026, round 142): starter pack v55, with Norm3 beta ver08, EpiStats beta ver11 and AnovaLab beta ver12,\n'
    '// and the counts of that day (verify/round142/make_test_v3z.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3y' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3z' &&", 'the version')
rep('/PrimeLoader_v3y\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3z\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3y\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3z\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3y, straight down the cable\\. /', '/^HP Prime Loader, v3z, straight down the cable\\. /', 'the details')

# ---- the programs the test names ----
rep("LAST('AnovaLab') === 'AnovaLab_beta_ver10' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver11' &&", "the page's example")
rep("(fourteen deletes, because ChiTable and Norm3 have seven older names each)", "(fifteen deletes, because ChiTable has seven older names and Norm3 eight)", 'two programs, words')
rep("line.endsWith('if they are there (14): '", "line.endsWith('if they are there (15): '", 'two programs, the number')
rep("/\\(14\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, ChiTable_beta_ver05, ChiTable_beta_ver06, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04, Norm3_beta_ver05, Norm3_beta_ver06\\.$/",
    "/\\(15\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, ChiTable_beta_ver04, ChiTable_beta_ver05, ChiTable_beta_ver06, Norm3, Norm3_beta_ver01, Norm3_beta_ver02, Norm3_beta_ver03, Norm3_beta_ver04, Norm3_beta_ver05, Norm3_beta_ver06, Norm3_beta_ver07\\.$/", 'two programs, the names')

# ---- the counts ----
rep("the 65 programs that travel by cable are 7,520,306 characters, which would be 238,832 reports of a G1 and 14,738 of a G2, and they can stand on a calculator under 558 names in all",
    "the 65 programs that travel by cable are 7,522,801 characters, which would be 238,912 reports of a G1 and 14,742 of a G2, and they can stand on a calculator under 561 names in all", 'counts, words')
rep("charsCable === 7520306 && reportsOf(namesCable, 55, 63) === 238832 && reportsOf(namesCable, 1015, 1023) === 14738 && ROOM === 558 &&",
    "charsCable === 7522801 && reportsOf(namesCable, 55, 63) === 238912 && reportsOf(namesCable, 1015, 1023) === 14742 && ROOM === 561 &&", 'counts, numbers')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
left = [l for l in s.split('\n') if 'v3y' in l and not l.lstrip().startswith('//')]
print('make_test_v3z: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'), '; lines of code that still say v3y:', len(left))
for l in left: print('   ', l.strip()[:200])
