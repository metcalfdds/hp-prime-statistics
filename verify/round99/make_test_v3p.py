#!/usr/bin/env python3
"""make_test_v3p.py -- round 99 (20 Dec 2026): prime-loader/tests/test_loader_v3p.js from test_loader_v3o.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3p changes, and so what its test must expect:
  - the page's version: v3p (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - Norm3, TTestLab and TTestLabG are beta ver02 (the usability round), so each has one older name more
    (Norm3_beta_ver01, TTestLab_beta_ver01, TTestLabG_beta_ver01): the 64 programs stand under 217 names, and when
    ChiTable and Norm3 go down the cable
    together the page sends four deletes, not three (ChiTable, ChiTable_beta_ver01, Norm3, Norm3_beta_ver01);
  - the cable's counts of the 64 programs: 6,662,114 characters, 211,585 reports of a G1 and 13,061 of a G2 (the cable's
    own test printed the same numbers, verify/round99/usbtest_before_output.txt).
Every other check reads the three programs' names from the page's catalog, so none names a version.  No check is dropped
or loosened.
Run from the repository's top folder:  python3 verify/round99/make_test_v3p.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3o.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3p.js')
# the new counts, first printed by the cable's own test (verify/round99/usbtest_before_output.txt)
CHARS, G1REP, G2REP, ROOM = 6662114, 211585, 13061, 217
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3p: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


def th(x):
    return '{:,}'.format(x)


rep('// test_loader_v3o.js -- drives PrimeLoader_v3o.html in Chromium', '// test_loader_v3p.js -- drives PrimeLoader_v3p.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3o.js PrimeLoader_v3o.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3p.js PrimeLoader_v3p.html PACK.zip\n'
    '// v3p (20 Dec 2026, round 99): Norm3, TTestLab and TTestLabG beta ver02; four deletes for ChiTable and Norm3; the\n'
    '// counts of round 99 (verify/round99/make_test_v3p.py)\n', 'the usage')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3o' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3p' &&", 'v2u, the version')
rep('/PrimeLoader_v3o\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3p\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3o\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3p\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3o, straight down the cable\\. /', '/^HP Prime Loader, v3p, straight down the cable\\. /', 'the details')
# ChiTable and Norm3 by the cable: Norm3 has two older names now
rep("'a delete was sent for each older name of the two (three deletes, because ChiTable has two older names since round 81); ",
    "'a delete was sent for each older name of the two (four deletes, because ChiTable has two older names since round 81 and Norm3 since round 99); ",
    'two by the cable, words')
rep("line.endsWith('if they are there (3): ' + ['ChiTable', 'Norm3']", "line.endsWith('if they are there (4): ' + ['ChiTable', 'Norm3']", 'two by the cable, the count')
rep("/\\(3\\): ChiTable, ChiTable_beta_ver01, Norm3\\.$/.test(line)", "/\\(4\\): ChiTable, ChiTable_beta_ver01, Norm3, Norm3_beta_ver01\\.$/.test(line)", 'two by the cable, the names')
if None in (CHARS, G1REP, G2REP):
    sys.exit('make_test_v3p: the counts are not filled in yet')
rep("the 64 programs that travel by cable are 6,659,658 characters, which would be 211,507 reports of a G1 and 13,055 of a G2, "
    "and they can stand on a calculator under 214 names in all",
    "the 64 programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, "
    "and they can stand on a calculator under %d names in all" % (th(CHARS), th(G1REP), th(G2REP), ROOM), 'counts, words')
rep("charsCable === 6659658 && reportsOf(namesCable, 55, 63) === 211507 && reportsOf(namesCable, 1015, 1023) === 13055 && ROOM === 214 &&",
    "charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d &&" % (CHARS, G1REP, G2REP, ROOM),
    'counts, numbers')
left = s.replace('v3o (20 Dec 2026, round 98)', '').replace('make_test_v3o', '').replace('v3o, the Math Labs', '').replace('15 (v3o)', '').replace('// v3o: and a Math Lab', '').replace("v3o: and a Math Lab's", '')
if 'v3o' in left:
    sys.exit('make_test_v3p: a v3o is left: %r' % left[left.index('v3o') - 60:left.index('v3o') + 30])
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3p: wrote', os.path.relpath(DST, ROOT))