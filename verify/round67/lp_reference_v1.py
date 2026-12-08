#!/usr/bin/env python3
"""lp_reference_v1.py -- references for FinanceLab beta ver09's linear-programming page (round 67, 7 Dec 2026).

A problem is (mx, g, C, S): mx 1 for MAX and 0 for MIN, the goal g = (a, b), the limits C = [c1, c2, d] * 3 in one list, and their
signs S (1 for <=, 2 for >=, 0 off), with x >= 0 and y >= 0 always, as the page keeps them.

    exact(mx, g, C, S)     the corner-point method in exact fractions (Python's fractions module): every corner, P at each, the
                           best P and every corner that has it, whether the region goes on forever, and whether P grows or falls
                           without end on it (from the directions in which the region goes on forever, found by exact arithmetic)
    linprog(mx, g, C, S)   a second way, which shares nothing with the corner method: SciPy's linprog (HiGHS), its status (a best
                           value, no region, or no end) and its best value
    model12(mx, g, C, S)   the program's own steps (fyOpCalc, fyOpIn, fyOpSort, fyOpUnb), each operation rounded to 12 significant
                           digits, half to even, in the program's order (../round61/bond12_model_v1.py's op): what the Prime works out,
                           with beta ver09's mend after Codex's review of pull request #89 (a corner tested without dividing, bounds
                           of 2E-11, and ok 3 where 12 digits cannot tell)
    codex89()              the case of that review, and others like it at the ends of the numbers a page takes
    rand_problem(rng, kind) problems of four kinds: small whole numbers; numbers with four decimals up to 999,999; lines through one
                           point, parallel lines and goals parallel to an edge (ties); and limits nearly parallel

    python3 verify/round67/lp_reference_v1.py [N]    (N problems of each kind: the exact method beside linprog, and the model of
                                                      the 12 digits beside the exact method; prints a summary)
"""
import os, sys, random
from fractions import Fraction as Fr
from decimal import Decimal as D
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round65'))
import fcst12_model_v2 as F12  # noqa: E402
op = F12.op
T10 = D('0.0000000001')
T11 = D('0.00000000001')
T2 = D('0.00000000002')


def active(C, S):
    return [(C[3 * k], C[3 * k + 1], C[3 * k + 2], S[k]) for k in range(3) if S[k] != 0]


# ---------------------------------------------------------------- exact
def exact(mx, g, C, S):
    lim = [(Fr(str(a)), Fr(str(b)), Fr(str(d)), s) for a, b, d, s in active(C, S)]
    lines = [(Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(1), Fr(0))] + [(a, b, d) for a, b, d, s in lim]

    def keeps(x, y):
        if x < 0 or y < 0: return False
        for a, b, d, s in lim:
            v = a * x + b * y - d
            if (s == 1 and v > 0) or (s == 2 and v < 0): return False
        return True
    pts = []
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            p1, q1, r1 = lines[i]; p2, q2, r2 = lines[j]
            det = p1 * q2 - p2 * q1
            if det == 0: continue
            x = (r1 * q2 - r2 * q1) / det; y = (p1 * r2 - p2 * r1) / det
            if keeps(x, y) and (x, y) not in pts: pts.append((x, y))
    ga, gb = Fr(str(g[0])), Fr(str(g[1]))
    P = [ga * x + gb * y for x, y in pts]
    # directions in which the region goes on forever: the edges of that cone lie along (1, 0), (0, 1) or a limit's line
    dirs = [(Fr(1), Fr(0)), (Fr(0), Fr(1))] + [v for a, b, d, s in lim for v in ((b, -a), (-b, a))]
    rec = [(u, v) for u, v in dirs if u >= 0 and v >= 0 and (u, v) != (0, 0)
           and all((s == 1 and a * u + b * v <= 0) or (s == 2 and a * u + b * v >= 0) for a, b, d, s in lim)]
    up = any(ga * u + gb * v > 0 for u, v in rec); dn = any(ga * u + gb * v < 0 for u, v in rec)
    out = dict(corners=pts, P=P, ub=bool(rec), up=up, dn=dn)
    if not pts: out.update(status='none', best=None, ties=[]); return out
    if (mx == 1 and up) or (mx == 0 and dn): out.update(status='unbounded', best=None, ties=[]); return out
    b = max(P) if mx == 1 else min(P)
    out.update(status='best', best=b, ties=[k for k, p in enumerate(P) if p == b])
    return out


# ---------------------------------------------------------------- SciPy's linprog
def linprog(mx, g, C, S):
    from scipy.optimize import linprog as LP
    A, bb = [], []
    for a, b, d, s in active(C, S):
        if s == 1: A.append([a, b]); bb.append(d)
        else: A.append([-a, -b]); bb.append(-d)
    c = [-g[0], -g[1]] if mx == 1 else [g[0], g[1]]
    r = LP(c, A_ub=A or None, b_ub=bb or None, bounds=[(0, None), (0, None)], method='highs')
    if r.status == 2: return 'none', None
    if r.status == 3: return 'unbounded', None
    if r.status != 0: return 'error %d' % r.status, None
    return 'best', (-r.fun if mx == 1 else r.fun)


# ---------------------------------------------------------------- the program's steps in 12 digits
def model12(mx, g, C, S):
    """fyOpCalc in 12 digits (beta ver09 after Codex's review of pull request #89): dict(kx, ky, qx, qy, kp, qp, rl, ok, b, t,
    ub, up, dn, am), b and t counted from 1 as in the program; ok 3 where 12 digits cannot tell"""
    def m(a, b): return op(a, b, '*')
    def ad(a, b): return op(a, b, '+')
    def sb(a, b): return op(a, b, '-')
    def dv(a, b): return op(a, b, '/')
    Cd = [D(str(v)) for v in C]
    ga, gb = D(str(g[0])), D(str(g[1]))
    lim = [(Cd[3 * k], Cd[3 * k + 1], Cd[3 * k + 2], S[k], k + 1) for k in range(3) if S[k] != 0]
    P_ = [D(1), D(0)] + [a for a, b, d, s, kk in lim]
    Q_ = [D(0), D(1)] + [b for a, b, d, s, kk in lim]
    R_ = [D(0), D(0)] + [d for a, b, d, s, kk in lim]
    L_ = [0, 0] + [kk for a, b, d, s, kk in lim]

    def keeps(nx, ny, dd, axx, ayy, mm, k1, k2):
        """fyOpIn: 0 out, 1 in as worked out, 2 in only within the rounding"""
        r = 1
        gg = D(1) if dd > 0 else D(-1)
        if m(nx, gg) < -m(T2, axx) or m(ny, gg) < -m(T2, ayy): return 0
        if m(nx, gg) < 0 or m(ny, gg) < 0: r = 2
        for a, b, d, s, kk in lim:
            if kk == k1 or kk == k2: continue
            v = m(sb(ad(m(a, nx), m(b, ny)), m(d, dd)), gg)
            t = m(T2, ad(ad(m(abs(a), axx), m(abs(b), ayy)), m(abs(d), mm)))
            if s == 1:
                if v > t: return 0
                if v > 0: r = 2
            else:
                if v < -t: return 0
                if v < 0: r = 2
        return r
    kx, ky, qx, qy, rl = [], [], [], [], []
    n = len(P_)
    for i in range(n - 1):
        for j in range(i + 1, n):
            dd = sb(m(P_[i], Q_[j]), m(P_[j], Q_[i]))
            mm = ad(abs(m(P_[i], Q_[j])), abs(m(P_[j], Q_[i])))
            if abs(dd) > m(T10, mm):
                nx = sb(m(R_[i], Q_[j]), m(R_[j], Q_[i]))
                ny = sb(m(P_[i], R_[j]), m(P_[j], R_[i]))
                axx = ad(abs(m(R_[i], Q_[j])), abs(m(R_[j], Q_[i])))
                ayy = ad(abs(m(P_[i], R_[j])), abs(m(P_[j], R_[i])))
                f = keeps(nx, ny, dd, axx, ayy, mm, L_[i], L_[j])
                if f > 0:
                    x = dv(nx, dd); y = dv(ny, dd)
                    ex = ad(dv(m(T2, ad(axx, m(abs(x), mm))), abs(dd)), m(T11, abs(x)))
                    ey = ad(dv(m(T2, ad(ayy, m(abs(y), mm))), abs(dd)), m(T11, abs(y)))
                    if abs(x) <= ex: x = D(0)
                    if abs(y) <= ey: y = D(0)
                    new = True
                    for k in range(len(kx)):
                        if abs(sb(x, kx[k])) <= ad(ad(ex, qx[k]), m(T11, ad(abs(x), abs(kx[k])))):
                            if abs(sb(y, ky[k])) <= ad(ad(ey, qy[k]), m(T11, ad(abs(y), abs(ky[k])))):
                                new = False; rl[k] = min(rl[k], f)
                    if new: kx.append(x); ky.append(y); qx.append(ex); qy.append(ey); rl.append(f)
    # fyOpSort
    N = len(kx)
    if N >= 3:
        cx, cy = D(0), D(0)
        for k in range(N): cx = ad(cx, kx[k]); cy = ad(cy, ky[k])
        cx = dv(cx, D(N)); cy = dv(cy, D(N))
        A = []
        for k in range(N):
            dx, dy = sb(kx[k], cx), sb(ky[k], cy)
            a = D(0)
            if dx != 0 or dy != 0:
                if dy >= 0:
                    a = dv(dy, ad(dx, dy)) if dx >= 0 else sb(D(1), dv(dx, sb(dy, dx)))
                else:
                    a = sb(D(2), dv(dy, sb(-dx, dy))) if dx < 0 else ad(D(3), dv(dx, sb(dx, dy)))
            a = sb(a, D('2.5'))
            if a < 0: a = ad(a, D(4))
            A.append(a)
        for i in range(N - 1):
            j = i
            for t in range(i + 1, N):
                if A[t] < A[j]: j = t
            if j != i:
                for Lst in (A, kx, ky, qx, qy, rl): Lst[i], Lst[j] = Lst[j], Lst[i]
    kp, qp = [], []
    for k in range(N):
        kp.append(ad(m(ga, kx[k]), m(gb, ky[k])))
        qp.append(ad(ad(m(abs(ga), qx[k]), m(abs(gb), qy[k])), m(T2, ad(abs(m(ga, kx[k])), abs(m(gb, ky[k]))))))
    # fyOpUnb
    U = [D(1), D(0)]; V = [D(0), D(1)]
    for a, b, d, s, kk in lim: U += [b, -b]; V += [-a, a]
    ub = up = dn = am = 0
    for j in range(len(U)):
        inn = 0 if (U[j] < 0 or V[j] < 0) else 1
        for a, b, d, s, kk in lim:
            if inn == 0: break
            sv = ad(m(a, U[j]), m(b, V[j])); tv = m(T2, ad(abs(m(a, U[j])), abs(m(b, V[j]))))
            if s == 2: sv = -sv
            if sv > tv: inn = 0
            if inn > 0 and sv > 0: inn = 2
        if inn > 0:
            ub = 1
            gv = ad(m(ga, U[j]), m(gb, V[j])); tv = m(T2, ad(abs(m(ga, U[j])), abs(m(gb, V[j]))))
            if inn == 1 and gv > tv: up = 1
            if inn == 1 and gv < -tv: dn = 1
            if mx == 0: gv = -gv
            if gv != 0 and gv > -tv and (inn == 2 or gv <= tv): am = 1
    out = dict(kx=kx, ky=ky, qx=qx, qy=qy, kp=kp, qp=qp, rl=rl, ub=ub, up=up, dn=dn, am=am, b=0, t=0)
    if N == 0: out['ok'] = 0; return out
    b = 0
    for k in range(1, N):
        if (mx == 1 and kp[k] > kp[b]) or (mx == 0 and kp[k] < kp[b]): b = k
    out['b'] = b + 1
    out['ok'] = 3
    if min(rl) == 2: return out
    if (mx == 1 and up) or (mx == 0 and dn): out['ok'] = 2; return out
    if am: return out
    for k in range(N):
        if k != b and out['t'] == 0 and abs(sb(kp[k], kp[b])) <= ad(qp[k], qp[b]): out['t'] = k + 1
    if rl[b] == 2: return out
    if out['t'] and rl[out['t'] - 1] == 2: return out
    out['ok'] = 1
    return out


# ---------------------------------------------------------------- problems
def frac2dec(f):
    """a fraction as a decimal of 60 digits (the model's context keeps 12)"""
    from decimal import localcontext
    with localcontext() as c:
        c.prec = 60
        return D(f.numerator) / D(f.denominator)


def within(vm, e, fx):
    """the model's value vm is within its bound e of the exact fraction fx (worked out in 60 digits)"""
    from decimal import localcontext
    with localcontext() as c:
        c.prec = 60
        return abs(D(vm) - frac2dec(fx)) <= D(e)


def r4(rng, lo, hi):
    return round(rng.uniform(lo, hi), rng.choice([0, 0, 1, 2, 4]))


def rand_problem(rng, kind):
    mx = rng.randint(0, 1)
    S = [rng.choice([1, 1, 2, 2, 0]) for _ in range(3)]
    if kind == 0:                     # small whole numbers
        g = [rng.randint(-20, 20), rng.randint(-20, 20)]
        C = []
        for _ in range(3): C += [rng.randint(-12, 12), rng.randint(-12, 12), rng.randint(-60, 200)]
    elif kind == 1:                   # four decimals, up to 999,999
        g = [r4(rng, -999999, 999999), r4(rng, -999999, 999999)]
        C = []
        for _ in range(3): C += [r4(rng, -999999, 999999), r4(rng, -999999, 999999), r4(rng, -999999, 999999)]
    elif kind == 2:                   # three lines through one point, parallel lines, a goal along an edge
        px_, py_ = rng.randint(0, 40), rng.randint(0, 40)
        C = []
        for _ in range(3):
            a, b = rng.randint(-9, 9), rng.randint(-9, 9)
            if a == 0 and b == 0: a = 1
            C += [a, b, a * px_ + b * py_]
        if rng.random() < 0.4:        # C2 parallel to C1
            f = rng.choice([1, 2, -1, 3])
            C[3], C[4], C[5] = f * C[0], f * C[1], f * C[2] + rng.choice([0, 0, 5, -5, 20])
        k = rng.randint(0, 2)
        f = rng.choice([1, 2, -1, -3, 100])
        g = [f * C[3 * k], f * C[3 * k + 1]] if rng.random() < 0.6 else [rng.randint(-9, 9), rng.randint(-9, 9)]
    else:                             # nearly parallel limits, of large numbers
        a, b = rng.randint(1000, 999999), rng.randint(1000, 999999)
        e1, e2 = rng.choice([1, -1, 2, 0.5, 0.0001]), rng.choice([1, -1, 3, 0.0001])
        C = [a, b, r4(rng, 0, 999999), a + e1, b + e2, r4(rng, 0, 999999), r4(rng, -10, 10), r4(rng, -10, 10), r4(rng, 0, 999999)]
        C = [min(999999, max(-999999, v)) for v in C]
        g = [r4(rng, -999, 999), r4(rng, -999, 999)]
    for k in range(3):
        if C[3 * k] == 0 and C[3 * k + 1] == 0: C[3 * k] = 1
    if g[0] == 0 and g[1] == 0: g[0] = 1
    return mx, g, C, S


def codex89():
    """the case of Codex's review of pull request #89 and others at the ends of the numbers a page takes: (name, problem, the
    exact status, the model's ok)"""
    cases = [
        ('Codex: x <= 999,998.9999, x >= 999,999, y <= 1', (1, [1, 1], [1, 0, 999998.9999, 1, 0, 999999, 0, 1, 1], [1, 2, 1])),
        ('the same with y >= 0 only, MIN', (0, [1, 1], [1, 0, 999998.9999, 1, 0, 999999, 0, 1, 1], [1, 2, 0])),
        ('a gap of a third of 0.0001: 3x <= 999,998, 3x >= 999,998.0001', (1, [1, 1], [3, 0, 999998, 3, 0, 999998.0001, 0, 1, 1], [1, 2, 1])),
        ('the gap closed: 3x <= 999,998, 3x >= 999,998', (1, [1, 1], [3, 0, 999998, 3, 0, 999998, 0, 1, 1], [1, 2, 1])),
        ('three lines through (2/3, 1/3), MAX x', (1, [1, 0], [1, 1, 1, 1, -2, 0, 3, 0, 2], [1, 1, 1])),
        ('three lines through (2/3, 1/3), MAX x + y', (1, [1, 1], [1, 1, 1, 1, -2, 0, 3, 0, 2], [1, 1, 1])),
    ]
    out = []
    for name, pr in cases:
        out.append((name, pr, exact(*pr)['status'], model12(*pr)['ok']))
    return out


def sweep(N=1500, seed=67):
    rng = random.Random(seed)
    tot = {}
    for kind in range(4):
        agree_lp = agree12 = text_bad = n_quest = same_k = same_t = lp_none = undecided = 0
        stats = {}
        for _ in range(N):
            mx, g, C, S = rand_problem(rng, kind)
            ex = exact(mx, g, C, S)
            st, val = linprog(mx, g, C, S)
            if st.startswith('error'): lp_none += 1          # linprog gave no answer (status 4: numerical difficulties); counted apart
            elif st == ex['status'] and (val is None or abs(float(ex['best']) - val) <= 1e-6 * (1 + abs(val))): agree_lp += 1
            md = model12(mx, g, C, S)
            if md['ok'] == 3: undecided += 1
            okm = md['ok'] == 3 or {1: 'best', 0: 'none', 2: 'unbounded'}[md['ok']] == ex['status']
            if okm and md['ok'] == 1:
                okm = within(md['kp'][md['b'] - 1], md['qp'][md['b'] - 1], ex['best'])
            agree12 += okm
            stats[ex['status']] = stats.get(ex['status'], 0) + 1
            # the same corners: as many, each within its bounds of an exact one
            ck = md['ok'] == 3 or len(md['kx']) == len(ex['corners']) and all(any(within(md['kx'][k], md['qx'][k], xe) and within(md['ky'][k], md['qy'][k], ye)
                                                                   for xe, ye in ex['corners']) for k in range(len(md['kx'])))
            same_k += ck
            same_t += (md['ok'] != 1) or ((md['t'] > 0) == (len(ex['ties']) > 1))
            for k in range(len(md['kx'])):
                # the exact corner nearest to the model's
                if not ex['corners']: break
                j = min(range(len(ex['corners'])), key=lambda i: abs(float(ex['corners'][i][0]) - float(md['kx'][k]))
                        + abs(float(ex['corners'][i][1]) - float(md['ky'][k])))
                xe, ye = ex['corners'][j]; pe = ex['P'][j]
                for vm, e, vx in ((md['kx'][k], md['qx'][k], xe), (md['ky'][k], md['qy'][k], ye), (md['kp'][k], md['qp'][k], pe)):
                    how = F12.v4(vm, e)
                    if how[0] == '?': n_quest += 1; continue
                    if F12.shown(D(vm), how) != F12.shown(frac2dec(vx), how):
                        text_bad += 1
        tot[kind] = (agree_lp, agree12, text_bad, n_quest, same_k, same_t, stats, lp_none, undecided)
        print('kind %d: %d problems %s; exact = linprog %d (linprog gave no answer %d); 12-digit model = exact %d (of them "12 digits '
              'cannot decide" %d; the same corners %d, the same tie %d); texts not the exact value\'s %d ("?" %d)'
              % (kind, N, sorted(stats.items()), agree_lp, lp_none, agree12, undecided, same_k, same_t, text_bad, n_quest), flush=True)
    return tot


if __name__ == '__main__':
    sweep(int(sys.argv[1]) if len(sys.argv) > 1 else 1500)
