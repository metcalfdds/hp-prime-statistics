"""test_Norm3.py -- the four-point standard (verify/standard/README.md) for Norm3 beta ver04: the unusual entries of point 1, and
of points 2 and 3 what a program can test. Run from any folder; no network, no R. One PASS or FAIL line for each check.
Expected probabilities: R 4, pnorm(x, m, s), both tails, printed to 10 digits and copied here."""
import os, sys, re, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'round105', 'test'))
from fin5 import *
N = new('programs/Norm3_beta_ver11.txt'); E = [0]
def run(a, ev=(), **k): E[0] += 1; return S(N, list(ev) + [K(4)], args=a, prec=True, **k).go()
num = lambda t: float(t.replace(',', '').replace('−', '-'))
def rd(tx):
    "the numbers of one picture: mean, SD, x0, z, density, both probabilities, each as (sign, number, decimals)"
    o = {}
    for t in tx:
        for k, pat in (('m', r'^Normal  μ (.) (-?-?[\d,.]+\d)'), ('s', r'^Normal .*σ (.) ([\d,.]+\d)'), ('x', r'x₀ (.) (-?[\d,.]+\d)'), ('z', r'^(?:x₀|p =).* z (.) (-?[\d,.]+\d)'), ('d', r'pdf (.) ([\d,.]+\d)'), ('lo', r'^P\(X ≤ x₀\) (.) ([\d.]+)'), ('hi', r'^P\(X > x₀\) (.) ([\d.]+)'), ('p', r'^p (=) ([\d.]+)')):
            q = re.search(pat, t)
            if q and not (k == 'x' and t.startswith('P(')): o[k] = (q[1], num(q[2]), len(q[2].partition('.')[2]))
    return o
def hold(tx):
    "point 2: the arithmetic with the numbers shown; '' if it holds"
    v = rd(tx)
    if 'lo' not in v: return ''
    if any(k not in v for k in 'mszx') or 'hi' not in v: return 'a number is missing: %s' % v
    L, H = v['lo'], v['hi']
    for a in (L, H):
        if a[0] == '=' and not 0.0001 <= a[1] <= 0.9999: return 'a probability shown as 0 or 1: %s' % (a,)
    if L[0] == H[0] == '=' and abs(L[1] + H[1] - 1) > .00011: return 'the two do not add up to 1'
    if v['z'][0] == '=':
        p = Phi(v['z'][1])
        if L[0] == '=' and abs(p - L[1]) > .000101 or L[0] == '<' and p > .00011 or L[0] == '>' and p < .99989: return 'z %s does not give P %s' % (v['z'], L)
        if all(v[k][0] == '=' for k in 'msx'):
            z = (v['x'][1] - v['m'][1]) / v['s'][1]
            if abs(z - v['z'][1]) > 1.06e-4 + 1.5e-5 * abs(z): return '(%s - %s) / %s = %.5f, shown z = %s' % (v['x'][1], v['m'][1], v['s'][1], z, v['z'][1])
    return ''
def every(p):
    b = [h for _, t, _ in p.pages for h in [hold(t)] if h]; w = widths(p)
    return [p.err] if p.err else b[:2] + w[:2]
print('POINT 1. the three numbers')
R = [(0,1,0,0.5,0.5,0),(0,1,1,0.8413447461,0.1586552539,1),(0,1,-1,0.1586552539,0.8413447461,-1),(0,1,1.96,0.9750021049,0.02499789515,1.96),(0,1,-1.96,0.02499789515,0.9750021049,-1.96),
 (0,1,2.5758,0.9949995763,0.005000423738,2.5758),(0,1,3.5,0.9997673709,0.000232629079,3.5),(0,1,3.89,0.9999498779,5.0122111e-05,3.89),(0,1,3.9,0.9999519037,4.809634402e-05,3.9),(0,1,-3.72,9.961138898e-05,0.9999003886,-3.72),
 (0,1,-3.719,0.0001000065259,0.9998999935,-3.719),(0,1,4,0.9999683288,3.167124183e-05,4),(0,1,8,1,6.220960574e-16,8),(0,1,-40,0,1,-40),(0,1,1000000,1,0,1000000),(0,1,-1000000,0,1,-1000000),
 (100,15,130,0.9772498681,0.02275013195,2),(100,15,107.5,0.6914624613,0.3085375387,0.5),(500,100,500,0.5,0.5,0),(3.1,0.02,3.115,0.7733726476,0.2266273524,0.75),(3.1,0.0234567,3.115,0.738743385,0.261256615,0.6394761411),
 (1000,0.5,1000.25,0.6914624613,0.3085375387,0.5),(1000000,0.01,1000000.0125,0.8943502255,0.1056497745,1.25),(1000000,1000000,2000000,0.8413447461,0.1586552539,1),(1,0.0001,1.00015,0.9331927987,0.06680720127,1.5),
 (0.0001,0.0001,0.0003,0.9772498681,0.02275013195,2),(0,10000000000,10000000000,0.8413447461,0.1586552539,1),(10**12,10**10,10**12,0.5,0.5,0),(-10**12,10000,-999999995000,0.6914624613,0.3085375387,0.5),(0,1e-9,1e-9,0.8413447461,0.1586552539,1),
 (12345678.123,1234.5678,12346000,0.6028459301,0.3971540699,0.2607203914),(-12.5,0.03,-12.49,0.6305586598,0.3694413402,0.3333333333),(0,0.0006,0.0006,0.8413447461,0.1586552539,1),(0.0123,0.0456,0.05,0.7958118557,0.2041881443,0.826754386)]
def same(v, p): return v[0] == '<' and v[1] == .0001 and p < .0001 or v[0] == '>' and v[1] == .9999 and p >= .99995 or v[0] == '=' and p >= .0001 and p < .99995 and abs(v[1] - p) <= .0000501
for m, s, x, lo, hi, z in R:
    p = run((m, s, x)); v = rd(p.pages[0][1]) if p.pages else {}; rl = re.search(r'\) ([=<>]) ([\d.]+)', p.ret or ' ')
    T('mean %s, SD %s, x %s' % (m, s, x), v and same(v['lo'], lo) and same(v['hi'], hi) and abs(v['z'][1] - z) <= 5.01e-5 * max(1, abs(z) * 1e-4) and rl and (rl[1], float(rl[2])) == v['lo'][:2] and not every(p), every(p) or 'P %s %s, %s %s' % (v['lo'][:2] + v['hi'][:2]))
print('      refused, with the numbers that are allowed')
for a, w in [((0, 1, 1.0001e12), 'from -1E12 to 1E12'), ((-1.0001e12, 1e10, 0), 'from -1E12 to 1E12'), ((0, 1, 1e49), 'from -1E12 to 1E12'), ((0, 1, 1e60), 'from -1E12 to 1E12'), ((0, 1.0001e10, 0), 'at most 1E10'), ((0, 1e55, 0), 'at most 1E10'),
             ((0, 9.99e-10, 0), 'at least 0.000000001 and at least |μ|/100,000,000'), ((1e6, 1e-3, 1e6), 'at least 0.000000001 and at least |μ|/100,000,000'), ((5, 0, 1), 'must be > 0'), ((0, 0, 5), 'must be > 0'), ((5, -1, 1), 'must be > 0'),
             ((0, 1, 1000001), 'at most 1,000,000 σ'), ((0, 1, -1000001), 'at most 1,000,000 σ'), ((0, 1e-9, 1), 'at most 1,000,000 σ'), (([1, 2], 1, 1), 'three numbers'), ((1, [1], 1), 'three numbers'), ((1, 1, []), 'three numbers'), (('a', 1, 1), 'three numbers')]:
    p = run(a)
    T('refused: %s' % (a,), p.err is None and not p.pages and w in str(p.ret), p.err or p.ret)
p = run((0, 0, 0)); T('three zeros, the form of the Program Catalog as it opens: N(0, 1), x = 1, and page 2 of the help says so', 'N(0.000, 1.000), P(X ≤ 1.00) = 0.8413' in p.ret)
print('POINTS 1 and 2. keys, soft keys, menu')
def final(p): return p.G['EP_NORM_MU'], p.G['EP_NORM_SD'], p.G['EP_NORM_X0']
near = lambda a, b: all(abs(x - y) <= 1e-9 * max(1, abs(y)) for x, y in zip(a, b))
for nm, ev, w in [('mean down', K(7), (-.25, 1, 1)), ('mean up', K(8), (.25, 1, 1)), ('SD down', K(12), (0, .8, 1)), ('SD up', K(2), (0, 1.25, 1)), ('x down', K(45), (0, 1, .8)), ('x up', K(50), (0, 1, 1.2)), ('0', K(47), (0, 1, 1)),
                  ('soft key 1', T_(1), (-.25, 1, 1)), ('soft key 2', T_(2), (.25, 1, 1)), ('soft key 3', T_(3), (0, .8, 1)), ('soft key 4', T_(4), (0, 1.25, 1)), ('View', T_(5), (0, 1, 1))]:
    p = run((0, 1, 1), [ev]); T('%s: mean, SD, x' % nm, near(final(p), w) and not every(p), every(p) or final(p))
p = S(N, [T_(6)], args=(0, 1, 1)).go(); E[0] += 1; T('Quit leaves', p.ended and 'P(X ≤ 1.00) = 0.8413' in p.ret)
p = run((0, 1, 1), [K(12)] * 7 + [K(2)] * 3); T('seven steps of SD down and three up: 1.25 ^ -4 = 0.4096, and each picture holds', near(final(p), (0, .4096, 1)) and rd(p.pages[-1][1])['s'][1] == .4096 and not every(p), every(p) or p.pages[-1][1][-4:-2])
p = run((0, .00012, .0001), [K(12)] * 3); T('SD down stops at 0.0001', near(final(p), (0, .0001, .0001)) and not every(p), every(p) or final(p))
p = run((0, .00002, 0), [K(12)]); T('SD down never raises a smaller SD that was typed', near(final(p), (0, .00002, 0)), final(p))
p = run((0, 9e9, 0), [K(2)] * 2); T('SD up stops at 1E10', near(final(p), (0, 1e10, 0)) and not every(p), final(p))
p = run((1e6, .01, 1e6), [K(12)] * 1); T('SD down stops at |mean| / 100,000,000', near(final(p), (1e6, .01, 1e6)), final(p))
p = run((0, 1, 1), [K(8)] * 24); T('mean moved 24 steps, out of the window: 6, z = -5, and the way back is shown', near(final(p), (6, 1, 1)) and not every(p) and 'Press 0 to fit the plot.' in p.pages[-1][1], every(p))
p = run((0, 1, 1), [K(8)] * 24 + [K(47)]); T('0 fits the window again: the hint is gone', '0 = fit window' not in p.pages[-1][1])
p = run((0, 1, 1), [K(50)] * 40); T('x moved 40 steps past the edge: the window follows, each picture holds', p.G['EP_NORM_X0'] > 8 and not every(p), every(p) or final(p))
p = run((0, 1, 1), [K(45)] * 45); T('x moved 45 steps down', p.G['EP_NORM_X0'] < -8 and not every(p), every(p) or final(p))
b0 = run((0, 1, 1)).pages[-1][1]
p = run((0, 1, 1), [K(30), P(0)]); T('Cancel at the menu: the same picture', p.pages[-1][1] == b0 and near(final(p), (0, 1, 1)))
p = run((0, 1, 1), [K(30), P(1), K(30), XY(100, 100)]); hp = [t for q in p.pages for t in q[1]]; T('Help: two pages, a key and a tap turn them, then the same picture', p.pages[-1][1] == b0 and any('help 1/2' in t for t in hp) and any('help 2/2' in t for t in hp) and not every(p), every(p))
p = run((0, 1, 1), [K(30), P(2), K(30), P(2), K(30), P(2), K(30), P(2)]); T('four views and back', p.pages[-1][1] == b0 and not every(p) and len({str(q) for q in p.scr}) == 4)
p = run((0, 1, 1), [K(8)] * 9 + [K(30), P(3)]); T('the menu fits the window', '0 = fit window' not in p.pages[-1][1] and not every(p)); p = S(N, [K(30), P(4)], args=(0, 1, 1)).go(); T('the menu quits', p.ended)
print('POINT 1. the finger')
bad = []; ct = 0
for a in ((0, 1, 1), (100, 15, 107.5), (3.1, .02, 3.115), (-1e6, 400, -1e6)):
    for x in range(24, 303, 9):
        for y in (187, 45):
            p = run(a, [XY(x, y)]); ct += 1; b = every(p); m, s, x0 = final(p); xx = a[0] - 4 * a[1] + (max(25, x) - 24) / 278 * 8 * a[1]; v = rd(p.pages[-1][1])
            if b: bad.append((a, x, y, b))
            elif 'p' in v:
                if abs(Phi((x0 - m) / s) - v['p'][1]) > .00051: bad.append((a, x, y, 'inverse', v))
            elif m == a[0] and abs(x - 163) > 6 and abs(x0 - xx) > .063 * a[1]: bad.append((a, x, y, x0, xx))
T('%d touches over the whole plot, four settings: x is where the finger is, to 1/100 of the window, and each picture holds' % ct, not bad, bad[:2] or '')
# the inverse: R qnorm(p), copied
Q = {.005: -2.575829, .01: -2.326348, .025: -1.959964, .05: -1.644854, .1: -1.281552, .25: -.6744898, .5: 0, .75: .6744898, .9: 1.281552, .95: 1.644854, .975: 1.959964, .99: 2.326348, .995: 2.575829}
got = {}; bad = []
for y in range(37, 191):
    p = run((0, 1, 1), [XY(310, y)]); b = every(p); v = rd(p.pages[-1][1]); g = v['p'][1]; got[g] = v['x'][1]
    if b or abs(v['x'][1] - ni(p, g)) > 5.1e-5 or abs((190 - y) / 153 - g) > .0055: bad.append((y, b, v))
T('154 heights on the 0-1 axis: p in steps of 0.01, x is its quantile', not bad and len(got) >= 101, bad[:2] or '%d different p, %s to %s' % (len(got), min(got), max(got)))
T('quantiles against R: 0.005 to 0.995', all(q in got and abs(got[q] - z) < 5.1e-5 for q, z in Q.items()), [(q, got.get(q)) for q, z in Q.items() if q not in got or abs(got[q] - z) >= 5.1e-5])
p = run((0, 1, 1), [XY(24 + 139, 60)]); T('a press on the mean line and no move: the mean stays', near(final(p), (0, 1, 1)), final(p))
for x, y in ((10, 100), (100, 10), (100, 205), (315, 5)): p = run((0, 1, 1), [XY(x, y)]); T('a touch outside the plot (%d, %d) changes nothing' % (x, y), p.pages[-1][1] == b0)
print('POINT 2. each picture, in long use')
b = []; n = 0
for sd in range(1, 9):
    rg = random.Random(sd); a = [(0, 1, 1), (3.1, .0234567, 3.115), (100, 15, 107.5), (-12.5, .03, -12.49)][sd % 4]
    ev = [rg.choice([K(7), K(8), K(12), K(2), K(45), K(50), K(47), XY(rg.randint(24, 302), rg.randint(37, 190)), XY(310, rg.randint(37, 190))]) for _ in range(45)]
    p = run(a, ev); n += len(p.pages); b += every(p)
T('%d pictures in 8 long sessions: (x - mean) / SD with the numbers shown is the z shown, z gives P, the two P add up to 1' % n, not b, b[:3] or '')
print('POINT 3. what the program chooses is said on the help')
hp = ' '.join(hp)
for w in ('μ by σ/4', '1/40 of the window', 'σ/1.25 or 1.25σ', '1/100 of the window', '0.005 to 0.995 in steps of 0.01', '0.025 and 0.975', '0.000000001 to 1E10', '|μ|/100,000,000', 'stops at 0.0001', '-1E12 to 1E12', 'at most 1,000,000 σ', '0, 0, 0 typed', 'rounds only what it shows', '< 0.0001 and > 0.9999', 'nearer 0 than 0.0005'):
    T('said: ' + w, w in hp)
print('ROUND 142. the approved line on a call from Home, and the first page of Help')
W142 = 'Teaching aid only. Not validated for clinical, forensic, or legal use.'
class S142(S):
    "notes how many screens had been shown when each message box came"
    def b_MSGBOX(s, t, *a): s.at = getattr(s, 'at', []) + [len(s.pages)]; return S.b_MSGBOX(s, t, *a)
p = S142(N, [K(4)], args=(100, 15, 115), prec=True).go(); E[0] += 1
T('Norm3(100,15,115) from Home: one box with the approved line, and it comes before the picture', p.said == [W142] and p.at == [0] and p.err is None and len(p.pages) >= 1 and 'P(X ≤ 115.00) = 0.8413' in str(p.ret), (p.said, getattr(p, 'at', None), p.ret))
b = [r[:3] for r in R if run(r[:3]).said != [W142]]; T('each of the %d calls of point 1: the same one box' % len(R), not b, b[:3])
p = run((0, 1, 1), [K(8)] * 5 + [K(45)] * 3 + [XY(100, 100), K(30), P(1), K(30), XY(100, 100), K(30), P(2)]); T('keys, a touch, Help and a view after it: the box is not shown again', p.said == [W142] and not every(p), every(p) or p.said)
b = [(a, p.said) for a in ((5, 0, 1), (0, 1, 1000001), (0, 1.0001e10, 0), (0, 1, 1e49), (0, 9.99e-10, 0)) for p in [run(a)] if p.said or p.pages]; T('a call that is refused: its sentence comes back, with no box and no picture', not b, b[:2])
import ppl as ppl142
ppl142.FIRST_RUN = True          # the pages of the first run are shown from here on (the checks above run without them, as before round 133)
p = run((0, 0, 0), [K(30)]); T('three zeros (Run in the Program Catalog): the first page carries the line, and no box comes', p.said == [] and len(p.pages) > 1 and W142 in p.pages[0][1] and 'Norm3: try this first' in p.pages[0][1] and 'N(0.000, 1.000), P(X ≤ 1.00) = 0.8413' in str(p.ret), (p.said, p.pages[0][1][:2] if p.pages else '', p.ret))
p = run(('a', 1, 1), [K(30)]); T('a text where a number belongs: the first page with the line, then the sentence, and no box', p.said == [] and p.pages and W142 in p.pages[0][1] and 'three numbers' in str(p.ret), (p.said, p.ret))
H9 = ['Light red shows the proportion of scores above x₀.', 'Blue shows the proportion at or below x₀.', 'In the opening example, x₀ is 115.', 'Change x₀ and the two proportions change, too.', 'They describe the group, not your test grade.',
      'μ is the mean. σ is the standard deviation.', 'x₀ is the score that divides the two areas.', 'The probability density function (pdf) gives', 'curve height. The S-curve shows the proportion ≤ x.']
p = run((100, 15, 115), [K(30), P(1), K(30), K(30), XY(100, 100)]); h1 = next((t for _, t, _ in p.pages if 'Help: reading the result' in t), [])
T('the first page of Help: its title, the nine approved lines in their order, and the way on', h1[:1] == ['Help: reading the result'] and h1[1:10] == H9 and 'Press any key or tap the screen for more help.' in h1 and p.err is None and p.said == [W142], h1 or [t[:2] for _, t, _ in p.pages])
p = run((100, 15, 115), [K(50)] * 3 + [K(30), P(1), K(30), K(30), XY(100, 100)]); h2 = next((t for _, t, _ in p.pages if 'Help: reading the result' in t), [])
T('the dividing value changed (three steps up, 115 to 124), Help opened again: the same page', h2 == h1 and abs(p.G['EP_NORM_X0'] - 124) < 1e-9 and p.err is None, (h2[:3], p.G['EP_NORM_X0']))
ppl142.FIRST_RUN = False
print('entries tried: %d' % E[0]); end()
