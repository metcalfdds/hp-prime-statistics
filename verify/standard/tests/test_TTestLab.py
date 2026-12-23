#!/usr/bin/env python3
"""test_TTestLab.py -- the four-point standard for TTestLab; test_TTestLabG.py runs the same checks on TTestLabG (tests() below).
Every number of the reference is worked out here: means and SDs from exact fractions, t from its formula, p and t crit by numerical
integration of the t density (kit_sess.ttail, checked there against R's pt), z by math.erfc.  Values from R are marked."""
from kit_sess import *
from fractions import Fraction as Fr
AL2, AL1 = [.2, .1, .05, .02, .01, .001], [.1, .05, .025, .01, .005, .0005]
D = {}
def crit(df, a):
    k = (round(df, 9), a)
    if k not in D: D[k] = inv(lambda x: ttail(df, x), a) if df else inv(ztail, a)
    return D[k]
def ms(l):
    f = [Fr(str(x)) for x in l]; m = sum(f) / len(f); s2 = sum((x - m) ** 2 for x in f) / (len(f) - 1); return float(m), math.sqrt(s2), len(l)
def truth(ty, a, tl, al):
    "ty 1 pooled, 2 separate: a = m1, s1, n1, m2, s2, n2; 3: mean and SD of the differences, pairs; 4: mean, SD, N, mu0; 5: x, n, p0; 6: x1, n1, x2, n2"
    d = None
    if ty <= 2:
        m1, s1, n1, m2, s2, n2 = a; sp = math.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)); d = (m1 - m2) / sp
        if ty == 1: df = n1 + n2 - 2; se = sp * math.sqrt(1 / n1 + 1 / n2)
        else: u, v = s1 ** 2 / n1, s2 ** 2 / n2; se = math.sqrt(u + v); df = (u + v) ** 2 / (u * u / (n1 - 1) + v * v / (n2 - 1))
        t = (m1 - m2) / se
    elif ty == 3: m, s, n = a; t = m / (s / math.sqrt(n)); df = n - 1; d = m / s
    elif ty == 4: m, s, n, mu = a; t = float(Fr(repr(m)) - Fr(repr(mu))) / (s / math.sqrt(n)); df = n - 1; d = (m - mu) / s
    elif ty == 5: x, n, p0 = a; t = (x / n - p0) / math.sqrt(p0 * (1 - p0) / n); df = 0
    else: x1, n1, x2, n2 = a; pp = (x1 + x2) / (n1 + n2); t = (x1 / n1 - x2 / n2) / math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n2)); df = 0
    f = (lambda z: ttail(df, z)) if df else ztail
    p = min(1, 2 * f(abs(t))) if tl == 0 else f(-t) if tl < 0 else f(t)
    return dict(t=t, df=df, p=p, crit=crit(df, al / 2 if tl == 0 else al), d=d, al=al, tl=tl, ty=ty)
def close(s, v, r=1e-7):
    "s, a number as shown, is v to the digits shown"
    return abs(num(s) - v) <= .5000001 * unit(s.replace('±', '')) + r * abs(v)
def five(p, w, G):
    "what is wrong on the five steps, the last five pages before the end of a session that shows them in order"
    e = []; S1, S2, S3, S4, S5 = [q for _, q, _ in p.pages[-5:]]; o = 'z' if w['ty'] >= 5 else 't'; j3, j5 = ' | '.join(S3), ' | '.join(S5)
    for k, q in enumerate((S1, S2, S3, S4, S5)):
        if not q or not q[0].startswith('Step %d.' % (k + 1)): return ['step %d is not there: %s' % (k + 1, q[:2])]
    m = [re.match(r'Report (?:t\(([\d,.]+)\)|z) = (\S+), p (=|<|>) ([\d.]+), (\w+)-tailed', x) for x in S5 if x.startswith('Report')][0]
    if o == 't' and not close(m.group(1), w['df']): e.append('df %s, not %.4f' % (m.group(1), w['df']))
    if not close(m.group(2), w['t'], 1e-6): e.append('t %s, not %.5f' % (m.group(2), w['t']))
    ps = m.group(3) + m.group(4); P_ = w['p']
    if not (P_ < .001 if ps == '<0.001' else P_ > .9994 if ps == '>0.999' else ps[0] == '=' and abs(num(m.group(4)) - P_) <= .0005001): e.append('p %s, not %.6f' % (ps, P_))
    if abs(P_ / w['al'] - 1) > 1e-6 and ('REJECT' in j5) != (P_ < w['al']): e.append('decision')
    if ('REJECT' in j5) == ('RETAIN' in j5): e.append('two decisions')
    q = re.search(o + r' obt = (\S+) is (not )?beyond ' + o + r' crit = (\S+):', j5); sg = -1 if w['tl'] < 0 else 1
    if not close(q.group(1), w['t'], 1e-6) or not close(q.group(3), sg * w['crit']): e.append('step 5: %s, not %.5f and %.5f' % (q.group(0), w['t'], w['crit']))
    if (w['tl'] == 0) != ('±' in q.group(3)): e.append('sign of crit')
    if 'REJECT' in j5 and not ((' higher' if w['t'] > 0 else ' lower') in j5): e.append('higher or lower')
    if ('the other way from' in j5) != (w['tl'] * w['t'] < 0 and 'RETAIN' in j5): e.append('other way')
    c = [x for x in S3 if 'exact' in x or x.startswith('z crit = ') or x.startswith('t crit = ')][0]
    if not close(re.search(r'crit = (±?\S+)', c).group(1), sg * w['crit']): e.append('step 3: ' + c)
    if w['d'] is not None:
        z = re.search(r"Cohen's d ([=<>]) (\S+)", j5)
        if not (close(z.group(2), w['d'], 1e-6) if z.group(1) == '=' else abs(w['d']) > 999): e.append("d %s, not %.4f" % (z.group(2), w['d']))
    # a p shown as 0.050 or as < 0.001 beside its alpha needs its digits
    if (w['al'] >= .001 and round(P_, 3) == round(w['al'], 3) or (w['al'] < .001 and 1e-4 <= P_ < .001)) and abs(P_ / w['al'] - 1) > 1e-6 and not re.search(r'\(p (=|<) 0\.\d{4}', j5): e.append('p %.6f beside alpha %s without its digits' % (P_, w['al']))
    ex = [re.search(r'Exact: \w+(?: obt)? = (\S+)', x).group(1) for x in S4 if 'rounded.  Exact:' in x]
    if ex:
        if not close(ex[0], w['t'], 1e-6): e.append('exact line')
    else:
        b = wrong([x for x in S4 if not x.startswith('sD = √(sum')] if 'xD' not in S4[1] else S4)
        if b: e.append('step 4: %s = %s, but %.8g' % b[0])
        z = [x for x in S4 if re.match(r'(\s+=|. obt =).* = \S+$', x) and '/' in x][-1].split('=')[-1]
        if not close(z, w['t'], 1e-6): e.append('step 4 ends with %s, not %.5f' % (z, w['t']))
    if not [x for x in S2 if 'rounded.  Exact:' in x]:
        b = wrong([x for x in S2 if 'crit' not in x and 'smaller of' not in x])
        if b and not any('rounded' in x for x in S2): e.append('step 2: %s = %s, but %.8g' % b[0])
    if not G and o == 't':              # the row of the printed table: the next smaller one (beta ver05; it was the closest one)
        R = list(range(1, 31)) + [40, 60, 120]; r = max([x for x in R if x <= w['df'] + 1e-9] or [1]); z = re.search(r'row df = (\d+):  t crit = (\S+)', j3)
        bk = {2: 31.598, 3: 12.941, 5: 6.859, 7: 5.405, 23: 3.767}.get(r) if w['al'] == (.001 if w['tl'] == 0 else .0005) else None
        tb = bk or round(crit(r, w['al'] / 2 if w['tl'] == 0 else w['al']), 3)
        if int(z.group(1)) != r or not close(z.group(2), sg * tb): e.append('table row %s' % z.group(0))
        rb = abs(w['t']) > tb if w['tl'] == 0 else w['t'] * w['tl'] > tb
        if (rb != ('REJECT' in j5)) != ('decides the other way' in j5): e.append('note on the table')
    return e
ALL5 = [SK(1), SK(2), SK(3), SK(4), SK(5), ESC]
FLOW = {1: [P(1), SK(1), SK(1), SK(6)], 2: [P(1), SK(1), SK(2), SK(6)], 3: [P(1), SK(2), SK(6)], 4: [P(2)], 5: [P(3)], 6: [P(4)]}
def tests(nm, G):
    L = Lab(nm); T = Tally(); A = lambda *a: (T.ok(*a)); tg = 'TZ' if G else 'TT'
    typed = {1: 1, 2: 1, 3: 2, 4: 1}; raw = {1: 2, 2: 2, 3: 1, 4: 2}
    start = lambda ty, way: [P(1)] + FLOW[ty] + ([P(way[ty])] if ty in way else [])
    good = {1: [15.89, 1.45, 44, 16.57, 1.11, 31], 2: [4.8185, 3.28798, 270, 6.4247, 3.74872, 146], 3: [-.4, 1.7, 12], 4: [1.58, 1.23, 10, .5], 5: [339, 870, .791], 6: [48, 216, 66, 216]}
    # ---- point 1: every field of every form at the ends of its range, one step past, 0, a negative number, a decimal
    M = ('mean', [0, -3.7, -10000, 10000, .0001, .00001], [-10000.01, 10000.01, 1000000, 1e60, -1e60]); SD = ('sd', [.00001, .0001, 1000, .01, 999.99999], [0, .000009, 1000.01, -1, -.00001, 1e60]); SD2 = ('sd', [0] + SD[1], SD[2][1:])
    N = ('n', [2, 3, 9999, 10000], [1, 0, -5, 10001, 10.5, 2.5, 1.5, 9999.5, 1e60]); X = ('x', None, [-1, 2.5, 1e60]); NN = ('nn', None, [0, -1, 1000001, 2.5, 1e60]); P0 = ('p0', [.00001, .99999, .001, .9995, .5, .0005], [0, 1, .000009, .999991, -.2, 1.5, 1e60])
    forms = {1: [M, SD2, N, M, SD2, N], 2: [M, SD2, N, M, SD2, N], 3: [M, SD, N], 4: [M, SD, N, M], 5: [X, NN, P0], 6: [X, NN, X, NN]}
    k = 0; says = {'mean': '-10,000 to 10,000', 'sd': '1,000', 'n': '10,000', 'x': 'whole number', 'nn': '1,000,000', 'p0': '0.00001 to 0.99999'}
    for ty in range(1, 7):
        bad = []; ref = []; na = nr = 0
        for i, (kind, okv, no) in enumerate(forms[ty]):
            if kind == 'x': okv = [0, 1, good[ty][i + 1] - 1, good[ty][i + 1]]
            if kind == 'nn': okv = [good[ty][i - 1], 1000000]
            for v in okv:
                f = list(good[ty]); f[i] = v; tl = (0, -1, 1)[k % 3]; q = k // 3 % 6; k += 1; al = (AL1 if tl else AL2)[q]; na += 1
                p = L.run(start(ty, typed) + [F(*f), P((1, 3, 2)[tl]), P(q + 1)] + ALL5)
                if p.said: bad.append((f, p.said)); continue
                e = five(p, truth(ty, f, tl, al), G)
                if e: bad.append((f, tl, al, e))
            for v in no:
                f = list(good[ty]); f[i] = v; nr += 1; g = good[ty]
                # refused with one sentence, then the menu; the good numbers typed again give the right answer
                p = L.run(start(ty, typed) + [F(*f), P(1), P(3), P(1)] + ([P(typed[ty])] if ty in typed else []) + [F(*g)] + ALL5)
                if len(p.said) != 1 or says[kind] not in p.said[0] and not (kind == 'sd' and '0.00001' in p.said[0]): ref.append((f, p.said)); continue
                e = five(p, truth(ty, g, 0, .05), G)
                if e: ref.append((f, e))
        t = {1: 'pooled t', 2: 'separate t', 3: 'pairs, typed', 4: 'one sample, typed', 5: 'one proportion', 6: 'two proportions'}[ty]
        A('1 %s: %d entries at the ends of the form give the right t or z, df, t crit, p, decision and worked lines' % (t, na), not bad, bad[:3] or '', na)
        A('1 %s: %d entries past the ends, 0, negative or decimal are refused by a sentence with the allowed numbers' % (t, nr), not ref, ref[:4] or '', nr)
    both = L.run(start(1, typed) + [F(5, 0, 10, 5, 0, 10), P(1), P(3), P(7)]); A('1 both SDs 0: refused', len(both.said) == 1 and 'no t' in both.said[0], both.said)
    # ---- point 1: lists
    r = np.random.default_rng(5); big = [round(float(x), 2) for x in r.normal(50, 9, 10000)]; big2 = [round(float(x), 1) for x in r.normal(50.3, 9, 10000)]
    lists = {'2 values': [3, 5], '3 values': [1.5, 2, 4], 'ties': [2, 2, 3, 3, 3, 9], 'a far-out value': [1, 2, 3, 2, 1, 4, 1000000], 'values near 1,000,000': [1000000, 1000003, 999998, 1000001], 'values near 0.0001': [.0001, .0003, .0002, .0004, .0002],
             'negative values': [-3, -1.5, -2, 0, 2], 'more than 5 decimals': [.1234567, .1234511, .1234599, .1234402], '10,000 values': big, 'values of 1E20': [1e20, 3e20, 2e20], 'eleven zeros and a 1': [0] * 11 + [1]}
    other = {'2 values': [4, 1], '3 values': [1, 2.25, 9], 'ties': [2, 1, 3, 3, 2, 8], 'a far-out value': [1, 3, 2, 2, 5, 0, 3], 'values near 1,000,000': [1000002, 1000000, 1000001, 999997], 'values near 0.0001': [.0002, .0001, .0003, .0001, .0001],
             'negative values': [-4, 1.5, -2, -1, 0], 'more than 5 decimals': [.1234501, .1234523, .1234477, .1234419], '10,000 values': big2, 'values of 1E20': [2e20, 1e20, 5e20], 'eleven zeros and a 1': [1] * 11 + [3]}
    for j, (t, l) in enumerate(lists.items()):
        o = other[t]; bad = []
        for ty in (1, 2, 3, 4):
            tl = (0, -1, 1)[(j + ty) % 3]; q = (j + ty) % 6; al = (AL1 if tl else AL2)[q]
            if ty <= 2: a = ms(l) + ms(o[:max(2, len(o) - 1)]); H = {'D1': l, 'D2': o[:max(2, len(o) - 1)]}
            elif ty == 3: a = ms([float(Fr(str(x)) - Fr(str(y))) for x, y in zip(l, o)]); H = {'D1': l, 'D2': o}
            else: a = ms(l) + (min(round(l[0] * .97, 3), 9e11),); H = {'D1': l}
            p = L.run(start(ty, raw) + ([F(a[3])] if ty == 4 else []) + [P((1, 3, 2)[tl]), P(q + 1)] + ALL5, H); e = p.said or five(p, truth(ty, a, tl, al), G)
            if e: bad.append((ty, tl, al, e))
        A('1 lists, %s: four tests give the right answers' % t, not bad, bad[:3] or '', 4)
    bad = []
    for ty in (1, 3, 4):
        for t, d1, d2 in (('empty', [], []), ('one value', [4], [4]), ('one list empty', [1, 2, 3], []) if ty != 4 else ('one value', [4], []), ('the other empty', [], [1, 2, 3])) + ((('two lengths', [1, 2, 3], [1, 2]),) if ty == 3 else ()) + (('over 50 digits', [1, 1e60], [1, 1e60]),):
            p = L.run(start(ty, raw) + [P(0)], {'D1': d1, 'D2': d2})
            if len(p.said) != 1 or not re.search('at least 2|more than 50 digits', p.said[0]) or p.ret is None: bad.append((ty, t, p.said, p.err))
    A('1 lists that are empty, too short, of two lengths or too large: one sentence each', not bad, bad[:3] or '', 16)
    bad = []
    for e_ in (6, 8, 10, 12, 20, 40):          # large scores: no number is cut by the edge (L.bad, at the end), t is right
        for add in (0, .12345):
            l, o = [10.0 ** e_ * z + add for z in (1.234567, 3.456789, 2.567891)], [10.0 ** e_ * z - add for z in (2.111111, 1.222222, 5.333333)]; l, o = [float('%.11e' % z) for z in l], [float('%.11e' % z) for z in o]
            for ty in (1, 2, 3, 4):
                a = ms(l) + ms(o) if ty <= 2 else ms([float(Fr(repr(x)) - Fr(repr(y))) for x, y in zip(l, o)]) if ty == 3 else ms(l) + (min(l[0], 5e11),)
                p = L.run(start(ty, raw) + ([F(a[3])] if ty == 4 else []) + [P(1), P(3)] + ALL5, {'D1': l, 'D2': o}); e = p.said or five(p, truth(ty, a, 0, .05), G)
                if e: bad.append((ty, e_, add, e))
    A('1 scores of 1,000,000 to 1E40, whole and with decimals: right answers, no number cut', not bad, bad[:3] or '', 48)
    p = [L.run(start(4, raw) + [F(m)] + [P(1), P(3), P(7)], {'D1': [1, 2, 4]}).said for m in (1e12, -1e12, 1e60)]; A('1 the mean of H0 for scores in D1: 1E12 and more is refused, with the limits', all(len(z) == 1 and '1,000,000,000,000' in z[0] for z in p), p[0], 3)
    bad = []
    for v in (7, .1, 1 / 3, 2 ** .5, 1.23456789012, .0001, 1000000, 9.99999999999):
        v = float('%.11e' % v)
        for n in (2, 3, 7, 8, 11, 60):
            for ty in (1, 3, 4):
                H = {'D1': [v] * n, 'D2': [round(v / 3, 5)] * n}
                p = L.run(start(ty, raw) + ([F(0)] if ty == 4 else []) + [P(1), P(3), P(7)], H)
                if len(p.said) != 1 or 'no t' not in p.said[0]: bad.append((ty, v, n, p.said, [round(p.G[tg + z], 14) for z in ('S1', 'SDV', 'SO')], '%g' % p.G[tg + 'T']))
    A('1 lists with all values equal have SD 0, so no t: 8 values, 6 lengths, three tests', not bad, '%d wrong %s' % (len(bad), bad[:3]) if bad else '', 144)
    H = {'D1': [5] * 6, 'D2': [1, 2, 3, 4, 5, 9]}; p = L.run(start(2, raw) + [P(1), P(3)] + ALL5, H); e = five(p, truth(2, ms(H['D1']) + ms(H['D2']), 0, .05), G); A('1 one list with all values equal, the other not', not e, e or '')
    # R: t.test(c(2,4,3,5), c(1,1,2,6)): t = 0.73855, df = 4.6242, p = 0.4959; var.equal=TRUE: p = 0.4880527; paired=TRUE: t = 1.2247, p = 0.3081
    H = {'D1': [2, 4, 3, 5], 'D2': [1, 1, 2, 6]}; s = [[x for x in pg(L.run(start(ty, raw) + [P(1), P(3), SK(5), ESC], H)) if 'Report' in x][0] for ty in (1, 2, 3)]
    R_ = TRUE_R; A('1 three tests on one small data set, as R prints them', s == R_, s)
    # ---- point 1: Cancel everywhere
    ex = {1: [2, 3, 4], 2: [2, 3, 4, 5]}[1 + G]; n = 0; bad = []; ENDS = [SK(1), SK(2), SK(3), SK(4), SK(5), ESC]
    PATHS = [[P(0)], [P(1), P(0)], [P(2), P(0)], [P(2), P(1), P(0)], [P(2), P(3), P(0)], [P(4), P(0)], [P(4), P(1), ESC], [P(4), P(1), SK(1), ESC], [P(4), P(1), SK(1), SK(2), ESC], [P(5), P(0)], [P(5), P(7 + G), P(0)], [P(6), ESC, ESC, ESC, ESC]]
    for x in ex + ['s1', 's2', 's3', 'typed']:
        op = [P(x)] if isinstance(x, int) else [P(ex[-1] + 1), P(int(x[1]))] if x != 'typed' else start(1, typed) + [F(*good[1]), P(1), P(3)]
        base = [q for _, q, _ in L.run(op + ENDS).pages[-5:]]; ty = L.p.G[tg + 'TY']; src = L.p.G[tg + 'SRC']
        extra = [[P(4)] + f + ([P(typed[t]), NO] if t in typed else [NO]) for t, f in FLOW.items() if t != ty and not (t <= 2 and ty <= 2)] + [[P(4)] + f + [P(0)] for t, f in FLOW.items() if t in typed and t != ty and not (t <= 2 and ty <= 2)]
        extra += [[P(1), P(typed[ty]), NO]] if ty in typed else [[P(1), NO]]
        if ty == 4: extra.append([P(1), P(2), NO])
        for path in PATHS + extra:
            if path == [P(1), P(0)] and ty >= 5: continue
            n += 1; p = L.run(op + [SK(6)] + path + ENDS, {'D1': [1, 2, 4], 'D2': [3, 1, 2]}); q = [z for _, z, _ in p.pages[-5:]]
            if q != base or p.said: bad.append((x, path, p.said, [(u, v) for g, h in zip(base, q) for u, v in zip(g, h) if u != v][:1]))
    A('1 Cancel at every menu, form, flowchart page and help page of the menu: the five steps stay as they were', not bad, bad[:3] or '%d ways' % n, n)
    bad = []; OPEN = [[P(1), P(0)]] + [[P(1)] + f + ([P(typed[t]), NO] if t in typed else [NO]) for t, f in FLOW.items()] + [[P(1)] + f + [P(0)] for t, f in FLOW.items() if t in typed] + [start(t, typed) + [F(*good[t]), P(0)] for t in FLOW] + [start(t, typed) + [F(*good[t]), P(2), P(0)] for t in FLOW] + [[P(1), P(1), ESC], [P(ex[-1] + 1), P(0)], [P(ex[-1] + 2), P(0)], [P(ex[-1] + 3), ESC, ESC, ESC, ESC]]
    for path in OPEN:
        p = L.run(path + [P(0)]); q = L.run(path + [P(ex[0])] + ENDS); z = [u for _, u, _ in L.run([P(ex[0])] + ENDS).pages[-5:]]
        if p.ret != nm + ': cancelled' or [u for _, u, _ in q.pages[-5:]] != z: bad.append((path, p.ret, p.err))
    A('1 Cancel at every menu and form of the opening: back to the opening menu, and the first example is right after it', not bad, bad[:3] or '', len(OPEN))
    # ---- the flowchart: taps on each box, on empty places, Run too early
    bad = []
    for ev, want in (([XY(90, 71), XY(40, 133), ENT], 1), ([XY(90, 71), XY(140, 133), SK(6)], 2), ([XY(230, 71), ENT], 3), ([SK(6), XY(160, 71), XY(5, 5), SK(4), SK(5), XY(40, 133), XY(90, 71), SK(6), XY(140, 133), SK(3), XY(40, 133), ENT], 1), ([SK(2), SK(3), SK(3), SK(1), SK(2), K(20), ENT], 2)):
        p = L.run([P(1), P(1)] + ev + [P(typed[want]), F(*good[want]), P(1), P(3)] + ALL5); e = p.G[tg + 'TY'] != want or five(p, truth(want, good[want], 0, .05), G)
        if e: bad.append((want, e, p.err))
    A('1 the flowchart: taps on its boxes, beside them, Run too early, Back twice', not bad, bad[:3] or '', 5)
    p = L.run([P(ex[0]), LF, SK(5), RT, RT, XY(150, 100), K(20), SK(1), LF, LF, ESC]); A('1 Left on step 1 and Right on step 5 stay there; dead keys and taps change nothing', [z[1][0][:7] for z in p.pages[1:]] == ['Step 1.', 'Step 1.', 'Step 5.', 'Step 5.', 'Step 5.', 'Step 5.', 'Step 5.', 'Step 1.', 'Step 1.', 'Step 1.'], [z[1][0][:7] for z in p.pages[1:]], 9)
    # ---- point 2: random problems, each worked line done again with the numbers shown
    import random; g = random.Random(7); bad = []; wrong.n = 0; m = 0
    for i in range(170):
        ty = i % 6 + 1; dec = g.choice([0, 1, 2, 3, 5]); u = lambda a, b: round(g.uniform(a, b), dec); s = lambda: max(round(g.uniform(.01, 30), dec), 10.0 ** -min(dec, 5) if dec else 1); c = lambda: g.choice([2, 3, 5, 12, 40, 61, 100, 999, 10000]); k0 = u(-40, 40)
        f = [k0, s(), c(), round(k0 + g.gauss(0, 2), dec), s(), c()] if ty <= 2 else [u(-5, 5), s(), c()] if ty == 3 else [k0, s(), c(), round(k0 + g.gauss(0, 2), dec)] if ty == 4 else None
        if ty == 5: n_ = g.choice([1, 7, 30, 1000, 999999]); f = [g.randint(0, n_), n_, g.choice([.5, .1, .33333, .00123, .9])]
        if ty == 6: n_, n2 = g.choice([1, 9, 40, 1234, 1000000]), g.choice([3, 25, 700, 98765]); f = [g.randint(0, n_), n_, g.randint(1, n2 - 1), n2]
        tl = g.choice([0, -1, 1]); q = g.randrange(6); p = L.run(start(ty, typed) + [F(*f), P((1, 3, 2)[tl]), P(q + 1)] + ALL5); m += 1
        e = p.said or five(p, truth(ty, f, tl, (AL1 if tl else AL2)[q]), G)
        if e or p.has('Exact:'): bad.append((f, tl, q, e))
    A('2 %d random typed problems: every answer right, %d worked lines give the number shown' % (m, wrong.n), not bad, bad[:3] or '', m)
    bad = []; wrong.n = 0
    for i in range(60):
        n_ = g.choice([2, 3, 4, 5, 6, 9, 30]); dec = g.choice([0, 1, 2, 3, 4]); l = [round(g.gauss(20, 6), dec) for _ in range(n_)]; o = [round(g.gauss(21, 6), dec) for _ in range(n_)]; ty = i % 4 + 1
        a = ms(l) + ms(o) if ty <= 2 else ms([float(Fr(str(x)) - Fr(str(y))) for x, y in zip(l, o)]) if ty == 3 else ms(l) + (20,)
        if ty == 3 and a[1] == 0: continue
        tl = g.choice([0, -1, 1]); q = g.randrange(6); p = L.run(start(ty, raw) + ([F(20)] if ty == 4 else []) + [P((1, 3, 2)[tl]), P(q + 1)] + ALL5, {'D1': l, 'D2': o}); e = p.said or five(p, truth(ty, a, tl, (AL1 if tl else AL2)[q]), G)
        if ty == 3 and not e:          # the table of the pairs on step 4: each row from the numbers shown
            it = visible(p.scr[-2]); rows = {}
            for z in it:
                if 38 <= z[3] <= 90 and val(z[1]) is not None: rows.setdefault(z[3], {})[z[2]] = z[1]
            md = val([z[1] for z in it if z[1].startswith('\ue000D = ')][0].split('=')[1]); tot = [z[1] for z in it if z[1].startswith('sum = ')][0].split('=')[1]
            for z in rows.values():
                x, y, w = z[12], z[114], z[214]
                if abs(val(x) - md - val(y)) > .50001 * unit(y) or abs(val(y) ** 2 - val(w)) > .50001 * unit(w): e = ['row %s %s %s, mean %s' % (x, y, w, md)]
            if n_ <= 5 and abs(sum(val(z[214]) for z in rows.values()) - val(tot)) > .50001 * unit(tot): e = ['sum %s' % tot]
        if e: bad.append((ty, l, o, e))
    A('2 60 random data sets from D1 and D2: the same, and each row and sum of the pairs\' table', not bad, bad[:2] or '%d worked lines' % wrong.n, 60)
    # typed numbers of more than 5 decimals: the page says that the numbers are rounded
    bad = []
    for ty, f in ((5, [1234, 10000, .1234567]), (5, [20, 1000000, .000015]), (5, [410, 1000, .3333333]), (1, [1.518456, .00004, 5, 1.518433, .00004, 5]), (4, [.123456, .0123456, 9, .1111111]), (3, [.0123456, .0234567, 40])):
        p = L.run(start(ty, typed) + [F(*f), P(1), P(3)] + ALL5); e = p.said or five(p, truth(ty, f, 0, .05), G)
        if e: bad.append((ty, f, e))
    A('2 typed numbers of more than 5 decimals: the answers are right and a line says where the numbers shown are rounded', not bad, bad[:4] or '', 6)
    # pooled or separate?
    bad = []; g = random.Random(3)
    for i in range(24):
        a = [g.choice([10, 12.5]), g.choice([1, 2, 5]), g.choice([5, 9, 40]), g.choice([10, 11.25]), g.choice([1, 2, 5]), g.choice([5, 9, 40])]; tl = (0, -1, 1)[i % 3]; al = .05
        p = L.run(start(1 + i % 2, typed) + [F(*a), P((1, 3, 2)[tl]), P(2 if tl else 3), SK(6), P(3), ESC, ESC]); q = p.pages[-2][1]; e = []
        for c, ty in ((2, 1), (3, 2)):
            w = truth(ty, a, tl, al); v = lambda lab: q[q.index([z for z in q if z.startswith(lab)][0]) + c - 1]
            se = abs(w['t']) and abs((a[0] - a[3]) / w['t'])
            if w['t'] and not close(v('SE'), se): e.append(('SE', v('SE'), se))
            if not close(v('t obt'), w['t'], 1e-6) or not close(v('df'), w['df']) or not close(v('t crit'), (-1 if tl < 0 else 1) * w['crit']): e.append((v('t obt'), v('df'), v('t crit')))
            if not (v('p (') == '< 0.001' if w['p'] < .001 else abs(num(v('p (').lstrip('> ')) - w['p']) < .00051): e.append((v('p ('), w['p']))
            if v('decision').startswith('reject') != (w['p'] < al): e.append('decision')
        j = ' '.join(q); s = (a[1] > a[4]) - (a[1] < a[4]); n_ = (a[2] > a[5]) - (a[2] < a[5])
        if ('the two tests are the same' in j) != (s == n_ == 0) or ('the same t.  df differs' in j) != ((s == 0) != (n_ == 0)) or ('SMALLER group has the LARGER SD' in j) != (s * n_ < 0) or ('LARGER group has the LARGER SD' in j) != (s * n_ > 0): e.append('sentence')
        if 'only df differs' in j: e.append('"only df differs", but t crit and p differ too')
        if e: bad.append((a, e))
    A('2 "Pooled or separate?" for 24 problems: both columns, and the sentence fits the sizes and SDs', not bad, bad[:3] or '', 24)
    # nothing old stays: the title, the labels and the numbers follow each change of the test
    seq = [(ex[0], None)]; p = L.run([P(ex[0]), SK(5), SK(6), P(4)] + FLOW[5] + [F(5, 10, .5), P(1), P(3), SK(6), P(4)] + FLOW[4] + [P(1), F(3, 1, 9, 2), P(3), P(2), SK(6), P(1), P(1), F(3, 2, 9, 2)] + ALL5)
    e = five(p, truth(4, [3, 2, 9, 2], 1, .05), G); pages = [q for _, q, _ in p.pages]; z = [q for q in pages if any('Report z' in x for x in q)][0]
    A('2 after new tests and numbers on step 5 nothing of the old problem stays', not e and not any('Hispanic' in x or 'Crossed' in x or 'Outcome' in x for q in pages[8:] for x in q) and any('z = 0.00' in x for x in z), e or '')
    # a p far out: 0 and 1
    bad = []
    for ty, f, tl in ((4, [10000, .00001, 10000, -10000], 0), (4, [10000, .00001, 10000, -10000], -1), (1, [0, 1000, 2, 10000, 1000, 2], 0), (5, [1000000, 1000000, .00001], 0), (5, [0, 1000000, .99999], 1), (6, [0, 1000000, 1000000, 1000000], 0), (4, [0, 1, 2, 0], 0), (3, [0, 1, 2], -1)):
        p = L.run(start(ty, typed) + [F(*f), P((1, 3, 2)[tl]), P(6)] + ALL5); e = p.said or five(p, truth(ty, f, tl, (AL1 if tl else AL2)[5]), G)
        if e: bad.append((ty, f, tl, e))
    A('1 a statistic of 0 and of the largest size, p shown as "< 0.001", "> 0.999" and 1.000', not bad, bad[:4] or '', 8)
    p = L.run(start(5, typed) + [F(339, 870, .791), P(1), P(3), SK(5), ESC]); A('2 a t or z past the end of the picture (12) is marked as off the plot', any('off the plot' in x for x in pg(p)), [x for x in pg(p) if x.startswith('z obt = -29.11')])
    p = L.run(start(1, typed) + [F(10, 2, 20, 8.72, 2, 20), P(1), P(3), SK(5), ESC]); A('2 p 0.05006 beside alpha 0.05 has its digits (R 0.0500577)', any('p = 0.05006' in x for x in pg(p)))
    # alpha 0.0005: "p < 0.001" would not say on which side p is
    bad = []
    for d in (1.55, 1.7, 1.75, 1.8, 1.9, 3):
        p = L.run(start(1, typed) + [F(d, 1, 10, 0, 1, 10), P(3), P(6)] + ALL5); e = five(p, truth(1, [d, 1, 10, 0, 1, 10], 1, .0005), G)
        if e: bad.append((d, e))
    A('2 alpha 0.0005: where p is below 0.001 the page gives its digits', not bad, bad[:3] or '', 6)
    # examples
    bad = []; n_ex = 7 if G else 6; EX = list(EXG if G else EXT)
    if G:       # the draft lottery's two lists: each number from 1 to 366 once, and the mean of each month as R gives it for the same list
        # (tapply(d, month, mean), run 22 Dec 2026).  This checks the list against itself, not against the 1969 record: no source file was opened.
        a1, a2 = [L.p.ns['f_TZ_DRAFT'](i) for i in (1, 2)]; q = a1 + a2; mm = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; e = [sum(q[sum(mm[:i]):sum(mm[:i + 1])]) / mm[i] for i in range(12)]
        R_M = [201.161, 202.966, 225.806, 203.667, 207.968, 195.733, 181.548, 173.452, 157.3, 182.452, 148.733, 121.548]
        A('2 the draft lottery: 1 to 366 once each, 182 and 184 days, the twelve monthly means as in R', sorted(q) == list(range(1, 367)) and len(a1) == 182 and all(abs(x - y) < .0006 for x, y in zip(e, R_M)), [round(x, 1) for x in e])
        EX[1] = (2, ms(a1) + ms(a2), 0, .05)
    for i in range(n_ex):
        ty, a, tl, al = EX[i]; p = L.run([P(ex[0]), SK(6), P(5), P(i + 1)] + ALL5); e = five(p, truth(ty, a, tl, al), G)
        if e: bad.append((i + 1, e))
    A('2 all %d examples' % n_ex, not bad, bad[:3] or '', n_ex)
    # HP's published examples (round 129): the page of each names the book, its part number and page and shows HP's answer beside this program's; then the five steps
    A8, B10 = [79, 84, 108, 114, 120, 103, 122, 120], [91, 103, 90, 113, 108, 87, 100, 80, 99, 54]; ONE = [2.73, .45, 2.52, 1.19, 3.51, 2.75, 1.79, 1.83, 1, .87, 1.9, 1.62, 1.74, 1.92, 1.24, 2.68]
    HP = {1: ((3, ms([-3, -3.2, -4.6, -3.4, -1.8]), 0, .05), ('part no. 09100-70800,', 'program III-2, page 6;', 't = -7.1554, df = 4'), 't(4) = -7.1554, p = 0.0020'),
          2: ((1, ms(A8) + ms(B10), 0, .05), ('part no. 09100-70800,', 'program III-1, page 2;', 'means 106.25 and 92.50, t = 1.73, df = 16'), 't(16) = 1.7316, p = 0.1026'),
          3: ((2, ms(A8) + ms(B10), 0, .05), ('part no. 00055-90004,', 'page 109;', 'd = 1.73'), 't(15.22) = 1.7338, p = 0.1032'),
          4: ((4, (175, 25, 15, 188), 0, .05), ('part no. 09100-70800,', 'program III-3, page 9.', 't = -2.01395'), 't(14) = -2.0140, p = 0.0636'),
          5: ((4, ms(ONE) + (2,), 0, .05), ('part no. 00055-90004,', 'page 95;', 'mean 1.86, s = 0.82, t = -0.69'), 't(15) = -0.6919, p = 0.4996'),
          6: ((4, ms([109, 115, 125, 113, 103]) + (100,), 0, .05), ('00075-90076, page 2', 'mean 113, s = 8.124, t = 3.5781'), 't(4) = 3.5781, p = 0.0232')}
    bad = []
    for i, ((ty, a, tl, al), says, own) in HP.items():
        for op in ([P(ex[-1] + 2), P(i), ESC], [P(ex[0]), SK(6), P(5), P(7 + G), P(i), ESC]):
            p = L.run(op + ALL5); e = five(p, truth(ty, a, tl, al), G); q = [z for _, z, _ in p.pages if z and z[0].startswith("HP's example: ")]
            if e or len(q) != 1 or not all(any(w in x for x in q[0]) for w in says + (own, 'The data and the printed answer are Hewlett-Packard')): bad.append((i, e, q))
    A("2 HP's 6 published examples, from both menus: the credit, HP's answer, this program's answer, and the five steps", not bad, bad[:2] or '', 12)
    # ---- point 3: the choices are on the screen or in help
    h = ' '.join(x for _, q, _ in L.run([P(ex[-1] + 3), ESC, ESC, ESC, ESC, P(0)]).pages for x in q); al_ = ' '.join(x for _, q, _ in L.run(start(5, typed) + [F(5, 1000, .0033), P(1), P(3)] + ALL5).pages for x in q)
    for t, c in (('typed numbers and scores are shown with 5 decimals at most', '5 decimals' in h), ("Cohen's d divides by the pooled s, or by sD", 'pooled s' in h and 'by sD' in h), ('the rule of 5 for the normal curve, on step 2', 'at least 5' in al_ and 'only rough' in al_), ('sample 1 minus sample 2', 'group 1 minus group 2' in h), ('the row of a printed table', 'next smaller row: 39 takes 30, the safer rule' in h and [L.p.ns['f_TT_TABDF'](d) for d in (1, 1.02, 4.5, 29.9, 29.9999999999, 30, 39.99, 40, 59, 60, 73, 119.9, 120, 9999)] == [1, 1, 4, 29, 30, 30, 30, 40, 40, 60, 60, 60, 120, 120] if not G else 'next smaller row' in h)):
        A('3 said on the screen or in help: ' + t, c)
    A('1 every number field takes numbers only (the calculator refuses a list there)', not L.loose, L.loose or '')
    A('1 2 no stop, no text past an edge, no help line too long in %d sessions' % L.n, not L.bad, L.bad[:4] or '')
    return T
TRUE_R = ['Report t(6) = 0.74, p = 0.488, two-tailed', 'Report t(4.62) = 0.74, p = 0.496, two-tailed', 'Report t(3) = 1.22, p = 0.308, two-tailed']
JAIL = ms([.3, .49, -.13, -.16, .41]); SLEEP = ms([1.2, 2.4, 1.3, 1.3, 0, 1, 1.8, .8, 4.6, 1.4])
EXT = [(1, [15.89, 1.45, 44, 16.57, 1.11, 31], 0, .05), (3, JAIL, -1, .05), (2, [4.8185, 3.28798, 270, 6.4247, 3.74872, 146], 0, .05), (4, SLEEP + (0,), 0, .05), (5, [339, 870, .791], 0, .05), (6, [48, 216, 66, 216], 0, .05)]
DARWIN = ms([6.125, -8.375, 1, 2, .75, 2.875, 3.5, 5.125, 1.75, 3.625, 7, 3, 9.375, 7.5, -6])
EXG = [(3, DARWIN, 0, .05), None, EXT[0], EXT[1], EXT[3], EXT[4], EXT[5]]
if __name__ == '__main__': tests('TTestLab', False).end()
