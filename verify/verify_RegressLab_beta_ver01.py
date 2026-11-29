#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_RegressLab_beta_ver01.py -- checks RegressLab beta ver01 (29 Nov 2026): multiple and polynomial regression,
with every coefficient's test, both tails of every test, the two bands, residuals, leverage and Cook's distance.

Roger, 28 Nov 2026: "yes lets start working on these extra programs for our advanced section"; and of every screen
that prints a tail area: "report both".  The brief (Draft 139's plan): RegressLab, "multiple and polynomial
regression", after Urroz (2000), Part II, MLIN and POLY.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no "1 - CDF",
     every number that a comment claims, the refusals' sentences, the build (the program is what
     verify/round26/make_regresslab.py writes), and the examples' data against their sources.
  A  arithmetic: every fit against an EXACT answer, the normal equations solved in rational arithmetic
     (fractions.Fraction), so that no rounding stands between the reference and the truth: Galileo's ramp at degrees 1
     to 5, every subset of the predictors of the two other examples, and 240 random problems (years as x, tiny and huge
     scales, far offsets); then statsmodels as a second reference where it is well conditioned (and where it is not:
     its raw quintic for Galileo is wrong); the bands; the refusals of rgFit; the formats.
     IN THE HARNESS THE t AND F COMMANDS ARE SCIPY'S OWN, so agreement there shows the formulas; the Prime's own
     commands are read on the Virtual Calculator (verify/round26/vc_numbers.py).
  B  behaviour: every soft key and key, every page, form, menu, Cancel and refusal; the data from the calculator's
     lists; the examples; the help.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument at
     the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30; form
     labels and help lines; what the program returns inside the Program Catalog's box.

    python3 verify/verify_RegressLab_beta_ver01.py            (a few minutes)
"""
import os, sys, io, re, json, math, time, itertools, subprocess, warnings
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, os.environ['HPKIT']); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
from hpkit.interp import Matrix  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

PROG = os.path.join('programs', 'RegressLab_beta_ver01.txt')          # in candidates/ until round 30 (29 Nov 2026)
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:1200]) if (detail != '' and not ok) else ''), flush=True)
    if ok: NPASS[0] += 1
    else: FAIL.append(name)


def key(h, name):
    for k in h.globals_:
        if k.lower() == name.lower(): return k
    raise KeyError(name)


def G(h, name): return h.globals_[key(h, name)]
def S(h, name, v): h.globals_[key(h, name)] = v


def px(text, font=1):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


def unknown_glyphs(text):
    return [c for c in text if str(ord(c)) not in GW]


def fresh():
    """the program loaded and started (rgInit: Galileo's ramp, degree 1), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 6000
    h.execute('rgInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS = [], [], [], [], [0]
def boxes(h): return [' '.join(m.lines) for m in h.msgboxes]


def run(script=None, seed=0, app=None):
    """a whole run of RegressLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed, app_data=app)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('RegressLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if err: ERRS.append(err)
    return h, res, err


def menus(h): return [list(a[0]) if len(a) == 1 and isinstance(a[0], list) else list(a) for c, a in h.log if c == 'DRAWMENU']
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def panel(pg): return sorted((int(t.y), int(t.x), t.text) for t in pg.texts if t.x >= 204 and t.font == 1 and 40 <= t.y <= 212)
def notes(pg): return [t.text for t in pg.texts if t.x == 6 and t.y in (192, 204)]
def texts(pg): return [t.text for t in pg.texts]
def page(h, title): return [p for p in h.pages if p.texts and p.texts[0].text.startswith(title)]
def then(*fs):
    def go(h):
        for f in fs: f(h)
        return h
    return go
def taps(pt, n):
    def go(h):
        for _ in range(n): h.tap(*pt)
        return h
    return go
def menu(n): return lambda h: h.press('Enter').choose(n)
def example(n): return lambda h: h.press('Enter').choose(5).choose(n)


# ---------------------------------------------------------------- the exact reference
def exact(y, cols, deg=None):
    """least squares by the normal equations in rational arithmetic: raw columns (deg None) or raw powers of cols[0]
    up to deg.  Returns floats of the exact b, SE, sums of squares, s, R^2, adjusted R^2, leverages, residuals, Cook's
    D, fitted values, and the exact inverse of X'X (for bands)."""
    n = len(y)
    if deg is None:
        X = [[Fr(1)] + [Fr(repr(float(c[i]))) for c in cols] for i in range(n)]
    else:
        X = [[Fr(repr(float(cols[0][i]))) ** k for k in range(deg + 1)] for i in range(n)]
    Y = [Fr(repr(float(v))) for v in y]
    p = len(X[0])
    A = [[sum(X[i][a] * X[i][b] for i in range(n)) for b in range(p)] for a in range(p)]
    rhs = [sum(X[i][a] * Y[i] for i in range(n)) for a in range(p)]
    M = [row[:] + [Fr(int(i == j)) for j in range(p)] for i, row in enumerate(A)]
    for k in range(p):
        piv = next(i for i in range(k, p) if M[i][k] != 0)
        M[k], M[piv] = M[piv], M[k]
        f = M[k][k]; M[k] = [v / f for v in M[k]]
        for i in range(p):
            if i != k and M[i][k] != 0:
                g = M[i][k]; M[i] = [a - g * b for a, b in zip(M[i], M[k])]
    Ai = [row[p:] for row in M]
    b = [sum(Ai[a][k] * rhs[k] for k in range(p)) for a in range(p)]
    fit = [sum(X[i][a] * b[a] for a in range(p)) for i in range(n)]
    res = [Y[i] - fit[i] for i in range(n)]
    SSE = sum(r * r for r in res)
    yb = sum(Y) / n
    SST = sum((v - yb) ** 2 for v in Y)
    df = n - p
    s2 = SSE / df
    lev = [sum(X[i][a] * Ai[a][bb] * X[i][bb] for a in range(p) for bb in range(p)) for i in range(n)]
    cook = [float(res[i] ** 2 * lev[i] / (p * s2 * (1 - lev[i]) ** 2)) if (s2 > 0 and lev[i] < 1) else 0.0 for i in range(n)]
    return dict(n=n, p=p, df=df, b=[float(v) for v in b], se=[math.sqrt(float(s2 * Ai[a][a])) for a in range(p)],
                SSE=float(SSE), SSR=float(SST - SSE), SST=float(SST), s=math.sqrt(float(s2)), R2=float(1 - SSE / SST),
                aR2=float(1 - (SSE / df) / (SST / (n - 1))), lev=[float(v) for v in lev], res=[float(v) for v in res],
                cook=cook, fit=[float(v) for v in fit], Ai=Ai, X=X, deg=deg, s2=s2)


def tails(t, df):
    return stats.t.cdf(t, df), stats.t.sf(t, df), 2 * stats.t.sf(abs(t), df)


def setdata(h, y, cols, mode=2, deg=1, inl=None, names=None, lv=2):
    n, k = len(y), len(cols)
    S(h, 'rgN', float(n)); S(h, 'rgK', float(k)); S(h, 'rgY', [float(v) for v in y])
    S(h, 'rgXM', Matrix([[float(cols[j][i]) for j in range(k)] for i in range(n)]))
    S(h, 'rgNm', names or ['c%d' % (j + 1) for j in range(k)]); S(h, 'rgYN', 'y')
    S(h, 'rgMode', float(mode)); S(h, 'rgDeg', float(deg)); S(h, 'rgIn', [float(v) for v in (inl or [1] * k)]); S(h, 'rgLv', float(lv))
    return h.execute('rgFit()')


def relerr(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


def cmpfit(h, E):
    """the largest relative errors of the program's fit against the exact one"""
    eb = max(relerr(a, b) for a, b in zip(G(h, 'rgBc'), E['b']))
    es = max(relerr(a, b) for a, b in zip(G(h, 'rgSE'), E['se']))
    er2 = abs(G(h, 'rgR2') - E['R2']) + abs(G(h, 'rgAR2') - E['aR2'])
    ess = max(relerr(G(h, 'rgSSE'), E['SSE']), relerr(G(h, 'rgSSR'), E['SSR']), relerr(G(h, 'rgS'), E['s']))
    el = max(abs(a - b) for a, b in zip(G(h, 'rgLev'), E['lev']))
    er = max(abs(a - b) for a, b in zip(G(h, 'rgRs'), E['res'])) / max(E['s'], 1e-300)
    ec = max(abs(a - b) / max(1.0, abs(b)) for a, b in zip(G(h, 'rgCk'), E['cook']))
    return dict(b=eb, se=es, r2=er2, ss=ess, lev=el, res=er, cook=ec)


import statsmodels.datasets as SD  # noqa: E402
import statsmodels.api as sm  # noqa: E402
import csv  # noqa: E402
_gal = [r for r in csv.reader(l for l in io.open(os.path.join('verify', 'round26', 'galileo_drake1978.csv'), encoding='utf-8') if not l.startswith('#'))][1:]
GAL_H = [float(a) for a, b in _gal]; GAL_D = [float(b) for a, b in _gal]
SL = SD.stackloss.load_pandas().data
SC = SD.statecrime.load_pandas().data
SLX = [list(SL.AIRFLOW), list(SL.WATERTEMP), list(SL.ACIDCONC)]
SCX = [list(SC.poverty), list(SC.single), list(SC.urban), list(SC.hs_grad)]

OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries, and the header names RegressLab beta ver01 and its date',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// REGRESSLAB - beta ver01' in SRC and '// beta ver01 (29 Nov 2026): first version' in SRC)
m = re.search(r'EXPORT RegressLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of RegressLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 2 and sum(f.count('[0]') for f in fields) == 2 and all(re.fullmatch(r'(\{[A-Za-z]+,\[0\]\},?)+', f) for f in fields), fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF|rgTL|rgTU|rgTP|rgFlo|rgFup)', code)
ones = sorted(set(re.findall(r'\b1 - (?:[0-9.]+E-?[0-9]+|\([^()]*\)|[A-Za-z0-9]+(?:\([^()]*\))?)', code)))
ALLOWED = {'1 - 1E-12': 'the 12-digit ceiling of a chance (rgCl)', '1 - ftL(2)': 'one minus a leverage, in Cook\'s distance',
           '1 - (rgSSE / rgDf)': 'adjusted R^2', '1 - rgIn(mpJ)': 'a predictor put in or taken out'}
check('S6 no tail is worked out as 1 minus the other tail: no "1 - <CDF>" and no "1 - <a tail>" anywhere; the %d kinds of "1 - x" in the code are each one of: %s'
      % (len(ones), '; '.join(sorted(set(ALLOWED.values())))), not bad and set(ones) <= set(ALLOWED), (bad, [o for o in ones if o not in ALLOWED]))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
gl = re.findall(r'^LOCAL ([^;/]*);', SRC, re.M)
glob_names = [g.strip() for l in gl for g in l.split(',')]
locs_ = [g.strip() for l in re.findall(r'^\s+LOCAL ([^;/]*);', SRC, re.M) for g in l.split(',')]
spell = {}
for kind_, names_ in (('routine', heads), ('file-level name', glob_names), ('local', locs_)):
    for n_ in names_: spell.setdefault(n_.lower(), set()).add((kind_, n_))
clash = {k_: v_ for k_, v_ in spell.items() if len(set(a for a, b in v_)) > 1 or len(set(b for a, b in v_)) > 1}
cs2 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v2.py'), PROG], capture_output=True, text=True)
check('S7 only RegressLab() and the lists RG_B and RG_RES are EXPORTed; the other %d routines and all %d names at file level begin with rg, and none is spelled like the program\'s own name or like a built-in when case is ignored; '
      'and no two of the routines, the names at file level and the %d locals share a spelling or differ only in case, which is stricter than the calculator needs (it tells names apart by case), '
      'because one spelling for two things, a file-level rgP beside the routine rgP of the first draft, passed the gate, case_scan_v1 and the harness, which keeps routines and variables apart; '
      'tools/case_scan_v2.py, which reports that, finds nothing here (%s)'
      % (len(heads), len(glob_names), len(locs_), cs2.stdout.strip()), cs2.returncode == 0 and exports == ['RG_B', 'RegressLab'] and 'RG_RES' in SRC.split('EXPORT RG_B, ')[1].split(';')[0]
      and all(n.startswith('rg') for n in heads + glob_names) and len(set(n.lower() for n in heads)) == len(heads)
      and 'regresslab' not in [n.lower() for n in heads] and not [n for n in heads + glob_names if n.lower() in names_b] and not clash,
      (exports, [n for n in heads + glob_names if n.lower() in names_b], clash))
help_pages = re.findall(r'rgPage\("RegressLab help (\d)/(\d): ([^"]+)"', SRC)
check('S8 the numbers that the comments claim: 65 points across a band (MAKELIST 1 to 65, filled at 0 to 64), degree 5 at most and five predictors at most, '
      '500 points at most, six help pages numbered 1/6 to 6/6, and the three limits of 12 digits named in the comments (a column is constant below 1E-9 of its mean, '
      'a combination below 1E-6 of its own length, and a fit passes through every point below 1E-20 of the total sum of squares)',
      'rgBF := MAKELIST(0, bdI, 1, 65, 1);' in SRC and 'FOR bdI FROM 0 TO 64 DO' in SRC and 'mcMx := MIN(5, rgN - 2);' in SRC and 'IF dkN > 5 THEN' in SRC
      and 'IF rgMode == 1 OR daK == 5 THEN daG := 0; END;' in SRC and 'IF daN > 500 THEN' in SRC and [(a, b) for a, b, c in help_pages] == [(str(i), '6') for i in range(1, 7)]
      and SRC.count('* 0.000000001 THEN') == 2 and 'IF ftAl <= ftCn(ftK) * 0.000001 THEN' in SRC and 'IF rgSSE <= rgSST * 1E-20 THEN\n' in SRC, help_pages)
msgs = re.findall(r'MSGBOX\((.*?)\);', SRC)
check('S9 every MSGBOX (%d of them) says in its sentence that nothing was changed, that the marker was not moved, that no point was picked, or that a list is left out and why' % len(msgs),
      len(msgs) == 10 and all(re.search(r'Nothing was changed|was not moved|no point was picked|so RegressLab leaves', mm) for mm in msgs), [mm[:80] for mm in msgs if not re.search(r'Nothing was changed|was not moved|no point was picked|so RegressLab leaves', mm)])
tmp = '/tmp/RegressLab_rebuilt.txt'
rb = subprocess.run([sys.executable, os.path.join('verify', 'round26', 'make_regresslab.py')], env=dict(os.environ, REGRESSLAB_OUT=tmp), capture_output=True, text=True)
check('S10 the program is exactly what its build writes (verify/round26/make_regresslab.py, from the three template parts, BayesLab\'s helpers renamed and the examples\' sources): %s'
      % rb.stdout.strip(), rb.returncode == 0 and os.path.exists(tmp) and io.open(tmp, encoding='utf-8').read() == SRC, (rb.stdout, rb.stderr[-400:]))


def lists_in(block):
    return [[float(v) for v in re.split(r',\s*', b.replace('\n', ' ').strip())] for b in re.findall(r':= \{([0-9.,\s\n-]+)\};', block)]


blk = [SRC[SRC.index('  IF lxI == %d THEN' % k):SRC.index('  END;', SRC.index('  IF lxI == %d THEN' % k))] for k in (1, 2, 3)]
g1, g2, g3 = lists_in(blk[0]), lists_in(blk[1]), lists_in(blk[2])
labs = re.findall(r'"([^"]+)"', blk[2][blk[2].index('rgLab :='):])
check('S11 the examples\' data in the program are their sources\' to the last digit: Galileo\'s 7 heights and distances (verify/round26/galileo_drake1978.csv, whose numbers are Drake\'s: 1000, 800, 600, 450, 300, 200, 100 punti high and 573, 534, 495, 451, 395, 337, 253 punti out), '
      'Brownlee\'s stack loss, 21 days x 4 columns (statsmodels), and the 51 states\' violent crime, poverty, single, urban and hs_grad, with their 51 names (statsmodels, the spaces at the end of three of them taken off); '
      'and each example starts with the predictors that its note names in the model (Galileo\'s height; all three of stack loss; poverty alone of the four)',
      GAL_H == [1000, 800, 600, 450, 300, 200, 100] and GAL_D == [573, 534, 495, 451, 395, 337, 253] and g1[:-1] == [GAL_D, GAL_H] and g2[:-1] == [list(SL.STACKLOSS)] + SLX and g3[:-1] == [list(SC.violent)] + SCX and labs[:51] == [s_.strip() for s_ in SC.index]
      and [g1[-1], g2[-1], g3[-1]] == [[1], [1, 1, 1], [1, 0, 0, 0]], (len(g1), len(g2), len(g3), labs[:3], g1[-1], g2[-1], g3[-1]))
if '--no-zip' not in sys.argv:
    from hpkit import program as kitprog  # noqa: E402
    import zipfile  # noqa: E402
    _chk = zipfile.ZipFile(os.path.join('verify', 'round30', 'checked', 'RegressLab_beta_ver01_checked.zip')).read('RegressLab_beta_ver01.hpprgm')
    _text, _, _start, _end = kitprog.read(_chk)
    check('S12 the checked file in its zip, verify/round30/checked/RegressLab_beta_ver01_checked.zip (beside the source in candidates/ until round 30; RegressLab_beta_ver01.hpprgm, %s bytes), holds this source character for character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
          kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))

# ================================================================ A. arithmetic
print('=== A. arithmetic against an exact answer')
h = fresh()
worst = {}
for d in (1, 2, 3, 4, 5):
    E = exact(GAL_D, [GAL_H], d)
    ok = setdata(h, GAL_D, [GAL_H], mode=1, deg=d, names=['height'])
    e = cmpfit(h, E)
    for k_, v in e.items(): worst[k_] = max(worst.get(k_, 0), v)
check('A1 Galileo\'s ramp at degrees 1 to 5 (the quintic leaves df = 1): the coefficients, their SEs, the sums of squares, s, R^2 and adjusted R^2, every residual, leverage and Cook\'s distance '
      'agree with the exact answer (largest relative errors: b %.1e, SE %.1e, sums and s %.1e; R^2 %.1e; leverage %.1e; residual %.1e of s; Cook %.1e)'
      % (worst['b'], worst['se'], worst['ss'], worst['r2'], worst['lev'], worst['res'], worst['cook']), all(v < 1e-9 for v in worst.values()), worst)
worst, nsub = {}, 0
for X_, y_ in ((SLX, list(SL.STACKLOSS)), (SCX, list(SC.violent))):
    k = len(X_)
    for r in range(1, k + 1):
        for sub in itertools.combinations(range(k), r):
            E = exact(y_, [X_[j] for j in sub])
            setdata(h, y_, X_, mode=2, inl=[1 if j in sub else 0 for j in range(k)])
            for k_, v in cmpfit(h, E).items(): worst[k_] = max(worst.get(k_, 0), v)
            nsub += 1
check('A2 every subset of the predictors of the two other examples (%d models: 7 of stack loss, 15 of state crime) agrees with the exact answer (largest relative errors: b %.1e, SE %.1e, '
      'sums %.1e; R^2 %.1e; leverage %.1e; residual %.1e of s; Cook %.1e)' % (nsub, worst['b'], worst['se'], worst['ss'], worst['r2'], worst['lev'], worst['res'], worst['cook']),
      nsub == 22 and all(v < 1e-9 for v in worst.values()), worst)
rng = np.random.default_rng(20261129)
worst, kinds, nprob, PROBS = {}, {}, 0, []
for it in range(240):
    kind = ['years', 'tiny', 'huge', 'offset', 'plain', 'negative'][it % 6]
    n = int(rng.integers(8, 41))
    if kind == 'years': x0 = [1980.0 + float(v) for v in rng.permutation(np.arange(45))[:n]]
    elif kind == 'tiny': x0 = list(rng.uniform(1e-7, 9e-7, n))
    elif kind == 'huge': x0 = list(rng.uniform(1e6, 5e6, n))
    elif kind == 'offset': x0 = list(rng.uniform(10000, 10010, n))
    elif kind == 'negative': x0 = list(rng.uniform(-500, -100, n))
    else: x0 = list(rng.normal(0, 3, n))
    x0 = [float('%.6g' % v) for v in x0]
    if it % 2 == 0:
        d = int(rng.integers(1, min(5, n - 2) + 1))
        z = (np.array(x0) - np.mean(x0)) / np.std(x0)
        y0 = [float('%.6g' % v) for v in (10 + 3 * z - 2 * z ** 2 + 0.5 * z ** 3 + rng.normal(0, 1, n)) * (1e6 if kind == 'huge' else 1)]
        E = exact(y0, [x0], d); PROBS.append((y0, [x0], d))
        if setdata(h, y0, [x0], mode=1, deg=d) != 1: worst['refused'] = worst.get('refused', 0) + 1; continue
    else:
        k = int(rng.integers(1, 6))
        cols = [x0] + [[float('%.6g' % v) for v in rng.normal(float(rng.uniform(-50, 50)), float(rng.uniform(0.5, 20)), n)] for _ in range(k - 1)]
        y0 = [float('%.6g' % (2 + sum((j + 1) * c[i] for j, c in enumerate(cols)) / 100 + rng.normal())) for i in range(n)]
        E = exact(y0, cols); PROBS.append((y0, cols, None))
        if setdata(h, y0, cols, mode=2) != 1: worst['refused'] = worst.get('refused', 0) + 1; continue
    for k_, v in cmpfit(h, E).items():
        worst[k_] = max(worst.get(k_, 0), v); kinds.setdefault(kind, 0); kinds[kind] = max(kinds[kind], v)
    nprob += 1
check('A3 240 random problems, half a curve of degree 1 to 5 and half 1 to 5 predictors, n from 8 to 40, with x as years, tiny (1E-7), huge (1E6 with y 1E6 times larger), '
      'offset far from 0 (10,000 + a fraction), negative and plain: all %d were fitted and agree with the exact answer (largest relative errors: b %.1e, SE %.1e, sums %.1e; R^2 %.1e; '
      'leverage %.1e; residual %.1e of s; Cook %.1e)' % (nprob, worst.get('b', 9), worst.get('se', 9), worst.get('ss', 9), worst.get('r2', 9), worst.get('lev', 9), worst.get('res', 9), worst.get('cook', 9)),
      nprob == 240 and 'refused' not in worst and all(v < 1e-7 for k_, v in worst.items()), (worst, kinds))
# statsmodels: a second reference where it is well conditioned, and where it is not
r = sm.OLS(SL.STACKLOSS, sm.add_constant(SL[['AIRFLOW', 'WATERTEMP', 'ACIDCONC']])).fit()
setdata(h, list(SL.STACKLOSS), SLX, mode=2)
inf = r.get_influence()
e_sm = max(max(relerr(a, b) for a, b in zip(G(h, 'rgBc'), r.params)), max(relerr(a, b) for a, b in zip(G(h, 'rgSE'), r.bse)),
           max(abs(a - b) for a, b in zip(G(h, 'rgLev'), inf.hat_matrix_diag)), max(abs(a - b) for a, b in zip(G(h, 'rgCk'), inf.cooks_distance[0])),
           abs(G(h, 'rgFv') - r.fvalue) / r.fvalue)
with warnings.catch_warnings():
    warnings.simplefilter('ignore')     # statsmodels warns that the raw powers are nearly singular: that is the point
    rq = sm.OLS(GAL_D, np.column_stack([np.array(GAL_H) ** k for k in range(6)])).fit()
E5 = exact(GAL_D, [GAL_H], 5)
check('A4 statsmodels as a second reference: for stack loss its coefficients, SEs, leverages (hat matrix), Cook\'s distances and F agree with RegressLab\'s to %.1e; '
      'and for Galileo\'s quintic statsmodels itself fails with raw powers of x (its R^2 is %.5f, the exact one %.5f), which is why every reference above is exact'
      % (e_sm, rq.rsquared, E5['R2']), e_sm < 1e-10 and abs(rq.rsquared - E5['R2']) > 1e-3, (e_sm, rq.rsquared, E5['R2']))
# the tests
worst = 0
for d in (1, 2, 3, 4):
    E = exact(GAL_D, [GAL_H], d)
    setdata(h, GAL_D, [GAL_H], mode=1, deg=d)
    for j in range(E['p']):
        tl, tu, tp = tails(E['b'][j] / E['se'][j], E['df'])
        worst = max(worst, abs(G(h, 'rgTL')[j] - tl) / tl, abs(G(h, 'rgTU')[j] - tu) / tu, abs(G(h, 'rgTP')[j] - tp) / tp)
    F = (E['SSR'] / (E['p'] - 1)) / E['s'] ** 2
    worst = max(worst, abs(G(h, 'rgFv') - F) / F, abs(G(h, 'rgFlo') - min(1 - 1e-12, stats.f.cdf(F, E['p'] - 1, E['df']))), abs(G(h, 'rgFup') - stats.f.sf(F, E['p'] - 1, E['df'])) / stats.f.sf(F, E['p'] - 1, E['df']))
    worst = max(worst, abs(G(h, 'rgTc') - stats.t.isf(0.025, E['df'])))
Ed, Ed1 = exact(GAL_D, [GAL_H], 3), exact(GAL_D, [GAL_H], 2)
Fpart = (Ed1['SSE'] - Ed['SSE']) / (Ed['SSE'] / Ed['df'])
check('A5 the tests at degrees 1 to 4: every coefficient\'s P(T < t), P(T > t) and two-sided p, the F statistic and its two tails, and t crit agree with SciPy at the exact t and F (largest relative error %.1e); '
      'and the F for adding the cubic term, t^2 = %.4f, is the textbook\'s partial F, (SSE of the quadratic - SSE of the cubic) / (SSE of the cubic / df) = %.4f' % (worst, (Ed['b'][3] / Ed['se'][3]) ** 2, Fpart),
      worst < 1e-9 and abs((Ed['b'][3] / Ed['se'][3]) ** 2 - Fpart) < 1e-9 * Fpart, worst)
# the bands
worst = 0
for lv, q in ((1, 0.05), (2, 0.025), (3, 0.005)):
    E = exact(GAL_D, [GAL_H], 3)
    setdata(h, GAL_D, [GAL_H], mode=1, deg=3, lv=lv)
    h.execute('rgBuild()')
    x0_, x1_ = G(h, 'rgX0'), G(h, 'rgX1'); tc = stats.t.isf(q, E['df'])
    for i in range(65):
        xv = x0_ + (x1_ - x0_) * i / 64
        a = [Fr(repr(xv)) ** k for k in range(4)]
        hh = float(sum(a[i_] * E['Ai'][i_][j_] * a[j_] for i_ in range(4) for j_ in range(4)))
        fv = sum(float(a[k]) * E['b'][k] for k in range(4))
        ref = (fv, fv - tc * E['s'] * math.sqrt(hh), fv + tc * E['s'] * math.sqrt(hh), fv - tc * E['s'] * math.sqrt(1 + hh), fv + tc * E['s'] * math.sqrt(1 + hh))
        got = (G(h, 'rgBF')[i], G(h, 'rgBC0')[i], G(h, 'rgBC1')[i], G(h, 'rgBP0')[i], G(h, 'rgBP1')[i])
        worst = max(worst, max(abs(g_ - r_) / max(1.0, abs(r_)) for g_, r_ in zip(got, ref)))
check('A6 the fit and its two bands at the 65 points across Galileo\'s chart (degree 3, levels 90%%, 95%% and 99%%) are the exact fit +/- t crit s root(h) and +/- t crit s root(1 + h), '
      'with h from the exact inverse of X\'X (largest relative error %.1e)' % worst, worst < 1e-9, worst)
# the refusals of rgFit
x1 = list(rng.normal(10, 2, 30)); y1 = [3 + 2 * a + float(rng.normal()) for a in x1]
ref_ = []
ref_.append((setdata(h, y1, [x1, [2 * a + 1 for a in x1]], mode=2), G(h, 'rgWhy'), G(h, 'rgMsg')))
ref_.append((setdata(h, y1, [x1, [a + 1e-8 * float(rng.normal()) for a in x1]], mode=2), G(h, 'rgWhy'), G(h, 'rgMsg')))
ok_near = setdata(h, y1, [x1, [a + 1e-4 * float(rng.normal()) for a in x1]], mode=2)
ref_.append((setdata(h, y1, [x1, [5.0] * 30], mode=2), G(h, 'rgWhy'), G(h, 'rgMsg')))
ref_.append((setdata(h, [7.0] * 30, [x1], mode=1, deg=1), G(h, 'rgWhy'), G(h, 'rgMsg')))
ref_.append((setdata(h, [1, 2, 3, 5.], [[1, 2, 3, 4.]], mode=1, deg=3), G(h, 'rgWhy'), G(h, 'rgMsg')))
ref_.append((setdata(h, [1, 2, 4, 3, 5, 4.], [[1, 1, 2, 2, 3, 3.]], mode=1, deg=3), G(h, 'rgWhy'), G(h, 'rgMsg')))
want = [(0, 3, 'c2 is (nearly) a combination of the predictors before it, so their coefficients cannot be told apart.'),
        (0, 3, 'c2 is (nearly) a combination of the predictors before it, so their coefficients cannot be told apart.'),
        (0, 2, 'c2 is the same number in every row (or nearly so, for 12 digits), so it cannot be used.'),
        (0, 2, 'y is the same number in every row (or nearly so, for 12 digits), so there is nothing to explain.'),
        (0, 1, 'A model with 4 terms needs at least 5 points, and there are 4.'),
        (0, 3, 'x has too few different values for a curve of degree 3, so its x^3 term cannot be told from the others.')]
check('A7 rgFit refuses, with its reason: a predictor that is an exact copy of another (2x + 1) or a copy to 1E-8; a predictor or a y that is the same number in every row; four terms for four points; '
      'and a cubic through only three different x values.  A predictor that differs from another by 1E-4 is still fitted (%s)' % ['refused', 'fitted'][int(ok_near)],
      [(int(a), int(b), c) for a, b, c in ref_] == want and ok_near == 1, [(a, b, c) for a, b, c in ref_])
fm = [h.execute('rgG(%r)' % v) for v in (155.8269, -0.001245217, 5.4767e-7, 76974.21, 12345678.9, -3.19e-12, 9.99951e-4, 0, 0.3333333)]
tk = [h.execute('rgTk(%r, %d, %d)' % a) for a in ((200, 0, 0), (1500, 0, 0), (2e8, 0, 1), (-2.5e-6, 0, 1), (1.25e5, 0, 1), (0, 0, 1))]
IVS = [((462.71, 508.29, 110), '462.7 to 508.3'), ((-0.0016853, -0.00080412, 196), MINUS + '0.001685 to ' + MINUS + '0.000804'),
       ((-0.0016853, -0.00080412, 110), MINUS + '0.0017 to ' + MINUS + '0.0008'), ((-1234567.8, 1234567.8, 196), MINUS + '1,234,568 to 1,234,568'),
       ((-1234567.8, 1234567.8, 110), MINUS + '1.23E6 to 1.23E6'), ((2.8e-7, 8.1e-7, 196), '2.800E' + MINUS + '7 to 8.100E' + MINUS + '7'),
       ((2.8e-7, 8.1e-7, 110), '2.8E' + MINUS + '7 to 8.1E' + MINUS + '7')]
iv = [h.execute('rgIv(%r, %r, %d)' % a) for a, w_ in IVS]
pw = [h.execute('rgPw(%r, %d)' % a) for a in ((0, 0), (-3, 3), (2.5, 2), (7, 0))]
ds = [h.execute('rgDegS(%d)' % d) for d in (1, 2, 3, 4, 5)]
check('A8 the formats: about four significant digits with commas, and a power of ten below 0.001 or from 10,000,000, where a mantissa that rounds up to 10 is carried into the power (9.99951E' + MINUS + '4 is 1.000E' + MINUS + '3) (%s); '
      'a tick\'s short form (%s); an interval whose ends keep their decimals together and lose them together until the text fits its width, and take the tick\'s short form when even that is too wide (%s), '
      'each no wider than its width at the glyph widths measured on the Virtual Calculator; a power that takes 0 to the power 0 as 1 (%s); and the curves\' names' % (fm, tk, iv, pw),
      fm == ['155.8', MINUS + '0.001245', '5.477E' + MINUS + '7', '76,974', '1.235E7', MINUS + '3.190E' + MINUS + '12', '1.000E' + MINUS + '3', '0', '0.3333']
      and tk == ['200', '1,500', '2E8', MINUS + '2.5E' + MINUS + '6', '1.25E5', '0'] and iv == [w_ for a, w_ in IVS] and all(px(v) <= a[2] for v, (a, w_) in zip(iv, IVS))
      and pw == [1, -27, 6.25, 1] and ds == ['a straight line', 'quadratic', 'cubic', 'quartic', 'quintic'], (fm, tk, iv, [px(v) for v in iv], pw, ds))

# ---- the calculator's 12 digits: the same arithmetic in a 12-digit model
sys.path.insert(0, os.path.join('verify', 'round26'))
import decimal12_model as D12  # noqa: E402
allp = [(GAL_D, [GAL_H], d) for d in (1, 2, 3, 4, 5)]
for X_, y_ in ((SLX, list(SL.STACKLOSS)), (SCX, list(SC.violent))):
    for r in range(1, len(X_) + 1):
        for sub in itertools.combinations(range(len(X_)), r): allp.append((y_, [X_[j] for j in sub], None))
allp += PROBS
same, w12, gal5 = 0.0, {}, 0.0
for k_, (y_, cols_, d_) in enumerate(allp):
    if d_ is None: setdata(h, y_, cols_, mode=2)
    else: setdata(h, y_, cols_, mode=1, deg=d_)
    M64 = D12.fit(y_, cols_, d_)
    same = max(same, max(relerr(a, b) for a, b in zip(M64['b'] + M64['se'], list(G(h, 'rgBc')) + list(G(h, 'rgSE')))),
               max(abs(a - b) for a, b in zip(M64['lev'], G(h, 'rgLev'))), max(abs(a - b) for a, b in zip(M64['res'], G(h, 'rgRs'))) / max(G(h, 'rgS'), 1e-300))
    M12 = D12.fit(y_, cols_, d_, prec=12)
    E = exact(y_, cols_, d_)
    e = dict(b=max(relerr(a, b) for a, b in zip(M12['b'], E['b'])), se=max(relerr(a, b) for a, b in zip(M12['se'], E['se'])), r2=abs(M12['R2'] - E['R2']),
             lev=max(abs(a - b) for a, b in zip(M12['lev'], E['lev'])), res=max(abs(a - b) for a, b in zip(M12['res'], E['res'])) / E['s'])
    for kk, vv in e.items(): w12[kk] = max(w12.get(kk, 0), vv)
    if k_ == 4: gal5 = max(e['b'], e['se'])
check('A9 the 12 digits of the calculator: RegressLab\'s arithmetic written again step for step (verify/round26/decimal12_model.py) finds the harness\'s own numbers in double precision (to %.1e), '
      'so it is the program\'s arithmetic; run in 12 significant digits on the same %d problems (Galileo at degrees 1 to 5, the 22 models of the examples, the 240 random ones), every coefficient and SE is right to %.1e '
      'relative, R^2 to %.1e, every leverage to %.1e and every residual to %.1e of s, so the four digits on the screen are the exact answer\'s; and Galileo\'s quintic, the header\'s example, comes out right to %.1e '
      '(the header: "Galileo\'s quintic comes out right to 1E-9, and 267 problems to 1E-8")' % (same, len(allp), max(w12['b'], w12['se']), w12['r2'], w12['lev'], w12['res'], gal5),
      same < 1e-11 and len(allp) == 267 and max(w12['b'], w12['se']) < 1e-8 and w12['r2'] < 1e-8 and w12['lev'] < 1e-8 and w12['res'] < 1e-8 and gal5 < 1e-9
      and "quintic comes out right to 1E-9, and 267 problems to 1E-8." in ' '.join(l.strip('/ ') for l in SRC.split('\n')),
      (same, w12, gal5))

# ================================================================ B. behaviour
print('=== B. behaviour')
from decimal import Decimal, ROUND_HALF_UP  # noqa: E402


# ---- the screen's formats, written again here from their rules (A8 holds the program's to fixed cases)
def fref(v, d):
    r = Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    return (MINUS if r < 0 else '') + '{:,.{}f}'.format(abs(r), d)


def gref(v):
    if v == 0: return '0'
    a = abs(v); e = math.floor(math.log10(a) + 1e-9)
    if 0.001 <= a < 1e7: return fref(v, max(0, min(10, 3 - e)))
    m = v / 10 ** e
    if abs(round(m, 3)) >= 10: e += 1; m = v / 10 ** e
    return fref(m, 3) + 'E' + (MINUS if e < 0 else '') + str(abs(e))


def pref(p):
    if p == 0: return '0.0000'
    if p == 1: return '1.0000'
    if p < 0.00005: return '< 0.0001'
    if p >= 0.99995: return '> 0.9999'
    return fref(p, 4)


def nw(s): return sum(3 if c in '.,' else (5 if c == MINUS else 6) for c in s)


def tkref(v):
    if v == 0: return '0'
    e = math.floor(math.log10(abs(v)) + 1e-9); m = round(v / 10 ** e, 2)
    if abs(m) >= 10: e += 1; m = round(v / 10 ** e, 2)
    return fref(m, 2).rstrip('0').rstrip('.') + 'E' + (MINUS if e < 0 else '') + str(abs(e))


def ivref(a, b, w):
    e = max(abs(a), abs(b))
    if e < 0.001 or e >= 1e7: s = gref(a) + ' to ' + gref(b)
    else:
        d = max(0, min(10, 3 - math.floor(math.log10(max(e, 0.001)) + 1e-9)))
        s = fref(a, d) + ' to ' + fref(b, d)
        while d > 0 and nw(s) > w: d -= 1; s = fref(a, d) + ' to ' + fref(b, d)
    if nw(s) > w: s = tkref(a) + ' to ' + tkref(b)
    return s


R2T, YH, PM = 'R' + chr(178), chr(375), chr(177)
DEGS = {1: 'a straight line', 2: 'quadratic', 3: 'cubic', 4: 'quartic', 5: 'quintic'}
LVQ = {1: 0.05, 2: 0.025, 3: 0.005}
LVN = {1: '90%', 2: '95%', 3: '99%'}


def tname(E, j, names=None):
    """the name of term j (0 = the constant), as the program writes it"""
    if j == 0: return 'const'
    if E['deg'] is not None: return 'x' if j == 1 else 'x^%d' % j
    return names[j - 1]


def ftest(E):
    F = (E['SSR'] / (E['p'] - 1)) / E['s'] ** 2
    return F, stats.f.cdf(F, E['p'] - 1, E['df']), stats.f.sf(F, E['p'] - 1, E['df'])


def top(E):
    """the F-test for the top term of a curve: F = t^2 on (1, df)"""
    F = (E['b'][-1] / E['se'][-1]) ** 2
    return F, stats.f.cdf(F, 1, E['df']), stats.f.sf(F, 1, E['df'])


def mark(E, x, lv=2):
    """the fit of a curve at x and its two bands, from the exact inverse of X'X"""
    a = [Fr(repr(float(x))) ** k for k in range(E['p'])]
    hh = float(sum(a[i] * E['Ai'][i][j] * a[j] for i in range(E['p']) for j in range(E['p'])))
    fv = sum(float(a[k]) * E['b'][k] for k in range(E['p']))
    tc = stats.t.isf(LVQ[lv], E['df'])
    return fv, tc * E['s'] * math.sqrt(hh), tc * E['s'] * math.sqrt(1 + hh)


def model_rows(E, k_text, lv=2):
    return [(44, 206, k_text), (56, 206, R2T + ' ' + fref(E['R2'], 4)), (68, 206, 'adj ' + R2T + ' ' + fref(E['aR2'], 4)), (80, 206, 's ' + gref(E['s']))]


def marker_rows(E, x, lv=2, xd=0):
    fv, c, q = mark(E, x, lv)
    return [(94, 206, 'At x = %s:' % fref(x, xd)), (106, 206, YH + ' ' + gref(fv)), (120, 206, LVN[lv] + ' for the mean:'), (132, 206, ivref(fv - c, fv + c, 110)),
            (146, 206, LVN[lv] + ' for one y:'), (158, 206, ivref(fv - q, fv + q, 110))]


def point_rows(E, i, y, lab=None, x=None):
    """the numbers of point i (1 = the first) when it is picked"""
    r = [(94, 206, 'Point %d of %d' % (i, E['n']))]
    if lab is not None: r.append((106, 206, lab))
    elif x is not None: r.append((106, 206, 'x ' + gref(x)))
    r += [(118, 206, 'y ' + gref(y)), (130, 206, YH + ' ' + gref(E['fit'][i - 1])), (142, 206, 'residual ' + gref(E['res'][i - 1])), (154, 206, 'leverage ' + fref(E['lev'][i - 1], 4))]
    if E['SSE'] > 0 and E['lev'][i - 1] < 0.9999999: r.append((166, 206, "Cook's D " + gref(E['cook'][i - 1])))
    return r


def equation(E, names=None):
    """the fitted equation in pieces, laid into lines of at most 290 pixels as rgShow lays them (rgNW's widths)"""
    pcs = [YH + ' = ' + gref(E['b'][0])] + [((MINUS + ' ') if E['b'][j] < 0 else '+ ') + gref(abs(E['b'][j])) + ' ' + tname(E, j, names) for j in range(1, E['p'])]
    out, y, w = [], 140, ''
    for j, pc in enumerate(pcs):
        t = pc if j == 0 else w + ' ' + pc
        if nw(t) > 290 and y < 176: out.append((y, w)); y += 12; t = pc
        w = t
    return out + [(y, w)]


def px_of(setup, i):
    """where point i is drawn, in a program set up by setup(h)"""
    h = fresh(); setup(h); h.execute('rgBuild()')
    v = h.execute('rgPtXY(%d)' % i)
    return int(v[0]), int(min(max(v[1], 44), 164))


def box_lines(name, res, width=26):
    """what a program returns, as the Program Catalog's box shows it after a run: the name, the line in quotes, wrapped
    by words at 26 characters; the box has five lines (CICatcher on the Virtual Calculator, 15 Nov 2026)"""
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


E1 = exact(GAL_D, [GAL_H], 1); E3 = exact(GAL_D, [GAL_H], 3)
GALE = {d: exact(GAL_D, [GAL_H], d) for d in (1, 2, 3, 4, 5)}

# ---- B1 the start and the end
h, res, err = run()
wel, chart = h.pages[0], h.pages[-1]
check('B1 RegressLab() opens on its page ("RegressLab", "beta ver01", "Any key or tap to begin"), a key shows the chart, and Esc ends the program with no error and nothing left unused',
      err is None and one(wel, 14, 10) == 'RegressLab' and one(wel, 244, 14) == 'beta ver01' and one(wel, 14, 214) == 'Any key or tap to begin' and h.leftover() == ([], [], []) and not h.warnings,
      (err, h.warnings, h.leftover()))
want = model_rows(E1, 'Degree 1') + marker_rows(E1, 550)
check('B2 the first chart is Galileo\'s ramp as a straight line: the title "A curve: degree 1 (a straight line)", the data "Galileo\'s ramp (Drake 1978), in punti:  n = 7", the legend of the bands, '
      'the axes\' names inside the box (distance up, height across), the soft keys Data, Model, Coefs, Tails, View, Menu, the note for the start, and at the right R^2, adjusted R^2 and s, '
      'and at the marker (x = 550, the middle of the data) the fitted y and both bands, every number the exact answer\'s: %s' % [w_[2] for w_ in want],
      one(chart, 6, 1) == 'A curve: degree 1 (a straight line)' and one(chart, 6, 16) == "Galileo's ramp (Drake 1978), in punti:  n = 7"
      and one(chart, 6, 28) == 'Shaded: 95% for the mean.  Dashed: for one y.' and one(chart, 45, 46) == 'distance' and one(chart, 197 - nw('height'), 151) == 'height'
      and menus(h)[-1] == ['Data', 'Model', 'Coefs', 'Tails', 'View', 'Menu'] and notes(chart) == ["Galileo's ramp.  Press + to add a", 'term; Model tests each degree.']
      and panel(chart) == want, (panel(chart), want, chart.lines()[:6]))
bl = box_lines('RegressLab_beta_ver01', res)
check('B3 the line that RegressLab returns, %r (%d characters), fits the five lines of the Program Catalog\'s box (%d lines at 26 characters, under the name RegressLab_beta_ver01), '
      'and RG_B and RG_RES hold the exact coefficients and residuals' % (res, len(res), len(bl)),
      res == 'RegressLab: degree 1, ' + R2T + ' 0.9264, n = 7; see RG_B and RG_RES' and len(bl) <= 5
      and np.allclose(G(h, 'RG_B'), E1['b'], rtol=1e-12) and np.allclose(G(h, 'RG_RES'), E1['res'], rtol=1e-10, atol=1e-10), (bl, G(h, 'RG_B')))

# ---- B4 the + and - keys
h, res, err = run(lambda h: h.press(*(['Plus'] * 5 + ['Minus'] * 5)))
pg = h.pages[1:]
want = [("Galileo's ramp.  Press + to add a", 'term; Model tests each degree.')]
for d in (2, 3, 4, 5):
    F, lo, up = top(GALE[d]); want.append(('Adding x^%d: F(1, %d) = %s,' % (d, GALE[d]['df'], gref(F)), 'below %s, above %s.' % (pref(lo), pref(up))))
want.append(('RegressLab goes up to degree 5,', 'a quintic, and no further.'))
for d in (4, 3, 2, 1):
    F, lo, up = top(GALE[d]); want.append(('Top term %s: F(1, %d) = %s,' % ('x' if d == 1 else 'x^%d' % d, GALE[d]['df'], gref(F)), 'below %s, above %s.' % (pref(lo), pref(up))))
want.append(('Degree 1, a straight line, is', 'the simplest curve there is.'))
got = [tuple(notes(p)) for p in pg]
titles = [one(p, 6, 1) for p in pg]
check('B4 the + key adds a degree and the - key takes one away, each with a note that gives the F-test for the top term of the new curve, below beside above (adding x^2: F(1, 4) = 26.49, ...); '
      '+ at degree 5 and - at degree 1 change nothing and say why; the title follows the degree; every F and tail is the exact fit\'s: %s' % got[1:5],
      err is None and got == want and titles == ['A curve: degree %d (%s)' % (d, DEGS[d]) for d in (1, 2, 3, 4, 5, 5, 4, 3, 2, 1, 1)], (got, want, titles))

# ---- B5 the Model page for a curve
h, res, err = run(lambda h: h.tap(*K2).tap(100, 99).tap(*K2).tap(100, 99).tap(*K2).tap(100, 10).tap(*K2).press('Enter'))
mp = [p for p in h.pages if p.func == 'rgPgEnd' and p.has('Which degree?')]
want = [(8, 12, 'Which degree?  Tap one')]
for d in (1, 2, 3, 4, 5):
    E = GALE[d]; y = 30 + 32 * (d - 1); F, lo, up = top(E)
    want += [(y, 12, '%d, %s:  %s %s   adj %s %s   s %s' % (d, DEGS[d], R2T, fref(E['R2'], 4), R2T, fref(E['aR2'], 4), gref(E['s']))),
             (y + 12, 24, '%s: F(1, %d) = %s' % ('x' if d == 1 else 'x^%d' % d, E['df'], gref(F))), (y + 12, 150, 'below ' + pref(lo)), (y + 12, 230, 'above ' + pref(up))]
want += [(196, 12, 'A degree earns its place when the chance above F is small.'), (220, 12, 'tap a degree to use it; any key = back')]
got = sorted((int(t.y), int(t.x), t.text) for t in mp[0].texts)
charts = [p for p in h.pages if p.func == 'rgDraw']
check('B5 the Model page of a curve lists every degree that 7 points allow (1 to 5), each with R^2, adjusted R^2 and s, and the F-test for adding its top term, below beside above, every number the exact fits\'; '
      'the current degree is shaded; a tap on degree 3 fits the cubic and says so; a tap on the current degree, a tap on the title and a key go back with nothing changed',
      err is None and len(mp) == 4 and got == sorted(want) and [one(p, 6, 1) for p in charts] == ['A curve: degree 1 (a straight line)', 'A curve: degree 3 (cubic)', 'A curve: degree 3 (cubic)', 'A curve: degree 3 (cubic)', 'A curve: degree 3 (cubic)']
      and notes(charts[1]) == ['Degree 3 (cubic) from', 'the Model page.'] and notes(charts[2]) == ['Drag the red marker.  The + and', MINUS + ' keys change the degree.']
      and [s_.args[:4] for s_ in mp[0].shapes if s_.cmd == 'RECT_P' and s_.args[4:5] == [0xEBF2FF]] == [[8, 27, 311, 54]], ([g for g in got if g not in want][:4], [w for w in want if w not in got][:4]))
check('B6 the help\'s claim "On Galileo\'s ramp the cubic earns its place, and the quartic does not" is the exact fits\': the chance above F for adding x^3 is %.4f and for adding x^4 %.4f, on either side of 0.05'
      % (top(GALE[3])[2], top(GALE[4])[2]), top(GALE[3])[2] < 0.05 < top(GALE[4])[2] and "On Galileo's ramp the cubic earns its place, and the" in SRC)

# ---- B7 Coefs, Tails and Every number for the cubic
h, res, err = run(lambda h: h.press('Plus', 'Plus').tap(*K3).press('Enter').tap(*K4).tap(10, 10).press('Enter').choose(4).press('Esc'))
cf, tl, sh = page(h, 'Coefficients')[0], page(h, 'Both tails')[0], page(h, 'Every number')[0]
tc = stats.t.isf(0.025, 3)
want = [(8, 12, 'Coefficients, 95% intervals'), (28, 12, 'y = distance, x = height;  df = 3'), (220, 12, 'tap or key = back to the chart')]
for j in range(4):
    y = 46 + 26 * j; b, se = E3['b'][j], E3['se'][j]
    want += [(y, 12, tname(E3, j)), (y, 70, 'b ' + gref(b)), (y, 190, 'SE ' + gref(se)), (y + 12, 70, '95% CI: ' + ivref(b - tc * se, b + tc * se, 196))]
got = sorted((int(t.y), int(t.x), t.text) for t in cf.texts)
check('B7 Coefs, for the cubic: each term\'s b, SE and 95%% interval b +/- (t crit)(SE), the exact fit\'s (%s)' % [w[2] for w in want if w[2].startswith('95% CI')],
      got == sorted(want), ([g for g in got if g not in want][:4], [w for w in want if w not in got][:4]))
want = [(8, 12, 'Both tails of every test'), (28, 12, 'df = (n ' + MINUS + ' p) = 3.  Two-sided p doubles the smaller tail.'), (220, 12, 'tap or key = back to the chart')]
for j in range(4):
    y = 44 + 24 * j; t_ = E3['b'][j] / E3['se'][j]
    want += [(y, 12, tname(E3, j)), (y, 76, 't = ' + fref(t_, 3)), (y + 12, 24, 'below ' + pref(stats.t.cdf(t_, 3))), (y + 12, 112, 'above ' + pref(stats.t.sf(t_, 3))),
             (y + 12, 200, 'two-sided p ' + pref(2 * stats.t.sf(abs(t_), 3)))]
F, lo, up = ftest(E3)
want += [(140, 12, 'All the terms: F(3, 3) = ' + gref(F)), (152, 24, 'below ' + pref(lo)), (152, 112, 'above ' + pref(up) + ", the F-test's p")]
got = sorted((int(t.y), int(t.x), t.text) for t in tl.texts)
check('B8 Tails, for the cubic: each term\'s t with P(T < t) beside P(T > t) and the two-sided p, and the F-test of all the terms with both of its tails; a chance that four decimals cannot show '
      'is "< 0.0001" or "> 0.9999", never 0.0000 or 1.0000; every number is the exact fit\'s, its tails SciPy\'s', got == sorted(want),
      ([g for g in got if g not in want][:4], [w for w in want if w not in got][:4]))
want = [(8, 12, 'Every number'), (28, 12, 'y = distance, x = height;  n = 7,  4 terms'), (44, 12, 'Source'), (44, 76, 'df'), (44, 110, 'sum of squares'), (44, 216, 'mean square'),
        (56, 12, 'Model'), (56, 76, '3'), (56, 110, gref(E3['SSR'])), (56, 216, gref(E3['SSR'] / 3)), (68, 12, 'Error'), (68, 76, '3'), (68, 110, gref(E3['SSE'])), (68, 216, gref(E3['SSE'] / 3)),
        (80, 12, 'Total'), (80, 76, '6'), (80, 110, gref(E3['SST'])), (98, 12, '%s %s    adj %s %s    s %s' % (R2T, fref(E3['R2'], 4), R2T, fref(E3['aR2'], 4), gref(E3['s']))),
        (110, 12, 'F(3, 3) = %s:  below %s,  above %s' % (gref(F), pref(lo), pref(up))), (128, 12, 'The fitted equation:')] + [(y, 12, t) for y, t in equation(E3)] + [
        (196, 12, 'Home keeps RG_B, the coefficients, and RG_RES.'), (220, 12, 'tap or key = back to the chart')]
got = sorted((int(t.y), int(t.x), t.text) for t in sh.texts)
check('B9 Every number (Menu, item 4), for the cubic: the analysis of variance (Model 3 df, Error 3, Total 6, with sums of squares and mean squares), R^2, the F-test with both tails, and the fitted equation %r, '
      'every number the exact fit\'s; and a tap or a key on each of the three pages goes back to the chart' % equation(E3)[0][1],
      got == sorted(want) and err is None and [p.func for p in h.pages].count('rgDraw') == 6, ([g for g in got if g not in want][:4], [w for w in want if w not in got][:4]))

# ---- B10 the level of the intervals
h, res, err = run(lambda h: h.press('Enter').choose(3).choose(1).press('Plus', 'Plus').tap(*K3).press('Enter').press('Enter').choose(3).choose(3).press('Enter').choose(3).choose(0).tap(*K3))
cfs = page(h, 'Coefficients')
c90, c99 = h.pages[2], [p for p in h.pages if p.func == 'rgDraw'][-1]
want90 = [(y, 70, '90% CI: ' + ivref(E3['b'][j] - stats.t.isf(0.05, 3) * E3['se'][j], E3['b'][j] + stats.t.isf(0.05, 3) * E3['se'][j], 196)) for j, y in enumerate((58, 84, 110, 136))]
want99 = [(y, 70, '99% CI: ' + ivref(E3['b'][j] - stats.t.isf(0.005, 3) * E3['se'][j], E3['b'][j] + stats.t.isf(0.005, 3) * E3['se'][j], 196)) for j, y in enumerate((58, 84, 110, 136))]
check('B10 Menu, Level of the intervals: 90%% makes the bands and the intervals 90%% ones ("90%% for the mean:", "Coefficients, 90%% intervals", each b +/- t(0.05, 3) SE), 99%% makes them 99%% ones, '
      'and Esc at the level\'s menu changes nothing (the intervals stay at 99%%)',
      err is None and [c.title for c in h.chooses] == ['RegressLab', 'Level of the intervals'] * 3 and h.chooses[1].items == ['90%', '95%', '99%']
      and panel(c90) == model_rows(E1, 'Degree 1') + marker_rows(E1, 550, lv=1) and one(cfs[0], 12, 8) == 'Coefficients, 90% intervals'
      and [(int(t.y), int(t.x), t.text) for t in cfs[0].texts if t.text.startswith('90%')] == want90 and one(cfs[1], 12, 8) == 'Coefficients, 99% intervals'
      and [(int(t.y), int(t.x), t.text) for t in cfs[1].texts if t.text.startswith('99%')] == want99 and panel(c99) == model_rows(E3, 'Degree 3') + marker_rows(E3, 550, lv=3),
      (panel(c90)[4:], [t.text for t in cfs[0].texts if '%' in t.text]))

# ---- B11 the marker: the keys, a finger, a typed value
hh = fresh(); X0, X1, AS, MD = G(hh, 'rgX0'), G(hh, 'rgX1'), G(hh, 'rgAs'), int(G(hh, 'rgMd'))
xv = lambda p: round(X0 + (p - 42) / (200 - 42) * (X1 - X0), MD)
h, res, err = run(lambda h: h.press('Right', 'Right', 'Left').drag([(100, 100), (120, 100), (150, 101)]).tap(250, 120).answer({'tmV': 300}).tap(250, 120).answer({'tmV': 5000}).tap(250, 120).answer(CANCEL))
cs = [p for p in h.pages if p.func == 'rgDraw']
mk = [one(p, 206, 94) for p in cs]
check('B11 the marker: the chart runs from %s to %s (the data\'s 100 to 1,000 and 10%% more on each side); the Right key moves the marker one step of %g and the Left key one back; a finger on the chart '
      'takes it to the finger and follows the finger; a tap on the numbers at the right asks for x (the form "The marker", "x:", "A value of x that the chart shows"), and 300 puts it there with the exact fit '
      'and both bands at 300; 5,000 is refused with "The chart runs from 10 to 1,090, so the marker was not moved."; Cancel changes nothing' % (fref(X0, MD), fref(X1, MD), AS),
      err is None and (X0, X1) == (10, 1090) and mk[:4] == ['At x = %s:' % fref(v, MD) for v in (550, 550 + AS, 550 + 2 * AS, 550 + AS)] and mk[-4] == 'At x = %s:' % fref(xv(150), MD)
      and panel(cs[-3])[4:] == marker_rows(E1, 300) and h.inputs[0].title == 'The marker' and h.inputs[0].labels == ['x:'] and h.inputs[0].helps == ['A value of x that the chart shows']
      and boxes(h) == ['The chart runs from 10 to 1,090, so the marker was not moved.'] and panel(cs[-1])[4:] == marker_rows(E1, 300), (mk, boxes(h)))

# ---- B12 the residuals, and the points one by one
p3 = px_of(lambda h: S(h, 'rgView', 2), 3)
h, res, err = run(lambda h: h.tap(*K5).tap(*p3).press('Right').press(*(['Left'] * 4)).tap(250, 120).answer({'tmV': 6}).tap(250, 120).answer({'tmV': 0})
                  .tap(250, 120).answer({'tmV': 2.5}).tap(250, 120).answer(CANCEL).tap(*K5))
cs = [p for p in h.pages if p.func == 'rgDraw']
rv = cs[1]
pick = lambda i: point_rows(E1, i, GAL_D[i - 1], x=GAL_H[i - 1])
check('B12 View shows the residuals against height, with the dashed lines at +/-2s ("Residuals (up) against height.  Dashed: %s2s.", "residual" up and "height" across inside the box, '
      '"Tap a point to see its numbers."); a tap on point 3 picks it, and the panel gives its x, y, fitted y, residual, leverage and Cook\'s distance, the exact fit\'s; Right picks point 4, Left four '
      'times goes 3, 2, 1 and round to 7; a tap on the panel asks for a point\'s number ("Pick a point", "A whole number from 1 to 7"), 6 picks point 6, and 0 and 2.5 are refused with '
      '"A point\'s number is a whole number from 1 to 7, so no point was picked."; View again shows the fit and the marker' % PM,
      err is None and one(rv, 6, 28) == 'Residuals (up) against height.  Dashed: ' + PM + '2s.' and one(rv, 45, 46) == 'residual' and one(rv, 197 - nw('height'), 151) == 'height'
      and panel(rv)[4:] == [(94, 206, 'Tap a point to'), (106, 206, 'see its numbers.')] and notes(rv) == ['Tap a point, or press the Left', 'and Right keys to step through.']
      and [one(p, 206, 94) for p in cs] == ['At x = 550:', 'Tap a point to'] + ['Point %d of 7' % i for i in (3, 3, 4, 3, 2, 1, 7, 6, 6, 6, 6)] + ['At x = 550:']
      and panel(cs[3])[4:] == pick(3) and panel(cs[9])[4:] == pick(6)
      and h.inputs[0].title == 'Pick a point' and h.inputs[0].helps == ['A whole number from 1 to 7']
      and boxes(h) == ["A point's number is a whole number from 1 to 7, so no point was picked."] * 2 and one(cs[-1], 6, 28) == 'Shaded: 95% for the mean.  Dashed: for one y.',
      ([one(p, 206, 94) for p in cs], panel(cs[2])[4:], boxes(h)))
h, res, err = run(lambda h: h.tap(*K5).drag([(p3[0], p3[1]), (p3[0] + 30, p3[1] - 20), (195, 60)]))
picked = [one(p, 206, 94) for p in h.pages if p.func == 'rgDraw'][2:]
nearest = []
for x_, y_ in ((p3[0], p3[1]), (p3[0] + 30, p3[1] - 20), (195, 60)):
    hq = fresh(); S(hq, 'rgView', 2); hq.execute('rgBuild()'); nearest.append(int(hq.execute('rgNear(%d, %d)' % (x_, y_))))
want_ = []
for k_ in nearest:
    if not want_ or want_[-1] != k_: want_.append(k_)
dd = [v for i_, v in enumerate(picked) if i_ == 0 or v != picked[i_ - 1]]
check('B13 in the residuals a finger picks the point nearest it and the pick follows the finger (points %s along the drag)' % want_,
      err is None and dd == ['Point %d of 7' % k_ for k_ in want_], (picked, want_))

# ---- B14 the examples
h, res, err = run(lambda h: h.press('Enter').choose(5).choose(2).tap(*K1).choose(2).choose(3).tap(*K1).choose(0).tap(*K1).choose(2).choose(0).press('Enter').choose(5).choose(0))
cs = [p for p in h.pages if p.func == 'rgDraw']
ESL = exact(list(SL.STACKLOSS), SLX); ESC1 = exact(list(SC.violent), [SCX[0]])
check('B14 the examples: Menu, Load an example, Stack loss gives "Several predictors: 3 in the model", "Stack loss (Brownlee 1965):  n = 21 days", observed against fitted ("stack loss" up, "fitted %s" across), '
      'the note "Brownlee (1965).  Model shows / which predictors earn their place." and its R^2, adjusted R^2 and s; Data, An example, State crime gives "Several predictors: 1 in the model" with poverty alone, '
      '"Violent crimes per 100,000, by state, 2009:  n = 51" and its note; Esc at the Data menu, at its list of examples and at Menu\'s list changes nothing' % YH,
      err is None and [c.title for c in h.chooses] == ['RegressLab', 'Load an example', 'Where are the data?', 'Load an example', 'Where are the data?', 'Where are the data?', 'Load an example', 'RegressLab', 'Load an example']
      and h.chooses[1].items == ["Galileo's ramp: a curve", 'Stack loss: 3 predictors', 'State crime 2009: 4 predictors'] and h.chooses[2].items == ['In my lists (C0-C9, D0-D9)', 'An example']
      and one(cs[1], 6, 1) == 'Several predictors: 3 in the model' and one(cs[1], 6, 16) == 'Stack loss (Brownlee 1965):  n = 21 days' and one(cs[1], 6, 28) == 'Observed y (up) against fitted ' + YH + ' (across).'
      and one(cs[1], 45, 46) == 'stack loss' and one(cs[1], 197 - nw('fitted ' + YH), 151) == 'fitted ' + YH and notes(cs[1]) == ['Brownlee (1965).  Model shows', 'which predictors earn their place.']
      and panel(cs[1]) == model_rows(ESL, '3 predictors') + [(94, 206, 'Tap a point to'), (106, 206, 'see its numbers.')]
      and one(cs[2], 6, 1) == 'Several predictors: 1 in the model' and one(cs[2], 6, 16) == 'Violent crimes per 100,000, by state, 2009:  n = 51' and one(cs[2], 45, 46) == 'violent'
      and notes(cs[2]) == ['Model: put single in, and watch', "what happens to poverty's t."] and panel(cs[2])[:4] == model_rows(ESC1, '1 predictor')
      and all(one(p, 6, 16) == one(cs[2], 6, 16) and panel(p)[:4] == panel(cs[2])[:4] for p in cs[3:]), [one(p, 6, 1) for p in cs])

# ---- B15 the Model page for several predictors
h, res, err = run(lambda h: h.press('Enter').choose(5).choose(3).tap(*K2).tap(60, 83).tap(60, 51).tap(60, 83).press('Enter'))
mps = page(h, 'Which predictors?')
SCN = ['poverty', 'single', 'urban', 'hs_grad']


def mrows(sub, msg=None):
    E = exact(list(SC.violent), [SCX[j] for j in sub])
    r = [(8, 12, 'Which predictors?  Tap one'), (28, 12, 'In the model: %s %s   adj %s %s   s %s' % (R2T, fref(E['R2'], 4), R2T, fref(E['aR2'], 4), gref(E['s'])))]
    for j in range(4):
        y = 46 + 32 * j
        if j in sub:
            t_ = sub.index(j) + 1; tv = E['b'][t_] / E['se'][t_]
            r += [(y, 26, SCN[j]), (y, 130, 'b %s   SE %s' % (gref(E['b'][t_]), gref(E['se'][t_]))), (y + 12, 26, 't(%d) = %s' % (E['df'], fref(tv, 3))),
                  (y + 12, 150, 'below ' + pref(stats.t.cdf(tv, E['df']))), (y + 12, 230, 'above ' + pref(stats.t.sf(tv, E['df'])))]
        else:
            r += [(y, 26, SCN[j]), (y + 12, 26, 'out of the model: tap to put it in')]
    return sorted(r + [(174, 12, msg or 'Each coefficient depends on what else is in.'), (220, 12, 'tap one to put it in or out; any key = back')])


gots = [sorted((int(t.y), int(t.x), t.text) for t in p.texts) for p in mps]
wants = [mrows([0]), mrows([0, 1]), mrows([1]), mrows([1], 'At least one predictor must stay in.')]
cs = [p for p in h.pages if p.func == 'rgDraw']
check('B15 the Model page for several predictors (state crime): each predictor in the model with its b, SE, t and both tails of its t-test, and each one out "out of the model: tap to put it in"; '
      'a tap on single puts it in, and poverty\'s t falls from %s to %s (its p from %s to %s), because the two overlap; a tap on poverty takes it out; a tap on single, the last one in, is refused with '
      '"At least one predictor must stay in."; every number is the exact fit\'s of each model; the chart then shows the model left, single alone'
      % (fref(exact(list(SC.violent), [SCX[0]])['b'][1] / exact(list(SC.violent), [SCX[0]])['se'][1], 3), fref(exact(list(SC.violent), SCX[:2])['b'][1] / exact(list(SC.violent), SCX[:2])['se'][1], 3),
         pref(2 * stats.t.sf(abs(exact(list(SC.violent), [SCX[0]])['b'][1] / exact(list(SC.violent), [SCX[0]])['se'][1]), 49)),
         pref(2 * stats.t.sf(abs(exact(list(SC.violent), SCX[:2])['b'][1] / exact(list(SC.violent), SCX[:2])['se'][1]), 48))),
      err is None and len(mps) == 4 and gots == wants and one(cs[-1], 6, 1) == 'Several predictors: 1 in the model' and panel(cs[-1])[:4] == model_rows(exact(list(SC.violent), [SCX[1]]), '1 predictor'),
      [([g for g in a if g not in b][:3], [w for w in b if w not in a][:3]) for a, b in zip(gots, wants)])

# ---- B17 the District of Columbia, before and after single is in (help page 5's claim)
def st1(h): h.execute('rgLoadEx(3)')
def st2(h): h.execute('rgLoadEx(3)'); S(h, 'rgIn', [1., 1., 0., 0.]); h.execute('rgFit()')
hq = fresh(); st1(hq); hq.execute('rgBuild()')
top1 = min(range(1, 52), key=lambda i: hq.execute('rgPtXY(%d)' % i)[1])
d1, d2 = px_of(st1, 9), px_of(st2, 9)
h, res, err = run(lambda h: h.press('Enter').choose(5).choose(3).tap(*d1).tap(*K2).tap(60, 83).press('Enter').tap(*d2))
cs = [p for p in h.pages if p.func == 'rgDraw']
EA, EB = exact(list(SC.violent), [SCX[0]]), exact(list(SC.violent), SCX[:2])
dc = list(SC.index).index('District of Columbia') + 1
single_ = list(SC.single)
check('B16 help page 5: in the state crime example the highest point (point %d) is the District of Columbia, and a tap on it gives its numbers, leverage %s (the help\'s "only 0.06", below 2p/n = %.3f); '
      'with single in, a tap on it gives leverage %s (the help\'s "0.49"), because its share of single parents, %.1f%%, is far above any state\'s (the next is %.1f%%); every number is the exact fit\'s'
      % (top1, fref(EA['lev'][8], 4), 4 / 51, fref(EB['lev'][8], 4), single_[8], sorted(single_)[-2]),
      err is None and top1 == dc == 9 and panel(cs[2])[4:] == point_rows(EA, 9, list(SC.violent)[8], lab='District of Columbia') and panel(cs[-1])[4:] == point_rows(EB, 9, list(SC.violent)[8], lab='District of Columbia')
      and '%.2f' % EA['lev'][8] == '0.06' and EA['lev'][8] < 4 / 51 and '%.2f' % EB['lev'][8] == '0.49' and max(single_) == single_[8] and 'its leverage is only 0.06.' in SRC and 'its leverage is 0.49,' in SRC,
      (panel(cs[2])[4:], panel(cs[-1])[4:]))

# ---- B18 a curve or several predictors
h, res, err = run(lambda h: h.press('Enter').choose(5).choose(3).press('Plus').press('Enter').choose(1).press('Plus').press('Enter').choose(1).press('Enter').choose(2).press('Enter').choose(2))
cs = [p for p in h.pages if p.func == 'rgDraw']
EP1, EP2 = exact(list(SC.violent), [SCX[0]], 1), exact(list(SC.violent), [SCX[0]], 2)
F2, lo2, up2 = top(EP2)
check('B17 Menu, A curve: the state crime data become a curve of violent on poverty, the first predictor ("A curve: degree 1 (a straight line)", the note "x is the first predictor, / poverty.", '
      '"violent" up and "poverty" across, the fit the exact one); + then adds x^2 (F(1, %d) = %s); A curve again changes nothing; Several predictors goes back to poverty alone; '
      'and in Several predictors the + key says "In Several predictors, Model / puts predictors in or out."' % (EP2['df'], gref(F2)),
      err is None and notes(cs[2]) == ['In Several predictors, Model', 'puts predictors in or out.'] and one(cs[3], 6, 1) == 'A curve: degree 1 (a straight line)'
      and notes(cs[3]) == ['x is the first predictor,', 'poverty.'] and one(cs[3], 45, 46) == 'violent' and one(cs[3], 197 - nw('poverty'), 151) == 'poverty'
      and panel(cs[3])[:4] == model_rows(EP1, 'Degree 1') and notes(cs[4]) == ['Adding x^2: F(1, %d) = %s,' % (EP2['df'], gref(F2)), 'below %s, above %s.' % (pref(lo2), pref(up2))]
      and one(cs[5], 6, 1) == 'A curve: degree 2 (quadratic)' and one(cs[6], 6, 1) == 'Several predictors: 1 in the model' and one(cs[7], 6, 1) == 'Several predictors: 1 in the model'
      and res == 'RegressLab: 1 predictor, ' + R2T + ' ' + fref(EA['R2'], 4) + ', n = 51; see RG_B and RG_RES', ([one(p, 6, 1) for p in cs], [notes(p) for p in cs]))

# ---- B20 the student's own lists
rng2 = np.random.default_rng(29)
xs = [float(v) for v in np.round(rng2.uniform(0, 20, 10), 2)]; ys = [float('%.4g' % (3 + 0.8 * v - 0.03 * v * v + rng2.normal(0, 0.7))) for v in xs]
xs2 = [float(v) for v in np.round(rng2.uniform(5, 9, 10), 3)]
APP = {'C1': ys, 'C2': xs2, 'C3': [1., 2.], 'C4': [1e50, 1., 2., 3.], 'C5': [float(v) for v in range(12)], 'D1': xs}
h, res, err = run(lambda h: h.tap(*K1).choose(1).choose(1).choose(2), app=APP)
cs = [p for p in h.pages if p.func == 'rgDraw']
EO = exact(ys, [xs], 1)
check('B18 Data, In my lists: the lists of 3 or more numbers are offered ("C1: 10 numbers", "C2: 10 numbers", "C5: 12 numbers", "D1: 10 numbers"; C3 holds 2 numbers and C4 a number of 1E50, '
      'so neither is offered, and a sentence says why C4 is left out); y is C1, and x is chosen from the lists of the same length (C2 or D1); the fit of C1 on D1 is the exact one ("y = C1, x = D1,  n = 10", the note '
      '"Your lists: 10 points. / Model tests the terms.")',
      err is None and [c.title for c in h.chooses] == ['Where are the data?', 'Which list holds y?', 'Which list holds x?']
      and boxes(h) == ['C4 holds a number of 1E50 or more, which is too large to square, so RegressLab leaves C4 out.']
      and h.chooses[1].items == ['C1: 10 numbers', 'C2: 10 numbers', 'C5: 12 numbers', 'D1: 10 numbers'] and h.chooses[2].items == ['C2: 10 numbers', 'D1: 10 numbers']
      and one(cs[1], 6, 16) == 'y = C1, x = D1,  n = 10' and one(cs[1], 45, 46) == 'C1' and notes(cs[1]) == ['Your lists: 10 points.', 'Model tests the terms.']
      and panel(cs[1])[:4] == model_rows(EO, 'Degree 1') and res == 'RegressLab: degree 1, ' + R2T + ' ' + fref(EO['R2'], 4) + ', n = 10; see RG_B and RG_RES',
      ([c.items for c in h.chooses], one(cs[1], 6, 16), panel(cs[1])[:4]))
# ---- new data start as a straight line
h, res, err = run(lambda h: h.press('Plus', 'Plus').tap(*K1).choose(1).choose(1).choose(2).press('Plus', 'Plus').press('Enter').choose(5).choose(2).press('Enter').choose(1), app=APP)
cs = [p for p in h.pages if p.func == 'rgDraw']
check('B19 new data start as a straight line, whatever degree the data before them had: Galileo at degree 3, then the lists C1 on D1 give "A curve: degree 1 (a straight line)"; '
      'at degree 3 again, Load an example, Stack loss, and then Menu, A curve give a straight line of stack loss on air, the first predictor',
      err is None and one(cs[2], 6, 1) == 'A curve: degree 3 (cubic)' and one(cs[3], 6, 1) == 'A curve: degree 1 (a straight line)' and one(cs[3], 6, 16) == 'y = C1, x = D1,  n = 10'
      and one(cs[5], 6, 1) == 'A curve: degree 3 (cubic)' and one(cs[6], 6, 1) == 'Several predictors: 3 in the model' and one(cs[7], 6, 1) == 'A curve: degree 1 (a straight line)'
      and notes(cs[7]) == ['x is the first predictor,', 'air.'] and panel(cs[7])[:4] == model_rows(exact(list(SL.STACKLOSS), [SLX[0]], 1), 'Degree 1'), [one(p, 6, 1) for p in cs])

cols5 = [[float('%.4g' % v) for v in rng2.normal(10 * (k + 1), 3, 12)] for k in range(6)]
y5 = [float('%.4g' % (5 + sum((k + 1) * 0.1 * cols5[k][i] for k in range(5)) + rng2.normal())) for i in range(12)]
APP5 = {'C1': y5, 'C2': cols5[0], 'C3': cols5[1], 'C4': cols5[2], 'C5': cols5[3], 'C6': cols5[4], 'C7': cols5[5], 'D0': [1., 2., 3.]}
h, res, err = run(lambda h: h.press('Enter').choose(2).tap(*K1).choose(1).choose(1).choose(1).choose(1).choose(1).choose(1).choose(1).tap(*K2).press('Enter'), app=APP5)
cs = [p for p in h.pages if p.func == 'rgDraw']
E5p = exact(y5, cols5[:5])
mp5 = page(h, 'Which predictors?')
check('B20 several predictors from the lists: "Predictor 1: which list?" offers the lists of the same length, and from the second on "That is all" too; after the fifth predictor nothing more is asked '
      '(five at most); the fit of C1 on C2 to C6 is the exact one ("y = C1;  predictors C2, C3, C4, C5, C6;  n = 12", "Several predictors: 5 in the model"), and its Model page lists the five',
      err is None and [c.title for c in h.chooses] == ['RegressLab', 'Where are the data?', 'Which list holds y?'] + ['Predictor %d: which list?' % k for k in range(1, 6)]
      and h.chooses[3].items == ['C%d: 12 numbers' % k for k in range(2, 8)] and h.chooses[4].items == ['C%d: 12 numbers' % k for k in range(3, 8)] + ['That is all']
      and h.chooses[7].items == ['C6: 12 numbers', 'C7: 12 numbers', 'That is all'] and one(cs[-1], 6, 16) == 'y = C1;  predictors C2, C3, C4, C5, C6;  n = 12'
      and one(cs[-1], 6, 1) == 'Several predictors: 5 in the model' and panel(cs[-1])[:4] == model_rows(E5p, '5 predictors') and len(mp5) == 1 and [t.text for t in mp5[0].texts if t.x == 26 and (t.y - 46) % 32 == 0] == ['C%d' % k for k in range(2, 7)],
      ([c.items for c in h.chooses][3:], one(cs[-1], 6, 16)))
h, res, err = run(lambda h: h.press('Enter').choose(2).tap(*K1).choose(1).choose(1).choose(1).choose(1).choose(5), app=APP5)
cs = [p for p in h.pages if p.func == 'rgDraw']
check('B21 "That is all" after the second predictor ends the questions: the fit is C1 on C2 and C3, the exact one',
      err is None and one(cs[-1], 6, 16) == 'y = C1;  predictors C2, C3;  n = 12' and panel(cs[-1])[:4] == model_rows(exact(y5, cols5[:2]), '2 predictors'), one(cs[-1], 6, 16))

# ---- B23 the lists' refusals: nothing changes
gal_chart = lambda p: one(p, 6, 1) == 'A curve: degree 1 (a straight line)' and one(p, 6, 16) == "Galileo's ramp (Drake 1978), in punti:  n = 7" and panel(p)[:4] == model_rows(E1, 'Degree 1')
cases = [({'C1': ys}, lambda h: h.tap(*K1).choose(1), ['RegressLab needs two lists of 3 or more numbers in C0-C9 or D0-D9 (DataLoad can put them there). Nothing was changed.']),
         ({'C1': [float(v) for v in range(501)], 'C2': [float(v) ** 0.5 for v in range(501)]}, lambda h: h.tap(*K1).choose(1).choose(1), ['RegressLab takes up to 500 points, and C1 holds 501. Nothing was changed.']),
         ({'C1': ys, 'C2': [1., 2., 3., 4.]}, lambda h: h.tap(*K1).choose(1).choose(1), ['No other list holds 10 numbers, as C1 does. Nothing was changed.']),
         ({'C1': [5.] * 10, 'C2': xs}, lambda h: h.tap(*K1).choose(1).choose(1).choose(1), ['C1 is the same number in every row (or nearly so, for 12 digits), so there is nothing to explain. Nothing was changed.']),
         ({'C1': ys, 'C2': xs}, lambda h: h.tap(*K1).choose(1).choose(0), []),
         ({'C1': ys, 'C2': xs}, lambda h: h.tap(*K1).choose(1).choose(1).choose(0), [])]
outs = []
for app_, sc_, want_ in cases:
    h, res, err = run(sc_, app=app_)
    outs.append((err is None and boxes(h) == want_ and gal_chart([p for p in h.pages if p.func == 'rgDraw'][-1]) and G(h, 'rgN') == 7, boxes(h)))
h, res, err = run(lambda h: h.press('Enter').choose(2).tap(*K1).choose(1).choose(1).choose(1).choose(1), app={'C1': ys, 'C2': xs, 'C3': [2 * v + 1 for v in xs]})
outs.append((err is None and boxes(h) == ['C3 is (nearly) a combination of the predictors before it, so their coefficients cannot be told apart. Nothing was changed.']
             and one([p for p in h.pages if p.func == 'rgDraw'][-1], 6, 16) == "Galileo's ramp (Drake 1978), in punti:  n = 7" and G(h, 'rgN') == 7, boxes(h)))
check('B22 the lists that cannot be used are refused, each with its sentence, and the data stay Galileo\'s: one list only; 501 points; no other list of the same length; a y that is the same number '
      'in every row; and (several predictors) a list that is a combination of the one before it (2x + 1); and Esc at "Which list holds y?" or at "Which list holds x?" changes nothing',
      all(o for o, b in outs), outs)

# ---- B24 a fit through every point, and the refusals of the + key
sq = {'C1': [1., 4., 9., 16., 25., 36.], 'C2': [1., 2., 3., 4., 5., 6.]}
p2 = px_of(lambda h: (S(h, 'rgN', 6.), S(h, 'rgK', 1.), S(h, 'rgY', sq['C1']), S(h, 'rgXM', Matrix([[v] for v in sq['C2']])), S(h, 'rgDeg', 2.), S(h, 'rgView', 2), h.execute('rgFit()')), 2)
h, res, err = run(lambda h: h.tap(*K1).choose(1).choose(1).choose(1).press('Plus').tap(*K4).press('Enter').press('Enter').choose(4).press('Enter').tap(*K2).press('Enter')
                  .tap(*K5).tap(*p2).press('Plus', 'Plus', 'Plus'), app=sq)
cs = [p for p in h.pages if p.func == 'rgDraw']
tl, sh, mc = page(h, 'Both tails')[0], page(h, 'Every number')[0], page(h, 'Which degree?')[0]
pk = [p for p in cs if one(p, 206, 94) == 'Point 2 of 6'][0]
check('B23 a fit through every point (y = x^2 at x = 1 to 6, degree 2): the note "Degree 2 passes through every / point, so nothing is left to test.", R^2 1.0000, adjusted R^2 1.0000 and s 0 set by the logic of the problem; '
      'Tails says "The fit passes through every point, so no error is / left to test with: there is no t and no F."; Every number says "No F: the fit passes through every point."; the Model page says '
      '"passes through every point: nothing to test" for degrees 2 to 4; a point picked has residual 0 and no Cook\'s distance; degree 3 passes through every point too, degree 4 as well, '
      'and degree 5 is refused with "Degree 5 needs at least 7 points, / and there are 6."',
      err is None and notes(cs[2]) == ['Degree 2 passes through every', 'point, so nothing is left to test.'] and panel(cs[2])[1:4] == [(56, 206, R2T + ' 1.0000'), (68, 206, 'adj ' + R2T + ' 1.0000'), (80, 206, 's 0')]
      and one(tl, 12, 30) == 'The fit passes through every point, so no error is' and one(tl, 12, 43) == 'left to test with: there is no t and no F.' and one(sh, 12, 110) == 'No F: the fit passes through every point.'
      and [t.text for t in mc.texts if t.x == 24] == ['x: F(1, 4) = ' + gref(top(exact(sq['C1'], [sq['C2']], 1))[0])] + ['passes through every point: nothing to test'] * 3
      and panel(pk)[4:] == [(94, 206, 'Point 2 of 6'), (106, 206, 'x ' + gref(2)), (118, 206, 'y ' + gref(4)), (130, 206, YH + ' ' + gref(4)), (142, 206, 'residual 0'), (154, 206, 'leverage ' + fref(exact(sq['C1'], [sq['C2']], 2)['lev'][1], 4))]
      and notes(cs[-3]) == ['Degree 3 passes through every', 'point, so nothing is left to test.'] and notes(cs[-2]) == ['Degree 4 passes through every', 'point, so nothing is left to test.']
      and notes(cs[-1]) == ['Degree 5 needs at least 7 points,', 'and there are 6.'], ([notes(p) for p in cs], panel(cs[2]), [t.text for t in mc.texts if t.x == 24], panel(pk)))
few = {'C1': [1., 2., 4., 3., 5., 4.], 'C2': [1., 1., 2., 2., 3., 3.]}
h, res, err = run(lambda h: h.tap(*K1).choose(1).choose(1).choose(1).press('Plus', 'Plus').tap(*K2).tap(100, 99).tap(*K2).press('Enter'), app=few)
cs = [p for p in h.pages if p.func == 'rgDraw']
mc = page(h, 'Which degree?')
check('B24 x with only three different values: degree 2 is fitted, degree 3 is refused with "x has too few different values / for a curve of degree 3.", and the Model page lists degrees 1 to 4 '
      '(6 points), 3 and 4 as "cannot be fitted" because "x has too few different values", where a tap changes nothing',
      err is None and notes(cs[-3]) == ['x has too few different values', 'for a curve of degree 3.'] and one(cs[-3], 6, 1) == 'A curve: degree 2 (quadratic)'
      and [t.text for t in mc[0].texts if t.x == 12 and t.y in (94, 126)] == ['3, cubic:  cannot be fitted', '4, quartic:  cannot be fitted']
      and [t.text for t in mc[0].texts if t.x == 24 and t.y in (106, 138)] == ['x has too few different values'] * 2 and not mc[0].has('5, quintic')
      and one(cs[-1], 6, 1) == 'A curve: degree 2 (quadratic)', ([notes(p) for p in cs], mc[0].lines()[:8] if mc else None))

# ---- the three pages of numbers for the widest models
def want_coefs(E, names, desc, lv=2):
    tc_ = stats.t.isf(LVQ[lv], E['df'])
    w = [(8, 12, 'Coefficients, %s intervals' % LVN[lv]), (28, 12, '%s;  df = %d' % (desc, E['df'])), (220, 12, 'tap or key = back to the chart')]
    for j in range(E['p']):
        y = 46 + 26 * j; b, se = E['b'][j], E['se'][j]
        w += [(y, 12, tname(E, j, names)), (y, 70, 'b ' + gref(b)), (y, 190, 'SE ' + gref(se)), (y + 12, 70, '%s CI: ' % LVN[lv] + ivref(b - tc_ * se, b + tc_ * se, 196))]
    return sorted(w)


def want_tails(E, names):
    w = [(8, 12, 'Both tails of every test'), (28, 12, 'df = (n ' + MINUS + ' p) = %d.  Two-sided p doubles the smaller tail.' % E['df']), (220, 12, 'tap or key = back to the chart')]
    for j in range(E['p']):
        y = 44 + 24 * j; t_ = E['b'][j] / E['se'][j]
        w += [(y, 12, tname(E, j, names)), (y, 76, 't = ' + fref(t_, 3)), (y + 12, 24, 'below ' + pref(stats.t.cdf(t_, E['df']))), (y + 12, 112, 'above ' + pref(stats.t.sf(t_, E['df']))),
              (y + 12, 200, 'two-sided p ' + pref(2 * stats.t.sf(abs(t_), E['df'])))]
    F_, lo_, up_ = ftest(E); y = 44 + 24 * E['p']
    w += [(y, 12, 'All the terms: F(%d, %d) = %s' % (E['p'] - 1, E['df'], gref(F_))), (y + 12, 24, 'below ' + pref(lo_)), (y + 12, 112, 'above ' + pref(up_) + ", the F-test's p")]
    return sorted(w)


def want_show(E, names, desc):
    F_, lo_, up_ = ftest(E); k = E['p'] - 1
    w = [(8, 12, 'Every number'), (28, 12, '%s;  n = %d,  %d terms' % (desc, E['n'], E['p'])), (44, 12, 'Source'), (44, 76, 'df'), (44, 110, 'sum of squares'), (44, 216, 'mean square'),
         (56, 12, 'Model'), (56, 76, str(k)), (56, 110, gref(E['SSR'])), (56, 216, gref(E['SSR'] / k)), (68, 12, 'Error'), (68, 76, fref(E['df'], 0)), (68, 110, gref(E['SSE'])), (68, 216, gref(E['SSE'] / E['df'])),
         (80, 12, 'Total'), (80, 76, fref(E['n'] - 1, 0)), (80, 110, gref(E['SST'])), (98, 12, '%s %s    adj %s %s    s %s' % (R2T, fref(E['R2'], 4), R2T, fref(E['aR2'], 4), gref(E['s']))),
         (110, 12, 'F(%d, %d) = %s:  below %s,  above %s' % (k, E['df'], gref(F_), pref(lo_), pref(up_))), (128, 12, 'The fitted equation:')] + [(y, 12, s_) for y, s_ in equation(E, names)] + [
         (196, 12, 'Home keeps RG_B, the coefficients, and RG_RES.'), (220, 12, 'tap or key = back to the chart')]
    return sorted(w)


def three(h):
    return [sorted((int(t.y), int(t.x), t.text) for t in page(h, title_)[0].texts) for title_ in ('Coefficients', 'Both tails', 'Every number')]


wide = []
h, res, err = run(lambda h: h.press(*(['Plus'] * 4)).tap(*K3).press('Enter').tap(*K4).press('Enter').press('Enter').choose(4).press('Enter'))
E_ = GALE[5]; wide.append(('Galileo\'s quintic (6 terms, df = 1)', err, three(h), [want_coefs(E_, None, 'y = distance, x = height'), want_tails(E_, None), want_show(E_, None, 'y = distance, x = height')], equation(E_)))
h, res, err = run(lambda h: h.press('Enter').choose(5).choose(3).tap(*K2).tap(60, 83).tap(60, 115).tap(60, 147).press('Enter').tap(*K3).press('Enter').tap(*K4).press('Enter').press('Enter').choose(4).press('Enter'))
E_ = exact(list(SC.violent), SCX); wide.append(('state crime with all four predictors', err, three(h), [want_coefs(E_, SCN, 'y = violent'), want_tails(E_, SCN), want_show(E_, SCN, 'y = violent')], equation(E_, SCN)))
h, res, err = run(lambda h: h.press('Enter').choose(2).tap(*K1).choose(1).choose(1).choose(1).choose(1).choose(1).choose(1).choose(1).tap(*K3).press('Enter').tap(*K4).press('Enter').press('Enter').choose(4).press('Enter'), app=APP5)
E_ = E5p; nm5 = ['C%d' % k for k in range(2, 7)]; wide.append(('the five predictors of the lists', err, three(h), [want_coefs(E_, nm5, 'y = C1'), want_tails(E_, nm5), want_show(E_, nm5, 'y = C1')], equation(E_, nm5)))
check('B25 Coefs, Tails and Every number for the widest models, %s: every number the exact fit\'s, the equation laid into lines (%s); the layout checks (D) read these pages too'
      % ('; '.join(w_[0] for w_ in wide), ' | '.join(' / '.join(s_ for y_, s_ in w_[4]) for w_ in wide)),
      all(w_[1] is None and w_[2] == w_[3] for w_ in wide),
      [(w_[0], w_[1], [([g for g in a if g not in b][:3], [x_ for x_ in b if x_ not in a][:3]) for a, b in zip(w_[2], w_[3])]) for w_ in wide])

# ---- B26 the soft keys' strip, the Enter key, Quit
h, res, err = run(lambda h: h.tap(10, 230).choose(0).tap(60, 230).press('Enter').tap(110, 230).press('Enter').tap(170, 230).press('Enter').tap(220, 230).tap(300, 230).choose(0).press('Enter').choose(7))
fn = [p.func for p in h.pages]
check('B26 each sixth of the soft keys\' strip is its key (Data, Model, Coefs, Tails, View, Menu, tapped near their edges), Enter is Menu, Esc at a menu goes back, and Quit (item 7) ends the program with its line',
      err is None and [c.title for c in h.chooses] == ['Where are the data?', 'RegressLab', 'RegressLab'] and page(h, 'Which degree?') and page(h, 'Coefficients') and page(h, 'Both tails')
      and one([p for p in h.pages if p.func == 'rgDraw'][-1], 6, 28) == 'Residuals (up) against height.  Dashed: ' + PM + '2s.' and res.startswith('RegressLab: degree 1')
      and h.chooses[1].items == ['A curve (polynomial)', 'Several predictors', 'Level of the intervals', 'Show every number', 'Load an example', 'Help', 'Quit'], ([c.title for c in h.chooses], fn))

# ---- B27 help
h, res, err = run(lambda h: h.press('Enter').choose(6).press(*(['Enter'] * 5)).tap(100, 100).press('Enter').choose(6).press('Enter', 'Enter', 'Esc'))
hp = page(h, 'RegressLab help')
check('B27 Menu, Help: six pages ("RegressLab help 1/6: What regression does" to "6/6: How the numbers are made"), each with its footer; a key or a tap turns the page, the last goes back to the chart, '
      'and Esc on page 3 goes straight back',
      err is None and [one(p, 12, 8) for p in hp] == ['RegressLab help 1/6: What regression does', 'RegressLab help 2/6: The chart and its keys', 'RegressLab help 3/6: Which terms earn a place',
                                                      'RegressLab help 4/6: Coefficients and tests', 'RegressLab help 5/6: Bands and points', 'RegressLab help 6/6: How the numbers are made',
                                                      'RegressLab help 1/6: What regression does', 'RegressLab help 2/6: The chart and its keys', 'RegressLab help 3/6: Which terms earn a place']
      and [one(p, 12, 220) for p in hp[:6]] == ['%d/6, tap or key = next page, Esc = back' % k for k in range(1, 6)] + ['6/6, tap or key = back to the chart'] and h.pages[-1].func == 'rgDraw',
      [one(p, 12, 8) for p in hp])
RUN_B = RUNS[0]

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)' % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t, px(t, int(f)), w) for t, f, w in rep_ if px(t, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG); _cut = sorted(set(t for t, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)' % (len(titles_), max(titles_, key=len), max(len(t) for t in titles_)),
      not _cut and len(titles_) >= 9 and max(len(t) for t in titles_) <= 31, _cut[:4])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
unk = sorted(set(c_ for t, f, w, x in dist for c_ in unknown_glyphs(t)))
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph used was measured there'
      % (len(dist), RUNS[0]), not over and not off and not unk and len(dist) > 500, (over[:4], off[:4], unk))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs_ = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d), and no menu has more than eight items; no form label is longer than 14 characters (%d labels) and no help line longer than 47 (%d lines, the longest %d); '
      'no form title is longer than 31 (%d different titles on the 2 forms); no sentence in a message box is longer than the 131 characters of TDist3D\'s longest (%d different messages, the longest %d)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), len(labs_), len(helps), max(len(x) for x in helps), len(ititles), len(set(ALLM)), max(len(m_) for m_ in ALLM)),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs_) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t) for t in ititles) <= 31 and len(ititles) == 2
      and max(len(m_) for m_ in ALLM) <= 131, (longi, [l for l in labs_ if len(l) > 14], [x for x in helps if len(x) > 47], sorted(ALLM, key=len)[-1]))
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
