#!/usr/bin/env python3
"""make_betadistlab_ver02.py -- BetaDistLab beta ver02 from beta ver01, with ChatGPT's approved wording and the same math (25 Dec 2026).

approved_wording.txt is the wording of ChatGPT's entry of 24 December 2026 in the shared log ("BetaDistLab, Approved Screen and Help Wording"),
as a table: the line of beta ver01 that a text belongs to, a tab, and the text.  Braces mark a number that the program puts in.  This script
puts each text into that line and changes nothing else on it.  A line that does not read as it did in beta ver01 stops the build.

    python3 verify/betadistlab_ver02/make_betadistlab_ver02.py            writes candidates/BetaDistLab_beta_ver02.txt
    python3 verify/betadistlab_ver02/make_betadistlab_ver02.py --check    compares it with the file that is there
"""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OLD = os.path.join(REPO, 'verify', 'round140', 'BetaDistLab_beta_ver01.txt'); OUT = os.path.join(REPO, 'candidates', 'BetaDistLab_beta_ver02.txt')
if not os.path.exists(OUT) and os.path.exists(os.path.join(REPO, 'programs', 'BetaDistLab_beta_ver02.txt')): OUT = os.path.join(REPO, 'programs', 'BetaDistLab_beta_ver02.txt')   # round 143
L = [''] + io.open(OLD, encoding='utf-8').read().split('\n')          # L[n] is line n of beta ver01
T, FORM, USED = {}, [], set()
for l in io.open(os.path.join(HERE, 'approved_wording.txt'), encoding='utf-8'):
    l = l.rstrip('\n')
    if not l or l[0] == '#': continue
    a, b = l.split('\t', 1)
    if a == 'form': FORM.append(b.split('\t'))
    else: T.setdefault(int(a), []).append(b)
SYM = {'≤': 'bdLe', '≥': 'bdGe', '−': 'bdMn', '×': 'bdTi'}


def E(n, k=0, /, **v):
    """the approved text k of line n as a PPL expression: its signs by their variables, its braces by the program's own numbers"""
    t = T[n][k]; USED.add((n, k)); parts = []
    for p in re.split(r'(\{\w+\}|[≤≥−×])', t):
        if not p: continue
        if p in SYM: parts.append(SYM[p])
        elif p[0] == '{' and p[-1] == '}': parts.append(v[p[1:-1]])
        else:
            assert '"' not in p and p.isascii(), (n, p); parts.append('"' + p + '"')
    return ' + '.join(parts)


def put(n, old, new):
    """line n of beta ver01: old, which must stand there exactly once, becomes new"""
    assert L[n].count(old) == 1, 'line %d does not read as it did: %r' % (n, L[n]); L[n] = L[n].replace(old, new)


def arg(n, new, head):
    """the first argument of the call `head` on line n, up to its last comma-separated numbers, becomes new"""
    m = re.match(r'(\s*(?:RETURN )?' + re.escape(head) + r'\()(.*?)((?:, [^,"()]+)*\);.*)$', L[n]); assert m and '"' in m[2], (n, L[n]); L[n] = m[1] + new + m[3]


F = lambda x: 'bdFs(%s)' % x
# ---- the opening page; the two lines of the project's warning are new, so the lines above them stand a little closer together
for n, y in zip(range(2030, 2039), (34, 52, 65, 83, 96, 114, 127, 145, 158)):
    m = re.match(r'  TEXTOUT_P\("[^"]*", G1, 14, (\d+), 1, (\w+), 292\);$', L[n]); L[n] = '  TEXTOUT_P(%s, G1, 14, %d, 1, %s, 292);' % (E(n), y, m[2])
WARN = ('Teaching aid only. Not validated for clinical,', 'forensic or legal use.')
L[2038] += ''.join('\n  TEXTOUT_P("%s", G1, 14, %d, 1, bdRED, 292);' % (w, y) for w, y in zip(WARN, (176, 189)))
put(2039, '"Any key or tap to begin", G1, 14, 205, 2', E(2039) + ', G1, 14, 210, 2'); put(2029, 'beta ver01', 'beta ver02')
# ---- the main page
arg(859, E(859), 'bdBusy'); arg(904, E(904, count='bdOf(bdOut())'), 'bdSay')
L[905] = '  drM := ' + E(905, a='bdSh(bdPa)', b='bdSh(bdPb)') + ';'
for n, o in ((910, '; it climbs at both ends.'), (913, '; below 1, so it climbs at an end.'), (915, '; all of it is on the scale.')): T[n][0] = ' ' + T[n][0]; put(n, '"' + o + '"', E(n))
arg(922, E(922), 'bdSay'); put(944, '"The cutoff is at the end of the scale."', E(944))
for n, o in ((975, 'GRE verbal 1975-76'), (979, 'GRE quantitative 1975-76'), (983, 'GRE combined (r = 0.55 assumed)'), (987, 'An IQ test, 40 to 160'), (991, 'A made-up quiz'), (1029, 'Your numbers')): put(n, '"' + o + '"', E(n))
put(906, 'the line shows them, so that it never says', 'the line shows them, so that it never speaks'); put(907, '"below 1" beside a 1.000.  With both below 1 the shorter words', 'of a rise at an end beside a 1.000.  The words are short enough to')
put(908, 'leave room for the decimals of two very small numbers.', 'leave room for the decimals of two very small numbers.')
# ---- the forms: titles, labels and hints
T[1004] = ['Score Scale and Cutoff']; T[1273] = ['Number-Correct Scores']; T[1449] = ['Normal Model and Score Limits']      # the entry gives the titles in a sentence
i = 0
for n, o, k in ((1004, 'The scale and the scores', 5), (1273, 'Number-correct scores', 4), (1449, "The model and the test's limits", 4)):
    put(n, '"' + o + '"', E(n)); f = FORM[i:i + k]; i += k
    assert L[n + 1].strip() == '{' + ', '.join('"%s"' % a for a, b in f) + '},', L[n + 1]                                     # the labels stay as they are
    L[n + 2] = '    {' + ', '.join('"%s"' % b for a, b in f) + '});'
assert i == len(FORM)
# ---- the refusals
MIN = 'bdF(-99999, 0)'
M = {1012: E(1012, minScore=MIN), 1017: E(1017, low=F('ezA(1)'), high=F('ezA(2)')), 1022: E(1022, low=F('ezB(1)'), high=F('ezB(2)')), 1026: E(1026, low=F('ezL'), high=F('ezU')),
     1280: E(1280), 1284: E(1284, low=F('nsN/100'), high=F('99*nsN/100')), 1289: E(1289, low=F('nsL(1)'), high=F('nsL(2)'), binSD='bdF((nsM*(1 - nsM/nsN))^0.5, 2)'), 1293: E(1293, n='bdF(nsN, 0)'),
     1456: E(1456, minMean='bdF(-9999, 0)'), 1460: E(1460), 1465: E(1465, low=F('zsL(1)'), high=F('zsL(2)')), 1469: E(1469, halfSD=F('zsS/2')),
     1631: E(1631, scores='rdA', rows='bdF(SIZE(rdV), 0)', counts='rdB'), 1635: E(1635, scores='rdA', rows='bdF(SIZE(rdV), 0)', counts='rdB', freqRows='bdF(SIZE(rdW), 0)'),
     1647: E(1647, low=F('bdLo'), high=F('bdHi'), scores='rdA'), 1658: E(1658, counts='rdB'), 1663: E(1663)}
for n, e in M.items(): assert re.match(r'    bdMsg\(.*\);$', L[n]), L[n]; L[n] = '    bdMsg(' + e + ');'
# ---- the menus
put(1040, '"Which scores?", {"GRE verbal, 1975-76", "GRE quantitative, 1975-76", "GRE combined, r = 0.55 assumed",', E(1040) + ', {' + ', '.join(E(1040, k) for k in (1, 2, 3)) + ',')
put(1041, '"An IQ test, 40 to 160", "A made-up quiz, 0 to 20", "Your own numbers"', ', '.join(E(1041, k) for k in (0, 1, 2)))
put(1679, '"Whose scores?", {"A made-up quiz of 30 students", "Your lists D1 and D2", "Your lists C1 and C2"}', E(1679) + ', {' + ', '.join(E(1679, k) for k in (1, 2, 3)) + '}')
put(1984, '"BetaDistLab", {"Percentiles", "Number-correct scores", "Floor and ceiling", "Your own scores"', E(1984) + ', {' + ', '.join(E(1984, k) for k in (1, 2, 3, 4)))
put(1985, '"The math, step by step", "Help", "Quit"', ', '.join(E(1985, k) for k in (0, 1, 2)))
# ---- percentiles, Math
arg(1065, E(1065), 'bdBusy'); arg(1078, E(1078), 'bdPage')
for n in (1079, 1097, 1098, 1100, 1101): arg(n, E(n), 'bdLn')
for n in (1080, 1081): assert E(n) in L[n], L[n]
put(1103, 'bdTtl + ": model estimates, not norms."', E(1103, title='bdTtl')); arg(1104, E(1104), 'bdPgEnd')
arg(1164, E(1164), 'bdPage')
V = {1165: dict(L=F('bdLo'), U=F('bdHi'), range=F('maR')), 1166: dict(mean=F('bdMu'), above=F('maA')), 1167: dict(below=F('maB'), sd=F('bdSd')), 1174: {}, 1175: dict(checkMean=F('bdLo + maR*maI/(maI + maJ)')), 1176: dict(checkSD=F('maS')), 1177: {}, 1179: {}, 1181: {}, 1183: {}}
for n, v in V.items(): m = re.match(r'(\s*)bdLn\(.*, (\d+), (\w+)\);$', L[n]); L[n] = m[1] + 'bdLn(' + E(n, **v) + ', ' + m[2] + ', ' + m[3] + ');'
arg(1185, E(1185), 'bdPgEnd')
# ---- number-correct scores
put(1206, '"Number right: " + bdF(bdNI, 0) + " questions, mean " + bdFs(bdNM) + ", SD " + bdFs(bdNS)', E(1206, n='bdF(bdNI, 0)', mean=F('bdNM'), sd=F('bdNS')))
put(1253, '"Binomial: every student has the same p, " + bdFd(bdNM/bdNI, 4) + "."', E(1253, p='bdFd(bdNM/bdNI, 4)'))
put(1254, '"Beta-binomial: p differs by student, as Beta(" + bdSh(bdNA) + ", " + bdSh(bdNB) + ")."', E(1254, a='bdSh(bdNA)', b='bdSh(bdNB)'))
arg(1259, E(1259), 'bdSay'); arg(1261, E(1261), 'bdSay'); put(1926, '"The cutoff is at the last question."', E(1926)); put(1929, '"The cutoff is at 0."', E(1929))
# ---- floor and ceiling
put(1337, '"Floor and ceiling: a normal model, mean " + bdFs(bdZM) + ", SD " + bdFs(bdZS)', E(1337, mean=F('bdZM'), sd=F('bdZS')))
for n, o in ((1379, 'mean'), (1381, 'scores past a limit'), (1387, 'are all kept'), (1393, 'count as the limit'), (1399, 'are left out'), (1432, 'The limits stay at least half an SD apart.'), (1436, 'The limits are 4.5 SDs from the mean, the edge of the picture.')): put(n, '"' + o + '"', E(n))
put(1400, '"Floor " + bdFs(bdZF) + ": the model puts " + bdPc(bdZR(1)) + " below it."', E(1400, percent='bdPc(bdZR(1))', floor=F('bdZF')))
put(1401, '"Ceiling " + bdFs(bdZC) + ": the model puts " + bdPc(bdZR(2)) + " above it."', E(1401, percent='bdPc(bdZR(2))', ceiling=F('bdZC'))); arg(1405, E(1405), 'bdSay')
# ---- your own scores
arg(1554, E(1554), 'bdBusy'); put(1694, '"Mean " + bdF(bdDS(2), 2) + ", SD " + bdF(bdDS(3), 2) + "; scale " + bdFs(bdDL) + " to " + bdFs(bdDU)', E(1694, mean='bdF(bdDS(2), 2)', sd='bdF(bdDS(3), 2)', L=F('bdDL'), U=F('bdDU')))
put(1695, '"largest gap"', E(1695))
for n in (1706, 1708, 1709, 1710): arg(n, E(n), 'bdSay')
# ---- the eleven help pages: each text in the place of the one that stood on its line
for n in range(1725, 1890):
    m = re.match(r'(    bdPage\(hgT \+ )"[^"]*"(, .*)$', L[n])
    if m: L[n] = m[1] + E(n) + m[2]; continue
    m = re.match(r'(    bdLn\()".*(, \d+, \w+\);)$', L[n])
    if m: L[n] = m[1] + E(n, minScore=MIN) + m[2]
# Help 11 says what has been checked.  ChatGPT's entry: "Update Help 11 only as evidence changes."  On 25 December 2026 this version was
# checked against SciPy and run on the Virtual Calculator too, so the sentence names both versions.
put(1887, '"In December 2026, version 01 was checked against SciPy"', '"In December 2026, versions 01 and 02 were checked against"'); put(1888, '"on a PC and run on the HP Prime Virtual Calculator."', '"SciPy on a PC and run on the HP Prime Virtual Calculator."')
arg(1890, E(1890), 'bdPgEnd'); put(1892, 'bdF(hgI, 0) + "/11, tap or key = next page, Esc = back"', E(1892, page='bdF(hgI, 0)'))
# ---- the line that the program returns
put(2081, '"BetaDistLab: at or below " + bdFs(bdCt) + ", normal " + bdPr(BD_VALS(3)) + ", beta " + bdPr(BD_VALS(4)) + "; see BD_VALS"', E(2081, cutoff=F('bdCt'), normal='bdPr(BD_VALS(3))', beta='bdPr(BD_VALS(4))'))
# ---- the header: the label, the change note, and what changed
put(4, 'beta ver01', 'beta ver02'); put(28, 'BetaDistLab_beta_ver01_CHANGES.md; it has not run on', 'BetaDistLab_beta_ver02_CHANGES.md; it has not run on')
n = next(k for k, l in enumerate(L) if l == '// beta ver01 (24 Dec 2026): first version.  Roger, 24 Dec 2026: "Yes",')
L[n] = '''// beta ver02 (25 Dec 2026): the same math in ChatGPT's words, which Roger
//   approved: the opening page, the pages, the forms, the messages and
//   all 11 Help pages.  New on the opening page is the warning that every
//   program carries.  Roger, 25 Dec 2026: "we gotta do the BetaDistLab".
''' + L[n]
left = [(a, k, T[a][k]) for a in T for k in range(len(T[a])) if (a, k) not in USED]; assert not left, left
S = '\n'.join(L[1:])
if '--check' in sys.argv:
    same = io.open(OUT, encoding='utf-8').read() == S; print(os.path.relpath(OUT, REPO).replace(os.sep, '/'), 'is what this script makes' if same else 'DIFFERS from what this script makes'); sys.exit(not same)
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(S); print('wrote', os.path.relpath(OUT, REPO), len(S), 'characters;', len(USED), 'approved texts in place')
