#!/usr/bin/env python3
"""make_test_v3m.py -- round 96 (20 Dec 2026): prime-loader/tests/test_loader_v3m.js from test_loader_v3l.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3m changes, and so what its test must expect:
  - the page's version: v3m (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - the cable's counts: DataLoad beta ver02 is 585 characters longer than beta ver01 by the cable and has one older
    name more (DataLoad_beta_ver01), so the 64 programs are 6,659,658 characters, 211,507 reports of a G1 and 13,055 of
    a G2, under 214 names (the cable's own test printed the same three numbers, verify/round96/usbtest_before_output.txt,
    and the page's catalog holds 150 older names for the cable, where v3l's held 149).
Every other check reads DataLoad's name from the page's catalog, so none names a version.  No check is dropped or
loosened.
Run from the repository's top folder:  python3 verify/round96/make_test_v3m.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3l.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3m.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3m: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3l.js -- drives PrimeLoader_v3l.html in Chromium', '// test_loader_v3m.js -- drives PrimeLoader_v3m.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3l.js PrimeLoader_v3l.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3m.js PrimeLoader_v3m.html PACK.zip\n'
    '// v3m (20 Dec 2026, round 96): DataLoad beta ver02; the counts of round 96 (verify/round96/make_test_v3m.py)\n', 'the usage')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3l',", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3m',", 'v2u, the version')
rep('/PrimeLoader_v3l\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3m\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3l\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3m\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3l, straight down the cable\\. /', '/^HP Prime Loader, v3m, straight down the cable\\. /', 'the details')
rep("the 64 programs that travel by cable are 6,659,073 characters, which would be 211,489 reports of a G1 and 13,054 of a G2, "
    "and they can stand on a calculator under 213 names in all",
    "the 64 programs that travel by cable are 6,659,658 characters, which would be 211,507 reports of a G1 and 13,055 of a G2, "
    "and they can stand on a calculator under 214 names in all", 'counts, words')
rep("charsCable === 6659073 && reportsOf(namesCable, 55, 63) === 211489 && reportsOf(namesCable, 1015, 1023) === 13054 && ROOM === 213 &&",
    "charsCable === 6659658 && reportsOf(namesCable, 55, 63) === 211507 && reportsOf(namesCable, 1015, 1023) === 13055 && ROOM === 214 &&",
    'counts, numbers')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3m: wrote', os.path.relpath(DST, ROOT))
