"""test_Norm3.py -- round 105: Norm3 beta ver03 against beta ver02. One check for each fault that was fixed.  (Since round 107 the new file is beta ver04.)"""
from fin5 import *
import subprocess, json
N = new('programs/Norm3_beta_ver11.txt'); V = old('programs/Norm3_beta_ver02.txt')
Rr = lambda e: float(subprocess.run(['Rscript', '-e', 'cat(sprintf("%.12f",' + e + '))'], capture_output=True, text=True).stdout)
def fr(f, a, ev=()): return S(f, list(ev) + [K(4)], args=a).go()
def nums(t): return [float(z.replace(',', '')) for z in re.findall(r'= (-?[\d.,]+\d)', t)]
def row(p, k=0): return [t for t in p.pages[k][1] if t.startswith('x₀') or t.startswith('p = ')][0]
print('1. x0, z and the probability')
a = (3.1, 0.02, 3.115); o = fr(V, a); n = fr(N, a)
O('Norm3(3.1, 0.02, 3.115)', row(o) + ' | ' + o.ret)
T('x0 = 3.115, z = 0.75, P = 0.7734', row(n).startswith('x₀ = 3.115, z = 0.75,') and 'P(X ≤ 3.115) = 0.7734' in n.ret, row(n) + ' | ' + n.ret)
T('R: pnorm(3.115, 3.1, 0.02)', round(Rr('pnorm(3.115,3.1,0.02)'), 4) == 0.7734, Rr('pnorm(3.115,3.1,0.02)')); T('R: pnorm(3.12, 3.1, 0.02) is the 0.8413 of the old line', round(Rr('pnorm(3.12,3.1,0.02)'), 4) == 0.8413)
rng = random.Random(5); bad = []; obad = 0; wid = set(); cnt = 0
for i in range(260):
    sd = 10 ** rng.uniform(-6, 5); mu = rng.choice([0, 1, -1]) * 10 ** rng.uniform(-2, 4); mu = float('%.4g' % mu)
    sd = max(float('%.3g' % sd), abs(mu) * 2e-8); x0 = float('%.12g' % (mu + sd * round(rng.uniform(-3.9, 3.9), rng.choice([1, 2, 3, 6]))))
    for f, l in ((N, bad), (V, None)):
        p = fr(f, (mu, sd, x0)); cnt += 1; assert p.err is None, (p.err, mu, sd, x0)
        r = row(p).replace('−', '-'); P1 = [t for t in p.pages[0][1] if t.startswith('P(X ≤')][0]
        if '<' in r.split(', pdf')[0] or '>' in r.split(', pdf')[0] or '<' in P1[8:]: continue
        x, z = nums(r)[:2]; pr = nums(P1)[0]; w = max(abs(Phi((x - mu) / sd) - pr), abs(Phi(z) - pr))
        if f == N and w > 0.000101: bad.append((mu, sd, x0, r, P1))
        if f == V and w > 0.000101: obad += 1
    wid |= set(widths(fr(N, (mu, sd, x0))))
O('of 260 random triples, those whose x0 or z gives another probability than the one shown', obad)
T('260 random triples: the x0 and the z shown give the P shown, to its last digit', not bad, bad[:3]); T('no text passes an edge in them', not wid, wid)
n = fr(N, (0, 1, 1)); o = fr(V, (0, 1, 1)); T('round numbers read as before: N(0, 1), x0 = 1', row(n) == row(o) and n.ret == o.ret, row(n))
n = fr(N, (0, 1, 0.004)); O('Norm3(0, 1, 0.004)', fr(V, (0, 1, 0.004)).ret); T('a small x0', 'P(X ≤ 0.004) = 0.5016;' in n.ret, n.ret)
n = S(N, [XY(150, 113), K(4)], args=(0, 1, 1)).go()
ev = [XY(314, 190 - int(.9 * 153)), K(4)]; o = S(V, ev, args=(0, 1, 1)).go(); n = S(N, ev, args=(0, 1, 1)).go(); q = lambda p: [t for t in p.all() if t.startswith('p = ')][0]
O('inverse, p = 0.900', q(o) + ' | ' + o.ret); T('the inverse: P(X <= 1.2816) = 0.9000', '1.2816' in q(n), q(n) + ' | ' + n.ret + ' | R qnorm %.6f' % Rr('qnorm(0.9)'))
print('2. sigma-, sigma+')
def T0(p):   # the shading's columns as (x, y1, y2), the old lines and the new one-column rectangles alike
    return sorted((i[0] if i[0]=='P' else 'L',) + ((i[1], min(i[2],i[4]), i[3], max(i[2],i[4]), i[-1]) if i[1]==i[3] else tuple(i[1:])) for i in p.scr[-1] if i[0] in 'LP' or i[0]=='R' and i[1]==i[3])
for f, w in ((V, 'before'), (N, 'after')):
    p = S(f, [K(8), K(12), K(2), K(4)], args=(0, 1, 1)).go(); c = [round(z[2] * G1, 2) for z in p.pages]
    if w == 'before': O('seconds on a G1: first picture, mu+, sigma-, sigma+', c); co = c; ov = p
    else: T('sigma- and sigma+ take under 70% of the time' , c[2] < .7 * co[2] and c[3] < .7 * co[3], c); T('the last picture after sigma-, sigma+ is the old one, but for the words changed', [t for t in p.lastp() if not t.startswith('Press ')] == ov.lastp() and T0(p) == T0(ov))
print('3. a key with no use here')
for f, w in ((V, 'before'), (N, 'after')):
    p = S(f, [K(22), K(22), K(8), K(4)], args=(0, 1, 1)).go(); c = [round(z[2] * G1, 2) for z in p.pages]
    if w == 'before': O('seconds after key 22', c[1])
    else: T('key 22 draws nothing; the next key works', c[1] < .02 and c[2] < .02 and p.has('μ = 0.250'), c)
print('4. the menu is named'); O('Ent on the picture', ov.has('Ent')); T('"Press Enter for the menu." on the picture, inside the edge', p.has('Press Enter for the menu.') and not widths(p))
print('5. what 0 does'); p = S(N, [K(2), K(47), K(30), P(1), K(4), K(4)], args=(0, 1, 1)).go()
T('0 = fit window: hint, help and menu', p.has('Press 0 to fit the plot.') and any('Fit the window to the bell' in z for z in p.menus2[0][1]) and any('0 fits the window.  Enter opens the menu.' in t for t in p.all()) and p.err is None, p.err)
print('6. random use, plain and with lists typed (a wrapper gives the three arguments)')
for li in ('', '1'):
    os.environ.pop('LISTS', None)
    if li: os.environ['LISTS'] = '1'
    e = set(); l = set()
    for sd in range(1, 13):
        w = Walker(N, seed=sd, events=120, extra='EXPORT NWR() BEGIN RETURN Norm3(%s); END;' % ['0,0,0', '100,15,107.5', '-12.5,0.03,-12.49', '1000000000,11.25,1000000013'][sd % 4]).go(); e |= {w.err} - {None}; l |= set(w.overs)
    T('12 random walks of 120 events' + (' with lists' if li else ''), not e and not l, [e, l] if e or l else '')
end()
