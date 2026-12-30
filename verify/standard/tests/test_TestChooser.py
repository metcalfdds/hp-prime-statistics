#!/usr/bin/env python3
"""test_TestChooser.py -- the four-point standard, TestChooser: every key, tap, cell and answer that the screens take.
The program has no number form and reads no list; its entries are a menu, keys and taps. The right answers are written here from
Glantz's table (scale by design) and from the wording of the twenty cases, not read from the program's own map."""
from kit_play import *
t = Tally(); M = Many('TestChooser')
UP, DN, LF, RT, ENT, ESC, PLUS, MINUS = K(2), K(12), K(7), K(8), K(30), K(4), K(50), K(45)
# the tests of Glantz's table, by scale (interval, nominal, ordinal, survival) and design (1 one sample ... 6 association)
W = [['One-sample t', 'Unpaired', 'One-way ANOVA', 'Paired t', 'Repeated-measures ANOVA', 'Pearson r'],
     ['One-proportion', 'Fisher', 'r x c', 'McNemar', "Cochran's Q", 'Relative risk'],
     ['One-sample Wilcoxon', 'Mann-Whitney', 'Kruskal-Wallis', 'Wilcoxon signed-rank', 'Friedman', 'Spearman'],
     ['One-sample survival', 'two groups', 'several groups', 'Before/after survival', 'Repeated survival', 'Cox']]
SC, DE = ['interval', 'nominal', 'ordinal', 'survival'], ['1 group vs a value', '2 independent groups', '3+ independent groups', 'before/after, same people', '3+ conditions, same people', 'association of 2 variables']
NODE0 = [(78, 65), (78, 125), (242, 65), (242, 125)]; NODE1 = [(78, 51), (78, 87), (78, 123), (242, 51), (242, 87), (242, 123)]
def clean(p): return not p.err and not p.overs
def det(s, a, d): return W[a][d] in s[0] and s[1] == SC[a] + '  |  ' + DE[d]
# ---- the guide: all 24 ends by taps, all 24 by arrow keys
bad = []
for a in range(4):
    for d in range(6):
        p = M.run([P(1), TAP(*NODE0[a]), TAP(*NODE1[d]), TAP(160, 175)])
        if not clean(p) or not det(p.scr, a, d) or W[a][d] not in p.G['TC_TEST']: bad.append((a, d, p.err, p.scr[:2]))
        q = M.run([P(1), LF, UP] + [DN] * (a % 2) + [RT] * (a // 2) + [ENT, LF, UP, UP] + [DN] * (d % 3) + [RT] * (d // 3) + [ENT, ENT])
        if not clean(q) or not det(q.scr, a, d): bad.append(('keys', a, d, q.err, q.scr[:2]))
t.ok('1 guide: each of 24 ends reached by taps and by keys is the test of Glantz\'s table', not bad, bad[:3] or '48 paths', 48)
p = M.run([P(1), UP, UP, LF, LF, DN, DN, DN, RT, RT, DN, ENT, UP, UP, UP, RT, RT, DN, DN, DN, DN, ENT, ENT])
t.ok('1 guide: arrows past every edge stay on the last box', clean(p) and det(p.scr, 3, 5), p.scr[:2], 14)
for d, w in ((0, 'Signed ranks?  Check symmetry first.'), (3, 'Signed ranks?  Check symmetry of the diffs.')):
    p = M.run([P(1), TAP(*NODE0[0]), TAP(*NODE1[d]), TAP(160, 175)]); t.ok('3 guide: %s sends nobody to signed ranks for skew alone (beta ver06; found by ChatGPT)' % W[0][d], clean(p) and any(w in x for x in p.scr) and not any('kewed' in x for x in p.scr), p.scr[-6:])
p = M.run([P(1), TAP(*NODE0[1]), TAP(*NODE1[1]), TAP(*NODE1[3]), TAP(160, 175)]); t.ok('2 guide: a second design tapped on the lit path replaces the first', det(p.scr, 1, 3), p.scr[:2])
p = M.run([P(1), TAP(*NODE0[1]), TAP(*NODE1[1]), RT]); t.ok('2 guide: an arrow on the lit path moves the answer with it', any("Cochran" in x for x in p.scr) and not any('Fisher' in x for x in p.scr) and "Cochran's Q-test" == p.G['TC_TEST'], p.G['TC_TEST'])
p = M.run([P(1), TAP(*NODE0[2]), TAP(*NODE1[0]), ESC, ESC, ESC, P(0)]); t.ok('1 guide: Esc goes up one level each time, then to the menu, then out', p.menusq and len(p.menusq) == 2 and not p.err, len(p.menusq))
p = M.run([P(1), TAP(*NODE0[2]), TAP(*NODE1[0]), TAP(160, 15), TAP(*NODE0[0]), TAP(*NODE1[0]), ENT]); t.ok('1 guide: the scale at the top is a way back; the new scale is used', det(p.scr, 0, 0), p.scr[:2])
# ---- the table: every cell on both of its pages, twice tapped and by Enter; its status line
CX = lambda c: 54 + 53 * c + 26
CY = lambda r: 40 + 35 * r + 17
bad = []
for off in (1, 0):
    for r in range(4):
        for c in range(5):
            d = c + off; go = [P(2)] + ([TAP(20, 20)] if off == 0 else [])
            p = M.run(go + [TAP(CX(c), CY(r))]); one = W[r][d] in ' '.join(p.scr[-4:]); a = clean(p)
            p = M.run(go + [TAP(CX(c), CY(r)), TAP(CX(c), CY(r))]); two = det(p.scr, r, d); a = a and clean(p)
            if not (a and one and two): bad.append((off, r, c, p.err, p.scr[:2]))
t.ok('1 table: 20 cells on each of 2 pages: one tap names the test, a second opens it', not bad, bad[:3] or '40 cells', 80)
p = M.run([P(2), LF, LF, LF, LF, UP, UP, ENT]); t.ok('1 table: Left past the first column ends at the one-sample column', det(p.scr, 0, 0), p.scr[:2], 6)
p = M.run([P(2)] + [RT] * 8 + [DN] * 6 + [ENT]); t.ok('1 table: Right and Down past the last cell end at Cox', det(p.scr, 3, 5), p.scr[:2], 14)
p = M.run([P(2), TAP(CX(1), CY(1)), TAP(20, 20), TAP(CX(1), CY(1))]); t.ok('2 table: after the corner key a tap at the same place selects the new cell, and does not open the old', 'Fisher' in ' '.join(p.scr) and not any(x == 'What:' for x in p.scr), p.scr[-2])
for key, nm in ((PLUS, 'row'), (MINUS, 'column')):
    p = M.run([P(2), key]); q = M.run([P(2), key, key]); r = M.run([P(2), key, RT])
    t.ok('2 table: the %s light\'s line goes when the light goes (same key, or an arrow)' % nm, ('row:' in p.scr[-2] or '2 independent groups' in p.scr[-2]) and 'Unpaired' in q.scr[-2] and 'One-way ANOVA' in r.scr[-2], [p.scr[-2], q.scr[-2], r.scr[-2]], 3)
bad = [r for r in range(4) if not M.run([P(2), TAP(20, CY(r))]).scr[-2].lower().startswith(['interval', 'nominal', 'ordinal', 'survival'][r])]
bad += [c for c in range(5) if [' ', '2 independent', '3+ independent', 'Before/after', '3+ conditions', 'Association'][c + 1] not in M.run([P(2), TAP(CX(c), 20)]).scr[-2]]
t.ok('1 table: each row name and column heading lights its own line', not bad, bad, 9)
# a grid of taps over every screen: no stop, nothing drawn off the screen
pts = [(x, y) for x in (0, 1, 53, 54, 106, 107, 160, 212, 265, 266, 318, 319) for y in (0, 3, 39, 40, 61, 62, 74, 75, 179, 180, 217, 218, 239)]
bad = []
for i in (1, 2, 3, 4):
    p = M.run([P(i)]); base = len(p.shots)
    for x, y in pts:
        p = M.run([P(i), TAP(x, y)] + ([P(0)] if y >= 218 else []))
        if (p.err and 'SCRIPT' not in p.err) or p.overs: bad.append((i, x, y, p.err, p.overs))
t.ok('1 taps at the edges and corners of all four parts: no stop, no text off the screen', not bad, bad[:2] or '%d taps' % (4 * len(pts)), 4 * len(pts))
bad = [i for i in (1, 2, 3, 4) if len(M.run([P(i), SOFT(4)]).shots) != 2 or M.run([P(i), SOFT(4)]).err]
t.ok('1 the blank fourth soft key does nothing on any part', not bad, bad, 4)
p = M.run([P(0)]); t.ok('1 Esc at the first menu ends the program with "no test looked at"', p.ret == 'TestChooser: no test looked at', p.ret)
# ---- the quiz: all 20 cases x all 20 cells. The key is written from the cases: (scale, design), then any second test, with why
KEY = {1: ((1, 3), (3, 3), 'skewed'), 2: ((2, 2), (2, 6), 'same 2x2'), 3: ((1, 4),), 4: ((3, 2),), 5: ((4, 2),), 6: ((1, 6),), 7: ((1, 2), (3, 2), 'skewed'), 8: ((2, 4),), 9: ((2, 3),), 10: ((3, 3),), 11: ((3, 4),),
       12: ((1, 5),), 13: ((3, 5),), 14: ((2, 5),), 15: ((3, 6),), 16: ((4, 3),), 17: ((4, 6),), 18: ((2, 6), (2, 2), 'same 2x2'), 19: ((1, 2),), 20: ((1, 4),)}
QX = lambda d: 54 + 53 * (d - 2) + 26
QY = lambda s: 62 + 29 * (s - 1) + 14
def first(case):
    def f(p): p.ns['f_TCQNEW'] = (lambda g=M.p.ns['f_TCQNEW_']: (g(), p.G['TCQORD'].remove(case), p.G['TCQORD'].insert(0, case), 0)[-1])
    return f
M.p.ns['f_TCQNEW_'] = M.p.ns['f_TCQNEW']; bad = []; two = []
for q, key in KEY.items():
    for s in range(1, 5):
        for d in range(2, 7):
            right = (s, d) in key[:2]; p = M.run([P(3), TAP(QX(d), QY(s))] + [ENT] * right, pre=first(q))
            ok = clean(p) and ((det(p.scr, s - 1, d - 1) and p.G['TCQRIGHT'] == 1) if right else (p.G['TCQRIGHT'] == 0 and p.has('Score = 0 of 1, case 1 of 20')))
            if not ok: bad.append((q, s, d, p.err, p.scr[:2]))
            if right: two.append((q, (s, d) == key[0], [x for x in p.shots[-1:] + []], p.shots))
M.p.ns['f_TCQNEW'] = M.p.ns['f_TCQNEW_']
t.ok('1 quiz: 20 cases x 20 cells: 24 answers right, 376 wrong, the right test\'s page opens', not bad and len(two) == 24, bad[:3] or len(two), 400)
# the green line of the second accepted test: the frame before the details page is caught in tcShow
fr = []; sh = M.p.ns['f_TCSHOW']; M.p.ns['f_TCSHOW'] = lambda: (sh(), fr.append([i[1] for i in visible(M.p.cur.get('G0', []))]), 0)[-1]
waits = True
for q in KEY:
    for n, cell in enumerate(KEY[q][:2]):
        fr.clear(); M.run([P(3), TAP(QX(cell[1]), QY(cell[0]))], pre=first(q)); s = [x for x in fr if any('Score = 1 of 1' in y for y in x)][-1]
        line = s[s.index(next(y for y in s if 'Score = 1' in y)) - 2]; says = s[s.index(next(y for y in s if 'Score = 1' in y)) - 1]; waits = waits and says == 'Right!  Tap the screen for its details.  Tap Back for the menu.' and len(M.p.scr if hasattr(M.p, 'scr') else [1]) > 0
        if n: t.ok('2 quiz case %d: the second accepted test is told why it is accepted' % q, 'Accepted too' in line and KEY[q][2] in line, line)
        elif 'Accepted' in line: t.ok('2 quiz case %d first answer' % q, False, line)
t.ok('2 quiz: after a right answer the reason stands until a key or a tap, and the page says so (beta ver06; it stood for 0.6 seconds)', waits)
M.p.ns['f_TCSHOW'] = sh; M.p.ns['f_TCQNEW'] = M.p.ns['f_TCQNEW_']
t.ok('3 quiz case 7 gives the reason for its first answer, and no longer says that only the t-test counts', 'BAC is measured' in M.p.ns['f_TCQ'](7)[6], M.p.ns['f_TCQ'](7)[6])
# wrong, then: the green cell opens the right test; Enter goes on; the score line
for sl, nm, want in ((5, 'Back', 'menu'), (6, 'Quit', 'end'), (1, 'Guide', 'guide'), (2, 'Table', 'table'), (3, 'Quiz', 'details'), (4, 'the empty key', 'details')):
    p = M.run([P(3), TAP(QX(4), QY(1)), TAP(53 * sl - 26, 230)], pre=first(3)); d_ = det(p.scr, 0, 3) or any(W[1][3] in x for x in p.scr[:1]); n_ = len(p.menusq or [])
    t.ok('2 quiz: after a right answer the soft key %s %s (beta ver07; every tap opened the details)' % (nm, {'menu': 'goes to the menu', 'end': 'ends the program', 'guide': 'opens the Guide', 'table': 'opens the Table', 'details': 'opens the details'}[want]), clean(p) and d_ == (want == 'details') and (want != 'menu' or n_ == 2) and (want == 'menu' or n_ == 1), (p.scr[:3], n_, p.err))
p = M.run([P(3), TAP(QX(4), QY(1)), ESC], pre=first(3)); t.ok('2 quiz: Back after a right answer goes to the menu, not to the details', clean(p) and p.G['TCQRIGHT'] == 1 and not det(p.scr, 0, 3), p.scr[:2])
p = M.run([P(3), TAP(QX(5), QY(4))], pre=first(3)); t.ok('2 quiz: a wrong answer shows its reason and keeps the score at 0 of 1', p.has('PAIRED') and p.has('Score = 0 of 1, case 1 of 20'), p.scr[-3:])
p = M.run([P(3), TAP(QX(5), QY(4)), TAP(QX(4), QY(1))], pre=first(3)); t.ok('1 quiz: a tap on the green cell opens the right test', det(p.scr, 0, 3), p.scr[:2])
p = M.run([P(3), TAP(QX(5), QY(4)), ENT], pre=first(3)); t.ok('2 quiz: the next case has no old reason and reads "case 2 of 20"', p.has('Score = 0 of 1, case 2 of 20') and not p.has('PAIRED'), p.scr[-2:])
p = M.run([P(3), TAP(QX(5), QY(4)), SOFT(2), SOFT(3)], pre=first(3)); t.ok('1 quiz: left for the table and back, the round goes on', p.has('Score = 0 of 1, case 2 of 20'), p.scr[-2:])
M.p.ns['f_TCQNEW'] = M.p.ns['f_TCQNEW_']
# whole rounds: k right answers; the end page
def rnd(k):
    ev = [P(3)]; M.p.rng.seed(k)
    M.run([P(3)]); M.p.rng.seed(k); order = None
    import random as _r
    M.run([P(3)], pre=lambda p: p.rng.seed(k)); order = list(M.p.G['TCQORD'])
    for i, q in enumerate(order):
        s, d = KEY[q][0]
        if i < k: ev += [TAP(QX(d), QY(s)), ENT, ESC]
        else: ev += [TAP(QX(5 if (s, d) != (4, 5) else 4), QY(4)), ENT]
    return ev, order
seen = set()
for k, w in ((0, 'Back to the Guide'), (1, 'Back to the Guide'), (13, 'Back to the Guide'), (14, 'Good.'), (17, 'Good.'), (18, 'Excellent'), (20, 'Excellent')):
    ev, order = rnd(k); p = M.run(ev, pre=lambda p: p.rng.seed(k)); seen.add(tuple(order))
    t.ok('1 quiz: a round with %d right ends with that number and its word' % k, clean(p) and sorted(order) == list(range(1, 21)) and p.has('Right test picked: %d of 20 cases.' % k) and p.has(w) and p.has('14'if k < 18 else '18'), p.scr[1:3] or p.err, 20)
t.ok('1 quiz: seven rounds, seven orders, each with every case once', len(seen) == 7)
p = M.run(ev + [ENT], pre=lambda p: p.rng.seed(20)); t.ok('2 quiz: a new round starts at "Score = 0 of 0, case 1 of 20"', p.has('Score = 0 of 0, case 1 of 20'), p.scr[-2:])
for v in (0.0, 0.9999999999):
    M.p.rng.random = lambda v=v: v; p = M.run([P(3)]); t.ok('1 quiz: the random number at its end (%s) still gives every case once' % v, sorted(p.G['TCQORD']) == list(range(1, 21)) and not p.err)
del M.p.rng.random
# ---- help and the details: the rules that the program goes by are said
p = M.run([P(4)]); q = M.run([P(4), ENT]); r = M.run([P(4), ENT, LF]); u = M.run([P(4), ENT, ENT, P(0)])
t.ok('1 help: forward, back, and out to the menu', p.has('help 1/2') and q.has('help 2/2') and r.has('help 1/2') and len(u.menusq) == 2, '', 4)
t.ok('3 help 1 calls the limits rules of thumb; help 2 gives the marks and the second answers', p.has('rules of thumb') and q.has('18 right = excellent, 14 = good') and q.has('Four of the 20 cases accept a second test'))
D = {i: M.p.ns['f_TCDETAIL'](i) for i in range(1, 25)}
t.ok('3 the limits on the pages have their size and source', "≥ 5 (Cochran's rule)" in D[6][1] and "Cochran's rule: expected < 5 in ≤ 20% of cells; none < 1." == D[7][1] and '≥ 10, so z is close' in D[22][1])
t.ok('2 every line of the 24 pages, the checks and the quiz fits its place', all(tw(x, 1) <= 296 for d in D.values() for x in d) and all(tw(M.p.ns['f_TCCHECK'](i), 1) <= 296 for i in D) and all(tw(x, 1) <= 312 for i in range(1, 21) for x in M.p.ns['f_TCQ'](i)[3:]))
# McNemar's formula as printed, by hand: b 5, c 14: (|5-14| - 1)^2/(5 + 14) = 64/19 = 3.3684 (R mcnemar.test 3.3684)
t.ok("2 McNemar's formula on the page gives R's 3.3684 for b 5, c 14", '(|b-c| - 1)²/(b+c)' in D[8][1] and abs((abs(5 - 14) - 1) ** 2 / (5 + 14) - 3.3684) < 5e-5)
# every program named on a page is in the repository
nm = set(re.findall(r'TTestLabG|AnovaLab|EpiStats|ChiTable|RankLab|SurvLab|TrendTest|NormExplorer', ' '.join(sum(D.values(), []) + [M.p.ns['f_TCCHECK'](i) for i in D])))
t.ok('2 the %d programs that the pages name exist' % len(nm), len(nm) == 8 and all(glob.glob(os.path.join(REPO, 'programs', n + '_beta_ver*.txt')) for n in nm), sorted(nm))
t.end()
