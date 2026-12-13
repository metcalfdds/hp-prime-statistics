#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_TrussLab_beta_ver01.py -- checks TrussLab beta ver01 (6 Dec 2026, round 59), the second showcase program for the
programmers' section of the Statisticles book: a truss bridge (Warren, Pratt or Howe) with a load that a finger drags across, each
bar colored by its force and drawn thicker for a bigger force, and the picked bar's influence line under the bridge.

Roger, 6 Dec 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one
from mathematics that really show off the HP's graphics...."; for engineering he chose the bridge truss.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as FieldLab's script.
  A  arithmetic: the three trusses' joints and bars; jwSolve against numpy's solve and against exact statics (each joint in
     balance, the supports by the lever rule, the middle bottom bar by the method of sections); the forces for every load and
     every place against numpy; the same elimination in 12 digits (Python's decimal) beside the exact answers; no force near a
     rounding tie; the history's claims about Pratt and Howe; the header's and the help pages' numbers.
  B  behaviour: whole runs with every soft key, key, tap, drag and menu item, each refusal, Roll and Roll stopped, the four help
     pages, TS_VALS and the returned line.
  D  layout, and Z the checked file, as FieldLab's script.

    python3 verify/verify_TrussLab_beta_ver01.py            (under a minute)
    python3 verify/verify_TrussLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, math, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL, Tap, Key  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import returned_lines  # noqa: E402
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402

PROG = os.path.join('extras', 'showcase', 'TrussLab_beta_ver01.txt')
NAME = 'TrussLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def setg(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text): return [c for c in text if str(ord(c)) not in GW]


def commas(s):
    def f(m):
        r = m.group(0)
        if m.start() > 0 and s[m.start() - 1] == '.': return r
        k = len(r) % 3 or 3
        out = r[:k]
        while k < len(r):
            out += ',' + r[k:k + 3]; k += 3
        return out
    return re.sub(r'\d{4,}', f, s)


def fx(x, d):
    """a number's text as vxF writes it: rounded once to d decimals, a half away from zero, with commas; the minus sign
    that STRING writes"""
    q = Decimal(repr(float(x)))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def sig(v):
    """vxSig's text: three significant digits, two decimals below 1, "0" below 0.005"""
    a = abs(v)
    if a < 0.005: return '0'
    if a < 1: return fx(v, 2)
    k = math.floor(math.log10(a))
    if 10 ** k > a: k -= 1
    if 10 ** (k + 1) <= a: k += 1
    if k <= 2: return fx(v, 2 - k)
    p = 10 ** (k - 2)
    r = float(Decimal(repr(v / p)).quantize(Decimal(1), rounding=ROUND_HALF_UP)) * p
    return fx(r, 0)


def qs(q): return ('+' + fx(q, 0) if q > 0 else fx(q, 0)) + ' nC'
def pos(x, y): return '%s cm across and %s cm up' % (fx(x / 20, 1), fx((216 - y) / 20, 1))


ALLC, ERRS, RUNS, RETS, MENUS = [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('jwInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of TrussLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('TrussLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def draws(h): return [s for s in h.screens if s.func == 'jwDraw']
def band(s): return [t for t in s.texts if t.y == 15]
def band_text(s): return ' | '.join(t.text for t in band(s))
def band_col(s): return [t.color for t in band(s)]


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names TrussLab beta ver01, its date, Roger\'s words and this script; the welcome '
      'page says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// TRUSSLAB - beta ver01' in SRC
      and '// beta ver01 (6 Dec 2026): first version.' in SRC and 'really show off the HP\'s graphics...."; for engineering he chose' in SRC
      and 'verify_TrussLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, jwGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT TrussLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of TrussLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
check('S5 the program has no INPUT form and no message box: nothing is typed, and every refusal is a line on the page',
      'INPUT(' not in SRC and 'MSGBOX(' not in SRC)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(glob.glob('candidates/*.txt'))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only TrussLab() and TS_VALS are EXPORTed; the other %d routines begin with jw, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and TrussLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['TS_VALS', 'TrussLab'] and all(n.startswith('jw') for n in heads if n != 'TrussLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'TrussLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + [f for f in glob.glob('extras/*/*.txt') if 'TrussLab' not in f]):
    # the other program's code, without its comments: a credit that names this program is no clash (round 77)
    oc_ = '\n'.join(l_.split('//')[0] for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', oc_)):
        if w_.lower() in mine or w_.lower() in ('ts_vals', 'trusslab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of TrussLab\'s %d routines, %d variables of the file, TS_VALS and TrussLab is spelled, ignoring case, like any word of the code of the '
      'other %d programs and the extras (their comments left out)' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
called = set(re.findall(r'\b(jw[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('jw'))
check('S8 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
# NetworkLab under whatever label it has now (round 81 made it beta ver02, with new words and the same code)
nksrc = io.open(sorted(glob.glob(os.path.join('programs', 'NetworkLab_beta_ver*.txt')))[-1], encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Drain', 'After', 'WaitAny', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'jw' + nm) is None or re.sub(r'\bjw', 'zj', body(SRC, 'jw' + nm)) != body(nksrc, 'zj' + nm)]
check('S9 the helpers are NetworkLab\'s (and so FishLab\'s) word for word but the prefix', not diff_, diff_)
dr_ = SRC[SRC.index('\njwDraw()'):SRC.index('\nEND;', SRC.index('\njwDraw()'))]
check('S10 the soft keys are drawn after the page\'s BLIT_P to the screen, in jwDraw, the one routine that draws the page (Lessons Learned rule 89)',
      dr_.rindex('BLIT_P(G0') < dr_.rindex('jwMenuKeys()') and SRC.count('jwMenuKeys();') == 1)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
R3 = 2 * 3 ** 0.5


def truss(t):
    """the truss as the header describes it, written again here: joints in metres, bars as (joint, joint, kind)"""
    if t == 1:
        J = [(4.0 * i, 0.0) for i in range(7)] + [(4.0 * i + 2, R3) for i in range(6)]
        B = [(i, i + 1, 1) for i in range(1, 7)] + [(i, i + 1, 2) for i in range(8, 13)]
        for i in range(1, 7): B += [(i, i + 7, 3), (i + 7, i + 1, 3)]
    else:
        J = [(4.0 * i, 0.0) for i in range(7)] + [(4.0 * i, 4.0) for i in range(1, 6)]
        B = [(i, i + 1, 1) for i in range(1, 7)] + [(i, i + 1, 2) for i in range(8, 12)] + [(1, 8, 3)]
        B += [(8, 3, 3), (9, 4, 3), (11, 4, 3), (12, 5, 3)] if t == 2 else [(2, 9, 3), (3, 10, 3), (5, 10, 3), (6, 11, 3)]
        B += [(7, 12, 3)] + [(i, i + 6, 4) for i in range(2, 7)]
    return J, B


def matrix(J, B):
    n = 2 * len(J); A = np.zeros((n, n))
    for b, (i, j, k) in enumerate(B):
        dx, dy = J[j - 1][0] - J[i - 1][0], J[j - 1][1] - J[i - 1][1]; L = math.hypot(dx, dy)
        A[2 * i - 2, b], A[2 * i - 1, b], A[2 * j - 2, b], A[2 * j - 1, b] = dx / L, dy / L, -dx / L, -dy / L
    m = len(B)
    A[0, m] = 1; A[1, m + 1] = 1; A[13, m + 2] = 1
    return A


def influence(t):
    J, B = truss(t); A = matrix(J, B); n = len(A)
    R = np.zeros((n, 5))
    for k in range(1, 6): R[2 * k + 1, k - 1] = 1
    X = np.linalg.solve(A, R)
    return X[:len(B), :], X[len(B):, :]


def forces(t, P, lx, INF=None):
    INF = influence(t)[0] if INF is None else INF
    x = (lx - 40) / 10; p = min(5, int(x // 4)); f = x / 4 - p
    i0 = INF[:, p - 1] if 1 <= p <= 5 else 0 * INF[:, 0]
    i1 = INF[:, p] if 1 <= p + 1 <= 5 else 0 * INF[:, 0]
    return P * ((1 - f) * i0 + f * i1)


NAMES = {1: 'Warren', 2: 'Pratt', 3: 'Howe'}
KIND = {1: 'Bottom bar', 2: 'Top bar', 3: 'Diagonal', 4: 'Upright'}


def barname(t, b):
    J, B = truss(t); k = B[b][2]
    return '%s %d of %d' % (KIND[k], sum(1 for q in B[:b + 1] if q[2] == k), sum(1 for q in B if q[2] == k))


def kn(v): return fx(abs(v) + 0.0000001, 1)


def state(v):
    if abs(v) < 0.05: return 'no force'
    return kn(v) + (' kN of tension (stretched)' if v > 0 else ' kN of compression (squeezed)')


h = fresh()
geo = {}
ok_geo = True
for t in (1, 2, 3):
    h.execute('jwSetType(%d)' % t)
    J, B = truss(t)
    gj = list(zip([float(v) for v in G(h, 'jwJX')], [float(v) for v in G(h, 'jwJY')]))
    gb = list(zip([int(v) for v in G(h, 'jwB1')], [int(v) for v in G(h, 'jwB2')], [int(v) for v in G(h, 'jwBK')]))
    ok_geo &= len(gj) == len(J) and all(abs(a - c) < 1e-10 and abs(b - d) < 1e-10 for (a, b), (c, d) in zip(gj, J)) and gb == B
    ok_geo &= 2 * len(J) == len(B) + 3 and abs(np.linalg.det(matrix(J, B))) > 1e-6
    geo[t] = (len(J), len(B), [sum(1 for q in B if q[2] == k) for k in (1, 2, 3, 4)])
    L = sorted(set(round(math.hypot(J[j - 1][0] - J[i - 1][0], J[j - 1][1] - J[i - 1][1]), 9) for i, j, k in B))
    ok_geo &= (L == [4.0]) if t == 1 else (L == [4.0, round(32 ** 0.5, 9)])
check('A1 the three trusses are the header\'s: Warren %s, Pratt %s, Howe %s (joints, bars, and bottom, top, diagonal and upright bars); each has '
      'twice as many equations as joints and as many unknowns (bars + 3); every bar of the Warren is 4 m long, and the Pratt\'s and Howe\'s '
      'are 4 m or 5.657 m; no truss can move (its matrix has a determinant that is not 0)' % (geo[1], geo[2], geo[3]),
      ok_geo and geo[1] == (13, 23, [6, 5, 12, 0]) and geo[2] == (12, 21, [6, 4, 6, 5]) == geo[3], geo)
worst = 0.0; INFH = {}
for t in (1, 2, 3):
    h.execute('jwSetType(%d)' % t)
    gi = np.array([float(v) for v in G(h, 'jwInf')]).reshape(-1, 5)
    INFH[t] = gi
    worst = max(worst, float(np.max(np.abs(gi - influence(t)[0]))))
check('A2 jwSolve against numpy\'s solve, for the three trusses: the force in every bar for a load of 1 at each of the five deck joints '
      'differs by at most %.1e' % worst, worst < 1e-11, worst)
res, lev = 0.0, 0.0
rng = random.Random(59)
for t in (1, 2, 3):
    J, B = truss(t)
    for _ in range(60):
        P = rng.choice(range(10, 101, 10)); lx = rng.randint(40, 280)
        setg(h, 'jwP', float(P)); setg(h, 'jwLX', float(lx)); h.execute('jwSetType(%d)' % t); h.execute('jwForce()')
        F = [float(v) for v in G(h, 'jwFc')]; ra, rb = float(G(h, 'jwRA')), float(G(h, 'jwRB'))
        x = (lx - 40) / 10
        lev = max(lev, abs(ra - P * (24 - x) / 24), abs(rb - P * x / 24))
        # each joint in balance: the bars' pulls, the supports, and the load's share at the two deck joints beside it
        p = min(5, int(x // 4)); f = x / 4 - p
        ext = np.zeros(2 * len(J)); ext[2 * p + 1] -= P * (1 - f); ext[2 * (p + 1) + 1] -= P * f
        ext[1] += ra; ext[13] += rb
        for b, (i, j, k) in enumerate(B):
            dx, dy = J[j - 1][0] - J[i - 1][0], J[j - 1][1] - J[i - 1][1]; L = math.hypot(dx, dy)
            ext[2 * i - 2] += F[b] * dx / L; ext[2 * i - 1] += F[b] * dy / L; ext[2 * j - 2] -= F[b] * dx / L; ext[2 * j - 1] -= F[b] * dy / L
        res = max(res, float(np.max(np.abs(ext))))
setg(h, 'jwP', 50.0); setg(h, 'jwLX', 160.0); h.execute('jwSetType(1)'); h.execute('jwForce()')
w3 = float(G(h, 'jwFc')[2])
setg(h, 'jwLX', 120.0); h.execute('jwSetType(2)'); h.execute('jwForce()')
p3 = float(G(h, 'jwFc')[2])
check('A3 exact statics for 180 random loads and places: with the program\'s forces, every joint is in balance (the largest force left over '
      'is %.1e kN), and the supports\' forces are the lever rule\'s (to %.1e kN).  By the method of sections: the Warren\'s third bottom bar '
      'with 50 kN in the middle has 25 x 10 / 3.4641 = 72.17 kN (program %.4f), and the Pratt\'s with 50 kN at 8 m has 33.33 x 8 / 4 = 66.67 kN '
      '(program %.4f)' % (res, lev, w3, p3), res < 1e-10 and lev < 1e-12 and abs(w3 - 250 / R3) < 1e-10 and abs(p3 - 200 / 3) < 1e-10, (res, lev, w3, p3))

# ---- the elimination again in the calculator's 12 digits ----
from decimal import Decimal as Dc, getcontext, localcontext


def solve12(t):
    J, B = truss(t)
    with localcontext() as c:
        c.prec = 12
        n = 2 * len(J); W = n + 5; m = len(B)
        A = [[Dc(0)] * W for _ in range(n)]
        JD = [(Dc(repr(x)), Dc('3.46410161514') if (t == 1 and y > 0) else Dc(repr(y))) for x, y in J]
        for b, (i, j, k) in enumerate(B):
            dx, dy = JD[j - 1][0] - JD[i - 1][0], JD[j - 1][1] - JD[i - 1][1]
            L = (dx * dx + dy * dy).sqrt()
            A[2 * i - 2][b] = dx / L; A[2 * i - 1][b] = dy / L; A[2 * j - 2][b] = -dx / L; A[2 * j - 1][b] = -dy / L
        A[0][m] = Dc(1); A[1][m + 1] = Dc(1); A[13][m + 2] = Dc(1)
        for k in range(1, 6): A[2 * k + 1][n + k - 1] = Dc(1)
        for cc in range(n):
            p = cc; f = abs(A[cc][cc])
            for r in range(cc + 1, n):
                if abs(A[r][cc]) > f: f = abs(A[r][cc]); p = r
            if p != cc: A[cc], A[p] = A[p], A[cc]
            tv = A[cc][cc]
            for r in range(cc + 1, n):
                f = A[r][cc]
                if f != 0:
                    f = f / tv
                    for q in range(cc + 1, W): A[r][q] = A[r][q] - f * A[cc][q]
                    A[r][cc] = Dc(0)
        INF = [[Dc(0)] * 5 for _ in range(m)]
        for k in range(5):
            X = [Dc(0)] * n
            for r in range(n - 1, -1, -1):
                s = A[r][n + k]
                for q in range(r + 1, n): s = s - A[r][q] * X[q]
                X[r] = s / A[r][r]
            for b in range(m):
                INF[b][k] = Dc(0) if abs(X[b]) < Dc('0.000000001') else X[b]
        return INF


e12, tdiff, ntext, near = 0.0, [], 0, 1.0
for t in (1, 2, 3):
    I12 = solve12(t); IX = influence(t)[0]
    e12 = max(e12, max(abs(float(I12[b][k]) - IX[b, k]) for b in range(len(I12)) for k in range(5)))
    with localcontext() as c:
        c.prec = 12
        for P in range(10, 101, 10):
            for lx in range(40, 281):
                x = Dc(lx - 40) / Dc(10); p = min(5, int(x / 4)); f = x / Dc(4) - p
                FX = forces(t, P, lx, IX)
                for b in range(len(I12)):
                    i0 = I12[b][p - 1] if 1 <= p <= 5 else Dc(0)
                    i1 = I12[b][p] if p + 1 <= 5 else Dc(0)
                    v = Dc(P) * ((1 - f) * i0 + f * i1)
                    if abs(v) < Dc('0.05'): s12 = 'no force'
                    else:
                        r_ = (abs(v) + Dc('0.0000001')).quantize(Dc('0.1'), rounding=ROUND_HALF_UP)
                        s12 = str(r_) + (' kN of tension (stretched)' if v > 0 else ' kN of compression (squeezed)')
                    sx = state(FX[b]); ntext += 1
                    if s12 != sx: tdiff.append((t, P, lx, b, s12, sx))
                    # how near the force is to a place where its text would change
                    a_ = abs(FX[b])
                    fr = (a_ * 10 + 0.5) % 1.0
                    near = min(near, abs(a_ - 0.05) if a_ < 1 else 1.0, min(fr, 1 - fr) / 10 if min(fr, 1 - fr) > 2e-9 else 1.0)
check('A4 the same elimination in 12 digits (Python\'s decimal, each step in the program\'s order) beside numpy: the forces for a load of 1 '
      'differ by at most %.1e; and for every truss, every load from 10 kN to 100 kN, every pixel of the deck and every bar (%s texts), the '
      'text of the force in 12 digits is the text in 16 digits (%d differ).  A force that is exactly half-way between two tenths is rounded '
      'up by both, because the program adds 0.0000001 first; the nearest any other force comes to a half-way place is %.1e kN'
      % (e12, commas(str(ntext)), len(tdiff), near), e12 < 1e-9 and not tdiff and near > 1e-6, (e12, tdiff[:3], near))
allbad = 0; nall = 0
for t in (1, 2, 3):
    h.execute('jwSetType(%d)' % t)
    for P in (10, 50, 100):
        for lx in range(40, 281, 3):
            setg(h, 'jwP', float(P)); setg(h, 'jwLX', float(lx)); h.execute('jwForce()')
            F = np.array([float(v) for v in G(h, 'jwFc')]); FX = forces(t, P, lx)
            nall += 1
            allbad += (np.max(np.abs(F - FX)) > 1e-9) or abs(float(G(h, 'jwMaxT')) - max(0, FX.max())) > 1e-9 \
                or abs(float(G(h, 'jwMaxC')) - max(0, -FX.min())) > 1e-9
check('A5 jwForce against numpy for %d cases (three trusses, three loads, every third pixel of the deck): every bar\'s force, the largest '
      'tension and the largest compression (%d differ)' % (nall, allbad), allbad == 0)
Fp, Fh = forces(2, 50, 160), forces(3, 50, 160)
Bp = truss(2)[1]
dg = [b for b, q in enumerate(Bp) if q[2] == 3][1:5]; up = [b for b, q in enumerate(Bp) if q[2] == 4]
IP_ = influence(2)[0]; IW = influence(1)[0]
mid_w = [b for b, q in enumerate(truss(1)[1]) if q[2] == 3][5]
check('A6 help page 2: with the load in the middle, the Pratt\'s four inner diagonals are stretched (%s kN) and its uprights are squeezed or '
      'idle (%s); the Howe\'s diagonals are squeezed (%s) and its uprights stretched or idle (%s).  Help page 3: a diagonal near the middle '
      'is stretched for part of the load\'s way and squeezed for the rest (Pratt diagonal 3: from %.3f to %.3f for a load of 1; Warren diagonal 6: '
      'from %.3f to %.3f)' % ([round(float(Fp[b]), 1) + 0.0 for b in dg], [round(float(Fp[b]), 1) + 0.0 for b in up], [round(float(Fh[b]), 1) + 0.0 for b in dg], [round(float(Fh[b]), 1) + 0.0 for b in up],
                              IP_[dg[1]].min(), IP_[dg[1]].max(), IW[mid_w].min(), IW[mid_w].max()),
      all(Fp[b] > 1 for b in dg) and all(Fp[b] < 1e-9 for b in up) and min(Fp[b] for b in up) < -1
      and all(Fh[b] < -1 for b in dg) and all(Fh[b] > -1e-9 for b in up) and max(Fh[b] for b in up) > 1
      and IP_[dg[1]].min() < -0.1 and IP_[dg[1]].max() > 0.1 and IW[mid_w].min() < -0.1 and IW[mid_w].max() > 0.1)
miss = []
for t in (1, 2, 3):
    h.execute('jwSetType(%d)' % t)
    J, B = truss(t)
    QX = [float(v) for v in G(h, 'jwQX')]; QY = [float(v) for v in G(h, 'jwQY')]
    if any(abs(QX[i] - (40 + round(10 * J[i][0]))) > 0 or abs(QY[i] - (92 - round(10 * J[i][1]))) > 0 for i in range(len(J))): miss.append(('pixels', t))
    for b, (i, j, k) in enumerate(B):
        mx, my = (QX[i - 1] + QX[j - 1]) / 2, (QY[i - 1] + QY[j - 1]) / 2
        if int(float(h.execute('jwNear(%r, %r)' % (mx, my)))) != b + 1: miss.append((t, b))
    if int(float(h.execute('jwNear(160, 125)'))) != 0: miss.append(('far', t))
check('A7 the joints\' pixels are 10 pixels a metre from (40, 92); a tap on the middle of each bar picks that bar, for all 65 bars of the '
      'three trusses, and a tap 33 pixels under the deck picks none', not miss, miss[:5])
nums = {
    '13 joints, 26 equations, 23 bars and 3 support forces (help 4)': 'has 13 joints, so it' in SRC and 'has 26 equations, for its 23 bars and 3 support forces.' in SRC and geo[1][:2] == (13, 23),
    '24 m in 6 panels of 4 m; 1 m is 10 pixels': 'jwQX := MAKELIST(40 + ROUND(10 * jwJX(buI), 0), buI, 1, jwNJ);' in SRC,
    '3.464 m high': abs(R3 - 3.46410161514) < 1e-11 and 'MAKELIST(3.46410161514, buI, 1, 6)' in SRC,
    'from 10 kN to 100 kN': 'IF jwP + ldD < 10 OR jwP + ldD > 100 THEN' in SRC,
    '49 steps of half a metre, at least 60 thousandths of a second each': 'roI <= 48' in SRC and 'jwLX := 40 + 5 * roI;' in SRC and 'TICKS - roT >= 60' in SRC,
    'from 1 pixel to 8 pixels at 100 kN': 'brH := (1 + 7 * ABS(jwFc(brB)) / (100 * jwMaxI)) / 2;' in SRC,
    'within 6 pixels': 'nrBD := 6.5;' in SRC,
}
check('A8 the header\'s and the help pages\' numbers are the code\'s: %s' % '; '.join(nums), all(nums.values()), [k for k, v in nums.items() if not v])

# ================================================================ B. behaviour
print('=== B. behaviour')


def l1(s): return [t.text for t in s.texts if t.y == 2][0]
def works(h): return [t.text for t in h.texts if t.text.startswith('Working out the ')]


hB, rB, eB = run()
d0 = draws(hB)[-1]
w0 = [s for s in hB.screens if s.menu][-1]
F0 = forces(1, 50, 160)
check('B1 the opening page; "Working out the Warren truss ..."; then the page: "%s", the picked bar "%s" in blue, the legend, the '
      'supports\' "25.0 kN up" twice, the load\'s "50 kN", the plot\'s title and its ends "+%s" and "%s%s", and the six soft keys; Esc ends it '
      'with "%s"' % (l1(d0), band_text(d0), kn(F0[2]), MINUS, kn(F0[2]), rB),
      works(hB) == ['Working out the Warren truss ...'] and l1(d0) == 'Warren truss, 24 m: a load of 50 kN, 12.0 m from the left end'
      and band_text(d0) == 'Bottom bar 3 of 6: ' + state(F0[2]) and band_col(d0) == [0x003CC8]
      and [t.text for t in d0.texts].count('25.0 kN up') == 2 and d0.has('50 kN') and d0.has('Bottom bar 3 of 6: its force (kN) for each place of the load')
      and d0.has('+' + kn(F0[2])) and d0.has(MINUS + kn(F0[2])) and w0.menu == ['Truss', 'Roll', 'Load +', 'Load ' + MINUS, 'Help', 'Menu']
      and rB == 'TrussLab: Warren truss, 50 kN at 12.0 m; see TS_VALS' and not eB
      and [round(float(v), 6) for v in G(hB, 'TS_VALS')] == [1, 50, 12, round(F0.max(), 6), round(-F0.min(), 6), 25, 25],
      (works(hB), l1(d0), band_text(d0), rB, eB, list(G(hB, 'TS_VALS'))))


def sc_truss(h): h.tap(*K1); h.tap(*K1); h.tap(*K1); h.tap(*K1)
hB, rB, eB = run(sc_truss)
ds = draws(hB)
check('B2 Truss goes Warren, Pratt, Howe, Warren, Pratt: %s; each truss is worked out once (%s) and kept' % ([l1(d).split(',')[0] for d in ds], works(hB)),
      [l1(d).split(' truss')[0] for d in ds] == ['Warren', 'Pratt', 'Howe', 'Warren', 'Pratt']
      and works(hB) == ['Working out the %s truss ...' % n for n in ('Warren', 'Pratt', 'Howe')] and rB.startswith('TrussLab: Pratt truss') and not eB)


def sc_drag(h): h.drag([(100, 100), (150, 100), (232, 100)])
hB, rB, eB = run(sc_drag)
ds = draws(hB); F = forces(1, 50, 232)
check('B3 a drag on the bridge moves the load with the finger: the page is drawn at 150 and at 232 while the finger is down (%s), and the '
      'forces are numpy\'s for the load at 19.2 m (the picked bar: "%s"; the supports "%s" and "%s")'
      % ([l1(d)[33:] for d in ds], band_text(ds[-1]), '10.0 kN up', '40.0 kN up'),
      [l1(d) for d in ds[1:]] == ['Warren truss, 24 m: a load of 50 kN, %s m from the left end' % x for x in ('11.0', '19.2', '19.2')]
      and band_text(ds[-1]) == 'Bottom bar 3 of 6: ' + state(F[2]) and ds[-1].has('10.0 kN up') and ds[-1].has('40.0 kN up') and not eB,
      [l1(d) for d in ds])


def sc_ends(h): h.drag([(100, 100), (20, 100), (-5, 90)]); h.drag([(60, 180), (200, 180), (319, 170)])
hB, rB, eB = run(sc_ends)
ds = draws(hB)
ends = [l1(d)[39:] for d in ds]
check('B4 a drag past the left end stops the load at 0.0 m, where the left support takes all of it ("50.0 kN up" and "0.0 kN up") and every '
      'bar has no force; a drag on the plot moves the load too, and past the right end it stops at 24.0 m', 
      '0.0 m from the left end' in l1(ds[2]) and ds[2].has('50.0 kN up') and ds[2].has('0.0 kN up') and band_text(ds[2]) == 'Bottom bar 3 of 6: no force'
      and band_col(ds[2]) == [0x5A5A5A] and '24.0 m from the left end' in l1(ds[-1]) and rB == 'TrussLab: Warren truss, 50 kN at 24.0 m; see TS_VALS' and not eB,
      [l1(d) for d in ds])


def sc_taps(h):
    h.tap(110, 75)        # the middle of a Warren diagonal (joints 2 and 9: (80,92)-(100,57) is diagonal 3; (100,57)-(120,92) diagonal 4)
    h.tap(200, 125)       # under the deck, on no bar: the load goes to 16.0 m
    h.tap(120, 180)       # on the plot: the load goes to 8.0 m
    h.tap(160, 20)        # on the text at the top: nothing
hB, rB, eB = run(sc_taps)
ds = draws(hB); F = forces(1, 50, 160)
b4 = [b for b, q in enumerate(truss(1)[1]) if q[:2] == (9, 3)][0]
check('B5 a tap on a bar picks it ("%s", with two green lines beside it); a tap under the deck puts the load there (16.0 m); a tap on the '
      'plot puts the load there (8.0 m); a tap on the text at the top changes nothing' % band_text(ds[1]),
      band_text(ds[1]) == barname(1, b4) + ': ' + state(F[b4]) and barname(1, b4) == 'Diagonal 4 of 12'
      and len([it for it in ds[1].shapes if it.cmd == 'LINE_P' and int(it.args[4]) == 0x008C3C and it.args[0] != it.args[2]]) == 2
      and '16.0 m' in l1(ds[2]) and '8.0 m' in l1(ds[3]) and l1(ds[4]) == l1(ds[3]) and band_text(ds[4]) == band_text(ds[3]) and not eB,
      [(l1(d)[33:], band_text(d)) for d in ds])


def sc_keys(h):
    h.press(7); h.press(8); h.press(8)          # left, right, right: 11.5, 12.0, 12.5
    h.press(2); h.press(2); h.press(2)          # up: bars 2, 1, 23
    h.press(12)                                 # down: bar 1
    h.press(50); h.press(45); h.press(45)       # +: 60; -: 50, 40
hB, rB, eB = run(sc_keys)
ds = draws(hB)
check('B6 the keys: Left and Right move the load half a metre (%s); Up and Down go through the bars and round the ends (%s); + and %s '
      'change the load (%s)' % ([l1(d).split(', ')[2][:6] for d in ds[1:4]], [band_text(d).split(':')[0] for d in ds[4:8]], MINUS,
                                [l1(d).split('load of ')[1][:6] for d in ds[8:]]),
      [l1(d).split(', ')[2] for d in ds[1:4]] == ['%s m from the left end' % x for x in ('11.5', '12.0', '12.5')]
      and [band_text(d).split(':')[0] for d in ds[4:8]] == ['Bottom bar 2 of 6', 'Bottom bar 1 of 6', 'Diagonal 12 of 12', 'Bottom bar 1 of 6']
      and [l1(d).split('load of ')[1].split(',')[0] for d in ds[8:]] == ['60 kN', '50 kN', '40 kN'] and not eB, [l1(d) for d in ds])


def sc_load(h):
    for _ in range(6): h.tap(*K3)      # 60 ... 100, then refused
    for _ in range(10): h.tap(*K4)     # 90 ... 10, then refused
hB, rB, eB = run(sc_load)
ds = draws(hB)
notes = [(i, band_text(d), band_col(d)) for i, d in enumerate(ds) if band_text(d).startswith('The load is from')]
check('B7 Load + stops at 100 kN and Load %s at 10 kN, each with a line in orange that lasts one page: %s' % (MINUS, [n[1] for n in notes]),
      [n[:2] for n in notes] == [(6, 'The load is from 10 kN to 100 kN here; it stays at 100 kN.'), (16, 'The load is from 10 kN to 100 kN here; it stays at 10 kN.')]
      and all(n[2] == [0xFF4500] for n in notes) and rB == 'TrussLab: Warren truss, 10 kN at 12.0 m; see TS_VALS' and not eB, notes)
hr = Harness(PROG, idle_key=None, home_minus=True)
hr.max_screens = 100000
hr.execute('jwInit()'); setg(hr, 'jwLX', 100.0)
hr.execute('jwRoll()')
rs = [s for s in hr.screens if s.func == 'jwDraw']
check('B8 Roll, with no key pressed: 49 pages, the load from 0.0 m to 24.0 m in steps of half a metre, and then the load stands where it '
      'stood (at 6.0 m)', [l1(s).split(', ')[2].split(' m')[0] for s in rs] == [fx(i / 2, 1) for i in range(49)] and float(G(hr, 'jwLX')) == 100.0,
      [l1(s).split(', ')[2][:5] for s in rs][:5])


def sc_roll(h): h.tap(*K2)
hB, rB, eB = run(sc_roll)
check('B9 Roll stopped by a key (the Esc key that the harness presses whenever the program waits): the roll ends after its first page, the '
      'load stands where it stood, and the key does not also end the program\'s page (the page is drawn again before the next Esc ends it)',
      [l1(d).split(', ')[2][:6] for d in draws(hB)] == ['12.0 m', '0.0 m ', '12.0 m'] and not eB, [l1(d) for d in draws(hB)])


def sc_menu(h):
    h.press('Enter'); h.choose(0)
    h.press('Enter'); h.choose(3)                  # Howe
    h.press('Enter'); h.choose(2)                  # Pratt
    h.press('Enter'); h.choose(5)                  # the bar with the most force
    h.press('Enter'); h.choose(1)                  # Warren
    h.press('Enter'); h.choose(4)                  # Roll, which the next key stops
    h.press('Enter')
    h.press('Enter'); h.choose(7)                  # Quit
hB, rB, eB = run(sc_menu)
ds = draws(hB); Fp = forces(2, 50, 160)
bz = int(np.argmax(np.abs(Fp) > np.abs(Fp).max() - 1e-9))
check('B10 the menu: Esc changes nothing; Howe truss; Pratt truss; "The bar with the most force" picks "%s"; Warren truss; Roll, '
      'stopped by a key; and Quit (7) ends the run with "%s"' % (band_text(ds[4]), rB),
      [l1(d).split(' truss')[0] for d in ds[:5]] == ['Warren', 'Warren', 'Howe', 'Pratt', 'Pratt'] and band_text(ds[4]) == barname(2, bz) + ': ' + state(Fp[bz])
      and rB == 'TrussLab: Warren truss, 50 kN at 12.0 m; see TS_VALS' and [c.title for c in hB.chooses] == ['TrussLab'] * 7 and [l1(d).split(', ')[2][:6] for d in ds[5:]] == ['12.0 m', '0.0 m ', '12.0 m'] and not eB,
      ([l1(d) for d in ds], band_text(ds[4]), rB, eB))


def sc_help(h):
    h.tap(*K5); h.press('Enter', 'Enter', 'Enter', 'Enter')
    h.tap(*K5); h.press('Esc')
    h.press('Enter'); h.choose(6); h.press('Enter', 'Esc')
hB, rB, eB = run(sc_help)
hp = [s for s in hB.screens if s.func == 'jwPgEnd']
hp_titles = [[t.text for t in s.texts if t.font == 2][0] for s in hp]
check('B11 the four help pages, in order, from the soft key and from the menu; Esc goes back from any of them: %s' % hp_titles[:4],
      hp_titles == ['TrussLab help 1/4: What you see', 'TrussLab help 2/4: Three famous trusses', 'TrussLab help 3/4: Try it',
                    'TrussLab help 4/4: How it is worked out', 'TrussLab help 1/4: What you see', 'TrussLab help 1/4: What you see',
                    'TrussLab help 2/4: Three famous trusses'] and not eB, hp_titles)
ww = fresh()
nw = 0
for t in (1, 2, 3):
    ww.execute('jwSetType(%d)' % t)
    for P, lx in ((100, 239), (100, 40), (100, 280), (10, 123), (100, 231), (100, 229)):
        setg(ww, 'jwP', float(P)); setg(ww, 'jwLX', float(lx)); ww.execute('jwForce()')
        for b in range(1, int(float(G(ww, 'jwNB'))) + 1):
            setg(ww, 'jwSel', float(b)); ww.execute('jwDraw()'); nw += 1
setg(ww, 'jwNote', 'The load is from 10 kN to 100 kN here; it stays at 100 kN.'); ww.execute('jwDraw()')
check('B12 the widest pages were drawn: every bar of every truss picked, with 100 kN at five places and 10 kN at one (%d pages)' % nw, nw == 6 * 65)

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t_, px(t_, int(f)), w) for t_, f, w in rep_ if px(t_, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the '
      'measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG)
_cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['TrussLab'],
      (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 150, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
check('D5 the one menu: no item longer than 30 characters (%s), and at most eight items, all in sight' % sorted({i_ for c_ in ALLC for i_ in c_.items}),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8, longi)
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['TrussLab: %s truss, %d kN at %s m; see TS_VALS' % (n_, p_, x_) for n_ in ('Warren', 'Pratt', 'Howe') for p_ in (10, 100) for x_ in ('0.0', '12.5', '24.0')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what TrussLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest words (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D8 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Truss', 'Roll', 'Load +', 'Load ' + MINUS, 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1840', '1844', '1848', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen has its commas (%d texts; the years are left alone)' % len(dist), not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('extras', 'showcase', 'TrussLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('TrussLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 extras/showcase/TrussLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
