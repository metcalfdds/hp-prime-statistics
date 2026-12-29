#!/usr/bin/env python3
"""make_test_v4a.py -- round 143 (28 Dec 2026): prime-loader/tests/test_loader_v4a.js from test_loader_v3z.js, by exact
replacements, each old text found exactly as often as this script says.

What the page v4a changes, and so what its test must expect:
  - the page's version: v4a (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - seven more programs: 72 programs where there were 65 (and 73 files with the bonus where there were 66), Volume III
    with 24 where it had 18, Volume IV with 9 where it had 8, Sample 5 with twelve, Sample 6 with ten and Sample 9
    with eight;
  - the counts: 7,964,488 characters, 252,944 reports of a G1 and 15,608 of a G2, under 589 names.

The count of programs is typed into the test in many places.  So the count is changed line by line: LINES names each
line of test_loader_v3z.js that says the count, with how often it says it, and the run stops unless the line says
"65" exactly that often, and stops at any other line of code that says "65".  No check is dropped or loosened.

Run from the repository's top folder:  python3 verify/round143/make_test_v4a.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3z.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v4a.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s                      # git may check text files out with CRLF (core.autocrlf)
s = s.replace('\r\n', '\n')

# ---- the count of programs, line by line (line numbers of test_loader_v3z.js) ----
LINES = {336: 1, 337: 2, 340: 1, 341: 1, 373: 1, 378: 2, 397: 2, 410: 1, 418: 2, 427: 1, 431: 1, 457: 1, 458: 1, 717: 1,
         734: 1, 789: 2, 790: 1, 832: 1, 947: 1, 1049: 1, 1050: 1, 1259: 1, 1261: 1, 1270: 2, 1273: 2, 1275: 2,
         1281: 2, 1282: 1}
KEEP = {}                               # no line of the code says 65 for anything else
FIRST_CODE = 196                        # above it the file is its history, which stays as it is
W65 = re.compile(r'(?<!\w)(?<!\d[,.])65(?!\w|[,.]\d|-bit)')
L = s.split('\n')
if not (L[FIRST_CODE - 1].startswith('const { chromium }') and L[FIRST_CODE - 2].startswith('//')):
    sys.exit('make_test_v4a: line %d is not the first line of code' % FIRST_CODE)
for i, line in enumerate(L, start=1):
    n = len(W65.findall(line))
    if i < FIRST_CODE or not n:
        continue
    if i in LINES:
        if n != LINES[i]:
            sys.exit('make_test_v4a: line %d says 65 %d times, not %d' % (i, n, LINES[i]))
        if i in (1281, 1282):           # with the bonus: 66 files became 73
            if line.count('66 files went on') != 1:
                sys.exit('make_test_v4a: line %d does not say "66 files went on" once' % i)
            line = line.replace('66 files went on', '73 files went on')
        L[i - 1] = W65.sub('72', line)
    elif i in KEEP:
        if n != KEEP[i]:
            sys.exit('make_test_v4a: line %d (kept) says 65 %d times, not %d' % (i, n, KEEP[i]))
    else:
        sys.exit('make_test_v4a: line %d says 65 and is in neither list: %s' % (i, line.strip()[:120]))
for i in list(LINES) + list(KEEP):
    if not W65.search(s.split('\n')[i - 1]):
        sys.exit('make_test_v4a: line %d does not say 65' % i)
s = '\n'.join(L)


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v4a: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3z.js -- drives PrimeLoader_v3z.html in Chromium', '// test_loader_v4a.js -- drives PrimeLoader_v4a.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3z.js PrimeLoader_v3z.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v4a.js PrimeLoader_v4a.html PACK.zip\n', 'the usage')
rep('// and the counts of that day (verify/round142/make_test_v3z.py)\n',
    '// and the counts of that day (verify/round142/make_test_v3z.py)\n'
    '// v4a (28 Dec 2026, round 143): starter pack v56, which holds seven more programs: BetaDistLab in Volume IV and in\n'
    '// Sample 9; BloodLab, EyewitnessLab and MatchLab in Volume III and in Sample 5; DamagesLab, DisparityLab and JuryLab\n'
    '// in Volume III and in Sample 6: 72 programs, and the counts of that day (verify/round143/make_test_v4a.py)\n', 'the note')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3z' &&", "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v4a' &&", 'the version')
rep('/PrimeLoader_v3z\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v4a\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3z\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v4a\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3z, straight down the cable\\. /', '/^HP Prime Loader, v4a, straight down the cable\\. /', 'the details')

# ---- Volumes III and IV and their Samples ----
rep("GROUPS[4].programs.join() === 'DNAMixLR,GlassLab,IDLab,LineupLab,LRLab,NetLab,PhotoGramLab,ProfileLab,TippettLab' && "
    "GROUPS[5].programs.join() === 'BenfordLab,DrugSampLab,ErrorRate,MetaLab,RiskLab,SurvLab,TTestLab' &&",
    "GROUPS[4].programs.join() === 'BloodLab,DNAMixLR,EyewitnessLab,GlassLab,IDLab,LineupLab,LRLab,MatchLab,NetLab,PhotoGramLab,ProfileLab,TippettLab' && "
    "GROUPS[5].programs.join() === 'BenfordLab,DamagesLab,DisparityLab,DrugSampLab,ErrorRate,JuryLab,MetaLab,RiskLab,SurvLab,TTestLab' &&", 'Samples 5 and 6, names')
rep('which hold every program once (27, 12, 18 and 8) and no chapter;', 'which hold every program once (27, 12, 24 and 9) and no chapter;', 'volumes, words')
rep("JSON.stringify([['I', 27], ['II', 12], ['III', 18], ['IV', 8]])", "JSON.stringify([['I', 27], ['II', 12], ['III', 24], ['IV', 9]])", 'volumes, numbers')
rep('(v3h) the rest of Volumes II and IV is one Sample each, of 12 and 7 programs, and (v3s) the rest of Volume III is two, of 9 (v3x: PhotoGramLab joined the first) and 7;',
    '(v3h) the rest of Volumes II and IV is one Sample each, of 12 and 8 programs (v4a: BetaDistLab joined Volume IV\\\'s), and (v3s) the rest of Volume III is two, of 12 (v3x: PhotoGramLab joined the first; v4a: BloodLab, EyewitnessLab and MatchLab too) and 10 (v4a: DamagesLab, DisparityLab and JuryLab joined the second);',
    'Samples, words')
rep("=== JSON.stringify([12, 9, 7, 7]) &&", "=== JSON.stringify([12, 12, 10, 8]) &&", 'Samples, numbers')

# ---- the counts ----
rep("the 72 programs that travel by cable are 7,522,801 characters, which would be 238,912 reports of a G1 and 14,742 of a G2, and they can stand on a calculator under 561 names in all",
    "the 72 programs that travel by cable are 7,964,488 characters, which would be 252,944 reports of a G1 and 15,608 of a G2, and they can stand on a calculator under 589 names in all", 'counts, words')
rep("charsCable === 7522801 && reportsOf(namesCable, 55, 63) === 238912 && reportsOf(namesCable, 1015, 1023) === 14742 && ROOM === 561 &&",
    "charsCable === 7964488 && reportsOf(namesCable, 55, 63) === 252944 && reportsOf(namesCable, 1015, 1023) === 15608 && ROOM === 589 &&", 'counts, numbers')

io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
left = [l for l in s.split('\n') if 'v3z' in l and not l.lstrip().startswith('//')]
print('make_test_v4a: wrote', os.path.relpath(DST, ROOT).replace(os.sep, '/'), '; lines of code that still say v3z:', len(left))
for l in left: print('   ', l.strip()[:200])
