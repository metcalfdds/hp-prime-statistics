#!/usr/bin/env python3
"""make_test_v3t.py -- round 130 (23 Dec 2026): prime-loader/tests/test_loader_v3t.js from test_loader_v3s.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3t changes, and so what its test must expect:
  - the page's version: v3t (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - the programs that the test names and that have new versions: AnovaLab beta ver08 (its newest older copy is ver07, the
    page's example), DrugSampLab beta ver04 and ChiTable beta ver04 (one older name more each, so eight deletes for
    ChiTable and Norm3, not seven);
  - the counts: 7,237,718 characters, 229,857 reports of a G1 and 14,187 of a G2, under 394 names;
  - the five Math Labs that have a new version.
No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round130/make_test_v3t.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3s.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3t.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3t: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3s.js -- drives PrimeLoader_v3s.html in Chromium', '// test_loader_v3t.js -- drives PrimeLoader_v3t.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3s.js PrimeLoader_v3s.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3t.js PrimeLoader_v3t.html PACK.zip\n', 'the usage')
rep('the counts of round 128 (verify/round128/make_test_v3s.py)\n',
    'the counts of round 128 (verify/round128/make_test_v3s.py)\n'
    '// v3t (23 Dec 2026, round 130): starter pack v49, the programs and Math Labs of rounds 127 and 129, and the counts of\n'
    '// that day (verify/round130/make_test_v3t.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3s' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3t' &&", 'the version')
rep('/PrimeLoader_v3s\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3t\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3s\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3t\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3s, straight down the cable\\. /', '/^HP Prime Loader, v3t, straight down the cable\\. /', 'the details')
rep("LAST('AnovaLab') === 'AnovaLab_beta_ver06' &&", "LAST('AnovaLab') === 'AnovaLab_beta_ver07' &&", "the page's example")
rep("CN('DrugSampLab') === 'DrugSampLab_beta_ver03' &&", "CN('DrugSampLab') === 'DrugSampLab_beta_ver04' &&", 'DrugSampLab')
rep("'DrugSampLab_beta_ver02', 'SeizureLab',", "'DrugSampLab_beta_ver02', 'DrugSampLab_beta_ver03', 'SeizureLab',", 'its older names')
rep("(seven deletes, because ChiTable has three older names and Norm3 four)", "(eight deletes, because ChiTable and Norm3 have four older names each)", 'two programs, words')
rep("line.endsWith('if they are there (7): '", "line.endsWith('if they are there (8): '", 'two programs, the number')
rep("/\\(7\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, Norm3,", "/\\(8\\): ChiTable, ChiTable_beta_ver01, ChiTable_beta_ver02, ChiTable_beta_ver03, Norm3,", 'two programs, the names')

# ---- the counts ----
rep("the 64 programs that travel by cable are 7,117,213 characters, which would be 226,033 reports of a G1 and 13,949 of a G2, and they can stand on a calculator under 358 names in all",
    "the 64 programs that travel by cable are 7,237,718 characters, which would be 229,857 reports of a G1 and 14,187 of a G2, and they can stand on a calculator under 394 names in all", 'counts, words')
rep("charsCable === 7117213 && reportsOf(namesCable, 55, 63) === 226033 && reportsOf(namesCable, 1015, 1023) === 13949 && ROOM === 358 &&",
    "charsCable === 7237718 && reportsOf(namesCable, 55, 63) === 229857 && reportsOf(namesCable, 1015, 1023) === 14187 && ROOM === 394 &&", 'counts, numbers')

# ---- the Math Labs ----
rep("twelve, FirstDigitLab_Claude 1.03 among them,", "twelve, FirstDigitLab_Claude 1.04 among them,", 'part 15, the words')
rep("!('BenfordLab_Claude' in L) && FD.version === '1.03' &&", "!('BenfordLab_Claude' in L) && FD.version === '1.04' &&", 'part 15, the version')
rep("R128", "R130", 'the table, its name', 5)
rep("FirstDigitLab_Claude: '1.03', GoldbachLab_Claude: '1.02', LogicLab_Claude: '1.03',", "FirstDigitLab_Claude: '1.04', GoldbachLab_Claude: '1.02', LogicLab_Claude: '1.04',", 'the table 1')
rep("PerfectNumberLab_Claude: '1.03', PiDigitsLab_Claude: '1.02',", "PerfectNumberLab_Claude: '1.03', PiDigitsLab_Claude: '1.03',", 'the table 2')
rep("PvsNPLab_Claude: '1.01', RiemannLab_Claude: '1.01', TwinPrimeLab_Claude: '1.03' };", "PvsNPLab_Claude: '1.02', RiemannLab_Claude: '1.01', TwinPrimeLab_Claude: '1.04' };", 'the table 3')
rep("(v3s) those of 22 December 2026, and all twelve", "(v3t) those of round 127, and all twelve", 'the table, words')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3t: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'))
