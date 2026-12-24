#!/usr/bin/env python3
"""make_test_v3w.py -- round 138 (23 Dec 2026): prime-loader/tests/test_loader_v3w.js from test_loader_v3v.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3w changes, and so what its test must expect:
  - the page's version: v3w (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - the counts: 7,345,219 characters, 233,268 reports of a G1 and 14,389 of a G2, under 490 names.
The test names none of the five programs of round 138 by its version.  No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round138/make_test_v3w.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3v.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3w.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3w: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3v.js -- drives PrimeLoader_v3v.html in Chromium', '// test_loader_v3w.js -- drives PrimeLoader_v3w.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3v.js PrimeLoader_v3v.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3w.js PrimeLoader_v3w.html PACK.zip\n', 'the usage')
rep('// that day, and 260,000 characters as the size from which a program goes alone (verify/round136/make_test_v3v.py)\n',
    '// that day, and 260,000 characters as the size from which a program goes alone (verify/round136/make_test_v3v.py)\n'
    '// v3w (23 Dec 2026, round 138): starter pack v52, the five programs of round 138, each with a new version, and the\n'
    '// counts of that day (verify/round138/make_test_v3w.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3v' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3w' &&", 'the version')
rep('/PrimeLoader_v3v\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3w\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3v\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3w\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3v, straight down the cable\\. /', '/^HP Prime Loader, v3w, straight down the cable\\. /', 'the details')

# ---- the counts ----
rep("the 64 programs that travel by cable are 7,342,998 characters, which would be 233,197 reports of a G1 and 14,384 of a G2, and they can stand on a calculator under 485 names in all",
    "the 64 programs that travel by cable are 7,345,219 characters, which would be 233,268 reports of a G1 and 14,389 of a G2, and they can stand on a calculator under 490 names in all", 'counts, words')
rep("charsCable === 7342998 && reportsOf(namesCable, 55, 63) === 233197 && reportsOf(namesCable, 1015, 1023) === 14384 && ROOM === 485 &&",
    "charsCable === 7345219 && reportsOf(namesCable, 55, 63) === 233268 && reportsOf(namesCable, 1015, 1023) === 14389 && ROOM === 490 &&", 'counts, numbers')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
left = [l for l in s.split('\n') if 'v3v' in l and not l.lstrip().startswith('//')]
print('make_test_v3w: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'), '; lines of code that still say v3v:', len(left))
for l in left: print('   ', l.strip()[:200])
