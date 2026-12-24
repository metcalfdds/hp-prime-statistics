"""test_FitCheck.py -- round 105: FitCheck beta ver05 against beta ver04. One check for each fault that was fixed.  (Since round 107 the new file is beta ver06.)"""
from fin5 import *
import subprocess
N = new('programs/FitCheck_beta_ver10.txt'); V = old('programs/FitCheck_beta_ver04.txt')
R_ = lambda e: subprocess.run(['Rscript', '-e', e], capture_output=True, text=True).stdout
def D(d1, d2=()):
    def g(s): s.H.update({'D%d' % k: [] for k in range(10)}); s.H['D1'] = list(d1); s.H['D2'] = list(d2)
    return g
def run(f, ev, d1=(), **k):
    p = S(f, [K(30)] + ev, pre=D(d1), **k).go()
    if p.err: print('   ERR', p.err)
    return p
TESTS = [P(9), P(1), T_(3), XY(150, 100), K(4), P(11)]
def tl(p): return ' '.join(p.G['FCTL']) if False else ' '.join(' '.join(q[1]) for q in p.pages)
w1 = run(N, [P(9)], [1]); mm = w1.menus2
def tests(f, d): return run(f, [P('Use my data'), P(1), T_(3), XY(150, 100), K(4), P(11)], d)
print('1. median < mean'); d = [2, 4, 4, 4, 10, 11, 11, 11, 12, 20]; o = tests(V, d); n = tests(N, d)
O('Tests page', [t for t in o.all() if 'Median' in t]); T('no false "<"', not n.has('Median =') and n.has('Right-skewed'), R_('x<-c(%s);cat(median(x),mean(x),mean((x-mean(x))^3)/mean((x-mean(x))^2)^1.5)' % ','.join(map(str, d))))
d = [1, 1, 2, 2, 2, 3, 3, 4, 9, 15]; T('shown when it is true', tests(N, d).has('Median = 2.5 < mean = 4.20'), [t for t in tests(N, d).all() if 'Median' in t])
rng = random.Random(2); bad = []
for i in range(25):
    d = [round(rng.expovariate(1) * rng.choice([1, 3]) + rng.choice([0, 5]), rng.choice([0, 1, 2])) for _ in range(rng.choice([8, 9, 12, 15]))]
    if len(set(d)) < 3: continue
    p = tests(N, d); m = re.search(r'Median = ([-\d.,]+) < mean = ([-\d.,]+)', ' '.join(p.all()))
    if p.err or (m and not float(m[1].replace(',', '')) < float(m[2].replace(',', ''))): bad.append((d, m and m[0], p.err))
T('25 random skewed samples: every "<" printed is true', not bad, bad[:2] or '')
print('4. three values'); o = tests(V, [1, 2, 3]); n = tests(N, [1, 2, 3]); O('{1,2,3}', [t for t in o.all() if 'Light' in t]); T('too few to judge', 'Fewer than 8 values: too few to judge the shape.' in re.sub(' +', ' ', ' '.join(n.all())) and not n.has('Light tails'))
T('8 values: the sentence on the shape as before', tests(V, [1, 2, 3, 4, 5, 6, 7, 8]).has('Light tails') and tests(N, [1, 2, 3, 4, 5, 6, 7, 8]).has('Light tails'))
print('2. the lineup'); lu = [P('Use my data'), P(1), T_(6), T_(1)]; d = [1.2, 2.3, 2.9, 3.1, 3.3, 4.8, 5.2, 9.9]
def pick(f, right=True):
    p = run(f, lu + [K(22)], d); j = p.G['FCLUPOS']; j = j if right else j % 20 + 1
    return run(f, lu + [XY(2 + 64 * ((j - 1) % 5) + 30, 32 + 40 * ((j - 1) // 5) + 15), T_(5), K(30), K(30), K(4), P(11)], d)
o = pick(V); n = pick(N); O('a right pick', [t for t in o.all() if '1 time in 20' in t][:2])
T('before the pick: someone who has not seen it', n.has('One plot is your data.  Let someone who has not seen it pick.')); T('after it', n.has("If you had not seen a plot of your data before, this is") and n.has('evidence (p = 0.05: 1 time in 20) that they are not normal.'))
T('Why says it, on one page as before', n.has('ask a friend') and sum(1 for q in n.pages if q[1] and q[1][0].startswith('Lineup: why')) == sum(1 for q in o.pages if q[1] and q[1][0].startswith('Lineup: why')), [t for q in n.pages if q[1] and q[1][0].startswith('Lineup: why') for t in q[1]][-7:])
n = pick(N, False); T('a wrong pick: no evidence, as before', n.has('You did not find your data')); T('nothing past an edge', not widths(n) and not widths(pick(N)))
hp = [run(f, [P('Help')] + [K(30)] * 14 + [P(11)]) for f in (V, N)]; T('help has as many pages as before, and says it', hp[0].err is None and hp[1].err is None and 'let a friend pick' in ' '.join(hp[1].all()), [z.pages[2][1][0] for z in hp])
print('3. the exact test'); bt = lambda f, x, n, p, ev=(): run(f, [P('Exact binomial'), P('Type'), F(x, n, p)] + list(ev) + [T_(2), XY(150, 100), K(4), P(11)])
for a in ((61, 100, .5), (339, 870, .791), (3, 100, .1)):
    try: o = bt(V, *a); n = bt(N, *a)
    except Exception as x: print(x); continue
    if o.err: print(o.menus2)
    if a[0] == 61: O('61 of 100', re.findall(r'A count.*?alone\.', ' '.join(o.all())))
    r = float(R_('cat(sprintf("%%.8f",binom.test(%d,%d,%g)$p.value))' % a)); m = re.findall(r'come up (.*?) of +the +time', ' '.join(n.all()))
    T('%d of %d, p0 %g: the rate' % a, m and m[0].split()[0] == ('less' if r < 1e-4 else 'about') and (r < 1e-4 or abs(float(re.findall(r'[\d.]+', m[0])[0]) - 100 * r) < .051), [m, 'R p = %.6f' % r])
print('8. x equal to E'); o = bt(V, 5, 10, .5); n = bt(N, 5, 10, .5); O('5 of 10', [t for t in o.all() if t.startswith('x is')][0]); T('exactly E', n.has('x is exactly E;'), [t for t in n.all() if t.startswith('x is')][0])
T('another x: as before', [t for t in bt(N, 7, 10, .5).all() if t.startswith('x is')] == [t for t in bt(V, 7, 10, .5).all() if t.startswith('x is')])
print('9. the axis for n = 1 and 2'); ax = lambda p: [i[1] for i in p.scr[-4] if i[0] == 'T' and i[3] == 149] or [i[1] for s_ in p.scr for i in s_ if i[0] == 'T' and i[3] == 149]
for nn_ in (1, 2):
    o = ax(bt(V, 1, nn_, .5)); n = ax(bt(N, 1, nn_, .5)); 
    if nn_ == 1: O('n = 1', o)
    k = len(set(n)); T('n = %d: each number once' % nn_, n[:k] == [str(z) for z in range(nn_ + 1)] and len(n) % k == 0 and n[:k] == n[-k:], n)
print('5. Benford, 1,000 values'); rng = random.Random(4); d = [round(10 ** rng.uniform(1, 5), 2) for _ in range(1000)]
class W2(S):
    def b_TEXTOUT_P(s, t, *a):
        g = a[0] if a and isinstance(a[0], str) else 'G0'
        if g == 'G0' and any(k in str(t) for k in ('digits of', 'drawing the')): s.busy.append((t, s.nst - s.mark))
        return Prog.b_TEXTOUT_P(s, t, *a)
def b2(cls, f, d, i=2): p = cls(f, [K(30), P('Use my data'), P(i), T_(4), K(4), P(11)], pre=D(d)).go(); return p
o = b2(W2, V, d); n = b2(W2, N, d); O('seconds with no word', round(o.pages[3][2] * G1, 1)); T('a note first', [t for t, _ in n.busy] == ['Counting the digits of 1,000 values'] and n.busy[0][1] < 3000 and n.err is None, [n.busy, round(n.pages[3][2] * G1, 1)])
T('the same fit', len(n.lastp()) == len(o.lastp()) and [n.G['FC_X2'], n.G['FC_P']] == [o.G['FC_X2'], o.G['FC_P']])
print('7. two digits, 5.23'); d = [5.23, 0.052, 12, 34, 56, 78, 91, 15, 17, 23, 29, 31]
o = b2(S, V, d, 3); n = b2(S, N, d, 3); O('box', o.said); T('the reason', n.said == ['2 of the values are below 10. This test takes numbers of 10 or more, so they are left out.'], n.said); T('nowhere "no second digit"', not n.has('no second digit') and 'no second digit' not in ''.join(l for l in open(N, encoding='utf-8') if not l.strip().startswith('//')))
print('10, 11. Rossi, the checks')
pr = lambda f, i: run(f, [P('Load a preset'), P(i), K(30), K(4), P(11)])
mn = [z for z in run(N, [P('Load a preset')]).menus2 if 'reset' in z[0]][-1][1]; ro = [i for i, z in enumerate(mn) if 'Rossi' in z][0] + 1; ne = [i for i, z in enumerate(mn) if 'Nelson' in z][0] + 1
fr = [6, 21, 39, 61, 38, 41, 35, 37, 24, 18, 12, 13, 11, 12, 6, 8, 5, 3, 3, 8, 3, 5, 3, 6, 1, 6, 4, 3]
n = pr(N, ro); O('Rossi', 'most were in their early twenties'); T('about half were 20 to 24', 'about half were 20 to 24' in ' '.join(n.all()), '%d of %d' % (sum(fr[3:8]), sum(fr)))
n = pr(N, ne); code = ''.join(l for l in open(N, encoding='utf-8') if not l.strip().startswith('//')); T('check, defense', '23 check amounts' in ' '.join(n.all()) and 'defense.' in ' '.join(n.all()) and not re.search('cheque|defence', code))
print('6. the lineup of 432 ages')
res = {}
for f in (V, N):
    p = W2(f, [K(30), P('Load a preset'), P(ro), K(30), T_(6), T_(1), XY(300, 200), XY(300, 200), T_(2), T_(1), T_(2), T_(6), K(4), P(11)], tmax=58).go()   # the two taps are spent while the samples are made
    assert p.err is None, p.err
    res[f] = p; c = [round(z[2] * G1, 1) for z in p.pages]
    if f == V: O('seconds: the lineup drawn (Q-Q), Hist, Q-Q again, Hist again', c[8:12])
    else: T('drawn faster, kept', c[8] < 4 and c[9] < 6 and c[10] < .3 and c[11] < .3, c[8:12])
V_, N_ = res[V], res[N]; key = lambda s_: [i[:6] for i in s_ if i[0] in 'RLP']
T('the same pictures, dot for dot (Q-Q, then histograms)', key(V_.scr[8]) == key(N_.scr[8]) and key(V_.scr[9]) == key(N_.scr[9]) and key(N_.scr[10]) == key(N_.scr[8]) and key(N_.scr[11]) == key(N_.scr[9]), [len(key(N_.scr[8])), len(key(N_.scr[9]))])
T('a note before each drawing', [t for t, _ in N_.busy] == ['Working: drawing the 20 plots'] * 2, N_.busy)
a = run(V, lu + [T_(2), K(4), K(4), P(11)], d); b_ = run(N, lu + [T_(2), K(4), K(4), P(11)], d); T('a small sample: the same pictures', [key(z) for z in a.scr] == [key(z) for z in b_.scr])
print('random use, plain and with lists typed')
for li in ('', '1'):
    os.environ.pop('LISTS', None)
    if li: os.environ['LISTS'] = '1'
    e = set(); l = set(); lo = set()
    for sd in range(1, 7): w = Walker(N, seed=sd, events=200).go(); e |= {w.err} - {None}; l |= {re.sub(r'line \d+', '', z) for z in w.overs}; w = Walker(V, seed=sd, events=200).go(); lo |= {re.sub(r'line \d+', '', z) for z in w.overs}
    T('6 random walks of 200 events' + (' with lists' if li else ''), not e and l <= lo, [e, l] if e or l else '')
end()
