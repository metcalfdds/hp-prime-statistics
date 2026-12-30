"""test_BloodLab.py: BloodLab beta ver05 against points 1 to 3 of verify/standard/README.md, in the second runner.
Independent numbers: the angle, its margin and every line of the pages are worked out again here from the numbers that the page itself shows."""
from kit_lab import *
FILE = next(p for p in ('candidates/BloodLab_beta_ver05.txt', 'programs/BloodLab_beta_ver05.txt') if os.path.exists(REPO + p))
L = Lab(FILE, 'BLOODLAB', quiet=('wbManyR',))
E1 = [K(30)]; END = [K(4)]; OUT = [K(4), K(4)]; PM, TI, MN, DG = '\u00b1', '\u00d7', '\u2212', '\u00b0'
num = lambda t: float(t.replace(',', '').replace(MN, '-'))
fs = lambda x: next(fx(x, d) for d in (0, 1, 2, 3) if d == 3 or abs(half(x, d) - half(x, 3)) < 1e-9)
ang = lambda r: math.degrees(math.asin(min(1, max(0, r))))
sg = lambda x: ('+' if half(x, 1) > 0 else '') + fx(x, 1)
M = lambda n: [S(6), P(n)]
SET = lambda n: [S(6), P(8), P(n)]
def marks(r, d=(0, 0, 0, 0)):
    "the four marks on the oval's last pixels (or off by d), as taps with Mark between them"
    x, y, W, Lg = (r.G[n] for n in ('WBX0', 'WBY0', 'WBPXW', 'WBPXL')); q = [int(a + b) for a, b in zip((x, half(x + Lg, 0) - 1, y, y + W - 1), d)]
    return q, [TAP(4 + q[0], 100), S(2), TAP(4 + q[1], 100), S(2), TAP(100, 18 + q[2]), S(2), TAP(100, 18 + q[3])]
def margin(w, l, s, t):
    "the numbers of the margin's table, each from the rounded ones before it"
    r = half(w / l, 4); a, b = half(s / l, 4), half(r * t / l, 4); sr = half(math.hypot(a, b), 4); m = half(1.96 * sr, 4); return r, a, b, sr, m, half(ang(r), 1), half(ang(r - m), 1), half(ang(r + m), 1)
def table(t, w, l, s, u):
    "are the table's cells and lines right?  -> what is wrong"
    r, a, b, sr, m, A, lo, hi = margin(w, l, s, u); v = a * a + b * b; p = int(half(100 * a * a / v, 0)) if v else 0; bad = []
    for row in (['Width W', fs(w) + ' mm', fs(s) + ' mm', fx(a, 4), str(p)], ['Length L', fs(l) + ' mm', fs(u) + ' mm', fx(b, 4), str(100 - p if v else 0)]):
        i = t.index(row[0]); bad += [] if t[i:i + 5] == row else [(row, t[i:i + 5])]
    for z in ('W/L = %s %s 1.96 %s %s   %s to %s' % (fx(r, 4), PM, TI, fx(sr, 4), fx(r - m, 4), fx(r + m, 4)), 'Arcsine gives an angle range of %s%s to %s%s.' % (fx(lo, 1), DG, fx(hi, 1), DG)): bad += [] if z in map(mi, t) or z in t else [z]
    if t[t.index('SD of W/L = square root of the sum of squared effects') + 1] != fx(sr, 4): bad.append('SR')
    return bad

# ---- point 2: a stain from its marks to Check; the main page, Math, the table of the margin, BL_VALS and the returned line ----
def stain(sf, sd, d=(0, 0, 0, 0)):
    pre = E1 + (SET(sf) if sf != 1 else []) + SET(4) + [F(sd)]; r0 = L.run(pre + END); q, ev = marks(r0, d); r = L.run(pre + ev + [S(4), K(4)] + M(2) + [K(4), S(3)] + END)
    if r.err or r.msgs or r.left: return [(r.err, r.msgs, r.left)]
    pg = pages(r); chk, mg, mt = txt(r, pg[-1]), txt(r, pg[-3]), txt(r, pg[-5]); mn = txt(r, pg[-6]); bad = []; T = r0.G['WBTR']
    w, l = (q[3] - q[2] + 1) / 10, (q[1] - q[0] + 1) / 10; s, t_ = (.3, .4) if r0.G['WBRO'] == 1 else (.1, .2); v = margin(w, l, s, t_); e = half(v[5] - T, 1)
    def want(t, z): bad.extend([] if any(mi(a) == z or a == z for a in t) else [(z, t[-9:])])
    want(mn, 'Width W: %s mm' % fx(w, 1)); want(mn, 'Length L: %s mm' % fx(l, 1)); want(mn, 'Estimated angle %s%s' % (fx(v[5], 1), DG)); want(mn, 'W/L = %s' % fx(v[0], 4)); want(mn, 'Approx. 95%% range %s%s to %s%s. Random error only.' % (fx(v[6], 1), DG, fx(v[7], 1), DG))
    want(mt, 'L = %d %s %d + 1 = %d pixels = %s mm' % (q[1], MN, q[0], q[1] - q[0] + 1, fx(l, 1))); want(mt, 'W = %d %s %d + 1 = %d pixels = %s mm' % (q[3], MN, q[2], q[3] - q[2] + 1, fx(w, 1)))
    if v[0] <= 1: want(mt, 'Angle = arcsin(%s) = %s%s' % (fx(v[0], 4), fx(v[5], 1), DG))
    want(chk, 'Yours %s%s, true %d%s, error %s%s' % (fx(v[5], 1), DG, T, DG, sg(e), DG))
    inside = v[6] <= T <= v[7]; bad += [] if any(('is within your range' in z) == inside and 'your range of' in z for z in chk) else [('inside', T, v, chk[-4:])]
    bad += table(mg, w, l, s, t_); up, dn = half(v[7] - v[5], 1), half(v[5] - v[6], 1)
    bad += [] if any((z.startswith('The upper limit stops at 90') and v[7] == 90) or (z.startswith('%s%s each way' % (fx(up, 1), DG)) and up == dn) or z.startswith('%s%s below and %s%s above' % (fx(dn, 1), DG, fx(up, 1), DG)) for z in mg) else [('sides', up, dn)]
    B = r.G['BL_VALS']; bad += [] if all(abs(a - b) < 1e-9 for a, b in zip(B, [w, l, v[5], v[6], v[7], 1, e, 0])) and mi(r.ret) == 'BloodLab. 1 stain checked, mean error %s degrees. See BL_VALS' % sg(e) else [('kept', B, r.ret)]
    return bad
for sf, nm in ((1, 'smooth'), (2, 'rough'), (3, 'either')):
    b = [stain(sf, sd) for sd in (1, 5, 77, 1234, 9999)]; C.ok('surface %s, 5 seeds: the main page, Math, the table of the margin, Check, BL_VALS and the returned line agree with their own numbers' % nm, not any(b), next((x[:2] for x in b if x), ''))
b = [stain(1, sd, d) for sd, d in ((5, (-15, 20, 0, 0)), (5, (0, 0, 6, -6)), (1, (4, -4, -3, 3)), (1, (0, 15, 0, 0)))]; C.ok('  and with marks that are far off', not any(b), next((x[:2] for x in b if x), ''))
b = []
for seed in range(1, 41):                                 # the shape that is drawn: its sine, and the tail's sentence
    r = L.run(E1 + SET(4) + [F(seed)] + END); G = r.G
    if abs(G['WBPXL'] - G['WBPXW'] / math.sin(math.radians(G['WBTR']))) > 1e-6 or not 12 <= G['WBTR'] <= 88 or (G['WBDIR'] == 0) != (G['WBTR'] >= 60): b.append((seed, G['WBTR'], G['WBPXL'], G['WBDIR']))
C.ok('40 seeds: the angle is from 12 to 88, L is W over its sine, and a stain has a tail below 60 degrees and none from there', not b, b[:2] or '')

# ---- point 1: the forms ----
refusals(L, 'Seed', E1 + SET(4), [5], {0: ([-1, 10000, 2.5, 1000000], ('from 0 to 9,999', 'whole'))}, '', lambda r: (r.G['WBSEED'], r.G['WBNO']), END)
r0 = L.run(E1 + SET(4) + [F(5)] + END); PL = E1 + SET(4) + [F(5)] + marks(r0)[1]
refusals(L, 'SDs of the stain', PL + M(2) + [S(2)], [.1, .2], {i: ([-.1, .501, -1000, 1000000], ('from 0 to 0.5 mm', 'Nothing was changed')) for i in (0, 1)}, '', lambda r: r.G['WBSD'], OUT)
refusals(L, 'Sizes of the mistakes', E1 + M(3) + [S(2)], [2, 1, 20, .5, 10], {i: ([-1, u + .1, 1000000], ('from 0 to %d' % u, 'Nothing was changed')) for i, u in enumerate((10, 5, 60, 3, 50))}, '', lambda r: r.G['WBAM'], OUT)
refusals(L, 'The true angle', E1 + M(3) + [S(1)], [30], {0: ([9, 86, 0, -30, 30.5, 1000000], ('from 10 to 85', 'whole', 'Nothing was changed'))}, '', lambda r: r.G['WBGA'], OUT)
hs = lambda r: (r.G['WBHD'], r.G['WBHA'], r.G['WBHS'], r.G['WBHM'])
refusals(L, 'The bullet hole', E1 + M(5) + [S(2)], [9, 40, .3, .3, 5], {0: ([3.9, 20.1, 0, -9, 1000000], ('from 4 to 20 mm',)), 1: ([9, 91, 0, -40, 40.5, 1000000], ('from 10 to 90', 'whole')), 2: ([0, .05, 1.1, -.3], ('from 0.1 to 1 mm',)), 3: ([0, .05, 1.1, -.3], ('from 0.1 to 1 mm',)), 4: ([0, .9, 50.1, -5, 1000000], ('from 1 to 50 m',))}, '', hs, OUT)
ow = lambda r: r.G['WBOW']
refusals(L, 'Your own W and L', E1 + M(7) + [S(1)], [4, 8], {0: ([0, .0999, -4, 500.1, 1000000], ('from 0.1 to 500 mm', 'Nothing was changed')), 1: ([3.999, 0, -8], ('at least as large as width W', 'Nothing was changed'))}, '', ow, OUT)
refusals(L, 'Your own W and L, a length above the largest', E1 + M(7) + [S(1)], [4, 8], {1: ([5000.1, 1000000], ('no greater than 5,000 mm', 'Nothing was changed'))}, '', ow, OUT)
refusals(L, 'Your own SDs', E1 + M(7) + [S(2)], [.1, .2], {0: ([-.1, 1.001, 1000000], ('from 0 to 1 mm', 'Nothing was changed')), 1: ([-.1, .801, 1000000], ('from 0 to 0.8 mm', 'Nothing was changed'))}, '', ow, OUT)
for nm, e in (('the stain', PL + M(2) + [S(2)]), ('your own numbers', E1 + M(7) + [S(2)])):
    for q in ((0, 0), (.0004, 0), (0, .0004)):
        r = L.run(e + [F(*q)] + OUT); C.ok('SDs of %s, %s and %s: refused, and the box says the smallest one' % ((nm,) + q), len(r.msgs) == 1 and '0.001 mm or more' in r.msgs[0] and 'Nothing was changed' in r.msgs[0] and not r.err, r.msgs or r.err)
    r = L.run(e + [F(.0004, .1236)] + OUT); C.ok('SDs of %s, 0.0004 and 0.1236: kept to 0.001, with a sentence' % nm, r.msgs == ['The lab rounded your entries to three decimal places.'] and not r.err and any(z in txt(r, pages(r)[-2]) for z in ('0.124 mm',)), r.msgs or r.err)
r = L.run(PL + M(2) + [S(2), F(0, .001), S(1)] + OUT); C.ok('an SD of 0.001 alone: taken, and Many says that it is too little for a picture', len(r.msgs) == 1 and 'Many needs an SD of at least 0.001 for W/L' in r.msgs[0] and not r.err, r.msgs or r.err)

# ---- your own numbers, from the smallest to the largest ----
b = []; n = 0
for w, l in ((.1, .1), (.1, 5000), (500, 500), (500, 5000), (4, 8), (3.333, 7.777), (12.5, 12.6), (.123, .2), (9, 9), (1, 1000)):
    r = L.run(E1 + M(7) + [S(1), F(w, l)] + OUT); n += 1; O = r.G['WBOW']; t = txt(r, pages(r)[-2]); cap = [max(.001, math.floor(250 * w + 1e-9) / 1000), max(.001, math.floor(100 * l + 1e-9) / 1000)]
    s, u = min(.1, cap[0]), min(.2, cap[1]); low = s < .1 or u < .2; v = margin(w, l, s, u); bad = table(t, w, l, s, u)
    if r.err or O != [w, l, s, u] or (len(r.msgs) == 1 and 'reduced one or both SDs' in r.msgs[0]) != low or bad: b.append((w, l, r.err, O, (s, u), r.msgs, bad[:2]))
    if v[6] <= v[7] and not any(z == 'Rounded to whole degrees, %d%s, range %d%s to %d%s' % (half(v[5], 0), DG, half(v[6], 0), DG, half(v[7], 0), DG) for z in t): b.append(('whole', w, l, v, [z for z in t if 'whole' in z]))
C.ok('Your own numbers, %d marks from 0.1 on 5,000 mm to 500 on 500: the table, the margin, the whole degrees; SDs too large for the mark are lowered with a sentence' % n, not b, b[:2] or '')
r = L.run(E1 + M(7) + [S(1), F(4.00049, 8)] + OUT); C.ok('W typed 4.00049: rounded to 0.001 mm, with a sentence', any('rounded W and L to the nearest 0.001 mm' in m for m in r.msgs) and r.G['WBOW'][:2] == [4, 8] and not r.err, r.msgs)
r = L.run(E1 + M(7) + [S(4), S(4), S(4)] + OUT); C.ok('Kind changes the sentences between a stain and a hole, not the numbers', find(r, 'and a straight path with no earlier impact.') != [] and r.G['WBOW'] == [4, 8, .1, .2] and not r.err)

# ---- what goes wrong: every mistake at its ends ----
b = []; n = 0
for A in (10, 30, 45, 60, 85):
    for am in ([0, 0, 0, 0, 0], [10, 5, 60, 3, 50], [2, 1, 20, .5, 10]):
        for on in ((1,), (2,), (3,), (4,), (5,), (1, 2, 3, 4, 5)):
            r0 = L.run(E1 + M(3) + [S(3)] + OUT); r = L.run(E1 + M(3) + [S(3), S(1), F(A), S(2), F(*am)] + [K({1: 42, 2: 43, 3: 44, 4: 37, 5: 38}[i]) for i in on] + OUT); t = [mi(z) for z in txt(r, pages(r)[-2])]; n += 1
            o = [am[i] if i + 1 in on else 0 for i in range(5)]; l0 = half(5 / math.sin(math.radians(A)), 3); w = 5 + o[1] + o[3]; l = (l0 + o[1] + o[0]) * math.cos(math.radians(o[2])); w, l = (half(z * (1 + o[4] / 100), 3) for z in (w, l)); shown_ = num([z for z in t if re.fullmatch(r'L [\d.]+ mm', z)][-1][2:-3]); l = shown_ if abs(shown_ - l) < .0011 else l; q = half(w / l, 4)
            z = next(z for z in t if z.startswith('W/L = '))
            want = 'W/L = %s. No angle has a sine above 1.' % fx(q, 4) if q > 1 else 'W/L = %s. Estimate %s%s, error %s%s' % (fx(q, 4), fx(ang(q), 1), DG, sg(half(ang(q), 1) - A), DG)
            # the last digit of L may differ: a half of 0.001 falls to either side in binary
            if r.err or r.msgs or z != want or 'W %s mm' % fs(w) not in t or 'L %s mm' % fs(l) not in t: b.append((A, am, on, z, want, [x for x in t if x.endswith(' mm')], r.err, r.msgs))
C.ok('What goes wrong, %d combinations of angle, sizes and mistakes: W, L, W/L, the angle and the error' % n, not b, b[:2] or '')

# ---- the bullet hole at the ends of its form ----
b = []; n = 0
for D in (4, 9, 20):
    for A in (10, 40, 90):
        for s, u, dist in ((.1, .1, 1), (1, 1, 50), (.3, .3, 5)):
            for e in (0, 1, 2):
                r = L.run(E1 + M(5) + [S(2), F(D, A, s, u, dist)] + [S(1)] * e + OUT); t = [mi(z) for z in txt(r, pages(r)[-2])]; n += 1; w, l = D + (e == 2), half(D / math.sin(math.radians(A)), 1) + 1.5 * (e == 1); v = margin(w, l, s, u); far = half(2 * dist * math.sin(math.radians(v[7] - v[6]) / 2), 2)
                want = ['Hole W %s mm, L %s mm' % (fx(w, 1), fx(l, 1)), 'W/L = %s' % fx(v[0], 4)] + (['W exceeds L even with the allowed measurement error.'] if v[0] - v[4] > 1 else ['Angle to wall %s%s. Approx. 95%% range %s%s to %s%s' % (fx(v[5], 1), DG, fx(v[6], 1), DG, fx(v[7], 1), DG), 'At %s m, the orange endpoints are %s m apart.' % (fs(dist), fx(far, 2))])
                if r.err or r.msgs or any(z not in t for z in want): b.append((D, A, s, dist, e, [z for z in want if z not in t], t[-4:], r.err, r.msgs))
C.ok('A bullet hole, %d holes at the ends of the form and between, with the three edges: W, L, W/L, the angle, the margin, how far apart its ends are' % n, not b, b[:2] or '')
r = L.run(E1 + M(5) + [S(2), F(9.04, 40, .3, .3, 5)] + OUT); C.ok('a bullet 9.04 mm wide: rounded to 9 mm, with a sentence', len(r.msgs) == 1 and 'rounded the bullet width to 9 mm' in r.msgs[0] and r.G['WBHD'] == 9, r.msgs)

# ---- simulations: the seed, stopping early, the clock ----
game = lambda sd, seed: (lambda r: (r.G['WBTR'], r.G['WBPXW'], r.G['WBX0'], r.G['WBY0']))(L.run(E1 + SET(4) + [F(sd)] + M(7) + [S(3), K(4), K(4), S(1)] + END, seed=seed))
C.ok('the same seed twice, with 500 repeats between: the same second stain; another seed, another stain', game(42, 1) == game(42, 2) != game(43, 1)); C.ok('  so with the seeds 1 and 9,999; a seed of 0 gives new stains', game(1, 1) == game(1, 9) and game(9999, 1) == game(9999, 9) and game(0, 1) != game(0, 2))
def new(t, ev=[], sd=1): L.p.ticks = t; r = L.run(E1 + ev + [S(1)] + END, seed=sd); return r.G['WBTR'], r.G['WBPXW'], r.G['WBX0'], r.G['WBY0']
C.ok('without a seed two new calculators, whose RANDOM starts at the same place, show other stains, because the clock is mixed in', len({new(t) for t in (1000, 1001, 5317, 98765)}) == 4, [new(t) for t in (1000, 1001, 5317)])
C.ok('  and with a seed of 42 the clock changes nothing', len({new(t, SET(4) + [F(42)], sd) for t, sd in ((1000, 1), (5317, 2), (98765, 3))}) == 1); L.p.ticks = 0
r = L.run(E1 + M(7) + [S(3), K(4)] + OUT, esc=1); t = next(t for t in (txt(r, i) for i in pages(r)) if any(z.endswith(' Simulated Measurements') for z in t)); C.ok('Esc at the first look: 100 repeats kept, and the page says so', '100 Simulated Measurements' in t and 'Stopped by Esc after 100 of 500.' in t and not r.err, t[:1])
r = L.run(E1 + M(8) + [P(5)]); C.ok('Quit ends the program, and with nothing checked the returned line says so', r.ret == 'BloodLab. 0 stains checked. See BL_VALS' and r.G['BL_VALS'] == [0] * 8, r.ret)
r = L.run(E1 + [S(3), S(4), K(4)] + M(2) + END); C.ok('Check, Math and the margin before the marks are placed: a note that says how many are left, no error', not r.err and find(r, 'four marks') + find(r, '4 marks') != [], r.err or '')

# ---- point 3: what is chosen and not measured is said, with its size ----
r = L.run(E1 + [S(5)] + [K(8)] * 12 + [K(4)] + END); H_ = [' '.join(txt(r, i)) for i in pages(r)[2:-1]]; every = ' '.join(H_); print('      the help has %d pages, %d words' % (len(H_), len(every.split())))
for w in ('They start at 0.1 and 0.2 mm on smooth surfaces, 0.3 and 0.4 mm on rough ones', 'Tap SDs to change the assumed SDs', 'The gray lines use an SD of 0.055 for W/L. We chose that value', 'The sizes of the effects are made up', 'You measured simulated ovals',
          'The lab draws a tail only below 60\u00b0. That cutoff is a rule for these drawings', 'limits the SDs to 25% of W and 10% of L', 'In this model', 'One angle cannot establish what happened, who was there, or whose blood it was', "cannot tell you the drop's starting height or speed", 'The flat oval model may fail', 'Do not use for casework', 'The edge distortions are made up', 'Abstract only.'): C.ok('the help says "%s"' % w, w in re.sub(' +', ' ', every))
C.ok('the help has 13 pages', len(H_) == 13 and all('help %d/13' % (i + 1) in h for i, h in enumerate(H_)), len(H_))
r = L.run(PL + M(2) + OUT); t = ' '.join(txt(r, pages(r)[-2])); C.ok('the page Margin of error says that the SDs are assumptions and what the margin leaves out', 'These SDs are assumptions.' in t and 'random errors only.' in t)
r = L.run(E1 + M(3) + OUT); C.ok('What goes wrong says that its sizes are examples', find(r, 'These sizes are examples.') != [])
r = L.run(E1 + M(4) + OUT); C.ok('the chart of the examiners says that the gray lines are our own fit', find(r, 'our model with an SD of 0.055 for W/L') != [])
r = L.run(E1 + M(7) + OUT); C.ok('Your own numbers says that this is no tool for casework', find(r, 'Try the example.') != [] and find(L.run(E1 + M(7) + [S(1), F(5, 12)] + OUT), 'Keep it out of casework.') != [])
r = L.run(E1 + [K(4)]); C.ok('the opening page says that the stain is simulated, that one angle cannot tell who or what, and that the lab is not for casework', all(find(r, z, pages(r)[0]) != [] for z in ('The stain is simulated.', 'One angle cannot tell you who was there or what happened.', 'Not validated for clinical,', 'Do not use for casework.')))
C.ok('no text of %d sessions leaves the screen or its place' % L.n, not L.lay, L.lay or '')
C.end()
