#!/usr/bin/env python3
"""make_test_v4b.py -- round 144 (28 Dec 2026, night): prime-loader/tests/test_loader_v4b.js from test_loader_v4a.js, by
exact replacements, each old text found exactly as often as this script says.

What the page v4b changes, and so what its test must expect:
  - the page's version: v4b (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - one program fewer, DisparityLab: 71 programs where there were 72 (and 72 files with the bonus where there were
    73), Volume III with 23 where it had 24, and Sample 6 with nine where it had ten;
  - the counts: 7,908,332 characters, 251,160 reports of a G1 and 15,498 of a G2, under 585 names.

The count of programs is typed into the test in many places.  So the count is changed line by line: LINES names each
line of test_loader_v4a.js that says the count, with how often it says it, and the run stops unless the line says
"72" exactly that often, and stops at any other line of code that says "72".  No check is dropped or loosened.

Run from the repository's top folder:  python3 verify/round144/make_test_v4b.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v4a.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v4b.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')

# ---- the count of programs, line by line (line numbers of test_loader_v4a.js) ----
LINES = {339: 1, 340: 2, 343: 1, 344: 1, 376: 1, 381: 2, 400: 2, 413: 1, 421: 2, 430: 1, 434: 1, 460: 1, 461: 1, 720: 1,
         737: 1, 792: 2, 793: 1, 835: 1, 950: 1, 1052: 1, 1053: 1, 1262: 1, 1264: 1, 1273: 2, 1276: 2, 1278: 2,
         1284: 2, 1285: 1}
KEEP = {}                               # no line of the code says 72 for anything else
FIRST_CODE = 199                        # above it the file is its history, which stays as it is
W72 = re.compile(r'(?<!\w)(?<!\d[,.])72(?!\w|[,.]\d|-bit)')
L = s.split('\n')
if not (L[FIRST_CODE - 1].startswith('const { chromium }') and L[FIRST_CODE - 2].startswith('//')):
    sys.exit('make_test_v4b: line %d is not the first line of code' % FIRST_CODE)
for i, line in enumerate(L, start=1):
    n = len(W72.findall(line))
    if i < FIRST_CODE or not n:
        continue
    if i in LINES:
        if n != LINES[i]:
            sys.exit('make_test_v4b: line %d says 72 %d times, not %d' % (i, n, LINES[i]))
        line = W72.sub('71', line)
        if i in (1284, 1285):           # with the bonus: 73 files became 72 (changed after the count, which was 72)
            if line.count('73 files went on') != 1:
                sys.exit('make_test_v4b: line %d does not say "73 files went on" once' % i)
            line = line.replace('73 files went on', '72 files went on')
        L[i - 1] = line
    elif i in KEEP:
        if n != KEEP[i]:
            sys.exit('make_test_v4b: line %d (kept) says 72 %d times, not %d' % (i, n, KEEP[i]))
    else:
        sys.exit('make_test_v4b: line %d says 72 and is in neither list: %s' % (i, line.strip()[:120]))
for i in list(LINES) + list(KEEP):
    if not W72.search(s.split('\n')[i - 1]):
        sys.exit('make_test_v4b: line %d does not say 72' % i)
s = '\n'.join(L)


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v4b: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v4a.js -- drives PrimeLoader_v4a.html in Chromium', '// test_loader_v4b.js -- drives PrimeLoader_v4b.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4a.js PrimeLoader_v4a.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4b.js PrimeLoader_v4b.html PACK.zip\n', 'the usage')
rep('// in Volume III and in Sample 6: 72 programs, and the counts of that day (verify/round143/make_test_v4a.py)\n',
    '// in Volume III and in Sample 6: 72 programs, and the counts of that day (verify/round143/make_test_v4a.py)\n'
    '// v4b (28 Dec 2026, night, round 144): starter pack v57, without DisparityLab, which went back to the candidates:\n'
    '// 71 programs, Volume III with 23, Sample 6 with nine, and the counts of that day (verify/round144/make_test_v4b.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v4a' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v4b' &&", 'the version')
rep('/PrimeLoader_v4a\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4b\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v4a\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4b\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v4a, straight down the cable\\. /', '/^HP Prime Loader, v4b, straight down the cable\\. /', 'the details')

# ---- Volume III and its second Sample ----
rep("GROUPS[5].programs.join() === 'BenfordLab,DamagesLab,DisparityLab,DrugSampLab,ErrorRate,JuryLab,MetaLab,RiskLab,SurvLab,TTestLab' &&",
    "GROUPS[5].programs.join() === 'BenfordLab,DamagesLab,DrugSampLab,ErrorRate,JuryLab,MetaLab,RiskLab,SurvLab,TTestLab' &&", 'Sample 6, names')
rep('which hold every program once (27, 12, 24 and 9) and no chapter;', 'which hold every program once (27, 12, 23 and 9) and no chapter;', 'volumes, words')
rep("JSON.stringify([['I', 27], ['II', 12], ['III', 24], ['IV', 9]])", "JSON.stringify([['I', 27], ['II', 12], ['III', 23], ['IV', 9]])", 'volumes, numbers')
rep('and 10 (v4a: DamagesLab, DisparityLab and JuryLab joined the second);', 'and 9 (v4a: DamagesLab, DisparityLab and JuryLab joined the second; v4b: DisparityLab left it again);', 'Samples, words')
rep("=== JSON.stringify([12, 12, 10, 8]) &&", "=== JSON.stringify([12, 12, 9, 8]) &&", 'Samples, numbers')

# ---- the counts ----
rep("the 71 programs that travel by cable are 7,964,488 characters, which would be 252,944 reports of a G1 and 15,608 of a G2, and they can stand on a calculator under 589 names in all",
    "the 71 programs that travel by cable are 7,908,332 characters, which would be 251,160 reports of a G1 and 15,498 of a G2, and they can stand on a calculator under 585 names in all", 'counts, words')
rep("charsCable === 7964488 && reportsOf(namesCable, 55, 63) === 252944 && reportsOf(namesCable, 1015, 1023) === 15608 && ROOM === 589 &&",
    "charsCable === 7908332 && reportsOf(namesCable, 55, 63) === 251160 && reportsOf(namesCable, 1015, 1023) === 15498 && ROOM === 585 &&", 'counts, numbers')

io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
left = [l for l in s.split('\n') if 'v4a' in l and not l.lstrip().startswith('//')]
print('make_test_v4b: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'), '; lines of code that still say v4a:', len(left))
for l in left: print('   ', l.strip()[:200])
