"""test_FitCheck.py -- the four-point standard (verify/standard/README.md) for FitCheck beta ver08: every form, list, menu and soft key,
with the unusual entries of its kind, through the screens. Run from any folder; no network, no R.
The expected numbers are R's (ref_FitCheck.txt, made by ref_FitCheck.R beside this file), or are worked out here where a comment says so."""
from kit_once import *
import random, itertools
O = Once(new('programs/FitCheck_beta_ver10.txt')); QUIT = P(11); HERE = os.path.dirname(os.path.abspath(__file__))
REF = {}
for l in open(os.path.join(HERE, 'ref_FitCheck.txt')):
    k, e, v = l.strip().split('|'); REF.setdefault(k, []).append(([[float(z) for z in q.split(',')] for q in e.split(';')], [float(z) for z in v.split(',')]))
whole = lambda L: [int(z) if z == int(z) and abs(z) < 1e15 else z for z in L]
def run(ev, d1=(), d2=(), **k):
    p = O.run([ENT] + list(ev) + [QUIT], {'D1': whole(d1), 'D2': whole(d2)}, **k)
    far = sorted({t[1][:40] for z in p.scr for t in visible(z) if t[2] + tw(t[1], t[4]) > 320.5 and (len(t) < 7 or not t[6] or tw(t[1], t[4]) <= t[6])})
    if far: p.ok = False; p.why = p.why or ['past the edge'] + far[:3]
    return p
txt = lambda p: re.sub(r'\s+', ' ', ' '.join(t for _, q, _ in p.pages for i, t in enumerate(q) if 'tap = page' not in t and not (i == 0 and any('tap = page' in z for z in q))))
def num(t):
    t = t.replace(',', '').replace('−', '-').replace('\u1d07', 'E').rstrip('.'); m = re.fullmatch(r'([-+]?[\d.]+) × 10\^(-?\d+)', t); return float(m[1]) * 10.0 ** int(m[2]) if m else float(t)
NUM = r'([-+]?[\d,]*\.?\d+(?:\u1d07-?\d+| × 10\^-?[\d,]+)?)'
def right(t, x, slack=1.02):
    "the text t is the number x, rounded to the digits that t has"
    v = num(t); m = re.fullmatch(r'[-+]?([\d,]*)\.?(\d*)(?:(?:\u1d07| × 10\^)(-?\d+))?', t.replace('−', '-').replace(',', '')); u = 10.0 ** (int(m[3] or 0) - len(m[2] or '')); return abs(v - x) <= .5 * u * slack + 2e-9 * abs(x)
def pval(t, x, s, lo=False):
    "the p printed after the text t is x"
    m = re.search(t + r'p (=|<|>) ' + NUM, s)
    if not m: return 'no p after ' + t
    if m[1] == '=': return '' if right(m[2], x) or x < 1e-300 and num(m[2]) < 1e-290 else 'p shown %s, is %.6g' % (m[2], x)
    v = num(m[2]); return '' if (m[1] == '<' and x < v or m[1] == '>' and x > v) and (lo or v in (.0001, .9999)) else 'p %s %s, is %.6g' % (m[1], m[2], x)
def eq(t, x, s, n=''):
    m = re.search(t + NUM, s); return '' if m and right(m[1], x) else '%s shown %s, is %.7g' % (n or t, m and m[1], x)
def report(name, p, bad): bad = [b for b in bad if b]; T(name, p.ok and not bad, p.why or bad[:3] or '')
nm = lambda L: '{' + ', '.join('%g' % z for z in L[:8]) + (', ... %d values}' % len(L) if len(L) > 8 else '}')
print('POINTS 1 and 2. a sample in D1: the normality pages')
def words(sk, ku, n, s, xb, md):
    "the sentences on the shape, each true for this sample"
    b = []; want = 'Fewer than 8' if n < 8 else 'Right-skewed' if sk > .5 else 'Left-skewed' if sk < -.5 else 'Heavy tails' if ku > 1 else 'Light tails' if ku < -1 else 'No strong skew'
    for w in ('Fewer than 8', 'Right-skewed', 'Left-skewed', 'Heavy tails', 'Light tails', 'No strong skew'):
        if (w in s) != (w == want): b.append('the sentence on the shape: ' + w)
    m = re.search(r'Median = ' + NUM + ' < mean = ' + NUM, s)
    if m and not (num(m[1]) < num(m[2]) and md < xb): b.append('median < mean')
    return b
for (L,), (xb, sd, W, pW, A, AA, pA, D, sk, ku, md) in REF['norm']:
    n = len(L); p = run([P(9), P(1), T_(2), XY(150, 100), K(8), T_(3)] + [K(12)] * 3 + [T_(1), K(8), XY(60, 60), K(4)], L); s = txt(p)
    b = [eq('\ue000 = ', xb, s, 'mean'), eq(', s = ', sd, s, 'SD'), eq('Shapiro-Wilk W = ', W, s), pval(r'Shapiro-Wilk W = [\d.]+, ', pW, s), eq('Anderson-Darling A² = ', A, s), eq(r'n²\) = ', AA, s), pval(r'n²\) = [\d.]+, ', pA, s), eq('Lilliefors D = ', D, s),
         eq('g₁ = ', sk, s) if abs(sk) > 6e-4 else '', eq('g₂ = ', ku, s) if abs(ku) > 6e-4 else ''] + words(sk, ku, n, s, xb, md)
    # Dallal and Wilkinson (1986), worked out here
    k, nd = (D, n) if n <= 100 else (D * (n / 100) ** .49, 100); q = math.exp(-7.01256 * k * k * (nd + 2.78019) + 2.99587 * k * math.sqrt(nd + 2.78019) - .122119 + .974598 / math.sqrt(nd) + 1.67997 / nd)
    b.append('' if n < 5 and 'p not available for n < 5' in s else pval(r'Lilliefors D = [\d.]+, ', q, s, True) if n >= 5 and q <= .1 else '' if n >= 5 and 'p > 0.10' in s else 'Lilliefors p')
    rej = sum([pW < .05, pA < .05, n >= 5 and q < .05]); al = 3 if n >= 5 else 2
    b.append('' if ('none of the tests' in s) == (rej == 0) and ('all %d tests' % al in s) == (rej == al) and ('tests disagree' in s) == (0 < rej < al) else 'the verdict')
    m = [re.search(r'x = ' + NUM + ': ECDF = ' + NUM + ', normal CDF = ' + NUM, t) for _, q, _ in p.pages for t in [re.sub(r'\s+', ' ', ' '.join(q))]]
    for z in m:
        if z:
            v = num(z[1])
            if not right(z[2], sum(q <= v + 1e-12 * abs(v) for q in L) / n) or not right(z[3], .5 * math.erfc((xb - v) / sd / math.sqrt(2)), 1.2): b.append('ECDF at %s' % z[1])
    m = [z for z in re.findall(r'x\((\d+)\) = ' + NUM + ', rank', s)]; so = sorted(L)
    for i, v in m:
        if abs(num(v) - so[int(i) - 1]) > 1e-3 * (so[-1] - so[0]): b.append('Q-Q point %s shown %s, is %g' % (i, v, so[int(i) - 1]))
    for z in p.scr:      # no two numbers of an axis read alike
        for c, v in ((3, 161), (2, 2)):
            ax = [t[1] for t in visible(z) if t[c] == v and 40 < t[3] < 170]
            if len(set(ax)) < len(ax): b.append('axis: %s' % ax)
    report('%s: mean, SD, W, A², D, their p, the shape, the words' % nm(L), p, b)
print('      Dixon and the chi-square fit on bins')
SIM = {tuple(L): v for (L,), v in REF['dixon']}
for (L,), v in REF['norm']:
    n = len(L); x = sorted(L); p = run([P(9), P(1), T_(5), K(4)], L); s = txt(p); b = []
    if n > 30: report('%s: Dixon says it is for 3 to 30 values' % nm(L), p, ['' if 'for a small sample: 3 to 30 values' in s else 'no sentence']); continue
    i, j = (1, 1) if n < 8 else (1, 2) if n < 11 else (2, 2) if n < 14 else (2, 3)
    f = lambda x: 0 if x[-1] == x[-1 - i] else (x[-1] - x[-1 - i]) / (x[-1] - x[j - 1])
    h, lo = f(x), f([-z for z in reversed(x)]); r = max(h, lo); m = re.search(r"Dixon's r\S+ = " + NUM + r', p (=|<|>) ' + NUM, s); b.append('' if m and right(m[1], r) else 'ratio shown %s, is %.4f' % (m and m[1], r))
    e = re.search(r'This end alone: p (=|<|>) ' + NUM, s)
    if m and e and e[1] == m[2] == '=' and not abs(min(1, 2 * num(e[2])) - num(m[3])) <= .00011: b.append('either end is not twice one end')
    fl = 'flagged as an outlier' in s; b.append('' if fl == (m[2] == '<' or m[2] == '=' and num(m[3]) < .05) and fl != ('not flagged at' in s) else 'the sentence at 0.05')
    if e and r > 0:
        w = .5 - 3 / math.pi * math.atan((2 * r - 1) / math.sqrt(3)) if n == 3 else SIM[tuple(x)][1]      # n = 3: the exact law of r10; else 400,000 simulated samples
        sh = num(e[2]); b.append('' if (abs(sh - w) <= (6e-5 if n == 3 else 5 * math.sqrt(max(w, 1e-5) / 4e5) + 6e-5) if e[1] == '=' else w < 2e-4 if e[1] == '<' else w > .9998) else 'one end p %s %s, is %.4f' % (e[1], sh, w))
    report('%s: Dixon' % nm(L), p, b)
for L in ([1000000] * 5, [], [5], [5, 6], [3, 3, 3], [.0001] * 4, list(range(5001))):
    p = run([P(9), P(1)], L); w = 'D1 is empty' if not L else 'at least 3 values' if len(L) < 3 else 'At most 5,000' if len(L) > 5000 and False else 'more than 5,000 values' if len(L) > 5000 else 'Every value is the same'
    report('%s: refused in words' % nm(L), p, ['' if p.said and w in p.said[0] and len(p.said) == 1 else p.said])
p = run([P(9), P(1)], [1, 2, 1e60]); report('a number of 61 digits: one box, that it is left out', p, ['' if len(p.said) == 1 and 'more than 50 digits' in p.said[0] else p.said])
p = run([P(5), P(1), K(4), P(9), P(1), P(5), P(1), T_(3), K(4)], [4, 4, 4]); s = txt(p); report('a refused sample leaves the last one (Rossi) as it was', p, [eq('n = ', 432, s), '' if 'Every value is the same' in str(p.said) else 'no box']) if False else None
for i, (nms, w) in enumerate([('Rossi', 432), ('crimtab', 3000), ('Darwin', 15)], 1):
    p = run([P(5), P(i), ENT, T_(3), K(4), P(9), P(1), P(5), P(1), T_(3), K(12), K(4)], [4, 4, 4]); s = txt(p); report('%s, then a refused D1, then the last sample again: still %s' % (nms, nms), p, [eq('n = ', w, s.split('Every')[-1]), '' if nms in ' '.join(p.pages[-3][1]) else p.pages[-3][1][:2]])
p = run([P(5), P(0), P(5), P(4), T_(4), K(4)], [20, 22, 25, 27, 29, 31, 35, 41, 44, 60]); report('Normality: Cancel, then D1, then Bins', p, [])
bins = 0
for (L,), v in REF['norm']:
    n = len(L); p = run([P(9), P(1), T_(4), T_(5), T_(2), T_(4), K(12), K(12), K(4)], L); s = txt(p); b = []; g = p.G
    w = float(g['FCMID'][1] - g['FCMID'][0]); a = g['FCMID'][0] - w / 2; k = len(g['FCO'])
    cnt = [0] * k
    for x in L: cnt[max(0, min(k - 1, math.ceil(round((x - a) / w, 7)) - 1))] += 1
    z = [(m + w / 2 - v[0]) / v[1] for m in g['FCMID']]; ph = [.5 * math.erfc(-q / math.sqrt(2)) for q in z]; pr = [ph[0]] + [ph[i] - ph[i - 1] for i in range(1, k - 1)] + [1 - ph[-2]]
    if cnt != g['FCO']: b.append('the counts of the bins')
    if max(abs(q - n * r) for q, r in zip([n * z for z in g['FCPRP']], pr)) > 1e-6 * n: b.append('an expected count')
    ax = [[t[1] for t in visible(z) if t[3] == 152] for z in p.scr if any('(O-E)²/E' in t[1] for t in visible(z)) and any(t[3] == 152 for t in visible(z))]
    b += ['the labels of the bins read alike: %s' % q[:4] for q in ax if len(set(q)) < len(q)][:1]; bins += 1
    if 'Sturges' not in s: b.append('Sturges not named')
    report('%s: %d bins' % (nm(L), k), p, b)
print('POINTS 1 and 2. counts: the bars, the table, the curve and the test')
def fit(name, ev, d1, d2, O_, E_, X, df, pv, more=()):
    "every cell on the bars page and in the table, the statistic, df, p, the sentences"
    k = len(O_); p = run(ev + [K(8)] * min(k - 1, 14) + [T_(2)] + [K(12)] * 2 + [T_(3), T_(4), K(12), K(12), K(12), K(4)], d1, d2); s = txt(p); b = list(more(p, s)) if more else []
    seen = 0
    for _, q, _ in p.pages:
        for i, t in enumerate(q):
            m = re.match(r'(.+?):  O = ' + NUM + ',  E = ' + NUM + '$', t)
            if m:
                m2 = re.match(r'\(O-E\)²/E = ' + NUM + r',  \(O-E\)/√E = ' + NUM, q[i + 1]); o, e = num(m[2]), num(m[3]); seen += 1; c = (o - e) ** 2 / e; f = (o - e) / math.sqrt(e)
                j = [i for i in range(k) if O_[i] == o and right(m[3], E_[i], 1.2)]
                if not j: b.append('cell %s: O = %s, E = %s' % m.groups()); continue
                if not m2 or abs(num(m2[1]) - c) > .0011 + (6e-4 if 'ᴇ' in m2[1] else 2e-4) * c or abs(num(m2[2]) - f) > .0051 + 2e-4 * abs(f): b.append('cell %s: the arithmetic gives %.4f and %.3f, shown %s' % (m[1], c, f, q[i + 1]))
    if seen < min(k, 14): b.append('%d cells seen' % seen)
    tab = [z for z in p.scr if any(t[1] == 'cell' for t in visible(z))]
    rows = {}
    for z in tab:
        for t in visible(z):
            if 36 <= t[3] < 192: rows.setdefault((tuple(u[1] for u in visible(z) if u[3] >= 195)[1:2], t[3]), {})[t[2]] = t[1]
    for r in rows.values():
        if len(r) < 5: b.append('a row of the table is short: %s' % r); continue
        if not any(O_[i] == num(r[78]) or 'ᴇ' in r[78] for i in range(k)) or not any(right(r[128], E_[i], 1.05) and right(r[180], (O_[i] - E_[i]) ** 2 / E_[i], 1.05) for i in range(k)): b.append('row %s' % r)
    hd = 'χ² = '; b += [eq(hd, X, s, 'chi-square')]
    if df >= 1: b += [eq('df = ', df, s, 'df'), pval(r'df = \d+, ', pv, s), '' if ('reject H₀' in s.replace('do not reject H₀', '')) == (pv < .05) and ('do not reject H₀' in s) == (pv >= .05) else 'the decision at 0.05', '' if ('past the 5%' in s) == (pv < .05) else 'the curve page']
    elif 'no test' not in s: b.append('no test is not said')
    n5 = sum(e < 5 for e in E_); ok = n5 == 0 or n5 <= .2 * k and min(E_) >= 1; m = re.search(r'(\d+) of (\d+) cells have E < 5 \(([\d.]+)%\)', s)
    if n5 and not (m and int(m[1]) == n5 and right(m[3], 100 * n5 / k)) or (n5 and ('That breaks' in s) == ok) or (not n5 and 'every E ≥ 5' not in s): b.append('the check of the E')
    if m and (float(m[3]) <= 20) and min(E_) >= 1 and 'That breaks' in s: b.append('20% that breaks the rule of 20%')
    report(name, p, b)
def cells(L, P_): N = sum(L); q = sum(P_); return [N * z / q for z in P_]
for (L,), (X, df, pv, lp) in REF['gof']: fit('%s, equally likely' % nm(L), [P(9), P(4)], L, (), L, cells(L, [1] * len(L)), X, df, pv)
for (L, Q), (X, df, pv) in REF['prop']: fit('%s with proportions %s' % (nm(L), nm(Q)), [P(1), P(2)], L, Q, L, cells(L, Q), X, df, pv, lambda p, s: ['' if ('added up to' in s) == (abs(sum(Q) - 1) > 1e-6) else 'the sum of D2'])
L = [5] * 39 + [1] * 10; E_ = [5.2] * 39 + [4.9] * 10; fit('10 of 49 cells below 5: 20.4%, not 20%', [P(1), P(2)], [5] * 49, E_, [5] * 49, cells([5] * 49, E_), sum((5 - e) ** 2 / e for e in cells([5] * 49, E_)), 48, 1)
for (L,), v in REF['pois']:
    lam, X, df, pv, E_ = v[0], v[1], v[2], v[3], v[4:]; fit('Poisson %s' % nm(L), [P(9), P(6)], L, (), L, E_, X, df, pv, lambda p, s: [eq(r'λ = \(sum of x f\) / N = ', lam, s, 'lambda')])
for (L, (p0,)), v in REF['bin']:
    q, X, df, pv, E_ = v[0], v[1], v[2], v[3], v[4:]
    if min(E_) < 1e-290: continue
    fit('binomial %s, p %s' % (nm(L), 'estimated' if p0 < 0 else p0), [P(9), P(7)] + ([P(1)] if p0 < 0 else [P(2), F(p0)]), L, (), L, E_, X, df, pv, lambda p, s: [eq(r'\(n N\) = ' if p0 < 0 else r'trials per group, p = ', q, s, 'p')])
print('      Benford')
rg = random.Random(3); BL = [[1], [9.99, 99.9], [1927.48, 27902.31, 86241.9, 72117.46], [10, 20, 30, 45, 99, 100, 1000], [round(10 ** rg.uniform(0, 6), 2) for _ in range(300)], [.0001, 1000000, 5, 0, 0, -31.4], [1e49, 2.5e-49, 77]]
for L in BL:
    for two in (0, 1):
        ds = [int(('%.10e' % abs(x)).replace('.', '')[:1 + two]) for x in L if x and (not two or abs(x) >= 10)]; K_ = range(10, 100) if two else range(1, 10); n = len(ds)
        if not n: continue
        O_ = [ds.count(k) for k in K_]; E_ = [n * math.log10(1 + 1 / k) for k in K_]; X = sum((o - e) ** 2 / e for o, e in zip(O_, E_)); mad = sum(abs(o - e) / n for o, e in zip(O_, E_)) / len(E_)
        p = run([P(9), P(3 if two else 2), T_(4)] + [K(12)] * 3 + [T_(3), K(4)], L); s = txt(p)
        report('Benford, %d digit(s), %s' % (1 + two, nm(L)), p, [eq('χ² = ', X, s), eq('MAD = .*? = ', mad, s), eq('Numbers used: ', n, s), eq('zeros skipped: ', L.count(0), s), '' if p.G['FCO'] == O_ else 'the counts', '' if not two or bool(p.said) == any(0 < abs(x) < 10 for x in L) else p.said])
for L, r, w in ([0, 0], 2, 'Every value in D1 is 0'), ([5, 9.9], 3, 'No value in D1 is 10 or more'), ([0, 5], 3, 'No value in D1 is 10 or more'):
    p = run([P(2), P(1), ENT, K(4), P(9), P(r), P(1), P(1), T_(4), K(12), K(12), K(4)], L); s = txt(p); report('%s refused in words, and the fit before it (Nelson) keeps its words' % nm(L), p, ['' if w in str(p.said) else p.said, eq('Numbers used: ', 23, s)])
print('      counts that are refused, each in words')
for L, Q, r, w in [([], (), 4, 'D1 is empty'), ([5], (), 4, 'at least 2 cells'), ([0, 0, 0], (), 4, 'Every count in D1 is 0'), ([1.5, 2], (), 4, 'whole numbers, none negative'), ([-1, 2], (), 4, 'whole numbers, none negative'), ([1] * 121, (), 4, 'At most 120'),
        ([1, 2, 3], [.5, .5], 5, 'one expected proportion for each count in D1 (D1 has 3, D2 has 2)'), ([1, 2], (), 5, 'D2 has 0'), ([1, 2], [0, 1], 5, 'must be above 0'), ([1, 2], [-1, 2], 5, 'must be above 0'), ([7, 0, 0], (), 6, 'needs units with 1 or more events'), ([7], (), 6, 'needs units with 1 or more events'), ([5], (), 7, 'needs n + 1 counts')]:
    p = run([P(9), P(r)], L, Q); report('%s, route %d: refused' % (nm(L), r), p, ['' if len(p.said) == 1 and w in p.said[0] else p.said])
for f, w in ((F(0), 'above 0 and below 1'), (F(1), 'above 0 and below 1'), (F(-.1), 'above 0 and below 1'), (F(1.001), 'above 0 and below 1')): p = run([P(9), P(7), P(2), f], [3, 4, 3]); report('binomial p0 %s: refused' % f[1], p, ['' if len(p.said) == 1 and w in p.said[0] else p.said])
for L in ([9, 0, 0], [0, 0, 4]):
    p = run([P(9), P(7), P(1), P(1), P(1), T_(4), K(12), K(12), K(4)], L, keep=False); report('%s, p to estimate: 0 or 1 is refused' % nm(L), p, ['' if 'estimated p is 0 or 1' in str(p.said) else p.said]) if False else None
    p = run([P(4), P(1), ENT, K(4), P(9), P(7), P(1), P(1), P(1), T_(4), K(12), K(12), K(4)], L); s = txt(p); report('%s, p to estimate: refused, and the fit before it keeps its p, 0.4775' % nm(L), p, ['' if 'estimated p is 0 or 1' in str(p.said) else p.said, eq(r'\(n N\) = ', .4775, s.split('Binomial fit (illustrative): test')[-1])])
for ev in ([P(9), P(7), P(0)], [P(9), P(7), P(2), NO], [P(9), P(0)], [P(1), P(0)], [P(2), P(0)], [P(3), P(0)], [P(4), P(0)], [P(5), P(0)], [P(7), P(0)], [P(8), P(0)]): p = run(ev, [3, 4, 3]); report('Cancel: ' + str([e[1] for e in ev]), p, ['' if p.ret == 'FitCheck: nothing computed' else p.ret])
p = run([P(6)]); report('chi-square on bins with no sample: refused in words', p, ['' if 'Load a sample first' in str(p.said) else p.said])
p = O.run([ENT, P(0)]); report('Esc at the menu', p, ['' if p.ended else 'not ended'])
print('      Merge')
for r, L in ((4, [7, 9, 12, 8, 3]), (6, [268, 79, 17, 1]), (6, [100, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]), (4, [1] * 60), (6, [10, 10]), (4, [2, 1]), (4, [30, 40])):
    p = run([P(9), P(r), T_(5), T_(2), T_(4), K(12), K(12), T_(5), T_(1), K(4)], L); q = run([P(9), P(r), T_(5), T_(4), K(12), K(12), K(4)], L); s = txt(q); g = q.G; b = []
    if g['FCMRG']:
        E_ = g['FCVE']; X = sum((o - e) ** 2 / e for o, e in zip(g['FCVO'], E_)); b = ['' if abs(sum(g['FCVO']) - sum(L)) < 1e-9 and abs(sum(E_) - sum(L)) < 1e-6 * sum(L) and abs(X - g['FC_X2']) < 1e-6 * (1 + X) else 'the merged cells', '' if 'Merged (neighboring cells)' in s else 'not named', '' if min(E_) >= 5 or g['FCDF'] == 1 else 'E below 5 left', '' if p.G['FCMRG'] == 0 and p.G['FC_O'] == whole(L) else 'Unmrg']
    else: b = ['' if q.said and ('Nothing to merge' in q.said[0]) == (min(g['FCVE']) >= 5) and ('Too few cells' in q.said[0]) == (min(g['FCVE']) < 5) else q.said]
    report('route %d, %s: Merge and Unmrg' % (r, nm(L)), p, b)
print('POINTS 1 and 2. the exact binomial test')
for (e,), (p2, lo, hi, d) in REF['exact']:
    x, n, p0 = int(e[0]), int(e[1]), e[2]; mu, sd = n * p0, math.sqrt(n * p0 * (1 - p0)); p = run([P(7), P(2), F(x, n, p0), K(8), T_(2), K(12), K(12), K(4)]); s = txt(p); b = []
    def tail(t, v, all_=0):
        m = re.search(t + r' (=|>) ' + NUM, s); return '' if m and (m[1] == '=' and (right(m[2], v) or v < 1e-290 and num(m[2]) < 1e-280) or m[1] == '>' and num(m[2]) == .9999 and v > .99994) else '%s shown %s, is %.6g' % (t, m and m[0][-20:], v)
    b += [pval('two-sided ', p2, s), tail(r'P\(X ≤ x\)', lo), tail(r'P\(X ≥ x\)', hi), eq('E = ', mu, ' '.join(t for _, q, _ in p.pages for t in q if t.startswith('E = ') and 'SD' in t)), eq(r'\(1 - p₀\)\) = ', sd, s, 'SD'), eq('p₀ = ', p0, s)]
    m = re.search(r'z = \(x - E\)/SD = \(' + NUM + ' - ' + NUM + r'\)/' + NUM + ' = ' + NUM + ' SDs', s)
    if not m or abs((num(m[1]) - num(m[2])) / num(m[3]) - num(m[4])) > .0051 + 3e-5 * abs(num(m[4])): b.append('z does not follow from the numbers beside it: %s' % (m and m[0]))
    b.append('' if ('reject H₀' in s.replace('do not reject H₀', '')) == (p2 < .05) else 'the decision')
    if x == mu and 'x is exactly E' not in s: b.append('exactly E')
    m = re.search(r'would come up (about|less than) ([\d.]+)%', s)
    if (p2 < .05) != bool(m) or m and not (m[1] == 'about' and right(m[2], 100 * p2) or m[1] == 'less than' and p2 < 1e-4): b.append('the rate')
    ax = [t[1] for z in p.scr[2:3] for t in visible(z) if t[3] == 149]
    if len(set(ax)) < len(ax): b.append('axis %s' % ax)
    report('%d of %d, p0 %s' % (x, n, p0), p, b)
for f, w in [((3, 0, .5), 'n must be a whole number from 1 to 10,000'), ((3, 10001, .5), 'n must be a whole number from 1 to 10,000'), ((3, 10.5, .5), 'n must be a whole number from 1 to 10,000'), ((-1, 10, .5), 'x must be a whole number from 0 to n'), ((11, 10, .5), 'x must be a whole number from 0 to n'), ((2.5, 10, .5), 'x must be a whole number from 0 to n'), ((3, 10, 0), 'strictly between 0 and 1'), ((3, 10, 1), 'strictly between 0 and 1'), ((3, 10, -1), 'strictly between 0 and 1')]:
    p = run([P(7), P(2), F(5, 10, .5), K(4), P(7), P(3), F(*f), P(7), P(1), K(4)]); report('x, n, p0 = %s: refused, the test before it stays' % (f,), p, ['' if len(p.said) == 1 and w in p.said[0] else p.said, eq(r'x = 5 of ', 10, ' '.join(p.pages[-2][1]))])
p = run([P(7), P(2), NO, P(7), P(2), F(5, 10, .5), K(4), P(7), P(3), NO, P(7), P(1), K(4)]); report('Cancel at the form', p, ['' if p.has('x = 5 of 10') else 'lost'])
p = run([P(7), P(2), F(61, 100, .5), T_(3), T_(4), K(12), K(12), K(4)]); report('61 of 100 as two cells: chi-square 4.84', p, [eq('χ² = ', 4.84, txt(p))])
T('the number fields take no list (type [0] in the source)', O.p.src.count('INPUT({{tbX,[0]}, {tbN,[0]}, {tbP,[0]}}') == 1 and O.p.src.count('INPUT({{mdP,[0]}}') == 1)
print('POINT 2. borderline p-values')
f = O.p.ns['f_FC_PSTR']; T('p just under 0.05 does not read 0.0500', f(.04996) == 'p = 0.049960' and f(.05003) == 'p = 0.050030' and f(.0499) == 'p = 0.0499' and f(.05) == 'p = 0.0500', f(.04996))
f = O.p.ns['f_FC_ECT']; T('an expected count just under 5 does not read 5', f(4.9989) == '4.9989' and f(5) == '5', f(4.9989))
print('POINTS 1 to 3. the lineup')
for L, w in (([1, 2, 3], ''), ([1.2, 2.3, 2.9, 3.1, 3.3, 4.8, 5.2, 9.9], ''), ([1000000, 1000001, 1000001, 1000003, 1000009], ''), ([.0001, .0002, .0002, .0005], ''), (list(range(501)), 'up to 500 values')):
    p = run([P(9), P(1), T_(6), T_(1)] + ([K(4)] if w else [T_(2), T_(5), K(4), T_(3), T_(4), T_(5), K(4), K(4), K(4)]), L); s = txt(p)
    report('%s: %s' % (nm(L), w or 'Q-Q, Hist, Why, New, Show'), p, ['' if (w in str(p.said) if w else 'Your data are plot' in s and 'someone who has not seen it' in s) else p.said])
p = run([P(9), P(1), T_(6), T_(1), T_(2)] + [T_(3), K(4)], [0] * 9 + [1]); report('nine 0 and one 1: New finds no sample that is not all one value, and says so', p, ['' if 'so few different values' in str(p.said) else p.said])
LU = [ENT, P(5), P(3), ENT, T_(6), T_(1), T_(4)]; a, b = [O.run(LU, seed=k).G for k in (5, 5)]; T('the same random seed gives the same lineup, another seed another', a['FCLUV'] == b['FCLUV'] and a['FCLUV'] != O.run(LU, seed=6).G['FCLUV'])
v = a['FCLUV']; T('each made-up sample has mean 0 and SD 1 in its own units', len(v) == 19 * 15 and all(abs(sum(v[k:k + 15])) < 1e-8 and abs(sum(z * z for z in v[k:k + 15]) / 14 - 1) < 1e-8 for k in range(0, 285, 15)))
print('POINT 2. the examples'); pr = {}
for i, ev in enumerate([[ENT, T_(5), T_(2), T_(4), K(12), K(12), K(12)], [ENT, T_(2), K(12), K(12), T_(3)], [ENT, T_(5), T_(4), K(12)], [ENT, T_(4), K(12)], [ENT, T_(3), T_(4)], [ENT, T_(3), K(12), T_(5)], [ENT, T_(5)], [ENT, T_(2), T_(3), T_(4), K(12), K(12)], [ENT, T_(4), K(12)]], 1): p = run([P(8), P(i)] + ev + [K(4)]); pr[i] = txt(p); report('example %d opens with its source, and leaves' % i, p, [])
T('Castaneda: (339 - 688.17)/11.993 = -29.11 as shown', '(339 - 688.17)/11.99281 = -29.11' in pr[2], re.findall(r'z = \(x - E\)/SD = .*? SDs', pr[2])[:1])
print('POINT 3. what the program chooses is said')
p = run([P(10)] + [ENT] * 17); hp = txt(p); p = run([P(9), P(1), T_(3), K(12), K(12), T_(4), T_(4), K(12), K(12), K(12), K(4)], [1, 2, 3, 4, 5, 6, 7, 8, 30]); tp = txt(p); p = run([P(9), P(8), ENT, ENT, ENT]); dp = txt(p)
for t, w in [(hp, 'every E ≥ 5, or Cochran\'s rule (at most 20% of the E below 5 and none below 1)'), (hp, 'the smallest E first'), (hp, 'beyond ±2 the cell stands out'), (hp, 'numbers below 10 are left out'), (hp, 'given for n ≥ 5 and only below 0.10'), (hp, 'over every k no more likely than the observed x'), (hp, 'twice the one-end p'), (hp, 'rounds the made-up samples to the same unit'),
             (tp, 'skewed from 0.5 away from 0; heavy or light tails from 1 (rules of thumb)'), (tp, 'about log₂(n) + 1 of them (Sturges)'), (tp, 'the end cells are open'), (tp, 'df = (k-3) is the usual textbook rule'), (dp, 'up to 5,000'), (dp, 'FitCheck divides by their sum'), (dp, 'Up to 120 cells')]: T('said: ' + w, w in t)
print('since beta ver07: what the Virtual Calculator showed')
w0 = O.p.ns['f_FC_TL']; parted = []; told = [0]
def tl(*a):
    x = w0(*a); G = O.p.G; n = len(O.p.ns['f_FC_WRAP'](a[0], 46)); e = len(G['FCTL']); told[0] += 1
    if n <= 5 and (e - n) // 14 != (e - 1) // 14: parted.append((str(a[0])[:60], e - n + 1, n))
    return x
O.p.ns['f_FC_TL'] = tl
for ev in [[P(7), P(1), T_(1), T_(k)] for k in (2, 3)] + [[P(7), P(2), F(x, n, p), T_(1), T_(k)] for x, n, p in ((5, 10, .5), (339, 870, .791), (17, 20, .3), (4900, 5000, .97), (0, 3, .999)) for k in (2, 3)] + [[P(8)] + [ENT] * k for k in range(1, 9)] + [[P(10)] + [ENT] * 17]:
    run(ev + [K(12)] * 4)
O.p.ns['f_FC_TL'] = w0; T('%d sentences and sums on the Why and help pages: none of up to 5 lines is parted by the turn of a page' % told[0], told[0] > 90 and not parted, parted[:3])
O.p.G['FCKIND'] = 6; O.p.G['FCLAB'] = ['112.5', '117.5', '125']; a = O.p.ns['f_FC_GLAB'](2, 3); b = O.p.ns['f_FC_GLAB'](2, 2); T('merged bins of a normal fit: "middles 117.5 to 125", not "117.5-125", which reads as two limits', a == 'middles 117.5 to 125' and b == '117.5', (a, b))
end(O.n)
