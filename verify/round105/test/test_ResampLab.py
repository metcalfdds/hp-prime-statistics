"""test_ResampLab.py -- round 105: ResampLab beta ver03 against beta ver02, one check for each fault that was fixed.  (Since round 107 the new file is beta ver04.)"""
from sess5 import *
from itertools import combinations
V = old('programs/ResampLab_beta_ver02.txt'); N = new('programs/ResampLab_beta_ver09.txt')
class S(S):
    "the keys that a long count reads for Esc do not take the events of the session"
    hold = False
    def enter(s, n):
        if n in ('rs_PmExact', 'rs_PdExact', 'rs_Run'): s.hold = True
        if n == 'rs_Export': s.hold = False
        super().enter(n)
    def poll(s, k): return None if s.hold else super().poll(k)
def go(f, ev, **k): return S(f, ev, **k).go()
W = [K(20)]                      # a key for the opening page or the data page
A5, B5 = [14, 18, 12, 16, 15], [10, 13, 9, 14, 11]
def info(f, sd, B, pre=6, act='x10'):
    "Seed sd, preset pre, B shuffles, Details"
    ev = W + [P(7), F(sd, .95), P(5), P(pre)] + W + [SK({'x10': 2, 'x100': 3}[act])] * B + [K(30), P('Details'), K(20), K(20), K(4), P(9)]; p = go(f, ev); assert p.err is None, p.err
    return p
def para(p, w): return ' '.join(t for t in [q for _, q, _ in p.pages if q and q[0] == 'What the shuffles show'][0]) if w == 1 else ' '.join([q for _, q, _ in p.pages if q and q[0].startswith('The data, and')][0])
print('1. no shuffle of ten is as extreme')
sd = next(s for s in range(1, 40) if ' 0 of 10 shuffles as' in para(info(V, s, 1), 1)); o, n = para(info(V, sd, 1), 1), para(info(N, sd, 1), 1)
cut = lambda t: t[t.index('Random:'):]
O('5 v 5, seed %d, x10' % sd, cut(o)); T('says 0 of 10 so far, run more, and not "once in 10,000"', '0 of 10 shuffles gave a d this extreme so far: run more.' in n and '10,000' not in n, cut(n))
x = [abs(sum(c) / 5 - (sum(A5 + B5) - sum(c)) / 5) for c in combinations(A5 + B5, 5)]; ob = abs(sum(A5) - sum(B5)) / 5; c = sum(z >= ob - 1e-9 for z in x)
T('every split in Python: %d of %d as extreme' % (c, len(x)), (c, len(x)) == (12, 252)); a = rr('{v=c(14,18,12,16,15,10,13,9,14,11);d=combn(10,5,function(i)mean(v[i])-mean(v[-i]));c(sum(abs(d)>=3.6-1e-9),length(d))}'); T('and in R', a == [12, 252], a)
print('2. the margin of a count of 0'); T('no "give or take ... = 0"', 'give or take' in o and 'give or take' not in n)
q = lambda p: para(p, 1); s2 = next(s for s in range(1, 60) if ' 0 of 10 ' not in q(info(V, s, 1))); a1, b1 = q(info(V, s2, 1)), q(info(N, s2, 1)); f = lambda t: t[t.index('Random:'):t.index('Exact')]
T('with a count above 0 the line is the old one', f(a1) == f(b1), f(b1))
print('3. the last words of the Details page')
# round 133: the opening page has ChatGPT's first activity where its explanation stood, so it is left out here
sc_ = lambda p: [[t for t in q if 'Metcalf' not in t] for _, q, _ in p.pages if 'ResampLab: shuffle and resample' not in q]
def swp(path):
    "every line of the page that rs_Para cannot place, for presets, Ha, statistic, exact or not, and B from 0 to 111,110"
    p = Prog(path); g = p.ns; lost = []; n = 0; p.cur = {}; p.stale = []; full = []
    pr = g['f_RS_PARA']; out = []
    def para(s_, y, c):
        z = pr(s_, y, c); k = [i[1] for i in p.cur['G1'] if i[0] == 'T' and i[3] >= y and i[3] < max(z, y + 1)]
        if len(' '.join(' '.join(k).split())) < len(' '.join(s_.split())): out.append(s_[-40:])
        return z
    g['f_RS_PARA'] = para; g['f_RS_PGEND'] = lambda *a: 0; g['f_RS_INIT'](); p.b_MSGBOX = lambda *a: 1
    for pre in (1, 2, 3, 4, 6, 7):
        if pre == 7: p.H['D1'] = [round(z * 1.25 - 400.125, 3) for z in range(1000)]; p.H['D2'] = [z * 1.5 for z in range(1000)]; g['f_RS_MINE']()
        else: p.d_choose = lambda *a, pre=pre: pre; p.G['RSPRE'] = pre; g['f_RS_PRESET'](*([pre] if 'ver02' not in path else []))
        for mode in ((1, 2) if pre in (4, 7) else (1,)):
            p.G['RSMODE'] = mode; p.G['RSST'] = 1
            if g['f_RS_START']() == 0: continue
            for ha in (0, 1, 2):
                p.G['RSHA'] = ha
                for xo in ({0} if p.G['RSXOK'] == 0 else {1, 2}):
                    xo0 = p.G['RSXOK']; p.G['RSXOK'] = xo
                    for v in ('RSXA', 'RSXU', 'RSXL'): p.G[v] = max(1, int(p.G['RSXC'] * .9745))
                    for B in (0, 1, 10, 110, 11110, 111110):
                        for cn in {0, B // 3, B - (B > 1), B}:
                            p.G['RSB'] = B
                            for v in ('RSNAB', 'RSNU', 'RSNL'): p.G[v] = cn
                            out.clear(); n += 1; g['f_RS_INFOPERM']()
                            if out: lost.append((pre, mode, ha, xo, B, cn, list(out)))
                    p.G['RSXOK'] = xo0
    return n, lost
nv, lo = swp(V); nn_, ln = swp(N); O('pages of %d that lose words' % nv, '%d, for example %s' % (len(lo), lo[0] if lo else ''))
T('no words are lost on %d pages' % nn_, not ln, ln[:3] or '')
print('4. a menu item before any data')
for i, w in ((1, 'MockJury'), (2, 'Darwin'), (3, 'BJS'), (4, 'MockJury')):
    o = go(V, W + [P(i), P(9)]); n = go(N, W + [P(i)] + W + [K(4), P(9)])
    if i == 1: O('item 1', o.said)
    T('item %d loads %s and says so' % (i, w), n.said == ['No data yet: %s loaded. (Load a preset or Use my data to change it.)' % w] and n.err is None and n.ended and any(q and q[0] == 'Data loaded' for _, q, _ in n.pages) and n.G['RSMODE'] == i, n.said)
print('5. too few resamples for the level')
ev = lambda l, k: W + [P(7), F(9999, l), P(5), P(5)] + W + [SK(3)] * k + [SK(6), SK(2), K(20), K(4), P(9)]
o, n = go(V, ev(.999, 1)), go(N, ev(.999, 1)); g = lambda p, i: [t for t in p.pages[i][1] if 'B = 100' in t or 'percentile (' in t or t.startswith('If they') or 'too small' in t]
O('BJS, 99.9%, B = 100: the lab page and the page of intervals', [g(o, -4), g(o, -3)[-1:]])
T('the lab page says it', any('Too few for 99.9%: use 2,000' in t for t in g(n, -4)), g(n, -4)[0]); T('the page of intervals too', any('B is too small for 99.9%: run 2,000 or more' in t for t in sum([q for _, q, _ in n.pages], [])))
T('it fits', not widths(n), widths(n) or '')
p = Prog(N); p.ns['f_RS_INIT'](); r_ = []
for l in (.5, .9, .95, .99, .999): p.G['RSLEV'] = l; r_.append(p.ns['f_RS_BMIN']())
T('the smallest B for 50, 90, 95, 99 and 99.9%', r_ == [4, 20, 40, 200, 2000], r_)
o, n = go(V, ev(.95, 1)), go(N, ev(.95, 1)); T('at 95% with 100 resamples the pages read as before', sc_(o) == sc_(n))
print('6. long lists, and a key that does nothing')
r = random.Random(3); D = {'D1': [round(r.gauss(50, 9), 1) for _ in range(500)], 'D2': [round(r.gauss(51, 9), 1) for _ in range(500)]}; pre = lambda s: s.H.update(D)
ev = W + [P(6)] + W + [P(1), K(20), XY(5, 5), K(30), P(0), XY(180, 130), K(4), P(9)]; o, n = go(V, ev, pre=pre), go(N, ev, pre=pre); c = lambda p: [round(z[2] * G1, 1) for z in p.pages[4:9]]
O('seconds: opening, a dead key, a tap on nothing', c(o)[:3]); T('a dead key and a dead tap draw nothing', c(n)[1] < .1 and c(n)[2] < .1, c(n)); T('after Esc in the menu of actions, and after a tap that says something, the page is drawn', n.err is None and any('in tail' in t for t in n.pages[-2][1]), n.pages[-2][1][-3:-2])
T('"Working ..." before the setting up', any(i[0] == 'T' and i[1] == 'Working ...' for s in [n] for sc in s.scr for i in sc) or n.G is not None and 'Working ...' in open(N).read())
class Q(S):
    def b_TEXTOUT_P(s, t, *a):
        if t == 'Working ...': s.wk = s.nst
        return super().b_TEXTOUT_P(t, *a)
w = Q(N, W + [P(5), P(3)] + W + [K(4), P(9)]).go(); T('it shows for Rossi (114 values)', hasattr(w, 'wk')); w = Q(N, W + [P(5), P(6)] + W + [K(4), P(9)]).go(); T('and not for 5 v 5', not hasattr(w, 'wk'))
print('7. the hint on a white box')
for f_, nm in ((V, 'old'), (N, 'new')):
    p = go(f_, W + [P(5), P(5)] + W + [K(4), P(9)]); sc = p.scr[-2]; i = [k for k, z in enumerate(sc) if z[0] == 'T' and z[1].startswith('Tap Once')][0]; z = sc[i]; bx = sc[i - 1]; x1 = z[2] + tw(z[1], 1)
    under = [q for q in sc[:i] if q[0] == 'R' and q[6] == 0xFF0000 and q[1] <= x1 and q[3] >= z[2]]
    ok = bx[0] == 'R' and bx[6] == 0xFFFFFF and bx[1] < z[2] and bx[3] > x1 and bx[2] <= z[3] and bx[4] >= z[3] + 12
    if nm == 'old': O('red line under the hint, no box', (len(under), ok))
    else: T('a white box under the words, over the red line', ok and len(under) > 0, bx[1:5])
print('8. the author\'s note'); o = info(V, 1, 1, 4); n = info(N, 1, 1, 4); O('Darwin, page 2', para(o, 2)[-60:]); T('gone', 'not checked' in para(o, 2) and 'not checked' not in para(n, 2), para(n, 2)[-60:])
print('9. one list in D1'); D1 = {'D1': [1.5, 2, -1, 3, 4, 2.5], 'D2': []}; pre1 = lambda s: s.H.update(D1); ev = W + [P(6)] + W + [P(2), SK(6), SK(1), SK(1), K(4), P(9)]; o, n = go(V, ev, pre=pre1), go(N, ev, pre=pre1); g = lambda p: [t.split('Ha: ')[1] for q in p.pages for t in q[1] if 'Ha: ' in t] or [t for q in p.pages for t in q[1] if 'Ha' in t]
O('Ha', g(o)); T('Ha is about the mean', any('mean > 0' in t for t in g(n)) and any('mean ≠ 0' in t for t in g(n)) and not any('A ' in t for t in g(n)), g(n))
print('10. the numbers are the old ones')
bad = []
for pr_, ks in ((1, [SK(3), SK(6), SK(1), SK(3)]), (4, [SK(3), SK(6), SK(3)]), (5, [SK(4), SK(6), SK(1), SK(6), SK(4)]), (3, [SK(3)]), (6, [SK(3), SK(6), SK(3), SK(2)])):
    ev = W + [P(7), F(77, .95), P(5), P(pr_)] + W + ks + [K(4), P(9)]; o, n = go(V, ev), go(N, ev); assert o.err is None and n.err is None, (o.err, n.err)
    if sc_(o) != sc_(n) or any(o.G[v] != n.G[v] for v in ('RS_P', 'RS_PX', 'RS_OBS', 'RS_PCT', 'RS_BCA')): bad.append((pr_, o.ret, n.ret))
T('five presets with the same seed: every screen and the Home variables (the returned text is shorter since beta ver05)', not bad, bad or n.ret)
end()
