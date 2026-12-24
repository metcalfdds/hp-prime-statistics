#!/usr/bin/env python3
"""make_test_v3x.py -- round 139 (23 Dec 2026): prime-loader/tests/test_loader_v3x.js from test_loader_v3w.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3x changes, and so what its test must expect:
  - the page's version: v3x (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - one more program, PhotoGramLab beta ver02: 65 programs where there were 64 (and 66 files with the bonus where
    there were 65), Volume III with 18 where it had 17, and Sample 5 with nine, PhotoGramLab among them;
  - the counts: 7,489,698 characters, 237,856 reports of a G1 and 14,672 of a G2, under 493 names.

The count of programs is typed into the test in many places, and "64" is also the size of a G1's report.  So the
count is changed line by line: LINES names each line of test_loader_v3w.js that says the count, with how often it
says it, and the run stops unless the line says "64" exactly that often.  The lines that say "64" for a report's
bytes are in KEEP, and the run stops unless every other line of code is in one list or the other.  No check is
dropped or loosened.

Run from the repository's top folder:  python3 verify/round139/make_test_v3x.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3w.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3x.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')

# ---- the count of programs, line by line (line numbers of test_loader_v3w.js) ----
LINES = {330: 1, 331: 2, 334: 1, 335: 1, 367: 1, 372: 2, 391: 2, 404: 1, 412: 2, 421: 1, 425: 1, 451: 1, 452: 1, 711: 1,
         728: 1, 783: 2, 784: 1, 826: 1, 941: 1, 1043: 1, 1044: 1, 1253: 1, 1255: 1, 1264: 2, 1267: 2, 1269: 2,
         1275: 2, 1276: 1}
KEEP = {288: 1, 838: 1, 1025: 1, 1038: 1, 1039: 1, 1046: 1, 1047: 2}      # a report's 64 bytes, and one old note
FIRST_CODE = 280                        # above it the file is its history, which stays as it is
W64 = re.compile(r'(?<!\w)(?<!\d[,.])64(?!\w|[,.]\d|-bit)')
L = s.split('\n')
for i, line in enumerate(L, start=1):
    n = len(W64.findall(line))
    if i < FIRST_CODE or not n:
        continue
    if i in LINES:
        if n != LINES[i]:
            sys.exit('make_test_v3x: line %d says 64 %d times, not %d' % (i, n, LINES[i]))
        if i in (1275, 1276):           # with the bonus: 65 files became 66
            if line.count('65 files went on') != 1:
                sys.exit('make_test_v3x: line %d does not say "65 files went on" once' % i)
            line = line.replace('65 files went on', '66 files went on')
        L[i - 1] = W64.sub('65', line)
    elif i in KEEP:
        if n != KEEP[i]:
            sys.exit('make_test_v3x: line %d (kept) says 64 %d times, not %d' % (i, n, KEEP[i]))
    else:
        sys.exit('make_test_v3x: line %d says 64 and is in neither list: %s' % (i, line.strip()[:120]))
for i in list(LINES) + list(KEEP):
    if not W64.search(s.split('\n')[i - 1]):
        sys.exit('make_test_v3x: line %d does not say 64' % i)
s = '\n'.join(L)


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3x: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3w.js -- drives PrimeLoader_v3w.html in Chromium', '// test_loader_v3x.js -- drives PrimeLoader_v3x.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3w.js PrimeLoader_v3w.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3x.js PrimeLoader_v3x.html PACK.zip\n', 'the usage')
rep('// counts of that day (verify/round138/make_test_v3w.py)\n',
    '// counts of that day (verify/round138/make_test_v3w.py)\n'
    '// v3x (23 Dec 2026, round 139): starter pack v53, which holds one more program, PhotoGramLab beta ver02, in Volume\n'
    '// III and in Sample 5: 65 programs, and the counts of that day (verify/round139/make_test_v3x.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3w' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3x' &&", 'the version')
rep('/PrimeLoader_v3w\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3x\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3w\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3x\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3w, straight down the cable\\. /', '/^HP Prime Loader, v3x, straight down the cable\\. /', 'the details')

# ---- Volume III and its first Sample ----
rep("GROUPS[4].programs.join() === 'DNAMixLR,GlassLab,IDLab,LineupLab,LRLab,NetLab,ProfileLab,TippettLab' &&",
    "GROUPS[4].programs.join() === 'DNAMixLR,GlassLab,IDLab,LineupLab,LRLab,NetLab,PhotoGramLab,ProfileLab,TippettLab' &&", 'Sample 5')
rep('which hold every program once (27, 12, 17 and 8) and no chapter;', 'which hold every program once (27, 12, 18 and 8) and no chapter;', 'volumes, words')
rep("JSON.stringify([['I', 27], ['II', 12], ['III', 17], ['IV', 8]])", "JSON.stringify([['I', 27], ['II', 12], ['III', 18], ['IV', 8]])", 'volumes, numbers')
rep('and (v3s) the rest of Volume III is two, of 8 and 7;', 'and (v3s) the rest of Volume III is two, of 9 (v3x: PhotoGramLab joined the first) and 7;', 'Samples 5 and 6, words')
rep("=== JSON.stringify([12, 8, 7, 7]) &&", "=== JSON.stringify([12, 9, 7, 7]) &&", 'Samples 5 and 6, numbers')

# ---- the counts ----
rep("the 65 programs that travel by cable are 7,345,219 characters, which would be 233,268 reports of a G1 and 14,389 of a G2, and they can stand on a calculator under 490 names in all",
    "the 65 programs that travel by cable are 7,489,698 characters, which would be 237,856 reports of a G1 and 14,672 of a G2, and they can stand on a calculator under 493 names in all", 'counts, words')
rep("charsCable === 7345219 && reportsOf(namesCable, 55, 63) === 233268 && reportsOf(namesCable, 1015, 1023) === 14389 && ROOM === 490 &&",
    "charsCable === 7489698 && reportsOf(namesCable, 55, 63) === 237856 && reportsOf(namesCable, 1015, 1023) === 14672 && ROOM === 493 &&", 'counts, numbers')

io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
left = [l for l in s.split('\n') if 'v3w' in l and not l.lstrip().startswith('//')]
print('make_test_v3x: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'), '; lines of code that still say v3w:', len(left))
for l in left: print('   ', l.strip()[:200])
