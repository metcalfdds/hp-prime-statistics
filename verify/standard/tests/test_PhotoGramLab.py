"""test_PhotoGramLab.py: PhotoGramLab beta ver02 against points 1 to 3 of verify/standard/README.md.
Independent numbers: the row of a point from angles alone (row = 80 + 170 tan(angle below the level - tilt)), and every line of the
pages worked out again from the numbers that the page itself shows."""
from kit_lab import *
import glob
FILE = next(p for p in ('candidates/PhotoGramLab_beta_ver02.txt', 'programs/PhotoGramLab_beta_ver02.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'PHOTOGRAMLAB', quiet=('hjManyRun', 'hjMpRun'))
SRC = open(REPO + FILE, encoding='utf-8').read()
E1 = [K(30)]; END = [K(4)]; PM, TI, MN = '\u00b1', '\u00d7', '\u2212'
num = lambda t: float(t.replace(',', '').replace(MN, '-'))
CAM = {1: (260, 18), 2: (300, 22), 3: (150, 0)}
def row(c, Y, Z):
    hc, t = CAM[c]; return 80 + 170 * math.tan(math.atan2(hc - Z, Y) - math.radians(t))
def col(c, X, Y, Z):
    hc, t = CAM[c]; a = math.radians(t); return 100 + 170 * X / (Y * math.cos(a) + (hc - Z) * math.sin(a))
hor = lambda c: 80 - 170 * math.tan(math.radians(CAM[c][1]))
ver = lambda c: 80 + 170 / math.tan(math.radians(CAM[c][1])) if CAM[c][1] else 0
def setup(c, ref, sd): return E1 + ([S(6), P(8), P(c)] if c != 1 else []) + ([S(6), P(8), P(5)] if ref == 2 else []) + ([S(6), P(8), P(6), F(sd)] if sd else [])
def marks(r, c, ref, d=(0, 0, 0, 0)):
    "the four marks on the nearest pixel, as taps with Mark between them"
    Y, T = r.G['HJPY'], r.G['HJTRUE']; q = [row(c, Y, T), row(c, Y, 0)] + ([row(c, 600, 0), row(c, 600, 203.2)] if ref == 1 else [col(c, -121.92, 356.16, 0), col(c, 121.92, 356.16, 0)])
    q = [int(half(a + b, 0)) for a, b in zip(q, d)]
    ev = [TAP(60, 18 + q[0]), S(2), TAP(60, 18 + q[1]), S(2)] + ([TAP(60, 18 + q[2]), S(2), TAP(60, 18 + q[3])] if ref == 1 else [TAP(4 + q[2], 150), S(2), TAP(4 + q[3], 150)])
    return q, ev
shr = lambda b, t, h, V: (b - t) / (b - h) * ((V - h) / (V - t) if V else 1)
# ---- point 2: the main page, the page Math and the page Margin of error, worked out again from the numbers they show ----
def photo(c, ref, sd, d=(0, 0, 0, 0)):
    r0 = L.run(setup(c, ref, sd) + END); q, ev = marks(r0, c, ref, d); T = r0.G['HJTRUE']; bad = []
    r = L.run(setup(c, ref, sd) + ev + [S(4), K(4), S(6), P(2), K(4), S(3)] + END)
    if r.err or r.msgs: return False, (r.err, r.msgs), q
    pg = pages(r); chk = txt(r, pg[-1]); mg = txt(r, pg[-3]); mt = txt(r, pg[-5]); mn = txt(r, pg[-6]); H, V = half(hor(c), 1), half(ver(c), 1); S_ = 203.2 if ref == 1 else 243.84
    want = lambda t, w: bad.append((w, t[-12:])) if not any(mi(z).startswith(w) for z in t) else None
    p = half(shr(q[1], q[0], H, V), 4)
    if ref == 1: k = half(shr(q[2], q[3], H, V), 4); hc = half(S_ / k, 1); nv = half(S_ * (q[1] - q[0]) / (q[2] - q[3]), 1); want(mt, "Camera's height = 203.2/%s = %s cm" % (fx(k, 4), fx(hc, 1)))
    else:
        R = half(row(c, 356.16, 0), 1); f = half(math.sqrt((V - 80) / (V - H)), 4) if V else 1; hc = half(S_ * (R - H) / (q[3] - q[2]) * f, 1); nv = half(S_ * (q[1] - q[0]) / (q[3] - q[2]), 1)
        want(mt, "Camera's height = ") if not any(fx(hc, 1) + ' cm' in z for z in mt) else None
    E = half(hc * p, 1); want(mt, "Person's height = %s %s %s = %s cm" % (fx(hc, 1), TI, fx(p, 4), fx(E, 1)))
    if not any('= %s cm' % fx(nv, 1) in z and z.startswith('By pixels alone') for z in mt): bad.append(('pixels', nv))
    i = E / 2.54; i = half(i, 1); ft = '%d ft %s in' % (i // 12, fx(i - 12 * (i // 12), 1)); want(mn, 'Height: %s cm (%s)' % (fx(E, 1), ft))
    # the table: the root of the sum of the squares shown, the percents, the margin
    mv = [num(z[:-3]) for z in mg[mg.index('Head, row'):] if re.fullmatch(r'[\d,.]+ cm', z)]; mv, sh = mv[:7], mv[7]
    if len(mv) != 7 or abs(half(math.sqrt(sum(a * a for a in mv)), 2) - sh) > 1e-9: bad.append(('SD', mv, sh))
    m = half(1.96 * sh, 1); want(mg, '%s %s %s cm' % (fx(E, 1), PM, fx(m, 1))); want(mg, '1.96 %s %s = %s, for 95%%' % (TI, fx(sh, 2), fx(m, 1))); want(mn, '%s %s cm, the 95%% margin' % (PM, fx(m, 1)))
    pc = [int(half(100 * a * a / sum(b * b for b in mv), 0)) for a in mv]; got = [int(z) for a, z in zip(mg, mg[1:]) if re.fullmatch(r'[\d,.]+ cm', a) and re.fullmatch(r'\d+', z)][:7]
    if got != pc: bad.append(('percents', got, pc))
    e = half(E - T, 1); want(chk, 'Yours %s, real height %s cm: error %s%s cm' % (fx(E, 1), fx(T, 1), '+' if e > 0 else '', fx(e, 1)))
    if d == (0, 0, 0, 0) and abs(E - T) > 6: bad.append(('far off', E, T))
    if r.G['PG_VALS'][:4] != [E, sh, nv, 1]: bad.append(('PG_VALS', r.G['PG_VALS']))
    return not bad, bad[:3], q
for c in (1, 2, 3):
    for ref in (1, 2):
        res = [photo(c, ref, sd) for sd in (1, 77, 9999)]; C.ok('camera %d, %s: the page Math, the table of the margin, the main page and Check agree with their own numbers (3 photos)' % (c, 'door' if ref == 1 else 'tiles'), all(x[0] for x in res), next((x[1:] for x in res if not x[0]), ''))
res = [photo(1, 1, 5, d) for d in ((-9, 9, 9, -9), (9, -9, -9, 9), (0, 0, -40, 0), (-40, 8, 0, 12))]; C.ok('  and with marks that are far off', all(x[0] for x in res), next((x[1:] for x in res if not x[0]), ''))
C.ok('the true rows of the first photo give its height by angles alone', abs(260 * shr(row(1, 400, 0), row(1, 400, 170), hor(1), ver(1)) - 170) < 1e-9)
# ---- point 1: the forms ----
st = lambda r: (r.G['HJCAM'], r.G['HJREF'], r.G['HJSEED'], r.G['HJNO'])
refusals(L, 'Seed', E1 + [S(6), P(8), P(6)], [5], {0: ([-1, 10000, 2.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', st, END)
r0 = L.run(E1 + END); q, ev = marks(r0, 1, 1); PL = E1 + ev; T0 = r0.G['HJTRUE']; H = 24.8; V = 603.2
top = [math.floor(10 * v + 1e-9) / 10 for v in (min(q[1] - q[0], q[2] - q[3]) / 10, (min(q[1], q[2]) - H) / 10, (V - max(q[1], q[2])) / 10, 20.32)]
OUT = [K(4), K(4)]; sd = lambda r: r.G['HJSD']
refusals(L, 'SDs', PL + [S(6), P(2), S(2)], [.5, .5, 30, .5], {i: ([-.1, top[i] + .1, -1000, 1000000], ('from 0 to %s ' % (fx(top[i], 1) if top[i] % 1 else fx(top[i], 0)), 'nothing was changed')) for i in range(4)}, '', sd, OUT)
r = L.run(PL + [S(6), P(2), S(2), F(0, 0, 0, 0)] + OUT); C.ok('all four SDs 0: refused, because no measurement is exact', len(r.msgs) == 1 and 'above 0' in r.msgs[0] and sd(r) == [.5, .5, 30, .5], r.msgs)
r = L.run(PL + [S(6), P(2), S(2), F(.0001, 0, 0, 0), S(1)] + OUT); C.ok('an SD of 0.0001 for a mark: taken; Many says that the height\'s SD is too small to draw', len(r.msgs) == 1 and 'below 0.1 cm' in r.msgs[0] and not r.err, r.msgs or r.err)
r = L.run(setup(3, 1, 0) + marks(L.run(setup(3, 1, 0) + END), 3, 1)[1] + [S(6), P(2), S(2), F(0, 0, 30, 0), S(1)] + OUT); C.ok('only the uprights\' SD, and a level camera, where it moves nothing: the same sentence, and no division by 0', len(r.msgs) == 1 and 'below 0.1 cm' in r.msgs[0] and not r.err, r.msgs or r.err)
refusals(L, 'Sizes of the sources', E1 + [S(6), P(3), S(2)], [3, 4, 2, 10, 4], {i: ([-1, u + 1, 1000000], ('from 0 to %d,' % u,)) for i, u in enumerate((15, 30, 20, 50, 15))}, '', lambda r: r.G['HJAM'], OUT)
refusals(L, 'New estimate', E1 + [S(6), P(4), S(2)], [180], {0: ([49, 251, 0, -5, 1000000, .0001], ('from 50 to 250 cm',))}, '', lambda r: r.G['HJKW'], OUT)
fit = lambda r: (r.G['HJFE'], r.G['HJFM'], r.G['HJFP'])
refusals(L, 'How many people fit', E1 + [S(6), P(5), S(1)], [178, 4, 100000], {0: ([129, 211, 0, -178, 1000000], ('from 130 to 210',)), 1: ([0, 41, -4, .0999], ('from 0.1 to 40',)), 2: ([99, 100000001, 0, -100, 1000.5], ('from 100 to 100,000,000', 'whole'))}, '', fit, OUT)
own = lambda r: (r.G['HJOWN'], r.G['HJOS']); OW = E1 + [S(6), P(6)]; g1, g2 = [198, 4826, 203.2], [769, 336, 1141, 544]; s0 = own(L.run(OW + OUT)); n = 0
for f1, f2, w in (([198, 4826, 9.9], g2, 'from 10 to 1,000 cm'), ([198, 4826, 1000.1], g2, 'from 10 to 1,000 cm'), ([198, 4826, 0], g2, 'from 10 to 1,000 cm'), ([198, 4826, -203.2], g2, 'from 10 to 1,000 cm'), ([198, 1000001, 200], g2, '1,000,000'), ([759.5, 4826, 200], g2, 'horizon must be 10 rows'),
                  ([198, 1150.9, 200], g2, 'uprights must meet'), ([198, 188.5, 200], g2, 'uprights must meet'), (g1, [769, 759.5, 1141, 544], "reference's top"), (g1, [769, 336, 1141, 1131.5], 'head must be'), (g1, [0, 0, 0, 0], "reference's top"), ([0, 0, 1000], [1000000, 950000, 1000000, 0], 'above 100 m')):
    r = L.run(OW + [S(1), F(*f1), F(*f2)] + OUT); C.ok('Your own photo, %s and %s: refused, nothing changed' % (f1, f2), len(r.msgs) == 1 and w in r.msgs[0] and 'Nothing was changed' in r.msgs[0] and own(r) == s0 and not r.err, r.msgs or r.err)
r = L.run(OW + [S(1), CANCEL, S(1), F(*g1), CANCEL, S(2), CANCEL, S(2), F(0, 0, 1, 1), CANCEL, S(3), CANCEL] + OUT); C.ok('Your own photo: Cancel at each of its six forms, nothing changed', own(r) == s0 and not r.msgs and not r.err)
for f1, f2, w in (([0, 0, 0, 0], [1, 1, 2, 2], 'must be different'), ([0, 0, 1, 1], [5, 0, 6, 1], 'parallel'), ([0, 0, 0, 1000001], [1, 1, 2, 2], '1,000,000'), ([0, 0, 1000, 0], [0, 200, 1000, 199.9], 'far away')):
    r = L.run(OW + [S(2), F(*f1), F(*f2)] + OUT); C.ok('Meet, %s and %s: refused with the reason' % (f1, f2), any(w in m for m in r.msgs) and own(r) == s0 and not r.err, r.msgs or r.err)
# ---- the page Your own photo, from the numbers it shows; cameras looking down, up and level ----
bad = []; n = 0
for hc, t, Yp, Hp, Yr, Hr in ((260, 18, 330, 178, 600, 203.2), (150, 0, 400, 165, 500, 100), (120, -8, 420, 181.3, 380, 203.2), (400, 30, 500, 150, 450, 91.44), (170, 2, 300, 199, 600, 30), (1000, 12, 3000, 172, 3300, 250)):
    R = lambda Y, Z: half(8 * (80 + 170 * math.tan(math.atan2(hc - Z, Y) - math.radians(t))), 1); h = half(8 * (80 - 170 * math.tan(math.radians(t))), 1); v = half(8 * (80 + 170 / math.tan(math.radians(t))), 1) if t else 0
    r = L.run(OW + [S(1), F(h, v, Hr), F(R(Yr, 0), R(Yr, Hr), R(Yp, 0), R(Yp, Hp))] + OUT); p = ' '.join(txt(r, pages(r)[-2])); n += 1
    a, b = half(shr(R(Yr, 0), R(Yr, Hr), h, v), 4), half(shr(R(Yp, 0), R(Yp, Hp), h, v), 4); E = half(Hr * b / a, 1)
    if r.err or 'reference %s, person %s' % (fx(a, 4), fx(b, 4)) not in p or '%s/%s = %s cm' % (fx(b, 4), fx(a, 4), fx(E, 1)) not in p or abs(E - Hp) > 1.2: bad.append((hc, t, E, Hp, r.err, r.msgs, p[-200:]))
C.ok('Your own photo: %d photos of cameras that look down, level and up: the page agrees with its numbers and with the real height' % n, not bad, bad[:1] or '')
# ---- the class study: lists of every kind ----
CL = E1 + [S(6), P(4)]; name = lambda r: r.G['HJKN']
for D1, D2, w in (([], [], 'empty'), ([160], [160], '3 to 100'), ([160, 170], [160, 170], '3 to 100'), ([160.] * 101, [160.] * 101, '3 to 100'), ([160, 170, 180], [160, 170], 'D1 has 3 numbers and D2 has 2'), ([1e6, 160, 160], [160] * 3, '50 to 250'), ([.0001, 160, 160], [160] * 3, '50 to 250'), ([160] * 3, [160, 49.9, 160], '50 to 250'), ([160] * 3, [160, 'x', 160], 'a number')):
    r = L.run(CL + [S(1), P(3)] + OUT, H={'D1': D1, 'D2': D2}); C.ok('lists of %d and %d, %s: refused, the old data stand' % (len(D1), len(D2), w), len(r.msgs) == 1 and w in r.msgs[0] and 'made-up' in name(r) and not r.err, r.msgs or r.err)
T975 = {3: 4.303, 4: 3.182, 5: 2.776, 12: 2.201, 100: 1.984}          # a printed t table, 2 df's last digit rounded
for nm, M, d in (('3 people', [160, 170, 180], [1, 2, 3]), ('all errors the same', [160, 170, 180, 190], [2, 2, 2, 2]), ('all errors 0', [160, 170, 180], [0, 0, 0]), ('ties', [170] * 5, [0, 0, 1, 1, -1]), ('one far out', [160, 165, 170, 175, 180], [0, 1, 0, -1, 60]), ('100 people', [150 + i % 50 for i in range(100)], [(i * 7) % 11 - 5 for i in range(100)]), ('an end at 0.0', [170] * 3, [1.5, 2.5, 3.5])):
    r = L.run(CL + [S(1), P(3), S(2), F(182.5)] + OUT, H={'D1': [a + b for a, b in zip(M, d)], 'D2': M}); t = [mi(z) for z in txt(r, pages(r)[-2])]; u = [mi(z) for z in txt(r, pages(r)[-3])]
    n = len(d); a = math.fsum(d) / n; s = math.sqrt(math.fsum((x - a) ** 2 for x in d) / (n - 1)); c = T975[n] * s / math.sqrt(n); p = T975[n] * s * math.sqrt(1 + 1 / n); sg = lambda x, k: ('+' if half(x, k) > 0 else '') + fx(half(x, k) + 0., k); lo, hi = half(a - c, 1), half(a + c, 1)
    w = '0 is at the edge of it' if s > 0 and (lo == 0 or hi == 0) else 'run too high' if lo > 0 else 'run too low' if hi < 0 else '0 is in it'; q_ = half(182.5 - half(a, 2), 1); q2 = half(p, 1)
    ok = not r.err and any('%d people.  Bias, the average error: %s cm.  SD: %s cm' % (n, sg(a, 2), fx(s, 2)) in z for z in t) and any('%s to %s cm (t = ' % (sg(a - c, 1), sg(a + c, 1)) in z for z in t) and any(w in z for z in t)
    ok = ok and any('Estimate 182.5, less the bias: %s %s %s cm, 95%%' % (fx(q_, 1), PM, fx(q2, 1)) in z for z in t) and any('So from %s to %s cm' % (fx(q_ - q2, 1), fx(q_ + q2, 1)) in z for z in t) and any('One more person: estimate %s %s %s %s cm' % ('+' if half(a, 2) < 0 else MN, fx(abs(a), 2), PM, fx(p, 1)) in z for z in u)
    C.ok('class study, %s: every number and the sentence ("%s")' % (nm, w), ok, '' if ok else t[-6:])
# ---- how many people fit ----
Phi = lambda x: .5 * math.erfc(-x / math.sqrt(2)); fs = lambda x: next(fx(x, d) for d in (0, 1, 2) if d == 2 or abs(half(x, d) - half(x, 2)) < 1e-9)
for a, m, p in ((130, .1, 100), (210, 40, 100000000), (178.25, 3.33, 5000), (161.3, 6.9, 1000), (199.9, .1, 100)):
    r = L.run(E1 + [S(6), P(5), S(1), F(a, m, p)] + OUT); t = [mi(z) for z in txt(r, pages(r)[-2])]; M, W = [100 * (Phi((a + m - u) / s) - Phi((a - m - u) / s)) for u, s in ((175.3, 7.5), (161.3, 6.9))]; k = half(p * (M + W) / 200, 0)
    C.ok('fit %s %s %s of %s: the range, both percents, the count' % (a, PM, m, p), not r.err and 'From %s to %s cm (%s %s %s):' % (fs(a - m), fs(a + m), fs(a), PM, fs(m)) in t and 'Men: %s%%' % fx(M, 1) in t and 'Women: %s%%' % fx(W, 1) in t and any('women, %s fit%s.' % (fx(k, 0), 's' if k == 1 else '') in z for z in t), t[-7:])
# ---- simulations: the seed, stopping early, the sentences ----
game = lambda sd, seed: (lambda r: (r.G['HJTRUE'], r.G['HJPX'], r.G['HJPY']))(L.run(E1 + [S(6), P(8), P(6), F(sd), S(1), S(6), P(3), K(4), S(1)] + END, seed=seed))
C.ok('the same seed twice, with the page of sources between: the same people', game(42, 1) == game(42, 2) != game(43, 1)); C.ok('  so with the seeds 1 and 9,999; a seed of 0 gives new people', game(1, 1) == game(1, 9) and game(9999, 1) == game(9999, 9) and game(0, 1) != game(0, 2))
def new(t, ev=[], sd=1):
    "the first two people of a session whose clock starts at t, on a calculator whose RANDOM starts at sd"
    L.p.ticks = t; r = L.run(E1 + ev + [S(1)] + END, seed=sd); return r.G['HJTRUE'], r.G['HJPX'], r.G['HJPY']
C.ok('without a seed two new calculators, whose RANDOM starts at the same place, show other people, because the clock is mixed in', len({new(t) for t in (1000, 1001, 5317, 98765)}) == 4, [new(t) for t in (1000, 1001, 5317)])
C.ok('  so after a seed of 42 and then a seed of 0', len({new(t, [S(6), P(8), P(6), F(42), S(6), P(8), P(6), F(0)]) for t in (1000, 5317, 98765)}) == 3)
C.ok('  and with a seed of 42 the clock changes nothing', len({new(t, [S(6), P(8), P(6), F(42)], sd) for t, sd in ((1000, 1), (5317, 2), (98765, 3))}) == 1); L.p.ticks = 0
r = L.run(PL + [S(6), P(2), S(1), K(4)] + OUT, esc=1); t = txt(r, pages(r)[-3]); C.ok('Esc at the first look: 100 repeats kept, and the page says so', 'The same photo, measured 100 times' in t and 'Stopped by Esc after 100 of 500.' in t and not r.err, t[:1])
r = L.run(E1 + [S(6), P(1)] + [K(12)] * 40 + [K(2)] * 90 + OUT); bad = []
for i in pages(r)[2:-1]:
    t = ' '.join(txt(r, i)); a, b, c = (float(re.search(w, t).group(1).replace(',', '')) for w in (r'Person: ([\d.]+) px', r'Door: ([\d.]+) px', r'person/door = ([\d,]+) cm'))
    if abs(203.2 * a / b - c) > .5 + 203.2 * .05 / b + 203.2 * a * .05 / b ** 2 or 'With perspective: 178 cm' not in t: bad.append(t)
C.ok('Near and far, from one end to the other (%d pages): the pixel height is its own numbers\', and no arrow leaves the floor' % len(pages(r)), not bad and not r.err, bad[:1] or r.err or '')
# ---- the scene map (beta ver02). Independent of the program: a place from two tapes by walking along the circle around A until B is as far away as the second tape says ----
MAP = E1 + [S(6), P(7)]; BK = [K(4), K(4)]; MO = lambda n: [S(4), P(n)]
mst = lambda r: (r.G['HJZL'], r.G['HJZM'], r.G['HJZU'], r.G['HJZV'], r.G['HJZN'], r.G['HJZS'])
def meet(a, b, L_):
    lo, hi = 0., math.pi
    for _ in range(80):
        m = (lo + hi) / 2; lo, hi = (m, hi) if math.dist((a * math.cos(m), a * math.sin(m)), (L_, 0)) < b else (lo, m)
    return a * math.cos(lo), a * math.sin(lo)
refusals(L, 'Marker 1 by a baseline', MAP + [S(2)], [120, 85], {0: ([-1, 500.1, 1000000, -120], ('from 0 to 500 cm', 'Nothing was changed')), 1: ([-1, 10000.1, 1000000, -85], ('from 0 to 10,000', 'Nothing was changed'))}, '', mst, BK)
refusals(L, 'Marker 2 by two tapes', MAP + [S(1), S(2)], [319, 376], {0: ([0, -319, .5, 1000000], ('from 1 to 10,000',)), 1: ([0, -376, 1000000, 10000.1], ('from 1 to 10,000',))}, '', mst, BK)
refusals(L, 'Marker 2, tapes that do not meet', MAP + [S(1), S(2)], [319, 376], {0: ([876, 1000, 124, 100], ('add up to more than A to B, 500 cm', 'differ by less')), 1: ([181, 819, 10, 5000], ('add up to more than A to B, 500 cm', 'differ by less'))}, '', mst, BK)
refusals(L, 'A to B, and the SDs', MAP + MO(7), [500, 1, 2], {0: ([0, 99.9, 10000.1, -500, 1000000], ('from 100 to 10,000',)), 1: ([0, -1, .04, 10.1, 1000], ('from 0.1 to 10 cm',)), 2: ([0, -2, .04, 10.1, 90], ('from 0.1 to 10 degrees',))}, '', mst, BK)
refusals(L, 'My own scene', MAP + MO(8) + [P(1)], [500], {0: ([0, 99.9, 10000.1, -500, 1000000], ('from 100 to 10,000',))}, '', mst, BK)
refusals(L, 'The taped distance', MAP + MO(2) + [P(1), S(1)], [180], {0: ([0, .9, -180, 20000.1, 1000000], ('from 1 to 20,000',))}, '', mst, [K(4)] + BK)
def mp(L_, sd, mk):
    "an own scene with these markers, all typed: the first is there already, a baseline marker"
    e = MAP + MO(8) + [P(1), F(L_)]
    for i, (m, u, v) in enumerate(mk):
        e += MO(5) if i else []
        r = L.run(e + BK); e += (MO(1) if r.G['HJZM'][i] != m else []) + [S(2), F(u, v)]
    return e + MO(7) + [F(L_, *sd)]
def page_ok(t, m, u, v, L_):
    "the page of a marker against its own readings"
    z = ' | '.join(t); g = re.search(r'Marker \d: (\S+) cm along, (\S+) cm off', z); x, y = num(g[1]), num(g[2]); w = (u, v) if m == 1 else meet(u, v, L_)
    return abs(x - w[0]) < .11 and abs(y - w[1]) < .11 + (.011 * abs(w[0]) / max(w[1], 1)) and ((('From A: %s cm' if m == 2 else 'Along: %s cm') % fs(u)) in z), z
fs = lambda x: next(fx(x, d) for d in (0, 1, 2) if d == 2 or abs(half(x, d) - half(x, 2)) < 1e-9)
bad = []; n = 0
for L_, sd, mk in ((100, (.1, .1), [(1, 0, 0), (1, 100, 10000), (2, 60, 60)]), (10000, (10, 10), [(1, 10000, 10000), (2, 9999.9, 9999.9), (2, 5000.1, 5000.1)]), (250.5, (1, 2), [(2, 200, 300.7), (2, 300, 60.5), (1, 125.3, .1)]), (100, (.5, 2), [(2, 10000, 9950), (1, 50, 50)]), (640, (2, 3), [(1, 333.3, 222.2), (2, 700.5, 123.4), (2, 123.4, 700.5), (1, 640, 1), (2, 640, 640), (1, 0, 640)])):
    e = mp(L_, sd, mk); r = L.run(e + [S(3), K(4), S(1)] * len(mk) + BK); n += len(mk)
    if r.err or r.msgs or r.left: bad.append((L_, r.err, r.msgs, r.left)); continue
    T = [txt(r, i) for i in pages(r)][-(3 * len(mk) + 2):-1]; i0 = len(mk) - 1
    for j in range(len(mk)):
        m, u, v = mk[(i0 + j) % len(mk)]; t, q_ = T[3 * j], T[3 * j + 1]; o, z = page_ok(t, m, u, v, L_)
        if not o: bad.append((L_, m, u, v, z[-250:]))
        k = q_.index('SD: root of the sum of squares'); rows = [[num(a) for a in q_[k - 5 * d + 3:k - 5 * d + 5]] for d in (3, 2, 1)]; s_ = [half(math.sqrt(sum(a[c] ** 2 for a in rows)), 2) for c in (0, 1)]; al = ' '.join(q_)
        if [num(a) for a in q_[k + 1:k + 3]] != s_: bad.append(('SD row', L_, m, u, v, rows, q_[k:k + 3]))
        if '95% margin' in al:
            g_ = [half(1.96 * a, 1) for a in s_]
            if '%s %s cm along, %s %s cm off: 95%% margins' % (PM, fx(g_[0], 1), PM, fx(g_[1], 1)) not in ' | '.join(t) or [num(a) for a in q_[q_.index('95%% margin: 1.96 %s SD, cm' % TI) + 1:][:2]] != g_: bad.append(('margin', L_, m, u, v, t[-3:]))
        elif 'No margin here:' not in t or 'over one SD this place does not move' not in al: bad.append(('none', L_, m, u, v))
        w = re.search(r'Pixels: (\S+)/(\S+) = (\S+) along, (\S+)/(\S+) = (\S+) off', al)
        if not w or half(num(w[1]) / num(w[2]), 1) != num(w[3]) or half(num(w[4]) / num(w[5]), 1) != num(w[6]): bad.append(('pixels', al[:300]))
        if m == 2:
            w = re.search(r'\((\S+)\^2 . (\S+)\^2 \+ (\S+)\^2\)/(\S+) = (\S+) Pythagoras: off = \((\S+)\^2 . (\S+)\^2\)\^0\.5 = (\S+) cm', al)
            if not w or half((num(w[1]) ** 2 - num(w[2]) ** 2 + num(w[3]) ** 2) / num(w[4]), 2) != num(w[5]) or abs(num(w[5])) != num(w[7]) or half(math.sqrt(num(w[6]) ** 2 - num(w[7]) ** 2), 1) != num(w[8]): bad.append(('steps', al[:420]))
C.ok('scene map, %d markers from the smallest to the largest numbers: the place, the steps, the SDs, the margins and the pixels agree with the numbers on the pages' % n, not bad, bad[:2] or '')
bad = []; r = L.run(MAP + MO(2) + [P(2), S(1), F(281), S(1), F(300), K(4)] + BK); T = [' '.join(txt(r, i)) for i in pages(r)]; D = [t for t in T if t.startswith('From marker')]
g = [num(x) for x in re.search(r'Differences Along: (\S+) Off: (\S+) SD: (\S+) 1.96 SD: (\S+) Distance: (\S+) . (\S+) cm', D[0]).groups()]; d = half(math.hypot(g[0], g[1]), 1); m_ = half(1.96 * math.hypot(g[2], 1), 1)
C.ok('the distance from marker 1 to marker 3 from the two differences on its page (%s), its margin from its SD, and a tape of 281 and of 300 cm against it' % d, g[4] == d and g[3] == g[5] == half(1.96 * g[2], 1) and half(281 - d, 1) == num(re.search(r'Tape 281: \+?(\S+) cm', D[1])[1]) and ('it agrees' in D[1]) == (abs(281 - d) <= m_) and ('a wrong digit' in D[2]) == (abs(300 - d) > m_) and not r.err, (g, D[1][-120:], D[2][-120:]))
ps = {}
for i in range(1, 5):
    r = L.run(MAP + [S(1)] * (i - 1) + MO(3)); t = [' '.join(txt(r, k)) for k in pages(r)]; t = next(z for z in t if 'measured 500 times' in z)
    ps[i] = num(re.search(r'In the ellipse: (\S+)%', t)[1]); a = [num(x) for x in re.search(r'SDs here: (\S+) along, (\S+) off; by the formula: (\S+) and (\S+)', t).groups()]
    C.ok('marker %d measured 500 times: %s%% in the ellipse, SDs %s and %s where the formula says %s and %s' % ((i, ps[i]) + tuple(a)), 91.5 <= ps[i] <= 98 and abs(a[0] / a[2] - 1) < .12 and abs(a[1] / a[3] - 1) < .12 and not r.err, t[-200:])
r = L.run(MAP + MO(3) + [K(4)] + BK, esc=1); t = next(z for z in [' '.join(txt(r, k)) for k in pages(r)] if 'In the ellipse' in z); C.ok('Esc at the first look: 100 repeats kept, and the page says so', 'measured 100 times' in t and 'Stopped by Esc after 100 of 500.' in t and 'give or take 4' in t and not r.err, t[:80])
task = lambda t0: (setattr(L.p, 'ticks', t0), tuple(L.run(MAP + MO(4) + [K(4)] + BK).G['HJZH'][:3]))[1]
C.ok('Plot one yourself: two new calculators, whose RANDOM starts at the same place, get other tasks, because the clock is mixed in', len({task(t0) for t0 in (1000, 1001, 5317, 98765)}) == 4); L.p.ticks = 0
bad = []
for sd in range(1, 9):
    e = MAP + MO(4) + [S(1)] * (sd % 3) + [TAP(100, 100), S(3)]; r = L.run(e + [K(4)] + BK, seed=sd); t = ' '.join(txt(r, pages(r)[-3])); z = r.G['HJZH']; w = (z[1], z[2]) if z[0] == 1 else meet(z[1], z[2], 500); c = r.G['HJZX']; d = math.hypot(100 - c - half(w[0] / 3, 0), 100 - 36 - half(w[1] / 3, 0)); g = re.search(r'Your cross is (\S+) pixels off: (\S+) cm', t)
    if not g or abs(num(g[1]) - d) > .051 or abs(num(g[2]) - 3 * num(g[1])) > .51 or ('Right:' in t) != (d < 2.05) or ('Close:' in t) != (2.05 <= d < 6.05): bad.append((z, d, t[-200:]))
C.ok('  the miss of a cross at one place, 8 tasks: the distance in pixels, in cm, and the sentence', not bad, bad[:1] or '')
r = L.run(MAP + [K(8)] * 3 + [S(1), K(12), S(3), K(4), S(5), K(4), K(14)] + BK); C.ok('PG_MAP in Home: four markers with along, off and two SDs', len(r.G['PG_MAP']) == 4 and all(len(z) == 4 for z in r.G['PG_MAP']) and abs(r.G['PG_MAP'][0][0] - 129) < 1e-9 and not r.err, r.G['PG_MAP'])
C.ok('  and before the map was open it is empty', L.run(E1 + END).G['PG_MAP'] == [])
# ---- point 3: what is chosen and not measured is said, with its size ----
r = L.run(E1 + [S(5)] + [K(8)] * 13 + [K(4)] + END); H_ = [' '.join(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_)
for w in ('0.5 pixel for a mark', '30 for the row V', '0.5 cm for the door', 'choices, not measurements', 'tenth of the length that it blurs', 'The sizes are examples', 'the horizon is taken to be right', 'Both take the errors to be roughly normal', 'worked out from the 5th and 95th percentiles', '3 rows for a mark, 5 for the horizon, 300 for the uprights',
          'It holds only if the camera was not rolled to a side', 'an error in them goes into every height in the same direction', 'middle row of the photo, row 80 here', 'should not know a suspect\'s height before', 'A height does not say who a person is', 'Criminisi, A., Reid, I., and Zisserman, A. (2000)', 'not for casework'):
    C.ok('the help says "%s"' % w, w in every)
for w in ('SD of 1 cm and a right', 'an SD of 2 degrees', 'These are choices, not', 'readings to within 1/4 inch, which is 0.6 cm', 'the shortest reading is the right angle', 'the same side of the line from A to', 'the numbers cannot tell which it is', '1 inch is 2.54 cm', 'one kind of unit only (OSAC, 2025)', 'The margins cover small random errors', 'a taped distance can find them',
          'A finished diagram needs more than this map', 'a proposed standard of the Organization of', 'The standard leaves the margin of a measurement out of its', "scene are this program's own"):
    C.ok('the help of the scene map says "%s"' % w, w in every)
C.ok('the help has 14 pages', len(H_) == 14 and all('help %d/14' % (i + 1) in h for i, h in enumerate(H_)), len(H_))
r = L.run(E1 + [K(4)]); C.ok('the opening page says that a height does not say who a person is', find(r, 'A height does not say who a person is.', pages(r)[0]) != [])
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
