"""test_RankLab.py -- round 105: RankLab beta ver03 against beta ver02, one check for each fault that was fixed.  (Since round 107 the new file is beta ver04.)"""
import re
from sess5 import *
from itertools import permutations
V = old('programs/RankLab_beta_ver02.txt'); N = new('programs/RankLab_beta_ver13.txt')
class S(S):
    "the keys that the ranking reads for Esc do not take the events of the session; late = an Enter left over when a message closes"
    late = False; hold = False
    def __init__(s, *a, **k): super().__init__(*a, **k); s.left = []; s.wk = 0
    def enter(s, n):
        if n == 'rk_Compute': s.hold = True
        if n in ('rk_Draw', 'rk_Open', 'rk_WaitAny'): s.hold = False
        super().enter(n)
    def poll(s, k):
        if k == 'key' and s.left: return ('key', s.left.pop())
        return None if s.hold else super().poll(k)
    def b_MSGBOX(s, *a):
        if s.late and s.said is not None and len(s.said) < 3: s.left = [30]
        s.hold = False; return super().b_MSGBOX(*a)
    def b_TEXTOUT_P(s, t, *a):
        s.wk += t == 'Working ...'; return super().b_TEXTOUT_P(t, *a)
def go(f, ev, late=False, **k): s = S(f, ev, **k); s.late = late; return s.go()
W = [K(20)]; UP, DN, LF, RT, X, ENT = K(2), K(12), K(7), K(8), K(4), K(30); Q = [X, P(0)]
pre = lambda n: [P('Load a preset'), P(n)]
def shot(p, i): return [q for q in p.scr[i]]
print('1. Spearman with ties in x and in y: the Null page')
D = {'D1': [1, 1, 1, 2, 3, 9], 'D2': [1, 1, 2, 1, 5, 7]}; dt = lambda d: (lambda s: s.H.update(d))
def rk(l): return [sum(z < v for z in l) + (sum(z == v for z in l) + 1) / 2 for v in l]
def rs(a, b_): ma = sum(a) / len(a); mb = sum(b_) / len(b_); return sum((x - ma) * (y - mb) for x, y in zip(a, b_)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b_)) ** .5
def null(d):
    a, b_ = rk(d['D1']), rk(d['D2']); o = rs(a, b_); l = [rs(a, q) for q in permutations(b_)]; m = len(l); return o, sum(z <= o + 1e-9 for z in l) / m, sum(z >= o - 1e-9 for z in l) / m
def mag(p):
    "the proportion of the null that the page colors magenta"
    q = p.ns; n = p.G['RKNULL']; return sum(n[i] for i in range(len(n)) if n[i] and q['f_RK_INTAIL'](p.G['RKNLO'] + i * p.G['RKNST'])) / p.G['RKNDEN']
ev = W + [P('Use my data'), P('Correlation'), SK(3)] + Q; o, n = go(V, ev, pre=dt(D)), go(N, ev, pre=dt(D)); o_, lo, up = null(D); pan = lambda p: [t for t in pg(p, -2) if 'magenta' in t or 'exact p' in t]
O('p on the page; the magenta bars hold', (pan(o), round(mag(o), 4))); T('all 720 orders in Python: twice the smaller tail is 0.1500, and the bars hold half of it', round(2 * min(lo, up), 4) == .15 and abs(mag(n) - min(lo, up)) < 1e-9 and 'p = 0.1500' in pan(n)[0], (round(mag(n), 4), pan(n)[0])); T('the page says so', pan(n)[1] == 'magenta = the smaller tail; two-sided p = twice it', pan(n)[1])
r = random.Random(8); bad = []; sym = 0
for k in range(60):
    m = r.randint(4, 6); d = {'D1': [r.randint(1, 4) for _ in range(m)], 'D2': [r.randint(1, 4) if k % 3 else i * 2 + 1 for i in range(m)]}; r.shuffle(d['D2'])
    if len(set(d['D1'])) < 2 or len(set(d['D2'])) < 2: continue
    n = go(N, ev, pre=dt(d))
    if n.err or not n.G['RKNOK']: assert n.err is None, n.err; continue
    _, lo, up = null(d); pv = min(1, 2 * min(lo, up)); tw = 'twice it' in str(pan(n)); sym += not tw
    if abs(n.G['RKPE'] - pv) > 1e-9 or abs((2 if tw else 1) * mag(n) - pv) > 1e-9 and pv < 1: bad.append((d, pv, mag(n), tw))
T('60 random small tables (%d with ties in one list or none): the bars and the sentence give the p' % sym, not bad and sym > 5, bad[:1] or '')
print('2. the runs test\'s ratio')
ev = W + pre('Draft 1970: runs') + Q; o, n = go(V, ev), go(N, ev); g = lambda p: [t for q in p.pages for t in q[1] if 'Runs / mean' in t or 'no evidence' in t][:2]
O('draft 1970', g(o)); T('no pattern is claimed', g(n) == ['Runs / mean = 0.93 (below 1: fewer runs than expected)', g(o)[1]], g(n)); T('it fits', not widths(n), widths(n) or '')
d = {'D1': [1, 2, 1, 2, 1, 2, 2, 1, 2, 1]}; n = go(N, W + [P('Use my data'), P('Runs')] + Q, pre=dt(d)); T('above 1', any('above 1: more runs than expected' in t for t in n.all()))
print('3. an Enter left over from a message')
ev = W + pre('Mock jury') + [K(45), P(0), X, P(0)]; o = go(V, ev, late=True); ev2 = W + pre('Mock jury') + [K(45), X, P(0)]; n = go(N, ev2, late=True); mn = lambda p: [t for t, _ in p.menus2 if t.startswith('Kruskal')]
O('menus that opened by themselves', mn(o)); T('none', mn(n) == [] and n.err is None and len(n.said) == 1 and n.ended, n.err)
print('4. and 6. the strip\'s words'); ev = W + [P('Wilcoxon'), SK(2)] + Q; o, n = go(V, ev), go(N, ev); ev1 = W + [P('Sign test'), SK(2)] + Q; o1, n1 = go(V, ev1), go(N, ev1); c = lambda p: [t for t in pg(p, -2) if 'midrank' in t]
O('caption', c(o)); T('it says that some are left out', c(n)[:1] == ['midrank above a value where there is room; orange mark = tied'] and not widths(n), c(n)); O('the sign test\'s title', pg(o1, -2)[0]); T('"the differences"', pg(n1, -2)[0] == 'Sign test: the differences' and pg(n, -2)[0] == pg(o, -2)[0], pg(n1, -2)[0])
print('5. a key that does nothing on the Rossi strip')
ev = W + pre('Rossi') + [SK(2), K(20), K(20), XY(2, 2), RT, XY(200, 140), SK(6), SK(3), SK(3)] + Q; o, n = go(V, ev), go(N, ev); c = lambda p: [round(z[2] * G1, 2) for z in p.pages if z[0] and z[0][0] in ('key', 'tap')]
O('seconds: strip, dead key, dead key, dead tap, Right, tap on a dot', c(o)[2:8]); T('only the strip, Right and the tap on a dot draw', all(z < .3 for z in c(n)[3:6]) and c(n)[2] > 1 and c(n)[6] > 1, c(n)[2:8]); T('"Working ..." before each drawing of the strip', n.wk == 4 and o.wk == 0, n.wk)
# the standard's step gave the axis numbers more room and wrote "range 1 to 15" for "range 1-15": these two are set aside
same = lambda i: (i[0], re.sub(r'((?:help|Page) \d+)/1[01]:', r'\1:', re.sub(r'(range -?[\d.]+)-(-?\d)', r'\1 to \2', str(i[1])))) + tuple(i[2:-2] if i[5] == 5921370 else i[3:-2] if i[3] == 38 and i[5] == 16711680 else i[2:-1])      # beta ver07: the red label may stand on the other side of its line
# the line above the strip is drawn last now, on white, and the numbers over the tallest stack stand 2 pixels lower (22 Dec 2026): left out here
low = lambda i: i[:3] + (44,) + i[4:] if i[0] == 'T' and i[3] in (42, 43) else i
# beta ver06: the red label has a white ground, and its line is drawn once more over it
gr = lambda s: [i for k, i in enumerate(s) if not (i[0] == 'R' and i[2] == 37 and i[-1] == i[-2] == 0xFFFFFF) and not (i[0] == 'L' and i in s[:k])]
sc = lambda p: [[same(low(i)) if i[0] == 'T' else i for i in gr(s) if not (i[0] == 'T' and i[3] in (205, 220)) and 'midrank' not in str(i[1]) and 'beta ver' not in str(i[1]) and i[:5] != ('R', 6, 33, 305, 43) and not (i[0] == 'R' and i[1] == 6 and i[3] == 313 and i[2] in (119, 120)) and i[1] != 'purposes.' and 'Friedman: the values' not in str(i[1]) and 'Friedman: ranks within' not in str(i[1])] for s in p.scr[2:] if not any('RankLab - rank tests' in str(i[1]) for i in s)]      # beta ver08: the opening page has one line more
T('every page is the old one', sc(o) == sc(n))
bad = []
for sd in range(1, 25):
    q = random.Random(sd); acts = [UP, DN, LF, RT, K(50), K(20), K(47), SK(4), SK(6), SK(1), SK(2), SK(3)] + [XY(q.randint(10, 310), q.randint(40, 200)) for _ in range(6)]
    ev = W + pre(['Darwin', 'Mock jury', 'US judges: 3', 'Roulette', 'Ozone', 'Draft 1970: day'][sd % 6])
    for _ in range(12):
        a = q.choice(acts); ev += [a] + ([X] if a == K(47) else [])
    o, n = go(V, ev), go(N, ev)
    if o.err or n.err: bad.append((sd, o.err, n.err)); continue
    st = lambda p: [[i for i in s if i[0] != 'T' or not any(z in str(i[1]) for z in ('midrank', 'Runs / mean', 'magenta', 'rank strip', 'the differences', 'Working', 'Assumes independent blocks', 'One lawyer may have rated', 'Mean ranks:', 'Unattr', 'Written r'))]      # since beta ver05 and ver06 (rounds 123 and 124): the judges' line, and whole names over the grid and in the mean ranks
          for s in sc(p) if not any('curve, df = 2 ' in str(i[1]) for i in s)]      # beta ver06 draws this curve at its true height
    if st(o) != st(n) or (o.ret or '').replace('rank correlation, ', '') != (n.ret or ''): bad.append(sd)
T('24 random sessions on six data sets: the same pages, frame for frame', not bad, bad or '')
print('7. a negative median'); d = {'D1': [-9990., -9995, -10004, -10007, -9999, -10020]}
ev = W + [P('Use my data'), P('One sample'), F(-10000)] + Q; o, n = go(V, ev, pre=dt(d)), go(N, ev, pre=dt(d)); g = lambda p: [t for q in p.pages for t in q[1] if t.startswith('d = D1')][:1]
O('m0 = -10,000', g(o)); T('in parentheses', [t.replace('−', '-') for t in g(n)] == ['d = D1 - (-10,000)'], g(n)); ev = W + [P('Use my data'), P('One sample'), F(5)] + Q; T('a positive one as before', g(go(N, ev, pre=dt(d))) == g(go(V, ev, pre=dt(d))) == ['d = D1 - 5'])
print('8. the numbers are the old ones')
bad = []
for k in range(1, 12):
    ev = W + pre('')[:1] + [P(k)] + ([P(1), P(2)] if False else []) + [SK(3), SK(1), K(45), SK(5), K(50)] + Q; o, n = go(V, ev), go(N, ev)
    if o.err or n.err or o.ret.replace('rank correlation, ', '') != n.ret or any(o.G[v] != n.G[v] for v in ('RK_STAT', 'RK_P', 'RK_PN', 'RK_EFF', 'RK_HL')): bad.append((k, o.err, n.err, o.ret, n.ret))
T('eleven presets: returned text and the Home variables', not bad, bad or n.ret)
end()
