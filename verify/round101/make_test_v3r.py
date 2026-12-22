#!/usr/bin/env python3
"""make_test_v3r.py -- round 101 (21 Dec 2026): prime-loader/tests/test_loader_v3r.js from test_loader_v3q.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3r changes, and so what its test must expect:
  - the page's version: v3r (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - six Math Labs have new versions (their screens say "probability" and "proportion" where they said "chance" and
    "share"): FirstDigitLab_Claude 1.02, which part 15 names, and a new check in part 15 that all six are in the catalog and carry their
    versions (EuclidLab_Claude, PerfectNumberLab_Claude, PiDigitsLab_Claude and PrimeRaceLab_Claude 1.01,
    FirstDigitLab_Claude and LogicLab_Claude 1.02) and the other six are 1.0.
The 64 programs of the starter pack are v47's, as for v3q, so the cable's counts are v3q's.  Part 15 already reads every
Math Lab from math-theory-claude/MathLabs_hpprgm.zip, byte for byte and source for source, so it tests the new files.
No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round101/make_test_v3r.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3q.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3r.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3r: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3q.js -- drives PrimeLoader_v3q.html in Chromium', '// test_loader_v3r.js -- drives PrimeLoader_v3r.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3q.js PrimeLoader_v3q.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3r.js PrimeLoader_v3r.html PACK.zip\n', 'the usage')
rep('// of round 100 (verify/round100/make_test_v3q.py)\n',
    '// of round 100 (verify/round100/make_test_v3q.py)\n'
    '// v3r (21 Dec 2026, round 101): six Math Labs with new versions, whose screens say "probability" and "proportion"\n'
    '// (verify/round101/make_test_v3r.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3q' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3r' &&", 'v2u, the version')
rep('/PrimeLoader_v3q\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3r\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3q\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3r\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3q, straight down the cable\\. /', '/^HP Prime Loader, v3r, straight down the cable\\. /', 'the details')
rep("check('v3o, the Math Labs: twelve, FirstDigitLab_Claude 1.01 among them,", "check('v3o, the Math Labs: twelve, FirstDigitLab_Claude 1.02 among them,", 'part 15, the words')
rep("!('BenfordLab_Claude' in L) && FD.version === '1.01' &&", "!('BenfordLab_Claude' in L) && FD.version === '1.02' &&", 'part 15, the version')
rep("          labNames.every(n => L[n].bytes === labFile(n).length), JSON.stringify(FD));\n",
    "          labNames.every(n => L[n].bytes === labFile(n).length), JSON.stringify(FD));\n"
    "    const R101 = { EuclidLab_Claude: '1.01', FirstDigitLab_Claude: '1.02', LogicLab_Claude: '1.02', PerfectNumberLab_Claude: '1.01',\n"
    "                   PiDigitsLab_Claude: '1.01', PrimeRaceLab_Claude: '1.01' };\n"
    "    check('v3r, the Math Labs of round 101 (\"probability\" and \"proportion\" on their screens): EuclidLab_Claude, PerfectNumberLab_Claude, ' +\n"
    "          'PiDigitsLab_Claude and PrimeRaceLab_Claude are 1.01, FirstDigitLab_Claude and LogicLab_Claude 1.02, the other six 1.0, and all twelve are checked',\n"
    "          Object.keys(R101).every(n => n in L) && labNames.every(n => L[n].version === (R101[n] || '1.0') && CATALOG.labs_checked[n] === true),\n"
    "          JSON.stringify(labNames.map(n => [n, L[n].version, CATALOG.labs_checked[n]])));\n",
    'part 15, the new check')
left = s.replace('v3q (21 Dec 2026, round 100)', '').replace('make_test_v3q', '')
if 'v3q' in left:
    sys.exit('make_test_v3r: a v3q is left: %r' % left[left.index('v3q') - 60:left.index('v3q') + 30])
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3r: wrote', os.path.relpath(DST, ROOT))
