#!/usr/bin/env python3
"""make_test_v3q.py -- round 100 (21 Dec 2026): prime-loader/tests/test_loader_v3q.js from test_loader_v3p.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3q changes, and so what its test must expect:
  - the page's version: v3q (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - EpiStats is beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03 (the labels of their forms, whole), so each has one
    older name more (EpiStats_beta_ver02, DNAMixLR_beta_ver03, BurrLab_beta_ver02): the 64 programs stand under 220 names;
  - the cable's counts of the 64 programs (the cable's own test printed them first, verify/round100/usbtest_before_output.txt).
Every other check reads the three programs' names from the page's catalog, so none names a version.  No check is dropped
or loosened.
Run from the repository's top folder:  python3 verify/round100/make_test_v3q.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3p.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3q.js')
# the new counts, first printed by the cable's own test (verify/round100/usbtest_before_output.txt)
CHARS, G1REP, G2REP, ROOM = 6664073, 211647, 13065, 220
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3q: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


def th(x):
    return '{:,}'.format(x)


if None in (CHARS, G1REP, G2REP):
    sys.exit('make_test_v3q: the counts are not filled in yet')
rep('// test_loader_v3p.js -- drives PrimeLoader_v3p.html in Chromium', '// test_loader_v3q.js -- drives PrimeLoader_v3q.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3p.js PrimeLoader_v3p.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3q.js PrimeLoader_v3q.html PACK.zip\n', 'the usage')
rep('// counts of round 99 (verify/round99/make_test_v3p.py)\n',
    '// counts of round 99 (verify/round99/make_test_v3p.py)\n'
    '// v3q (21 Dec 2026, round 100): EpiStats beta ver03, DNAMixLR beta ver04 and BurrLab beta ver03; 220 names; the counts\n'
    '// of round 100 (verify/round100/make_test_v3q.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3p' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3q' &&", 'v2u, the version')
rep('/PrimeLoader_v3p\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3q\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3p\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3q\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3p, straight down the cable\\. /', '/^HP Prime Loader, v3q, straight down the cable\\. /', 'the details')
rep("the 64 programs that travel by cable are 6,662,114 characters, which would be 211,585 reports of a G1 and 13,061 of a G2, "
    "and they can stand on a calculator under 217 names in all",
    "the 64 programs that travel by cable are %s characters, which would be %s reports of a G1 and %s of a G2, "
    "and they can stand on a calculator under %d names in all" % (th(CHARS), th(G1REP), th(G2REP), ROOM), 'counts, words')
rep("charsCable === 6662114 && reportsOf(namesCable, 55, 63) === 211585 && reportsOf(namesCable, 1015, 1023) === 13061 && ROOM === 217 &&",
    "charsCable === %d && reportsOf(namesCable, 55, 63) === %d && reportsOf(namesCable, 1015, 1023) === %d && ROOM === %d &&" % (CHARS, G1REP, G2REP, ROOM),
    'counts, numbers')
left = s.replace('v3p (20 Dec 2026, round 99)', '').replace('make_test_v3p', '')
if 'v3p' in left:
    sys.exit('make_test_v3q: a v3p is left: %r' % left[left.index('v3p') - 60:left.index('v3p') + 30])
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3q: wrote', os.path.relpath(DST, ROOT))
