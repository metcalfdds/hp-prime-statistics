"""test_TTestLab.py -- round 105: TTestLab beta ver03 against beta ver02, one check for each fault that was fixed.
test_TTestLabG.py runs the same checks on TTestLabG (tests() below).  (Since round 107 the new file was beta ver04, since round 123 beta ver05, and since round 129 it is beta ver06.)"""
from sess5 import *
import math
POOL = [P(1), P(1), SK(1), SK(1), SK(6), P(1)]; SEP = [P(1), P(1), SK(1), SK(2), SK(6), P(1)]
TW = [P(1), P(3)]                                        # two-tailed, alpha 0.05
def tests(nm, G):
    V = old('programs/%s_beta_ver02.txt' % nm); N = new('programs/%s_beta_ver0%d.txt' % (nm, 5 if G else 6)); up = ('tz' if G else 'tt').upper(); tg = up.lower()
    go = lambda f, ev, **k: S(f, ev, **k).go()
    print('1. "Pooled or separate?" with the form\'s own starting numbers')
    ev = POOL + [F()] + TW + [K(30), P(3), K(4)]
    o, n = go(V, ev), go(N, ev); g = lambda p: [t for t in p.pages[-2][1] if 'either way' in t or 'the same.' in t]
    O('mean 0, SD 1, N 10 twice', g(o)); T('"N1 = N2 and s1 = s2: the two tests are the same."', g(n) == ['N₁ = N₂ and s₁ = s₂: the two tests are the same.'], g(n))
    a = rr('t.test(c(-1,0,1,2),c(3,5,4,6),var.equal=TRUE)$parameter,t.test(c(-1,0,1,2),c(3,5,4,6))$parameter'); T('R: with N and s equal, pooled df = Welch df', abs(a[0] - a[1]) < 1e-9, a)
    for f in [(0, 1, 10, 0, 2, 10), (0, 1, 10, 0, 1, 12), (0, 3, 10, 0, 1, 12), (0, 1, 10, 0, 3, 12)]:
        ev = POOL + [F(*f)] + TW + [K(30), P(3), K(4)]; q = lambda p: [t for t in p.pages[-2][1] if 'the same t' not in t]      # that line has new words since the standard's tests
        T('the other cases read as before %s' % (f,), q(go(V, ev)) == q(go(N, ev)))
    print('2. 1,000 pairs, and a key that does nothing')
    r = random.Random(4); D = {'D1': [round(r.gauss(50, 10), 2) for _ in range(1000)], 'D2': [round(r.gauss(51, 10), 1) for _ in range(1000)]}
    pre = lambda s: s.H.update(D)
    ev = [P(1), P(1), SK(1 + 1), SK(6), P(1)] + TW + [K(20), SK(4), K(20), XY(150, 100), K(4)]
    o, n = go(V, ev, pre=pre), go(N, ev, pre=pre); c = lambda p: [round(z[2] * G1, 1) for z in p.pages[-5:]]
    O('seconds: step 1, a dead key, step 4, a dead key, a tap on the picture', c(o)); cn = c(n)
    T('step 1 and step 4 under 1.5 s, a dead key and a dead tap under 0.1 s', cn[0] < 1.5 and cn[1] < .1 and cn[2] < 1.5 and cn[3] < .1 and cn[4] < .1, cn)
    sh = lambda p, i: [t for t in p.pages[i][1] if t != 'Esc = quit']
    T('steps 1 and 4 show what they showed', sh(o, -5) == sh(n, -5) and sh(o, -3) == sh(n, -3), [t for t in sh(n, -3) if 'obt =' in t])
    T('t from Python for the 1,000 pairs', abs(n.G[up + 'T'] - (lambda d: (sum(d) / 1000) / (math.sqrt(sum((x - sum(d) / 1000) ** 2 for x in d) / 999) / math.sqrt(1000)))([a - b for a, b in zip(D['D1'], D['D2'])])) < 1e-6, n.G[up + 'T'])
    bz = [s for s in [n] if any('Working ...' in str(i[1]) for scr in s.scr for i in scr if i[0] == 'T')]
    T('"Working ..." is on the screen while the pairs are read', bool(bz))
    q = Prog(N); w = Prog(V); bad = []
    for k in range(400):
        l = [round(r.uniform(-300, 300), r.choice([0, 0, 1, 2, 3, 4, 5, 7])) for _ in range(r.randint(1, 7))]
        if q.ns['f_%s_COLDEC' % up[:2]](l) != w.ns['f_%s_COLDEC' % up[:2]](l): bad.append(l)
    T('the count of decimals is the old count for 400 random lists', not bad, bad[:2] or '')
    e1 = P(2) if G else P(3)
    for e, ks in ([(P(2), 3), (P(5), 2)] if G else [(P(3), 2)]):
        o, n = go(V, [e, SK(4), SK(1), K(4)]), go(N, [e, SK(4), SK(1), K(4)])
        T('the example\'s pairs: step 1 and step 4 as before', all(sh(o, i) == sh(n, i) for i in (-1, -2, -3)) and n.G[up + 'K1'] == ks, n.pages[-2][1][3:6])
    print('3. steps 3 and 5 are not drawn again')
    ev = [P(4)] + [SK(3), K(20), SK(5), K(20), XY(160, 100), SK(5), K(8), K(7), K(4)]
    o, n = go(V, ev), go(N, ev); c = lambda p: [round(z[2] * G1, 2) for z in p.pages[-9:]]
    O('seconds after 3, a dead key, 5, a dead key, a tap, 5 again, Right, Left', c(o)[1:]); cn = c(n)
    T('only a change of step draws', all(cn[i] < .06 for i in (2, 4, 5, 6, 7)) and cn[1] > .3 and cn[3] > .3 and cn[8] > .15, cn[1:]); T('Left goes to step 4', any('Step 4' in t for t in pg(n)))
    ev = [P(4), SK(5), K(30), P(6), K(20), K(20), K(20), K(20), K(4)]; n = go(N, ev); T('after Help from the menu the step is drawn again', any('Step 5' in t for t in pg(n)), pg(n)[0])
    ev = [P(4), SK(5), K(30), P(2), P(2), P(3), K(4)]; n = go(N, ev); T('after new tails the step is drawn with them', any('one-tailed' in t for t in pg(n)))
    print('4. an SD too small to show')
    ev = SEP + [F(0.00003, 0.000002, 10, 0.00001, 0.000003, 10)] + TW + [SK(4), SK(5), K(4)]
    o = go(V, ev); O('SDs 0.000002 and 0.000003', [t for t in o.pages[-2][1] if t.strip().startswith('=')][-2:] + [pg(o)[2]])
    n = go(N, SEP + [F(0.00003, 0.000002, 10, 0.00001, 0.000003, 10)] + TW + [P(7)]); T('refused with a sentence', n.said == ['An SD above 0 must be at least 0.00001. Choose Edit the numbers to change it.'], n.said)
    n = go(N, [P(1), P(2), P(1), F(0.00003, 0.000002, 10, 0)] + TW + [P(7)]); T('one sample: refused', len(n.said) == 1 and 'at least 0.00001' in n.said[0])
    n = go(N, [P(1), P(1), SK(2), SK(6), P(2), F(0.00003, 0.000002, 10)] + TW + [P(7)]); T('dependent samples: refused', len(n.said) == 1 and 'at least 0.00001' in n.said[0])
    n = go(N, SEP + [F(0.00003, 0.00002, 10, 0.00001, 0.00001, 10)] + TW + [SK(4), K(4)]); x = [t for t in pg(n) if t.strip().startswith('=')][-1]; a = rr('0.00002/sqrt((0.00002^2+0.00001^2)/10)')[0]
    T('SDs 0.00002 and 0.00001, the smallest: step 4 gives R\'s t', n.said == [] and x.endswith('= %.2f' % a), x + ' | R %.4f' % a)
    n = go(N, SEP + [F(5, 0, 10, 3, 1, 10)] + TW + [K(4)]); T('an SD of 0 in one group is still taken', n.said == [] and 'Step 1' in pg(n)[0])
    fs = [z for _, r_, _ in n.forms2 for z in r_[1]]; T('the form names the lowest SD', any('0.00001 to 1,000' in z for z in fs) and max(tw(z, 1) for z in fs) <= 299, fs[1])
    print('4b. typed numbers of more than 5 decimals')
    ev = SEP + [F(1.518456, 0.00004, 5, 1.518433, 0.00004, 5)] + TW + [SK(2), SK(4), SK(5), K(4)]
    o, n = go(V, ev), go(N, ev); a = rr('(1.518456-1.518433)/sqrt(2*0.00004^2/5)')[0]; l = lambda p: [t for t in p.pages[-2][1] if 'obt' in t or t.strip().startswith('=')][-1]
    O('means 1.518456 and 1.518433: step 4 | step 5', [t for t in o.pages[-2][1] if t.strip().startswith('=')][-1] + ' | ' + [t for t in pg(o) if 'Report' in t][0])
    T('step 4 gives the exact t beside the rounded one', 'The numbers above are rounded.  Exact: t obt = %.2f' % a in n.pages[-2][1], 'R %.4f' % a)
    n = go(N, [P(1), P(2), P(1), F(1.518456, 0.00004, 5, 1.51843)] + TW + [SK(4), K(4)]); T('one sample too', any('Exact: t obt' in t for t in pg(n)), pg(n)[-1])
    bad = 0
    for k in range(150):
        f = [round(r.uniform(-50, 50), r.choice([0, 1, 2, 5])), round(r.uniform(.1, 30), r.choice([1, 2, 5])), r.randint(2, 400)] * 1 + [round(r.uniform(-50, 50), r.choice([0, 1, 2, 5])), round(r.uniform(.1, 30), r.choice([1, 2, 5])), r.randint(2, 400)]
        n = go(N, (SEP if k % 2 else POOL) + [F(*f)] + TW + [SK(4), SK(2), K(4)]); assert n.err is None, (n.err, f); bad += n.has('Exact: ')
    T('the line does not come for 150 typed sets of at most 5 decimals', bad == 0, bad)
    print('5. a negative second mean')
    ev = POOL + [F(5, 2, 12, -3, 2, 12)] + TW + [SK(4), K(4)]; o, n = go(V, ev), go(N, ev); g = lambda p: [t for t in pg(p) if t.strip().startswith('= (')]
    O('means 5 and -3', g(o)); T('brackets', any('(5 - (-3))/' in t.replace('−', '-') for t in g(n)), g(n))
    ev = SEP + [F(-9999.99999, 999.99999, 10000, -9999.99998, 999.99999, 9999)] + TW + [SK(4), SK(2), K(4)]; n = go(N, ev); T('the widest numbers still fit', not widths(n), widths(n) or '')
    print('6. a rare event')
    ev = [P(1), P(3), F(1, 1000000, 0.00001)] + TW + [SK(5), K(4)]; o, n = go(V, ev), go(N, ev); g = lambda p: [t for t in pg(p) if 'Difference' in t or 'REJECT' in t]
    O('x = 1, n = 1,000,000, p0 = 0.00001', g(o)); T('the difference has 3 digits', any(t.replace('−', '-').endswith('= -0.000009') for t in g(n)), g(n))
    ev = [P(1), P(4), F(123, 1000000, 987, 999999)] + TW + [SK(5), K(4)]; n = go(N, ev); a = rr('123/1000000-987/999999')[0]; T('two proportions', any(t.replace('−', '-').endswith('= %.6f' % a) for t in g(n)), '%s | R %.9f' % (g(n), a)); T('it stays clear of "magenta area = p"', all(8 + tw(t, 1) < 216 for t in g(n)))
    ev = [P(1), P(4), F(48, 216, 66, 216)] + TW + [SK(5), K(4)]; T('0.001 and more as before', g(go(V, ev)) == g(go(N, ev)), g(go(N, ev)))
    print('7. what Esc does')
    o, n = go(V, [P(4), K(8), K(8), K(8), K(8), K(4)]), go(N, [P(4), K(8), K(8), K(8), K(8), K(4)]); T('each of the five steps says "Esc = quit", clear of its title', sum('Esc = quit' in p for _, p, _ in n.pages) == 5 and not o.has('Esc = quit') and all(8 + tw(p[0], 2) < 262 for _, p, _ in n.pages[1:]))
    if G:
        print('8. the t crit of the hand rule')
        ev = SEP + [F(0, 1000, 2, 0, 0.00001, 10000)] + TW + [SK(2), K(4)]; o, n = go(V, ev), go(N, ev); g = lambda p: [t for t in pg(p) if 'safe' in t]
        O('df 1.00 and 1', g(o)); T('"never smaller"', g(n) == ['t crit = ±12.706: never smaller, so a safe test.'], g(n))
        T('R: the hand df never gives a smaller t crit', rr('min(sapply(1:2000,function(i){set.seed(i);n=sample(2:60,2);s=runif(2,.1,9);a=s^2/n;d=sum(a)^2/sum(a^2/(n-1));qt(.975,min(n)-1)-qt(.975,d)}))')[0] > -1e-9)
    else:
        print('8. a p that rounds to alpha'); ev = POOL + [F(10, 2, 20, 8.72, 2, 20)] + TW + [SK(5), K(4)]; o, n = go(V, ev), go(N, ev); g = lambda p: [t for t in pg(p) if 'p = ' in t]
        a = rr('2*pt(-(10-8.72)/(2*sqrt(2/20)),38)')[0]; O('means 10 and 8.72, SDs 2, N 20', g(o)); T('the page gives 4 digits of p, and row 30 of the table agrees (beta ver05: the next smaller row)', '(p = %.5f: just above α = 0.050.)' % a in g(n), '%s | R %.7f' % (g(n), a))
        ev = POOL + [F(10, 2, 20, 8.7175, 2, 20)] + TW + [SK(5), K(4)]; n = go(N, ev); a = rr('2*pt(-(10-8.7175)/(2*sqrt(2/20)),38)')[0]; T('row 30 does not reject where the exact p just does, and the page says so', '(p = %.5f.  Table row 30, ±2.042, decides the other way.)' % a in g(n), '%s | R %.7f' % (g(n), a))
        ev = POOL + [F(10, 2, 61, 9.283, 2, 61)] + TW + [SK(5), K(4)]; o, n = go(V, ev), go(N, ev); a = rr('2*pt(-(10-9.283)/(2*sqrt(2/61)),120)')[0]; O('means 10 and 9.283, SDs 2, N 61', g(o)); T('and where the table agrees', '(p = %.5f: just above α = 0.050.)' % a in g(n) and not widths(n), '%s | R %.7f' % (g(n), a))
        ev = [P(1), P(2), P(1), F(1.28, 2.0, 12, 0)] + TW + [SK(5), K(4)]; T('the one-sample page as before', g(go(V, ev)) == g(go(N, ev)))
        print('9. the row of the printed table'); p = Prog(N); T('df 73, 38, 100, 40, 119, 500: rows 60, 30, 60, 40, 60, 120, the next smaller (round 123)', [p.ns['f_TT_TABDF'](d) for d in (73, 38, 100, 40, 119, 500)] == [60, 30, 60, 40, 60, 120])
        o, n = go(V, [P(6), K(20), K(20), K(20), P(0)]), go(N, [P(7), K(20), K(20), K(20), K(20), P(0)]); g = lambda p: [t for t in p.all() if 'the table lacks' in t or 'df it lacks' in t]; O('help page 2', g(o)); T('the help says so', g(n) == ['df it lacks takes the next smaller row: 39 takes 30, the safer rule)'] and not widths(n), g(n))
        a = rr('qt(.975,100),qt(.975,60)'); T('R: the t crit of the smaller row is never smaller, so the table is on the safe side', a[1] > a[0], a)
    print('10. everything else on the screens is as it was')
    bad = []; ok = 0
    for k in range(60):
        ty = k % 5; u = lambda: round(r.uniform(-20, 20), r.choice([0, 1, 2])); s = lambda: round(r.uniform(.5, 9), r.choice([1, 2])); m = lambda: r.randint(3, 200)
        if ty < 2: b = (POOL if ty else SEP) + [F(u(), s(), m(), abs(u()), s(), m())]
        elif ty == 2: b = [P(1), P(1), SK(2), SK(6), P(2), F(u(), s(), m())]
        elif ty == 3: b = [P(1), P(2), P(1), F(u(), s(), m(), u())]
        else: b = [P(1), P(4), F(r.randint(1, 50), 90, r.randint(1, 50), 80)]
        ev = b + [P(r.randint(1, 3)), P(r.randint(1, 6)), SK(1), SK(2), SK(3), SK(4), SK(5), K(4)]; o, n = go(V, ev), go(N, ev); assert o.err is None and n.err is None, (o.err, n.err)
        cl = lambda p: [[t.replace(' (off the plot)', '') for t in q if t != 'Esc = quit' and 'just ' not in t and not t.startswith('(p ') and 'safe' not in t and (G or 't-table, row df' not in t)] for _, q, _ in p.pages]
        if cl(o) != cl(n) or o.ret != n.ret: bad.append((b, [x for x, y in zip(sum(cl(o), []), sum(cl(n), [])) if x != y][:2]))
    T('60 random problems, five steps each: the same lines and the same returned text', not bad, bad[:2] or n.ret)
    return V, N
if __name__ == '__main__':
    tests('TTestLab', False); end()
