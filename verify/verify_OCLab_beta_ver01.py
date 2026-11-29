#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_OCLab_beta_ver01.py -- checks OCLab beta ver01 (28 Nov 2026), operating characteristic curves and power
curves for a test of a mean (z or t) and for a single sampling plan.

Roger, 28 Nov 2026: "yes lets start working on these extra programs for our advanced section"; and of every screen
that prints a tail area: "report both".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no "1 - CDF",
     and every number that a comment claims (32 nodes, 33 points a curve, six help pages, six slots).
  A  arithmetic against SciPy, statsmodels and brute force: the Gauss-Legendre table against NumPy's; the chi-square
     upper tail; the three areas of the z statistic and of the noncentral t (both forms of the integral); the
     hypergeometric and the binomial tails; the values that HP printed in the HP-65 Stat Pac 2 (programs 28 and 29)
     and the HP-67/97 Stat Pac 1 (program 20); the smallest n for a power (z and t); the smallest sampling plan;
     Student's ten differences; the small helpers.
  B  behaviour: every soft key and key, every form with its Cancel and each of its refusals (nothing changes),
     every menu with its Esc, the drag, the typed marker, the zoom to both ends, the Tails page for each kind of
     test and for plans, the two Find pages with Enter and without, the four examples, the six help pages.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument
     at the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30;
     form labels and help lines; what the program returns inside the Program Catalog's box.

    python3 verify/verify_OCLab_beta_ver01.py            (about two minutes)
    python3 verify/verify_OCLab_beta_ver01.py --sweep    the t areas at EVERY df from 1 to 9,999 (about half an
                                                         hour; its record is verify_OCLab_beta_ver01_sweep_output.txt)
"""
import os, sys, io, re, json, math, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402

PROG = os.path.join('programs', 'OCLab_beta_ver01.txt')          # in candidates/ until round 30 (29 Nov 2026)
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (('   ' + str(detail)[:900]) if (detail != '' and not ok) else ''), flush=True)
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
    """the program loaded and started (ocInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 6000
    h.execute('ocInit()')
    return h


def run(script=None, seed=0):
    """a whole run of OCLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('OCLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if err: ERRS.append(err)
    return h, res, err


ALLC, ALLI, ALLM, ERRS, RUNS = [], [], [], [], [0]
def boxes(h): return [' '.join(m.lines) for m in h.msgboxes]
VY = (103, 127, 151, 175, 199)
def vals(pg): return [t.text for t in pg.texts if t.x in (216, 268) and t.y in VY]
def page_with(h, sub): return [p for p in h.pages if p.has(sub)]
def menus(h): return [list(a[0]) if len(a) == 1 and isinstance(a[0], list) else list(a) for c, a in h.log if c == 'DRAWMENU']


# ---------------------------------------------------------------- references (SciPy)
def z3(d, zc):
    """lower tail, middle, upper tail of a normal statistic with mean d against -zc and +zc; worked out for |d| and
    mirrored, so that the middle is never a difference of two numbers close to 1"""
    a = abs(d)
    lo, up = stats.norm.cdf(-zc - a), stats.norm.cdf(a - zc)
    mid = stats.norm.cdf(zc - a) - lo
    return (up, mid, lo) if d < 0 else (lo, mid, up)


def z_ref(mu, mu0, sd, n, alpha, side):
    d = (mu - mu0) * math.sqrt(n) / sd
    zc = stats.norm.isf(alpha / 2 if side == 1 else alpha)
    return z3(d, zc) + (zc,)


NAN_PTS = [0]


def nct3(tc, nu, d):
    """lower tail, middle, upper tail of a noncentral t with nu df and noncentrality d against -tc and +tc: SciPy's
    nct, and where nct gives no number (it returns nan at some large df, seen at df 999 and 3,999 on 28 Nov 2026) a
    direct integration by QUADPACK of P(Z < ...) over the density of S = sqrt(chi-square / df), which shares no code
    with the program's Gauss-Legendre table"""
    if d == 0:
        lo = stats.t.cdf(-tc, nu); return lo, stats.t.cdf(tc, nu) - lo, stats.t.sf(tc, nu)
    lo, up, cd = stats.nct.cdf(-tc, nu, d), stats.nct.sf(tc, nu, d), stats.nct.cdf(tc, nu, d)
    if lo == lo and up == up and cd == cd:
        return lo, cd - lo, up
    NAN_PTS[0] += 1
    from scipy import integrate
    rn = math.sqrt(nu)
    f = lambda s: stats.chi.pdf(s * rn, nu) * rn
    a, b = max(0.0, 1 - 14 / math.sqrt(2 * nu)), 1 + 14 / math.sqrt(2 * nu)
    q = lambda g: integrate.quad(lambda s: g(s) * f(s), a, b, epsabs=1e-13, epsrel=1e-12, limit=400)[0]
    return (q(lambda s: stats.norm.cdf(-tc * s - d)), q(lambda s: stats.norm.cdf(tc * s - d) - stats.norm.cdf(-tc * s - d)), q(lambda s: stats.norm.cdf(d - tc * s)))


def t_ref(mu, mu0, sd, n, alpha, side):
    d = (mu - mu0) * math.sqrt(n) / sd
    nu = n - 1
    tc = stats.t.isf(alpha / 2 if side == 1 else alpha, nu)
    return nct3(tc, nu, d) + (tc,)


def acc_rej(lo, mid, up, side):
    if side == 1: return mid, lo + up
    if side == 2: return lo + mid, up
    return mid + up, lo


def p4(v):
    """the program's ocP, in Python: four decimals, never 0.0000 or 1.0000 for a chance strictly between 0 and 1"""
    if v == 0: return '0.0000'
    if v == 1: return '1.0000'
    if v < 0.00005: return '< 0.0001'
    if v >= 0.99995: return '> 0.9999'
    return '%.4f' % v


def commas(v, d=0):
    s = '{:,.{}f}'.format(abs(v), d)
    return (MINUS if v < 0 else '') + s


def box_lines(name, res, width=26):
    """what a program returns, as the Program Catalog's box shows it after a run: the name, the line in quotes, wrapped
    by words at 26 characters; the box has five lines (CICatcher on the Virtual Calculator, 15 Nov 2026)"""
    out, cur = [], ''
    for w in ('%s "%s"' % (name, res)).split(' '):
        if cur and len(cur) + 1 + len(w) > width: out.append(cur); cur = w
        else: cur = (cur + ' ' + w) if cur else w
    return out + [cur]


# ================================================================ the full df sweep (its own run)
def sweep():
    h = fresh()
    h.execute('ocGLInit()')
    S(h, 'ocSide', 2.0)
    worst, worst_rel, forms, n_areas, t0 = (0, None), (0, None), {1: 0, 2: 0}, 0, time.time()
    max_b = 0
    for nu in range(1, 10000):
        for tail in (0.0005, 0.025, 0.2):
            S(h, 'ocAl', tail)
            h.execute('ocTPrep(6, %d)' % nu)
            tc = G(h, 'ocTc')[5]
            ref_tc = stats.t.isf(tail, nu)
            f = int(G(h, 'ocFm')[5]); forms[f] += 1
            if f == 2: max_b = max(max_b, nu)
            if abs(tc - ref_tc) > 1e-9 * max(1, ref_tc): worst = (9, ('t crit', nu, tail, tc, ref_tc))
            for d in (0, 0.7, 2, 4, 8, -3):
                h.execute('ocTArea(6, %d, %r)' % (nu, d)); n_areas += 1
                got = (G(h, 'ocLo'), G(h, 'ocMi'), G(h, 'ocUp'))
                ref = nct3(tc, nu, d)
                for nm, a, b in zip(('lower', 'middle', 'upper'), got, ref):
                    e = abs(a - b)
                    if e > worst[0]: worst = (e, (nm, nu, tail, d, a, b))
                    if b > 1e-6 and e / b > worst_rel[0]: worst_rel = (e / b, (nm, nu, tail, d, a, b))
        del h.screens[:]; del h.log[:]
        if nu % 1000 == 0:
            print('  df to %5d: %7d areas, worst absolute error so far %.2e, %.0f s' % (nu, n_areas, worst[0], time.time() - t0), flush=True)
    print('SWEEP: every df from 1 to 9,999, tail areas 0.0005, 0.025 and 0.2, noncentrality 0, 0.7, 2, 4, 8 and -3: %d areas (three for each)' % n_areas)
    print('  form 1 (over S) used %d times, form 2 (over Z) %d times; the largest df that took form 2 was %d' % (forms[1], forms[2], max_b))
    print('  worst absolute error against SciPy nct: %.2e at %s' % worst)
    print('  SciPy nct gave no number at %d of the points; there the reference is a direct integration by QUADPACK' % NAN_PTS[0])
    print('  worst relative error where the area is above 1e-6: %.2e at %s' % worst_rel)
    ok = worst[0] < 2e-9 and max_b <= 10
    print('SWEEP ' + ('PASS' if ok else 'FAIL') + ': every area within 2e-9 of SciPy, and form 2 only at df of 10 or fewer')
    sys.exit(0 if ok else 1)


if '--sweep' in sys.argv:
    sweep()

OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries, and the header names OCLab beta ver01 and its date',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// OCLAB - beta ver01' in SRC and '// beta ver01 (28 Nov 2026): first version' in SRC)
m = re.search(r'EXPORT OCLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of OCLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 8 and all(re.fullmatch(r'(\{[A-Za-z]+,\[0\]\},?)+', f) for f in fields), fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF|oc[A-Za-z]+\()', code)
ones = sorted(set(re.findall(r'\b1 - (?:[0-9.]+E-?[0-9]+|[A-Za-z0-9]+)', code)))
check('S6 no upper tail is worked out as 1 minus a lower tail: no "1 - <CDF>" anywhere; the only "1 - x" in the code are %s (a fraction of good items, the 12-digit ceiling, the chart turned over, a square)' % ones,
      not bad and set(ones) <= {'1 - evX', '1 - fpA', '1 - fpC', '1 - 1E-12', '1 - ocPw', '1 - glX'}, (bad, ones))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
check('S7 only OCLab() and the list OC_PA are EXPORTed; the other %d routines all begin with oc, none is spelled like the program\'s own name or like a built-in when case is ignored' % len(heads),
      exports == ['OC_PA', 'OCLab'] and all(n.startswith('oc') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'oclab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b], (exports, [n for n in heads if n.lower() in names_b]))
help_pages = re.findall(r'ocPage\("OCLab help (\d)/(\d): ([^"]+)"', SRC)
check('S8 the numbers that the comments claim: 32 nodes (the lists are filled 1 to 32 and mirrored at 33 - i from 16 roots), 33 points a curve (5 x 33 = 165), '
      '6 slots of 32 (192), and six help pages numbered 1/6 to 6/6',
      SRC.count('MAKELIST(0, glI, 1, 32, 1)') == 2 and 'FOR glI FROM 1 TO 16 DO' in SRC and 'ocGX(33 - glI) := glX;' in SRC
      and SRC.count('MAKELIST(0, ivI, 1, 165, 1)') == 3 and 'FOR buI FROM 0 TO 32 DO' in SRC and SRC.count('MAKELIST(0, ivI, 1, 192, 1)') == 2
      and SRC.count('MAKELIST(0, ivI, 1, 6, 1)') == 2 and [(a, b) for a, b, c in help_pages] == [(str(i), '6') for i in range(1, 7)], help_pages)
check('S9 every MSGBOX that refuses a typed value says that nothing was changed (or worked out, or moved, or drawn), in the same sentence',
      all(re.search(r'nothing was changed|was worked out|was not moved|was not drawn|keeps both risks', mm) for mm in re.findall(r'MSGBOX\((.*?)\);', SRC)),
      [mm[:80] for mm in re.findall(r'MSGBOX\((.*?)\);', SRC) if not re.search(r'nothing was changed|was worked out|was not moved|was not drawn|keeps both risks', mm)])

sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as kitprog  # noqa: E402
import zipfile  # noqa: E402
_chk = zipfile.ZipFile(os.path.join('verify', 'round30', 'checked', 'OCLab_beta_ver01_checked.zip')).read('OCLab_beta_ver01.hpprgm')
_text, _, _start, _end = kitprog.read(_chk)
check('S10 the checked file in its zip, verify/round30/checked/OCLab_beta_ver01_checked.zip (beside the source in candidates/ until round 30; OCLab_beta_ver01.hpprgm, %s bytes), holds this source character for character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
      kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))

# ================================================================ A. arithmetic
print('=== A. arithmetic against SciPy')
h = fresh()
h.execute('ocGLInit()')
gx, gw = np.polynomial.legendre.leggauss(32)
ex, ew = max(abs(a - b) for a, b in zip(G(h, 'ocGX'), gx)), max(abs(a - b) for a, b in zip(G(h, 'ocGW'), gw))
check('A1 the 32 Gauss-Legendre nodes and weights that ocGLInit works out are NumPy\'s (largest differences %.1e and %.1e)' % (ex, ew), ex < 1e-13 and ew < 1e-13)
S(h, 'ocAU', 180 / math.pi * (math.pi / 180))     # (the harness has no angle setting: the factor is 1)
worst = 0
for nu in range(1, 11):
    for x in (1e-9, 0.01, 0.5, 1, 3, 7.5, 20, 60, 200, 900, 1399):
        got = h.execute('ocQChi(%d, %r)' % (nu, x)); ref = stats.chi2.sf(x, nu)
        worst = max(worst, abs(got - ref) / ref if ref > 0 else abs(got))
edge = (h.execute('ocQChi(3, 0)'), h.execute('ocQChi(4, -2)'), h.execute('ocQChi(5, 1500)'))
check('A2 the chi-square upper tail as a sum of positive terms (ocQChi), df 1 to 10, x from 1e-9 to 1,399: largest relative error %.1e against chi2.sf; 1 at x <= 0 and 0 past 1,400 (where it is below 1e-290)' % worst,
      worst < 1e-11 and edge == (1.0, 1.0, 0.0) and stats.chi2.sf(1400, 10) < 1e-290, (worst, edge))
worst = 0
for d in (0, 0.3, 1, 1.96, 2.5, 4, 7, 12, 40, -0.3, -2, -9):
    for zc in (float(stats.norm.isf(0.0005)), 1.959964, 1.644854, float(stats.norm.isf(0.2))):
        h.execute('ocZArea(%r, %r)' % (d, zc))
        for a, b in zip((G(h, 'ocLo'), G(h, 'ocMi'), G(h, 'ocUp')), z3(d, zc)):
            worst = max(worst, abs(a - b) / b if b > 1e-290 else abs(a - b))
check('A3 the three areas of the z statistic (ocZArea), 12 noncentralities and 4 critical values: largest RELATIVE error %.1e, down to areas of 1e-290 (lower tails only, so the smallest tail keeps its digits; the harness\'s NORMALD_CDF is SciPy\'s own, so this checks the three formulas and the mirror image, not the Prime\'s normal curve, whose values were read on the Virtual Calculator)' % worst, worst < 1e-9, worst)

# the noncentral t: a reduced grid here (every df to 60, then a ladder); --sweep does every df to 9,999
S(h, 'ocSide', 2.0)
worst, wrel, formB, sums = (0, None), (0, None), set(), 0
DFS = list(range(1, 61)) + [75, 99, 120, 150, 200, 299, 400, 499, 750, 999, 1500, 2500, 4999, 7500, 9999]
for nu in DFS:
    for tail in (0.0005, 0.001, 0.005, 0.025, 0.05, 0.1, 0.2):
        S(h, 'ocAl', tail)
        h.execute('ocTPrep(6, %d)' % nu)
        tc = G(h, 'ocTc')[5]
        if G(h, 'ocFm')[5] == 2: formB.add(nu)
        if abs(tc - stats.t.isf(tail, nu)) > 1e-9 * tc: worst = (9, ('t crit', nu, tail))
        for d in (0, 0.1, 0.5, 1, 2, 3, 4, 6, 8, 12, 20, 37, -1, -3, -7):
            h.execute('ocTArea(6, %d, %r)' % (nu, d))
            got = (G(h, 'ocLo'), G(h, 'ocMi'), G(h, 'ocUp'))
            sums = max(sums, abs(sum(got) - 1))
            for nm, a, b in zip(('lower', 'middle', 'upper'), got, nct3(tc, nu, d)):
                e = abs(a - b)
                if e > worst[0]: worst = (e, (nm, nu, tail, d, a, b))
                if b > 1e-6 and e / b > wrel[0]: wrel = (e / b, (nm, nu, tail, d, a, b))
    del h.screens[:]; del h.log[:]
check('A4 the three areas of the noncentral t (ocTPrep, ocTArea) against SciPy nct at %d df (every df from 1 to 60, then a ladder to 9,999), 7 tail areas from 0.0005 to 0.2 and 15 noncentralities from -7 to 37: '
      'largest absolute error %.1e, largest relative error %.1e where the area is above 1e-6; the three areas add up to 1 within %.1e; the second form of the integral was used at df %s and nowhere else '
      '(the sweep of every df to 9,999 is a run of its own: --sweep); SciPy\'s nct gave no number at %d of these points, where the reference is a direct integration by QUADPACK' % (len(DFS), worst[0], wrel[0], sums, sorted(formB), NAN_PTS[0]),
      worst[0] < 2e-9 and wrel[0] < 1e-6 and sums < 1e-9 and formB == set(range(1, 11)), (worst, wrel, sorted(formB)))
neg = []
for nu, d in ((4, 2.5), (30, 1.2), (3, 0.4)):
    S(h, 'ocAl', 0.025); h.execute('ocTPrep(6, %d)' % nu)
    h.execute('ocTArea(6, %d, %r)' % (nu, d)); a = (G(h, 'ocLo'), G(h, 'ocMi'), G(h, 'ocUp'))
    h.execute('ocTArea(6, %d, %r)' % (nu, -d)); b = (G(h, 'ocLo'), G(h, 'ocMi'), G(h, 'ocUp'))
    neg.append(a[0] == b[2] and a[1] == b[1] and a[2] == b[0])
check('A4b a negative noncentrality gives the mirror image of the positive one, digit for digit (both forms)', all(neg), neg)

# the hypergeometric, against scipy.stats.hypergeom
rs = np.random.RandomState(20261128)
worst, wsmall, cases = (0, None), (0, None), 0
for i in range(600):
    N = int(rs.choice([2, 5, 20, 50, 200, 1000, 5000, 100000, 1000000]))
    n = int(rs.randint(1, min(N, 2000) + 1)); M = int(rs.randint(0, N + 1)); c = int(rs.randint(0, n))
    h.execute('ocHyp(%d, %d, %d, %d)' % (N, M, n, c)); cases += 1
    a, r = G(h, 'ocLo'), G(h, 'ocUp')
    ra, rr = stats.hypergeom.cdf(c, N, M, n), stats.hypergeom.sf(c, N, M, n)
    for nm, x, y in (('accept', a, ra), ('reject', r, rr)):
        e = abs(x - y)
        if 0 < y < 1 and e > worst[0]: worst = (e, (nm, N, M, n, c, x, y))
        if 1e-250 < y < 1e-3 and e / y > wsmall[0]: wsmall = (e / y, (nm, N, M, n, c, x, y))
exact = []
for N, M, n, c, want in ((200, 0, 20, 0, (1.0, 0.0)), (200, 3, 20, 3, (1.0, 0.0)), (10, 9, 5, 3, (0.0, 1.0)), (50, 50, 10, 9, (0.0, 1.0)), (7, 2, 7, 1, (0.0, 1.0)), (7, 2, 7, 2, (1.0, 0.0))):
    h.execute('ocHyp(%d, %d, %d, %d)' % (N, M, n, c)); exact.append((G(h, 'ocLo'), G(h, 'ocUp')) == want)
h.execute('ocHyp(1000, 900, 1000, 100)'); tiny = (G(h, 'ocLo'), G(h, 'ocUp'))
h.execute('ocHyp(100000, 50000, 2000, 5)'); tiny2 = (G(h, 'ocLo'), G(h, 'ocUp'), stats.hypergeom.logcdf(5, 100000, 50000, 2000) / math.log(10))
check('A5 one lot (ocHyp), %d random lots of 2 to 1,000,000 items with samples up to 2,000: largest absolute error %.1e against hypergeom.cdf and .sf, and largest RELATIVE error %.1e on tails from 1e-250 to 0.001 '
      '(both tails are sums of positive terms); 0 and 1 exactly where logic gives them (%d cases); a chance too small for any term to be held (true value 10^%.0f) is kept above 0 and prints as "< 0.0001"'
      % (cases, worst[0], wsmall[0], len(exact), tiny2[2]),
      worst[0] < 1e-11 and wsmall[0] < 1e-9 and all(exact) and tiny == (0.0, 1.0) and 0 < tiny2[0] < 1e-250 and tiny2[1] == 1 - 1e-12 and p4(tiny2[0]) == '< 0.0001' and tiny2[2] < -300,
      (worst, wsmall, exact, tiny, tiny2))

# ocEval in a sampling plan: the binomial and the lot
S(h, 'ocMode', 2.0); S(h, 'ocLot', 0.0); S(h, 'ocPn', [50.0, 200.0, 2000.0]); S(h, 'ocPc', [2.0, 1.0, 37.0])
worst, wsm = 0, 0
for k, (n, c) in enumerate(((50, 2), (200, 1), (2000, 37)), 1):
    for p in (1e-6, 0.001, 0.01, 0.02, 0.05, 0.11, 0.3, 0.5, 0.77, 0.999):
        h.execute('ocEval(%d, %r)' % (k, p))
        a, r = G(h, 'ocAc'), G(h, 'ocRj'); ra, rr = stats.binom.cdf(c, n, p), stats.binom.sf(c, n, p)
        for x, y in ((a, ra), (r, rr)):
            if y > 1e-290:
                if y < 1e-3: wsm = max(wsm, abs(x - y) / y)
                elif y < 1 - 1e-11: worst = max(worst, abs(x - y))
h.execute('ocEval(1, 0)'); e0 = (G(h, 'ocAc'), G(h, 'ocRj'), G(h, 'ocMi'))
h.execute('ocEval(1, 1)'); e1 = (G(h, 'ocAc'), G(h, 'ocRj'))
check('A6 an endless process (ocEval, BINOMIAL_CDF both ways): 3 plans at 10 fractions from 1e-6 to 0.999, largest absolute error %.1e and largest relative error on a tail below 0.001 %.1e (the rejecting tail is the lower tail '
      'of the good items); at p = 0 the chance of accepting is exactly 1 and of rejecting exactly 0, and at p = 1 the other way round' % (worst, wsm),
      worst < 1e-12 and wsm < 1e-8 and e0 == (1.0, 0.0, 0.0) and e1 == (0.0, 1.0), (worst, wsm, e0, e1))

# HP's own printed values
S(h, 'ocLot', 200.0); S(h, 'ocPn', [20.0]); S(h, 'ocPc', [0.0])
hpA = [(0, '1.00'), (0.02, '0.65'), (0.04, '0.42'), (0.06, '0.27'), (0.08, '0.17'), (0.1, '0.11'), (0.12, '0.07'), (0.14, '0.04')]
gotA = []
for p, want in hpA:
    h.execute('ocEval(1, %r)' % p); gotA.append(('%.2f' % G(h, 'ocAc'), G(h, 'ocXu') * 200, G(h, 'ocAc'), stats.hypergeom.cdf(0, 200, round(200 * p), 20)))
check('A7 HP-65 Stat Pac 2, program 28 (Type A; the same example is in the HP-67/97 Stat Pac 1, program 20): N = 200, n = 20, c = 0 at p = 0, .02, ... .14 gives %s, the eight values that the manual prints '
      '(1.00, 0.65, 0.42, 0.27, 0.17, 0.11, 0.07, 0.04), with M = N p whole items in the lot' % [g[0] for g in gotA],
      [g[0] for g in gotA] == [w for p, w in hpA] and all(abs(g[1] - round(g[1])) < 1e-9 and abs(g[2] - g[3]) < 1e-12 for g in gotA), gotA)
S(h, 'ocLot', 0.0); S(h, 'ocPn', [200.0]); S(h, 'ocPc', [1.0])
hpB = [(0, '1.00'), (0.01, '0.40'), (0.02, '0.09'), (0.03, '0.02'), (0.04, '0.0027')]
gotB = []
for p, want in hpB:
    h.execute('ocEval(1, %r)' % p); gotB.append(('%.*f' % (len(want) - 2, G(h, 'ocAc'))))
check('A8 HP-65 Stat Pac 2, program 29 (Type B): n = 200, c = 1 at p = 0, .01, .02, .03, .04 gives %s, the five values that the manual prints (1.00, 0.40, 0.09, 0.02, 0.0027)' % gotB, gotB == [w for p, w in hpB], gotB)

# ocEval in a test of a mean: z and t, three kinds of alternative
worst, wt, nchk = 0, 0, 0
for kn in (1, 0):
    for side in (1, 2, 3):
        for alpha in (0.001, 0.05, 0.2):
            hh = fresh()
            S(hh, 'ocM0', 100.0); S(hh, 'ocSD', 15.0); S(hh, 'ocKn', float(kn)); S(hh, 'ocAl', alpha); S(hh, 'ocSide', float(side))
            S(hh, 'ocNs', [2.0, 5.0, 16.0, 100.0, 10000.0])
            hh.execute('ocPrep()')
            for k, n in enumerate((2, 5, 16, 100, 10000), 1):
                for mu in (100, 100.4, 103, 110, 140, 99.2, 91, 60):
                    hh.execute('ocEval(%d, %r)' % (k, mu)); nchk += 1
                    lo, mid, up, crit = (z_ref if kn else t_ref)(mu, 100, 15, n, alpha, side)
                    a, r = acc_rej(lo, mid, up, side)
                    e = max(abs(G(hh, 'ocAc') - a), abs(G(hh, 'ocRj') - r), abs(G(hh, 'ocLo') - lo), abs(G(hh, 'ocMi') - mid), abs(G(hh, 'ocUp') - up))
                    if kn: worst = max(worst, e)
                    else: wt = max(wt, e)
check('A9 a test of a mean (ocPrep, ocEval): z and t, the three alternatives, alpha 0.001, 0.05 and 0.2, n = 2, 5, 16, 100 and 10,000, eight true means on both sides of 100: %d points; the chance of not rejecting, '
      'the chance of rejecting and the three areas are SciPy\'s within %.1e (z) and %.1e (t, noncentral t)' % (nchk, worst, wt), worst < 1e-12 and wt < 2e-9, (worst, wt))

# Find n: the smallest n whose power reaches the target
def pow_ref(n, d, alpha, side, kn):
    e = d * math.sqrt(n)
    if kn:
        zc = stats.norm.isf(alpha / 2 if side == 1 else alpha)
        return stats.norm.sf(zc - e) + (stats.norm.cdf(-zc - e) if side == 1 else 0)
    tc = stats.t.isf(alpha / 2 if side == 1 else alpha, n - 1)
    lo, mid, up = nct3(tc, n - 1, e)
    return up + (lo if side == 1 else 0)


def beta_ref(n, d, alpha, side, kn):
    """the chance of NOT rejecting, as its own sum (never 1 - power)"""
    e = d * math.sqrt(n)
    if kn:
        lo, mid, up = z3(e, stats.norm.isf(alpha / 2 if side == 1 else alpha))
    else:
        lo, mid, up = nct3(stats.t.isf(alpha / 2 if side == 1 else alpha, n - 1), n - 1, e)
    return mid if side == 1 else lo + mid


def brute_n(d, P, alpha, side, kn):
    if pow_ref(10000, d, alpha, side, kn) < P: return 0
    lo, hi = 2, 10000
    if pow_ref(2, d, alpha, side, kn) >= P: return 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pow_ref(mid, d, alpha, side, kn) >= P: hi = mid
        else: lo = mid
    return hi


from statsmodels.stats.power import TTestPower  # noqa: E402
badn, nfind, sm_bad, nsm = [], 0, [], 0
for side in (1, 2):
    for alpha in (0.01, 0.05, 0.2):
        hh = fresh(); hh.execute('ocGLInit()')
        S(hh, 'ocSide', float(side)); S(hh, 'ocAl', alpha); hh.execute('ocPrep()')
        for d in (0.02, 0.05, 0.1, 0.25, 0.4, 0.8, 1.5, 3.0, 9.0):
            for P in (0.5, 0.8, 0.95, 0.999):
                zc = G(hh, 'ocZc')
                guess = min(10000, math.ceil(((zc + stats.norm.ppf(P)) / d) ** 2))
                nz = int(hh.execute('ocSolveN(%r, %r, 1, %d)' % (d, P, guess)))
                nt = int(hh.execute('ocSolveN(%r, %r, 0, %d)' % (d, P, nz if nz else 10000)))
                rz, rt = brute_n(d, P, alpha, side, 1), brute_n(d, P, alpha, side, 0)
                nfind += 2
                if (nz, nt) != (rz, rt): badn.append((side, alpha, d, P, nz, rz, nt, rt))
                if rt > 2 and rt < 10000:
                    # statsmodels' own power at the n found and at one fewer (its solve_power is not used: it came
                    # back with 6.1 for d = 3, alpha 0.01, power 0.999, where the answer is 8, because SciPy's nct
                    # gives no number at n = 6 and at n = 8, and its root finder then loses its way; 28 Nov 2026)
                    alt = 'two-sided' if side == 1 else 'larger'
                    pa = TTestPower().power(effect_size=d, nobs=rt, alpha=alpha, alternative=alt)
                    pb = TTestPower().power(effect_size=d, nobs=rt - 1, alpha=alpha, alternative=alt)
                    if pa == pa and pb == pb:
                        nsm += 1
                        if not (pa >= P - 1e-9 and pb < P + 1e-9): sm_bad.append((side, alpha, d, P, rt, pa, pb))
        del hh.screens[:]
check('A10 the smallest n for a wanted power (ocSolveN): %d searches (two-sided and one-sided, alpha 0.01, 0.05, 0.2, nine effect sizes from 0.02 to 9, four powers from 0.5 to 0.999) give the n that a search of SciPy\'s '
      'normal and noncentral t gives, for the z-test and for the t-test, and 0 where even 10,000 is too few; statsmodels\' TTestPower.power says the same in the %d searches where it gives a number at the n found and at one fewer (the power reaches the target at n and not at n - 1)' % (nfind, nsm),
      not badn and not sm_bad and nsm >= 100, (badn[:4], sm_bad[:4], nsm))

# Student's ten differences
dd = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4]
check('A11 Student\'s ten differences (the comment in ocExample): mean %.2f, s = %.2f, and t = %.2f with 9 df' % (np.mean(dd), np.std(dd, ddof=1), np.mean(dd) / (np.std(dd, ddof=1) / math.sqrt(10))),
      '%.2f' % np.mean(dd) == '1.58' and '%.2f' % np.std(dd, ddof=1) == '1.23' and 'ocM0 := 0; ocSD := 1.23; ocKn := 0' in SRC and 'ocSetMk(1.58);' in SRC)

# the small helpers
h = fresh()
hc = [h.execute('ocCm("%s")' % s) for s in ('999', '1000', '1234567.25', '0.123456', '12345.6789', 'n = 10000, c = 1999')]
hf = [h.execute('ocF(%r, %d)' % a) for a in ((1234.5678, 2), (0.00001234, 4), (10000, 0), (-2500.5, 1), (0.5, 3))]
ht = [h.execute('ocT(%r)' % a) for a in (100, 0.05, 1.23, -10000, 0.0001, 1234.5678912, 98.60, 0.2)]
hp = [h.execute('ocP(%r)' % a) for a in (0, 1, 1e-300, 0.00004999, 0.00005, 0.4840, 0.99994, 0.99995, 1 - 1e-12, 0.5)]
check('A12 the helpers: commas %s; fixed decimals %s; "as typed" %s; probabilities %s' % (hc, hf, ht, hp),
      hc == ['999', '1,000', '1,234,567.25', '0.123456', '12,345.6789', 'n = 10,000, c = 1,999']
      and hf == ['1,234.57', '0.0000', '10,000', MINUS + '2,500.5', '0.500']
      and ht == ['100', '0.05', '1.23', MINUS + '10,000', '0.0001', '1,234.567891', '98.6', '0.2']
      and hp == ['0.0000', '1.0000', '< 0.0001', '< 0.0001', '0.0001', '0.4840', '0.9999', '> 0.9999', '> 0.9999', '0.5000'], (hc, hf, ht, hp))
nice = [h.execute('ocNice(%r)' % v) for v in (0.0013, 0.02, 0.04, 0.5, 1, 3.2, 7, 16, 20, 1000, 99999)]
nicew = [h.execute('ocNiceW(%r)' % v) for v in (37.2, 1, 1.2, 0.019, 240, 7.1, 9.5, 0.062)]
step = [(h.execute('ocStep(%r, 1)' % v), h.execute('ocStep(%r, -1)' % v)) for v in (1, 2, 5, 40, 0.05, 0.002, 1000)]
check('A13 the ladders: ocNice %s; ocNiceW %s; ocStep up and down %s' % (nice, nicew, step),
      np.allclose(nice, [0.002, 0.02, 0.05, 0.5, 1, 5, 10, 20, 20, 1000, 100000], rtol=1e-12)
      and np.allclose(nicew, [40, 1, 1.5, 0.02, 250, 8, 10, 0.08], rtol=1e-12)
      and np.allclose(step, [(2, 0.5), (5, 1), (10, 2), (50, 20), (0.1, 0.02), (0.005, 0.001), (2000, 500)], rtol=1e-12), (nice, nicew, step))
nw = [(s, h.execute('ocNW("%s")' % s), px(s)) for s in ('0', '100', '10,000', '0.05', MINUS + '2.5', '1,234.5678', MINUS + '9,999.123456')]
check('A14 ocNW, the width that centers a tick\'s label, is the measured width of the number in font 1 (digits, periods, commas and the minus sign): %s' % [(s, int(a)) for s, a, b in nw], all(a == b for s, a, b in nw), nw)

# ================================================================ B. behaviour
print('=== B. behaviour')
# ---- B1 the start, the chart, the end
h, res, err = run()
wel, chart = h.pages[0], h.pages[-1]
ns = (4, 9, 16, 25, 36)
ref = [acc_rej(*z_ref(110, 100, 15, n, 0.05, 1)[:3], 1) for n in ns]
rows = [(t.text, t.y) for t in chart.texts if t.x in (216, 268) and t.y in VY]
check('B1 OCLab() opens on its page ("OCLab", "beta ver01", "Any key or tap to begin"), a key shows the chart, and Esc ends the program with no error and nothing left unused',
      err is None and wel.has('OCLab') and wel.find('beta ver01') is not None and wel.has('Any key or tap to begin') and h.leftover() == ([], [], []) and not h.warnings, (err, h.warnings, h.leftover()))
check('B2 the first chart: "OC curves: two-sided z-test", "H₀: μ = 100, σ = 15, α = 0.05", five curves n = 4, 9, 16, 25, 36, the window 60 to 140, the marker at μ = 110.0, and the soft keys Setup, Sizes, Power, Tails, Find n, Menu',
      chart.has('OC curves: two-sided z-test') and chart.has('H₀: μ = 100, σ = 15, α = 0.05') and [t.text for t in chart.texts if t.x == 216 and t.font == 1 and t.text.startswith('n = ')] == ['n = %d' % n for n in ns]
      and (G(h, 'ocX0'), G(h, 'ocX1'), G(h, 'ocMk')) == (60.0, 140.0, 110.0) and chart.has('μ = 110.0') and menus(h)[-1] == ['Setup', 'Sizes', 'Power', 'Tails', 'Find n', 'Menu'],
      (chart.lines()[:8], menus(h)[-1:], G(h, 'ocX0'), G(h, 'ocX1'), G(h, 'ocMk')))
want_rows = []
for i, (a, r) in enumerate(ref): want_rows += [(p4(a), 103 + 24 * i), (p4(r), 103 + 24 * i)]
check('B3 beside each curve the chance of not rejecting and the chance of rejecting at the marker, side by side, are SciPy\'s to four decimals (%s), and the list OC_PA holds the five chances of not rejecting' % [p4(a) + ' / ' + p4(r) for a, r in ref],
      rows == want_rows and np.allclose(G(h, 'OC_PA'), [a for a, r in ref], atol=1e-12), (rows, G(h, 'OC_PA')))
bl = box_lines('OCLab_beta_ver01', res)
check('B4 the line that OCLab returns, %r (%d characters), fits the five lines of the Program Catalog\'s box (%d lines at 26 characters, under the name OCLab_beta_ver01; four lines were seen on the Virtual Calculator)' % (res, len(res), len(bl)),
      res == 'OCLab: two-sided z-test, 5 curves; the chance of each at the marker is in OC_PA' and len(bl) <= 5, bl)
cy = G(h, 'ocCY'); cx = G(h, 'ocCX')
dev = max(abs(cy[(k * 33) + i] - acc_rej(*z_ref(cx[(k * 33) + i], 100, 15, n, 0.05, 1)[:3], 1)[0]) for k, n in enumerate(ns) for i in range(33))
sym = all(cy[k * 33 + i] == cy[k * 33 + 32 - i] for k in range(5) for i in range(33))
check('B5 the 5 x 33 points kept for the curves are SciPy\'s chances of not rejecting at 33 true means from 60 to 140 (largest difference %.1e), and a two-sided curve is the same on both sides of 100' % dev,
      dev < 1e-12 and sym and np.allclose(cx[:33], np.linspace(60, 140, 33)))

# ---- B6 the keys and the soft keys
h, res, err = run(lambda h: h.press('Right', 'Right', 'Left').tap(*K3).tap(*K3))
titles = [p.texts[0].text for p in h.pages[1:]]
mks = [next(t.text for t in p.texts if t.x == 206 and t.text.startswith('μ')) for p in h.pages[1:]]
check('B6 Right, Right, Left move the marker by one step of 2 (110, 112, 114, 112); soft key 3 turns the chart over to "Power curves: two-sided z-test" with the key now reading "OC", and back',
      err is None and mks[:4] == ['μ = 110.0', 'μ = 112.0', 'μ = 114.0', 'μ = 112.0'] and titles[4] == 'Power curves: two-sided z-test' and titles[5] == 'OC curves: two-sided z-test'
      and [m[2] for m in menus(h)[3:6]] == ['Power', 'OC', 'Power'] and h.pages[5].has('Up: power = P(reject H₀).  Across: the true mean μ'), (mks, titles, [m[2] for m in menus(h)]))
h, res, err = run(lambda h: h.tap(*K3))
pw = h.pages[-1]
dots = [s.args for s in pw.shapes if s.cmd == 'RECT_P' and len(s.args) == 5 and s.args[2] - s.args[0] == 4 and s.args[3] - s.args[1] == 4]
ypow = [int(172 - r * (172 - 46) + 0.5) for a, r in ref]
check('B7 turned over, each curve\'s dot at the marker stands at the height of its power (pixel rows %s for powers %s), and the numbers beside the curves stay "not rej." then "reject"' % (ypow, ['%.4f' % r for a, r in ref]),
      [int(d[1] + 2) for d in dots] == ypow and pw.has('not rej.') and [(t.text, t.y) for t in pw.texts if t.x in (216, 268) and t.y in VY] == want_rows, (dots, ypow))

# ---- B8 zoom to both ends
h, res, err = run(lambda h: h.press(*(['Plus'] * 22)))
narrow = [G(h, 'ocW'), [p.find('The chart cannot go') is not None for p in h.pages[-3:]], h.pages[-1].find('any narrower than this.') is not None]
check('B8 the + key narrows the chart down the 1-2-5 ladder from 40 to 0.00001 (20 presses) and then stops, with the note "The chart cannot go any narrower than this." and the chart unchanged',
      err is None and abs(narrow[0] - 1e-5) < 1e-18 and narrow[1] == [False, True, True] and narrow[2], narrow)
mkt = [t for t in h.pages[-1].texts if t.x == 206 and t.text.startswith('μ')][0]
check('B8b at that width the marker reads %r in font %d, %d pixels wide: inside the 112 pixels beside the chart' % (mkt.text, mkt.font, px(mkt.text, mkt.font)), px(mkt.text, mkt.font) <= 112 and mkt.font == 1, mkt)
h, res, err = run(lambda h: h.press(*(['Minus'] * 13)))
check('B9 the - key widens the chart from 40 to 100,000 (11 presses) and then stops, with the note "The chart cannot go any wider than this."',
      err is None and G(h, 'ocW') == 100000 and h.pages[-1].has('any wider than this.') and not h.pages[-3].has('The chart cannot go'), G(h, 'ocW'))

# ---- B10 the finger
h, res, err = run(lambda h: h.drag([(100, 100), (120, 100), (150, 101)]).tap(60, 90))
mks = [next(t.text for t in p.texts if t.x == 206 and t.text.startswith('μ')) for p in h.pages[1:]]
mks = [m_ for i_, m_ in enumerate(mks) if i_ == 0 or m_ != mks[i_ - 1]]       # the frame after the finger lifts repeats the last one
xv = lambda x_: round(60 + (x_ - 34) / 166 * 80, 1)
check('B10 a finger on the chart: the marker goes to the finger and follows it (%s for pixels 100, 120, 150), and a tap at pixel 60 moves it to %s' % ([xv(100), xv(120), xv(150)], xv(60)),
      err is None and mks[1:5] == ['μ = %.1f' % xv(v) for v in (100, 120, 150, 60)], mks)
h, res, err = run(lambda h: h.tap(250, 120).answer({'tmV': 105}).tap(250, 60).answer(CANCEL).tap(250, 150).answer({'tmV': 200}).tap(100, 10).tap(10, 200))
inp = h.inputs
check('B11 a tap on the numbers at the right opens the form "The marker" ("True mean μ:"); 105 moves the marker; Cancel moves nothing; 200 is refused with the chart\'s range in the sentence (%r) and moves nothing; a tap above or below the chart does nothing'
      % (boxes(h)[0] if boxes(h) else None),
      err is None and len(inp) == 3 and inp[0].title == 'The marker' and inp[0].labels == ['True mean μ:'] and G(h, 'ocMk') == 105.0 and len(boxes(h)) == 1
      and boxes(h)[0] == 'The chart runs from 60.0 to 140.0, so the marker was not moved.  The − key makes the chart wider.' and h.leftover() == ([], [], []), (boxes(h), G(h, 'ocMk'), h.leftover()))

# ---- B12 Setup: the numbers, with every refusal
def setup_num(ans): return lambda h: h.tap(*K1).choose(1).answer(ans)
h, res, err = run(lambda h: h.tap(*K1).choose(0).tap(*K1).choose(1).answer(CANCEL))
c0 = h.chooses[0]
check('B12 Setup opens the menu "Setup: two-sided z-test" (The numbers: μ₀, SD and α / z-test or t-test / Sides of the test); Esc changes nothing, and Cancel on the form "Test of a mean" changes nothing',
      err is None and c0.title == 'Setup: two-sided z-test' and c0.items == ['The numbers: μ₀, SD and α', 'z-test or t-test', 'Sides of the test']
      and h.inputs[0].title == 'Test of a mean' and h.inputs[0].labels == ['μ₀ (H₀ mean):', 'σ (known):', 'α:']
      and (G(h, 'ocM0'), G(h, 'ocSD'), G(h, 'ocAl')) == (100.0, 15.0, 0.05) and not boxes(h), (c0.title, c0.items, h.inputs[0].labels))
refusals = [({'snM': 10000.5}, 'The mean under H₀ must be from −10,000 to 10,000, so nothing was changed.'),
            ({'snM': -10001}, 'The mean under H₀ must be from −10,000 to 10,000, so nothing was changed.'),
            ({'snS': 0}, 'The standard deviation must be from 0.0001 to 1,000, so nothing was changed.'),
            ({'snS': -3}, 'The standard deviation must be from 0.0001 to 1,000, so nothing was changed.'),
            ({'snS': 1000.01}, 'The standard deviation must be from 0.0001 to 1,000, so nothing was changed.'),
            ({'snM': 5000, 'snS': 0.004}, 'That standard deviation is too small beside a mean of 5,000 for the calculator\'s 12 digits, so nothing was changed.'),
            ({'snA': 0.0009}, 'α must be from 0.001 to 0.2 (0.05 is usual), so nothing was changed.'),
            ({'snA': 0.21}, 'α must be from 0.001 to 0.2 (0.05 is usual), so nothing was changed.'),
            ({'snM': 50, 'snS': 10, 'snA': 0.5}, 'α must be from 0.001 to 0.2 (0.05 is usual), so nothing was changed.')]
badr = []
for ans, want in refusals:
    h, res, err = run(setup_num(ans))
    if err or boxes(h) != [want] or (G(h, 'ocM0'), G(h, 'ocSD'), G(h, 'ocAl'), G(h, 'ocW')) != (100.0, 15.0, 0.05, 40.0): badr.append((ans, boxes(h), err))
check('B13 the form refuses, each with a sentence that gives the range, and changes nothing (not one field): a mean past ±10,000, a standard deviation of 0, below 0 or past 1,000, one too small beside its mean for 12 digits, '
      'and an α below 0.001 or above 0.2 (%d refusals, one of them with two good fields beside the bad one)' % len(refusals), not badr, badr[:3])
h, res, err = run(setup_num({'snM': 50, 'snS': 10, 'snA': 0.01}))
check('B14 good numbers are taken together: μ₀ = 50, σ = 10, α = 0.01 gives z crit %.4f, the window %s to %s and the line "H₀: μ = 50, σ = 10, α = 0.01"' % (G(h, 'ocZc'), G(h, 'ocX0'), G(h, 'ocX1')),
      err is None and abs(G(h, 'ocZc') - stats.norm.isf(0.005)) < 1e-12 and (G(h, 'ocX0'), G(h, 'ocX1')) == (20.0, 80.0) and h.pages[-1].has('H₀: μ = 50, σ = 10, α = 0.01') and G(h, 'ocMk') == 57.5,
      (G(h, 'ocZc'), G(h, 'ocX0'), G(h, 'ocX1'), G(h, 'ocMk')))

# ---- B15 z or t, and the sides
h, res, err = run(lambda h: h.tap(*K1).choose(2).choose(0).tap(*K1).choose(2).choose(2))
ck = h.chooses[1]
pg = h.pages[-1]
tref = [acc_rej(*t_ref(G(h, 'ocMk'), 100, 15, n, 0.05, 1)[:3], 1) for n in ns]
rows = vals(pg)
cy, cx = G(h, 'ocCY'), G(h, 'ocCX')
dev = max(abs(cy[k * 33 + i] - acc_rej(*t_ref(cx[k * 33 + i], 100, 15, n, 0.05, 1)[:3], 1)[0]) for k, n in enumerate(ns) for i in range(33))
hw = fresh(); S(hw, 'ocKn', 0.0); hw.execute('ocPrep()'); hw.execute('ocBuild()')
work = [t.text for s in hw.screens for t in s.texts if t.text.startswith('Working')]
check('B15 "z-test or t-test" opens "Which test of a mean?" (z-test: σ is known / t-test: s is from the sample); Esc changes nothing; the t-test gives "OC curves: two-sided t-test" and "s = 15", t crit for n = 4 of %.4f, '
      'a wider window (%s to %s), numbers beside the curves that are SciPy\'s noncentral t (%s), and 5 x 33 kept points within %.1e of it; while the calculator works, ocPrep and ocBuild write what they are doing straight onto the screen (%s)'
      % (G(h, 'ocTc')[0], G(h, 'ocX0'), G(h, 'ocX1'), rows[:2], dev, sorted(set(work))),
      err is None and ck.title == 'Which test of a mean?' and ck.items == ['z-test: σ is known', 't-test: s is from the sample'] and G(h, 'ocKn') == 0 and pg.has('OC curves: two-sided t-test')
      and pg.has('H₀: μ = 100, s = 15, α = 0.05') and abs(G(h, 'ocTc')[0] - stats.t.isf(0.025, 3)) < 1e-9 and (G(h, 'ocX0'), G(h, 'ocX1')) == (50.0, 150.0)
      and rows == [x for a, r in tref for x in (p4(a), p4(r))] and dev < 2e-9
      and sorted(set(work)) == ["Working: curve 1 of 5", "Working: curve 2 of 5", "Working: curve 3 of 5", "Working: curve 4 of 5", "Working: curve 5 of 5", "Working: the t-table"],
      (ck.items, rows, [x for a, r in tref for x in (p4(a), p4(r))], dev, sorted(set(work))))
sides_ok = []
for kn in (1, 0):
    for side in (2, 3):
        pre = (lambda h: h.tap(*K1).choose(2).choose(2)) if kn == 0 else (lambda h: h)
        h, res, err = run(lambda h, pre=pre, side=side: pre(h).tap(*K1).choose(3).choose(side))
        pg = h.pages[-1]
        fref = z_ref if kn else t_ref
        sref = [acc_rej(*fref(G(h, 'ocMk'), 100, 15, n, 0.05, side)[:3], side) for n in ns]
        rows = vals(pg)
        want_title = 'OC curves: %s %s' % ('upper-tail' if side == 2 else 'lower-tail', 'z-test' if kn else 't-test')
        cy, cx = G(h, 'ocCY'), G(h, 'ocCX')
        dev = max(abs(cy[k * 33 + i] - acc_rej(*fref(cx[k * 33 + i], 100, 15, n, 0.05, side)[:3], side)[0]) for k, n in enumerate(ns) for i in range(33))
        want_mk = (100 + G(h, 'ocW') / 4) if side == 2 else (100 - G(h, 'ocW') / 4)
        sides_ok.append(err is None and pg.texts[0].text == want_title and rows == [x for a, r in sref for x in (p4(a), p4(r))] and dev < 2e-9 and G(h, 'ocMk') == want_mk
                        and abs(G(h, 'ocZc') - stats.norm.isf(0.05)) < 1e-12)
cs = h.chooses[-1]
check('B16 "Sides of the test" opens "Alternative hypothesis" (Two-sided: μ ≠ μ₀ / Upper tail: μ > μ₀ / Lower tail: μ < μ₀); for the upper and the lower tail, z and t, the title, the numbers beside the curves and the '
      '5 x 33 kept points are SciPy\'s one-sided values, the critical value uses α whole, and the marker starts on the side that the test looks at',
      all(sides_ok) and cs.title == 'Alternative hypothesis' and cs.items == ['Two-sided: μ ≠ μ₀', 'Upper tail: μ > μ₀', 'Lower tail: μ < μ₀'], (sides_ok, cs.items))
h, res, err = run(lambda h: h.tap(*K1).choose(3).choose(0))
check('B16b Esc on "Alternative hypothesis" changes nothing', err is None and G(h, 'ocSide') == 1 and G(h, 'ocMk') == 110.0)

# ---- B17 the sample sizes
def sizes(ans): return lambda h: h.tap(*K2).answer(ans)
h, res, err = run(sizes(CANCEL))
i0 = h.inputs[0]
check('B17 Sizes opens "Sample sizes, one per curve" with five fields that hold the five sizes; Cancel changes nothing',
      err is None and i0.title == 'Sample sizes, one per curve' and i0.labels == ['n, curve %d:' % i for i in range(1, 6)] and G(h, 'ocNs') == [4.0, 9.0, 16.0, 25.0, 36.0]
      and set(i0.helps) == {'A whole number from 2 to 10,000; 0 = no curve'}, (i0.title, i0.labels, i0.helps))
sz_ref = 'Each sample size must be a whole number from 2 to 10,000, or 0 to leave its curve out, so nothing was changed.'
bads = []
for ans, want in (({'szA': 1}, sz_ref), ({'szB': 2.5}, sz_ref), ({'szC': 10001}, sz_ref), ({'szE': -4}, sz_ref), ({'szA': 100, 'szB': 0.5}, sz_ref),
                  ({'szA': 0, 'szB': 0, 'szC': 0, 'szD': 0, 'szE': 0}, 'The chart needs at least one sample size, so nothing was changed.')):
    h, res, err = run(sizes(ans))
    if err or boxes(h) != [want] or G(h, 'ocNs') != [4.0, 9.0, 16.0, 25.0, 36.0]: bads.append((ans, boxes(h), err))
check('B18 the form refuses a size of 1, a size that is not whole, a size past 10,000, a size below 0, and five zeros, each with its sentence, and changes nothing', not bads, bads[:3])
h, res, err = run(sizes({'szA': 25, 'szB': 0, 'szC': 100, 'szD': 0, 'szE': 2}))
pg = h.pages[-1]
check('B19 sizes 25, 0, 100, 0, 2 give three curves in that order (n = 25, n = 100, n = 2), a window set by the smallest (n = 2: %s to %s), and the line that OCLab returns says "3 curves"' % (G(h, 'ocX0'), G(h, 'ocX1')),
      err is None and G(h, 'ocNs') == [25.0, 100.0, 2.0] and [t.text for t in pg.texts if t.x == 216 and t.text.startswith('n = ')] == ['n = 25', 'n = 100', 'n = 2']
      and (G(h, 'ocX0'), G(h, 'ocX1')) == (40.0, 160.0) and res.startswith('OCLab: two-sided z-test, 3 curves;'), (G(h, 'ocNs'), G(h, 'ocX0'), G(h, 'ocX1'), res))
h, res, err = run(sizes({'szA': 10000, 'szB': 0, 'szC': 0, 'szD': 0, 'szE': 0}))
check('B19b one curve of n = 10,000 prints its size with a comma, and the line returned says "1 curve"', err is None and h.pages[-1].has('n = 10,000') and '1 curve;' in res, res)

# ---- B20 the Tails page
def tails_rows(pg):
    return [[t.text for t in sorted(pg.texts, key=lambda t: t.x) if t.y == 71 + 25 * k] for k in range(5)]


h, res, err = run(lambda h: h.tap(*K4))
tp = page_with(h, 'Both tails at')[0]
r3 = [z_ref(110, 100, 15, n, 0.05, 1) for n in ns]
want = [['n = %d' % n, p4(lo), p4(mid), p4(up)] for n, (lo, mid, up, zc) in zip(ns, r3)]
bars = [s.args for s in tp.shapes if s.cmd == 'RECT_P' and len(s.args) == 5 and s.args[3] - s.args[1] == 7]
def bar_ref(parts, colors, k):
    out, x = [], 110
    y = 71 + 25 * k
    wA = int(200 * parts[0] + 0.5)
    if wA > 0: out.append((x, y + 13, x + wA, y + 20, colors[0]))
    x += wA
    wB = min(310 - x, int(200 * parts[1] + 0.5))
    if wB > 0: out.append((x, y + 13, x + wB, y + 20, colors[1]))
    x += wB
    if x < 310: out.append((x, y + 13, 310, y + 20, colors[2]))
    return out
RED, GRN = 0xFF0000, 0x008C3C
wbars = [b for k, (lo, mid, up, zc) in enumerate(r3) for b in bar_ref((lo, mid, up), (RED, GRN, RED), k)]
check('B20 Tails, two-sided z-test: "Both tails at μ = 110.0", the heads lower tail / middle / upper tail with reject H₀ / not rejected / reject H₀, and for each n the three areas side by side, SciPy\'s to four decimals (%s ...); '
      'every row\'s three areas add up to 1; "z crit 1.960" under each name; each bar is cut in the same proportions, red, green, red' % want[0],
      err is None and tails_rows(tp) == want and all(abs(lo + mid + up - 1) < 1e-12 for lo, mid, up, zc in r3) and len([t for t in tp.texts if t.text == 'z crit 1.960']) == 5
      and [tuple(int(v) for v in b) for b in bars] == wbars
      and [t.text for t in tp.texts if t.y == 43] == ['lower tail', 'middle', 'upper tail'] and [t.text for t in tp.texts if t.y == 55] == ['reject H₀', 'not rejected', 'reject H₀']
      and tp.has('In every row the areas add up to 1.  Red = reject H₀.') and tp.has('A two-sided z-test.  Each row is one sample size.'), (tails_rows(tp), want, bars[:3], wbars[:3]))
tl_ok = []
for kn in (1, 0):
    for side in (2, 3):
        pre = (lambda h: h.tap(*K1).choose(2).choose(2)) if kn == 0 else (lambda h: h)
        h, res, err = run(lambda h, pre=pre, side=side: pre(h).tap(*K1).choose(3).choose(side).tap(*K4))
        tp = page_with(h, 'Both tails at')[0]
        fref = z_ref if kn else t_ref
        mk = G(h, 'ocMk')
        rr = [fref(mk, 100, 15, n, 0.05, side) for n in ns]
        if side == 2:
            want = [['n = %d' % n, p4(lo + mid), p4(up)] for n, (lo, mid, up, c) in zip(ns, rr)]
            heads_ = (['the rest', 'upper tail'], ['not rejected', 'reject H₀'])
            wbars = [b for k, (lo, mid, up, c) in enumerate(rr) for b in bar_ref((lo + mid, 0, up), (GRN, GRN, RED), k)]
        else:
            want = [['n = %d' % n, p4(lo), p4(mid + up)] for n, (lo, mid, up, c) in zip(ns, rr)]
            heads_ = (['lower tail', 'the rest'], ['reject H₀', 'not rejected'])
            wbars = [b for k, (lo, mid, up, c) in enumerate(rr) for b in bar_ref((lo, 0, mid + up), (RED, GRN, GRN), k)]
        bars = [tuple(int(v) for v in s.args) for s in tp.shapes if s.cmd == 'RECT_P' and len(s.args) == 5 and s.args[3] - s.args[1] == 7]
        crit = ['%s crit %.3f' % ('z' if kn else 't', c) for lo, mid, up, c in rr]
        tl_ok.append(err is None and tails_rows(tp) == want and [t.text for t in tp.texts if t.y == 43] == heads_[0] and [t.text for t in tp.texts if t.y == 55] == heads_[1]
                     and bars == wbars and [t.text for t in tp.texts if t.x == 6 and 'crit' in t.text] == crit)
check('B21 Tails for a one-sided test (upper and lower, z and t): two areas side by side, the tail that rejects and "the rest", SciPy\'s to four decimals, with a bar of two pieces; under each name its own critical value (t crit differs from row to row)',
      all(tl_ok), tl_ok)
h, res, err = run(lambda h: h.tap(*K4).press('Enter').tap(*K4).tap(160, 120))
check('B22 a key or a tap leaves the Tails page for the chart, and nothing has changed', err is None and len(page_with(h, 'Both tails at')) == 2 and h.pages[-1].has('OC curves: two-sided z-test') and G(h, 'ocMk') == 110.0)

# ---- B23 Find n
def findn(ans, pre=None, post=None):
    def sc(h):
        if pre: pre(h)
        h.tap(*K5).answer(ans)
        if post: post(h)
    return sc
h, res, err = run(findn(CANCEL))
i0 = h.inputs[0]
check('B23 Find n opens "Find the sample size" (True mean μ: with the marker\'s value, Power wanted: 0.8); Cancel works nothing out',
      err is None and i0.title == 'Find the sample size' and i0.labels == ['True mean μ:', 'Power wanted:'] and not page_with(h, 'the sample size for a test') and G(h, 'ocNs') == [4.0, 9.0, 16.0, 25.0, 36.0], (i0.title, i0.labels))
badf = []
for ans, pre, want in (({'fnM': 10001}, None, 'The true mean must be from −10,000 to 10,000, so nothing was worked out.'),
                       ({'fnM': 105, 'fnP': 0.49}, None, 'The power wanted must be from 0.5 to 0.999 (0.8 is usual), so nothing was worked out.'),
                       ({'fnM': 105, 'fnP': 0.9995}, None, 'The power wanted must be from 0.5 to 0.999 (0.8 is usual), so nothing was worked out.'),
                       ({'fnM': 100}, None, 'The true mean is the mean under H₀, so there is no difference for the test to catch, and no sample size was worked out.'),
                       ({'fnM': 95}, lambda h: h.tap(*K1).choose(3).choose(2), 'An upper-tail test looks for a true mean above 100, so it cannot catch 95, and no sample size was worked out.'),
                       ({'fnM': 105}, lambda h: h.tap(*K1).choose(3).choose(3), 'A lower-tail test looks for a true mean below 100, so it cannot catch 105, and no sample size was worked out.')):
    h, res, err = run(findn(ans, pre))
    if err or boxes(h) != [want] or page_with(h, 'the sample size for a test') or G(h, 'ocNs') != [4.0, 9.0, 16.0, 25.0, 36.0]: badf.append((ans, boxes(h), err))
check('B24 Find n refuses a true mean past ±10,000, a power below 0.5 or above 0.999, a true mean equal to H₀\'s, and a true mean on the side that a one-sided test does not look at, each with its sentence, and works nothing out', not badf, badf[:3])
h, res, err = run(findn({'fnM': 106, 'fnP': 0.8}))
fp = page_with(h, 'the sample size for a test')[0]
nz, nt = brute_n(0.4, 0.8, 0.05, 1, 1), brute_n(0.4, 0.8, 0.05, 1, 0)
wl = ['OCLab: the sample size for a test', 'H₀: μ = 100, σ = 15, α = 0.05, two-sided', 'True mean μ = 106, power wanted = 0.8', 'The difference is 0.4000 standard deviations.',
      'z-test (σ is known):', 'the smallest n = %d: power %s, β = %s' % (nz, p4(pow_ref(nz, 0.4, 0.05, 1, 1)), p4(beta_ref(nz, 0.4, 0.05, 1, 1))), 't-test (s is from the sample):',
      'the smallest n = %d: power %s, β = %s' % (nt, p4(pow_ref(nt, 0.4, 0.05, 1, 0)), p4(beta_ref(nt, 0.4, 0.05, 1, 0))), 'The t-test needs the same n or a little more, because', 's is itself an estimate of σ.',
      'Power = P(reject H₀), and β = P(do not reject H₀).', 'Enter = draw a curve for this n; another key = back']
check('B25 Find n for a true mean of 106 and a power of 0.8: the page gives the smallest n for the z-test (%d) and for the t-test (%d), each with its power and, beside it, β (both worked out as positive sums, and SciPy\'s to four decimals), as a search of SciPy gives them; any key but Enter goes back and adds no curve' % (nz, nt),
      err is None and fp.lines() == wl and G(h, 'ocNs') == [4.0, 9.0, 16.0, 25.0, 36.0] and (nz, nt) == (50, 52), (fp.lines(), wl))
h, res, err = run(findn({'fnM': 106, 'fnP': 0.8}, post=lambda h: h.press('Enter')))
check('B26 Enter on that page draws the z-test\'s n: with five curves already, n = %d takes the fifth curve\'s place, and the marker goes to the true mean that was asked about (106)' % nz,
      err is None and G(h, 'ocNs') == [4.0, 9.0, 16.0, 25.0, float(nz)] and G(h, 'ocMk') == 106.0, (G(h, 'ocNs'), G(h, 'ocMk')))
h, res, err = run(findn({'fnM': 91, 'fnP': 0.9}, pre=lambda h: h.tap(*K2).answer({'szA': 9, 'szB': 0, 'szC': 0, 'szD': 0, 'szE': 0}).tap(*K1).choose(2).choose(2), post=lambda h: h.press('Enter')))
nt9 = brute_n(0.6, 0.9, 0.05, 1, 0)
check('B27 in a t-test with one curve, Find n for a true mean BELOW H₀\'s (91, power 0.9) adds the t-test\'s n = %d as a second curve' % nt9, err is None and G(h, 'ocNs') == [9.0, float(nt9)] and G(h, 'ocKn') == 0, G(h, 'ocNs'))
h, res, err = run(findn({'fnM': 100.01, 'fnP': 0.999}, post=lambda h: h.press('Enter')))
fp = page_with(h, 'the sample size for a test')[0]
check('B28 a difference too small for 10,000 (true mean 100.01, power 0.999): both lines say "even n = 10,000 does not reach that power", the footer offers only the way back, and Enter adds nothing',
      err is None and fp.lines().count('even n = 10,000 does not reach that power') == 2 and fp.has('Any key or tap = back to the chart') and G(h, 'ocNs') == [4.0, 9.0, 16.0, 25.0, 36.0], fp.lines())

# ---- B29 the menu, and the sampling plans
h, res, err = run(lambda h: h.press('Enter').choose(0).tap(*K6).choose(2))
cm = h.chooses[0]
pg = h.pages[-1]
ra, rr = stats.binom.cdf(2, 50, 0.05), stats.binom.sf(2, 50, 0.05)
check('B29 Enter and soft key 6 open the menu "OCLab" (Test of a mean / Sampling plan / Type the marker\'s value / Load an example / Help / Quit); Esc changes nothing; "Sampling plan" shows "OC curves: sampling plans", '
      '"An endless process: type B (binomial)", the plan n = 50, c = 2, the window 0 to 0.2, the marker at p = 0.050 with accept %s and reject %s (SciPy\'s binomial), and the soft keys Setup, Plans, Reject, Tails, Find, Menu' % (p4(ra), p4(rr)),
      err is None and cm.title == 'OCLab' and cm.items == ['Test of a mean', 'Sampling plan', "Type the marker's value", 'Load an example', 'Help', 'Quit']
      and pg.has('OC curves: sampling plans') and pg.has('An endless process: type B (binomial)') and pg.has('n = 50, c = 2') and (G(h, 'ocX0'), G(h, 'ocX1'), G(h, 'ocMk')) == (0.0, 0.2, 0.05)
      and pg.has('p = 0.050') and vals(pg) == [p4(ra), p4(rr)] and pg.has('accept') and menus(h)[-1] == ['Setup', 'Plans', 'Reject', 'Tails', 'Find', 'Menu']
      and res == 'OCLab: sampling plans, 1 curve; the chance of each at the marker is in OC_PA' and len(box_lines('OCLab_beta_ver01', res)) <= 5, (cm.items, pg.lines()[:6], menus(h)[-1], res))
cy, cx, cr = G(h, 'ocCY'), G(h, 'ocCX'), G(h, 'ocCR')
dev = max(max(abs(cy[i] - stats.binom.cdf(2, 50, cx[i])), abs(cr[i] - stats.binom.sf(2, 50, cx[i]))) for i in range(33))
check('B30 the plan\'s 33 kept points, accepting and rejecting, are SciPy\'s binomial tails from p = 0 to 0.2 (largest difference %.1e)' % dev, dev < 1e-12 and cy[0] == 1 and cr[0] == 0)
toplan = lambda h: h.press('Enter').choose(2)
h, res, err = run(lambda h: toplan(h).tap(*K3).press('Right').press('Minus').press('Minus').press('Minus').press('Plus'))
pgs = h.pages
check('B31 in a plan soft key 3 reads "Reject" and turns the chart to "Rejection curves: sampling plans" (the key then reads "Accept"); Right moves the marker one step (0.050 to 0.055); the - key widens 0.2, 0.5, 1 and then stops with its note; + narrows again',
      err is None and pgs[3].has('Rejection curves: sampling plans') and pgs[3].has('Up: P(reject the lot).  Across: fraction defective p') and menus(h)[2][2] == 'Accept' and pgs[4].has('p = 0.055')
      and pgs[7].has('any wider than this.') and G(h, 'ocX1') == 0.5, ([p.texts[0].text for p in pgs], G(h, 'ocX1')))
h, res, err = run(lambda h: toplan(h).press(*(['Plus'] * 6)))
check('B31b the + key narrows a plan\'s chart 0.2, 0.1, 0.05, 0.02, 0.01 and then stops with its note', err is None and G(h, 'ocX1') == 0.01 and h.pages[-1].has('any narrower than this.') and not h.pages[-3].has('The chart cannot go'), G(h, 'ocX1'))

# ---- B32 the plans' form
def plans(ans, pre=None):
    def sc(h):
        toplan(h)
        if pre: pre(h)
        h.tap(*K2).answer(ans)
    return sc
h, res, err = run(plans(CANCEL))
i0 = h.inputs[0]
check('B32 Plans opens "Sampling plans" with n and c for three plans; Cancel changes nothing', err is None and i0.title == 'Sampling plans'
      and i0.labels == ['n, plan 1:', 'c, plan 1:', 'n, plan 2:', 'c, plan 2:', 'n, plan 3:', 'c, plan 3:'] and G(h, 'ocPn') == [50.0] and G(h, 'ocPc') == [2.0], (i0.labels,))
n_ref = 'Each sample size n must be a whole number from 1 to 2,000, or 0 to leave its plan out, so nothing was changed.'
badp = []
for ans, pre, want in (({'plA': 2001}, None, n_ref), ({'plA': 12.5}, None, n_ref), ({'plC': -5}, None, n_ref),
                       ({'plB': 50}, None, 'In plan 1 the acceptance number c must be a whole number from 0 to (n − 1), so nothing was changed.'),
                       ({'plC': 80, 'plD': -1}, None, 'In plan 2 the acceptance number c must be a whole number from 0 to (n − 1), so nothing was changed.'),
                       ({'plE': 80, 'plF': 1.5}, None, 'In plan 3 the acceptance number c must be a whole number from 0 to (n − 1), so nothing was changed.'),
                       ({'plA': 0, 'plC': 0, 'plE': 0}, None, 'The chart needs at least one plan, so nothing was changed.'),
                       ({'plC': 150, 'plD': 3}, lambda h: h.tap(*K1).choose(1).answer({'slN': 100}), 'The sample of 150 is larger than the lot of 100, so nothing was changed.')):
    h, res, err = run(plans(ans, pre))
    if err or boxes(h) != [want] or G(h, 'ocPn') != [50.0] or G(h, 'ocPc') != [2.0]: badp.append((ans, boxes(h), err))
check('B33 the form refuses an n past 2,000, an n that is not whole or is below 0, a c of n or more, a c below 0, a c that is not whole, three plans of n = 0, and (in a lot) a sample larger than the lot, each with its sentence, and changes nothing',
      not badp, badp[:3])
h, res, err = run(plans({'plA': 0, 'plB': 7, 'plC': 100, 'plD': 2, 'plE': 2000, 'plF': 1999}))
pg = h.pages[-1]
check('B34 plans (0, 7), (100, 2), (2000, 1999) give two curves, n = 100, c = 2 and n = 2,000, c = 1,999 (with commas), and a window as wide as it goes, because the second plan accepts almost any lot',
      err is None and G(h, 'ocPn') == [100.0, 2000.0] and G(h, 'ocPc') == [2.0, 1999.0] and pg.has('n = 100, c = 2') and pg.has('n = 2,000, c = 1,999') and G(h, 'ocX1') == 1.0, (G(h, 'ocPn'), G(h, 'ocX1')))

# ---- B35 the lot
def lot(pick, ans=None, pre=None):
    def sc(h):
        toplan(h)
        if pre: pre(h)
        h.tap(*K1).choose(pick)
        if ans is not None: h.answer(ans)
    return sc
h, res, err = run(lot(0))
cl = h.chooses[1]
check('B35 in a plan Setup opens "Where do the items come from?" (One lot of N items (type A) / An endless process (type B)); Esc changes nothing',
      err is None and cl.title == 'Where do the items come from?' and cl.items == ['One lot of N items (type A)', 'An endless process (type B)'] and G(h, 'ocLot') == 0, (cl.title, cl.items))
h, res, err = run(lot(1, CANCEL))
check('B36 "One lot" opens the form "The lot" (Lot size N: 1,000 to begin with); Cancel changes nothing', err is None and h.inputs[0].title == 'The lot' and h.inputs[0].labels == ['Lot size N:'] and G(h, 'ocLot') == 0)
lot_ref = 'The lot size must be a whole number from 2 to 1,000,000, so nothing was changed.'
badl = []
for ans, want in (({'slN': 1}, lot_ref), ({'slN': 1000001}, lot_ref), ({'slN': 250.5}, lot_ref), ({'slN': -20}, lot_ref),
                  ({'slN': 30}, 'A lot of 30 is smaller than the sample of 50 in one of the plans, so nothing was changed.')):
    h, res, err = run(lot(1, ans))
    if err or boxes(h) != [want] or G(h, 'ocLot') != 0: badl.append((ans, boxes(h), err))
check('B37 the form refuses a lot of 1, a lot past 1,000,000, a lot that is not whole or is below 0, and a lot smaller than a plan\'s sample, each with its sentence, and changes nothing', not badl, badl[:3])
h, res, err = run(lambda h: lot(1, {'slN': 500})(h) or h.press('Right').tap(100, 100).tap(*K4))
pgs = h.pages
tp = page_with(h, 'Accept and reject at')[0]
mk = G(h, 'ocMk'); M = round(mk * 500)
ra, rr = stats.hypergeom.cdf(2, 500, M, 50), stats.hypergeom.sf(2, 500, M, 50)
cy, cx = G(h, 'ocCY'), G(h, 'ocCX')
dev = max(abs(cy[i] - stats.hypergeom.cdf(2, 500, round(cx[i] * 500), 50)) for i in range(33))
whole = all(abs(cx[i] * 500 - round(cx[i] * 500)) < 1e-9 for i in range(33))
check('B38 a lot of 500: "Lot of N = 500 items: type A (hypergeometric)"; the marker stands on a whole number of defective items and says so ("M = 25 defective" at p = 0.050), Right moves it by a whole number of items (3 here, to M = 28 at p = 0.056), '
      'a tap puts it on the nearest whole item (M = %d); the 33 kept points stand on whole items and are SciPy\'s hypergeometric (largest difference %.1e)' % (M, dev),
      err is None and pgs[3].has('Lot of N = 500 items: type A (hypergeometric)') and pgs[3].has('M = 25 defective') and pgs[3].has('p = 0.050') and pgs[4].has('M = 28 defective') and pgs[4].has('p = 0.056')
      and abs(mk * 500 - M) < 1e-9 and M == 40 and dev < 1e-12 and whole, ([p.lines()[:3] for p in pgs[3:5]], mk, dev, whole))
wantp = [['n = 50, c = 2', p4(ra), p4(rr)]]
bars = [tuple(int(v) for v in s.args) for s in tp.shapes if s.cmd == 'RECT_P' and len(s.args) == 5 and s.args[3] - s.args[1] == 7]
check('B39 Tails for a plan: "Accept and reject at p = %s", the heads X ≤ c / accept the lot and X > c / reject, and P(X ≤ 2) = %s beside P(X > 2) = %s (SciPy\'s hypergeometric), with a bar of a green piece and a red piece' % (commas(mk, 3), p4(ra), p4(rr)),
      tails_rows(tp)[:1] == wantp and [t.text for t in tp.texts if t.y == 43] == ['X ≤ c', 'X > c'] and [t.text for t in tp.texts if t.y == 55] == ['accept the lot', 'reject']
      and bars == bar_ref((ra, 0, rr), (GRN, GRN, RED), 0) and tp.has('In every row the two areas add up to 1.  Red = reject.') and tp.has('X = defective items in the sample.  Each row is one plan.'),
      (tails_rows(tp)[:1], wantp, bars))
h, res, err = run(lambda h: lot(1, {'slN': 500})(h) or h.tap(*K1).choose(2))
check('B40 "An endless process" goes back to type B (the lot size 0, the binomial line on the chart)', err is None and G(h, 'ocLot') == 0 and h.pages[-1].has('An endless process: type B (binomial)'))
h, res, err = run(lambda h: h.press('Enter').choose(2).tap(*K2).answer({'plA': 3, 'plB': 0}).tap(*K1).choose(1).answer({'slN': 4}).press('Right', 'Right', 'Right', 'Left').tap(190, 100))
ms = [next(t.text for t in p.texts if t.x == 206 and t.text.startswith('M = ')) for p in h.pages[4:]]
ms = [m_ for i_, m_ in enumerate(ms) if i_ == 0 or m_ != ms[i_ - 1]]
check('B41 a very small lot (N = 4, n = 3, c = 0; the chart runs to p = 0.5): the marker moves one whole item at a time and stops at the chart\'s edge (%s)' % ms,
      err is None and ms == ['M = 1 defective', 'M = 2 defective', 'M = 1 defective', 'M = 2 defective'] and G(h, 'ocX1') == 0.5, (ms, G(h, 'ocX1')))

# ---- B42 Find a plan
def brute_plan(p1, a, p2, b, nmax=2000):
    for c in range(0, nmax):
        if stats.binom.cdf(c, nmax, p2) > b: return None
        lo_, hi_ = c + 1, nmax
        if stats.binom.cdf(c, lo_, p2) <= b: hi_ = lo_
        while hi_ - lo_ > 1:
            m_ = (lo_ + hi_) // 2
            if stats.binom.cdf(c, m_, p2) <= b: hi_ = m_
            else: lo_ = m_
        if stats.binom.sf(c, hi_, p1) <= a: return hi_, c
    return None


def slow_plan(p1, a, p2, b, nmax=400):
    """the definition itself, with no halving: the smallest n, and for it the smallest c, that keeps both risks"""
    for n in range(1, nmax + 1):
        for c in range(0, n):
            if stats.binom.sf(c, n, p1) <= a and stats.binom.cdf(c, n, p2) <= b: return n, c
    return None


def findplan(ans, pre=None, post=None):
    def sc(h):
        toplan(h)
        if pre: pre(h)
        h.tap(*K5).answer(ans)
        if post: post(h)
    return sc
h, res, err = run(findplan(CANCEL))
i0 = h.inputs[0]
check('B42 Find opens "Find a sampling plan" (Good lot p₁: 0.01, Its risk α: 0.05, Bad lot p₂: 0.06, Its risk β: 0.1); Cancel works nothing out',
      err is None and i0.title == 'Find a sampling plan' and i0.labels == ['Good lot p₁:', 'Its risk α:', 'Bad lot p₂:', 'Its risk β:'] and not page_with(h, 'the smallest sampling plan') and G(h, 'ocPn') == [50.0], i0.labels)
badq = []
for ans, want in (({'fpA': 0.00005}, 'The good lot\'s fraction p₁ must be from 0.0001 to 0.5, so no plan was worked out.'),
                  ({'fpA': 0.6, 'fpC': 0.7}, 'The good lot\'s fraction p₁ must be from 0.0001 to 0.5, so no plan was worked out.'),
                  ({'fpC': 0.01}, 'The bad lot\'s fraction p₂ must be larger than p₁ and no more than 0.9, so no plan was worked out.'),
                  ({'fpC': 0.95}, 'The bad lot\'s fraction p₂ must be larger than p₁ and no more than 0.9, so no plan was worked out.'),
                  ({'fpB': 0.25}, 'The risk α must be from 0.001 to 0.2, so no plan was worked out.'),
                  ({'fpB': 0.0001}, 'The risk α must be from 0.001 to 0.2, so no plan was worked out.'),
                  ({'fpD': 0.6}, 'The risk β must be from 0.001 to 0.5, so no plan was worked out.'),
                  ({'fpD': 0}, 'The risk β must be from 0.001 to 0.5, so no plan was worked out.'),
                  ({'fpA': 0.05, 'fpC': 0.051}, 'No plan with a sample of 2,000 or fewer keeps both risks, because the two fractions are too close together.'),
                  ({'fpA': 0.02, 'fpC': 0.03, 'fpB': 0.05, 'fpD': 0.05}, 'No plan with a sample of 2,000 or fewer keeps both risks, because the two fractions are too close together.')):
    h, res, err = run(findplan(ans))
    if err or boxes(h) != [want] or page_with(h, 'the smallest sampling plan') or G(h, 'ocPn') != [50.0]: badq.append((ans, boxes(h), err))
check('B43 Find refuses a p₁ outside 0.0001 to 0.5, a p₂ that is not larger than p₁ or is past 0.9, an α outside 0.001 to 0.2 and a β outside 0.001 to 0.5, and says so when no plan of 2,000 or fewer keeps both risks '
      '(once by the rough n, once by the search itself: brute force agrees that there is none), each with its sentence', not badq and brute_plan(0.02, 0.05, 0.03, 0.05) is None, badq[:3])
h, res, err = run(findplan({}))
fp = page_with(h, 'the smallest sampling plan')[0]
bp = brute_plan(0.01, 0.05, 0.06, 0.1)
wl = ['OCLab: the smallest sampling plan', 'Good lot p₁ = 0.01, with a risk α of 0.05 at most', 'Bad lot p₂ = 0.06, with a risk β of 0.1 at most', 'n = %d, c = %d' % bp,
      'Take %d items, and accept when %d or fewer are defective.' % bp, 'At the good lot\'s p₁:',
      'accept %s   reject %s' % (p4(stats.binom.cdf(bp[1], bp[0], 0.01)), p4(stats.binom.sf(bp[1], bp[0], 0.01))), 'At the bad lot\'s p₂:',
      'accept %s   reject %s' % (p4(stats.binom.cdf(bp[1], bp[0], 0.06)), p4(stats.binom.sf(bp[1], bp[0], 0.06))),
      'The search uses the binomial (type B), which is close to', "a lot's own curve when n is a tenth of the lot or less.", 'Enter = draw this plan; another key = back']
check('B44 Find with the form\'s own numbers (p₁ = 0.01, α = 0.05, p₂ = 0.06, β = 0.1) gives the plan n = %d, c = %d, which is the smallest by the definition itself (a search with no halving), and at each fraction '
      'the chance of accepting beside the chance of rejecting; any key but Enter adds no plan' % bp, err is None and fp.lines() == wl and bp == slow_plan(0.01, 0.05, 0.06, 0.1) and G(h, 'ocPn') == [50.0], (fp.lines(), wl))
badb, nplans = [], 0
for p1, a, p2, b in ((0.01, 0.05, 0.08, 0.1), (0.02, 0.05, 0.1, 0.1), (0.005, 0.01, 0.05, 0.05), (0.05, 0.2, 0.2, 0.5), (0.1, 0.05, 0.3, 0.1), (0.5, 0.1, 0.9, 0.1), (0.0001, 0.001, 0.01, 0.001),
                     (0.01, 0.05, 0.03, 0.1), (0.2, 0.01, 0.4, 0.01), (0.03, 0.1, 0.045, 0.2), (0.4, 0.2, 0.9, 0.5), (0.001, 0.05, 0.9, 0.1)):
    h, res, err = run(findplan({'fpA': p1, 'fpB': a, 'fpC': p2, 'fpD': b}))
    bp_ = brute_plan(p1, a, p2, b); nplans += 1
    got = page_with(h, 'the smallest sampling plan')
    if bp_ is None:
        if got or len(boxes(h)) != 1: badb.append((p1, a, p2, b, 'a plan where none exists'))
    else:
        if err or not got or not got[0].has('n = %s, c = %s' % (commas(bp_[0]), commas(bp_[1]))): badb.append((p1, a, p2, b, bp_, got[0].lines()[3] if got else boxes(h)))
        if bp_[0] <= 400 and slow_plan(p1, a, p2, b) != bp_: badb.append((p1, a, p2, b, 'halving', bp_, slow_plan(p1, a, p2, b)))
check('B45 %d more pairs of fractions and risks, from close together to far apart: the plan on the page is the one that a search of SciPy\'s binomial gives (and, where n is 400 or fewer, the smallest by the definition itself)' % nplans, not badb, badb[:3])
h, res, err = run(findplan({}, post=lambda h: h.press('Enter')))
check('B46 Enter draws the plan as a second curve (n = 50, c = 2 and n = %d, c = %d)' % bp, err is None and G(h, 'ocPn') == [50.0, float(bp[0])] and G(h, 'ocPc') == [2.0, float(bp[1])], (G(h, 'ocPn'), G(h, 'ocPc')))
h, res, err = run(findplan({}, pre=lambda h: h.tap(*K2).answer({'plA': 10, 'plB': 0, 'plC': 20, 'plD': 1, 'plE': 30, 'plF': 2}), post=lambda h: h.press('Enter')))
check('B47 with three plans already, the found plan takes the third plan\'s place', err is None and G(h, 'ocPn') == [10.0, 20.0, float(bp[0])] and G(h, 'ocPc') == [0.0, 1.0, float(bp[1])], (G(h, 'ocPn'), G(h, 'ocPc')))
h, res, err = run(findplan({}, pre=lambda h: h.tap(*K1).choose(1).answer({'slN': 60}), post=lambda h: h.press('Enter')))
check('B48 in a lot of 60 the found plan (n = %d) is not drawn, and the sentence says why: %r' % (bp[0], boxes(h)[-1] if boxes(h) else None),
      err is None and boxes(h) == ['The plan\'s sample of %d is larger than the lot of 60, so the plan was not drawn.' % bp[0]] and G(h, 'ocPn') == [50.0], boxes(h))

# ---- B49 the examples
h, res, err = run(lambda h: h.press('Enter').choose(4).choose(0))
ce = h.chooses[1]
check('B49 "Load an example" lists Made-up scores (z-test) / Student\'s sleep data (t-test) / HP-65: one lot of 200 (type A) / HP-65: a process (type B); Esc changes nothing',
      err is None and ce.title == 'Load an example' and ce.items == ['Made-up scores (z-test)', "Student's sleep data (t-test)", 'HP-65: one lot of 200 (type A)', 'HP-65: a process (type B)'] and G(h, 'ocMode') == 1, ce.items)
ex = []
for i, (title, summ, note, mk) in enumerate((('OC curves: two-sided z-test', 'H₀: μ = 100, σ = 15, α = 0.05', ['Made-up scores: under H₀ the', 'mean is 100, and σ = 15.'], 110),
                                              ('OC curves: two-sided t-test', 'H₀: μ = 0, s = 1.23, α = 0.05', ['Student (1908): 10 differences,', 'mean 1.58 and s = 1.23.'], 1.58),
                                              ('OC curves: sampling plans', 'Lot of N = 200 items: type A (hypergeometric)', ['HP-65 Stat Pac 2, program 28:', 'N = 200, n = 20, c = 0.'], 0.02),
                                              ('OC curves: sampling plans', 'An endless process: type B (binomial)', ['HP-65 Stat Pac 2, program 29:', 'n = 200, c = 1.'], 0.01)), 1):
    h, res, err = run(lambda h, i=i: h.press('Enter').choose(2).tap(*K3).press('Enter').choose(4).choose(i).press('Up'))
    pg = page_with(h, note[0])
    ex.append(err is None and len(pg) == 1 and pg[0].texts[0].text == title and pg[0].has(summ) and pg[0].has(note[1]) and abs(G(h, 'ocMk') - mk) < 1e-12 and G(h, 'ocPw') == 0
              and not h.pages[-1].has(note[0]))
check('B50 each example sets its own test or plan, shows the OC curves (not the chart turned over), puts the marker where the source has a number (the sleep data\'s mean 1.58; p = 0.02 and 0.01 from HP\'s tables), and says where it comes from '
      'in two short lines under the chart for one frame (the next key, here one that does nothing else, clears them)', all(ex), ex)
h, res, err = run(lambda h: h.press('Enter').choose(4).choose(2))
pg = h.pages[-1]
sl = [acc_rej(*t_ref(1.58, 0, 1.23, n, 0.05, 1)[:3], 1) for n in (5, 10, 20)]
check('B51 Student\'s sleep data: curves for n = 5, 10 and 20, and at the observed mean 1.58 the t-test with n = 10 rejects with a chance of %s (SciPy: %.4f)' % (p4(sl[1][1]), sl[1][1]),
      vals(pg) == [x for a, r in sl for x in (p4(a), p4(r))] and G(h, 'ocNs') == [5.0, 10.0, 20.0])
h, res, err = run(lambda h: h.press('Enter').choose(4).choose(3).tap(*K4))
tp = page_with(h, 'Accept and reject at')[0]
check('B52 the HP-65 lot at p = 0.02: Tails prints accept %s beside reject %s (SciPy\'s hypergeometric; the manual prints 0.65)' % (tails_rows(tp)[0][1], tails_rows(tp)[0][2]),
      tails_rows(tp)[0] == ['n = 20, c = 0', p4(stats.hypergeom.cdf(0, 200, 4, 20)), p4(stats.hypergeom.sf(0, 200, 4, 20))] and tails_rows(tp)[0][1] == '0.6539' and tp.has('Accept and reject at p = 0.020'), tails_rows(tp)[0])

# ---- B53 the menu's other items, and the help
h, res, err = run(lambda h: h.press('Enter').choose(3).answer({'tmV': 123.4}).press('Enter').choose(2).press('Enter').choose(1))
check('B53 "Type the marker\'s value" moves the marker (123.4); going to the plans and back to the test keeps the test\'s numbers and sets the marker and the window afresh',
      err is None and h.inputs[0].title == 'The marker' and (G(h, 'ocMode'), G(h, 'ocM0'), G(h, 'ocSD'), G(h, 'ocNs'), G(h, 'ocMk')) == (1.0, 100.0, 15.0, [4.0, 9.0, 16.0, 25.0, 36.0], 110.0)
      and page_with(h, 'μ = 123.4'), (G(h, 'ocMk'),))
h, res, err = run(lambda h: h.press('Enter').choose(2).press('Enter').choose(3).answer({'tmV': 0.5}))
check('B53b in a plan the form asks for "Fraction p:", and a value off the chart is refused with the chart\'s range: %r' % (boxes(h)[0] if boxes(h) else None),
      err is None and h.inputs[0].labels == ['Fraction p:'] and boxes(h) == ['The chart runs from 0.000 to 0.200, so the marker was not moved.  The − key makes the chart wider.'] and G(h, 'ocMk') == 0.05, boxes(h))
h, res, err = run(lambda h: h.press('Enter').choose(5).press('Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter'))
hp_ = [p for p in h.pages if p.texts and p.texts[0].text.startswith('OCLab help ')]
ht_ = [p.texts[0].text for p in hp_]
check('B54 Help shows six pages, each headed "OCLab help n/6: <topic>" (%s), and the sixth key comes back to the chart' % [t.split(': ')[1] for t in ht_],
      err is None and ht_ == ['OCLab help 1/6: What an OC curve is', 'OCLab help 2/6: The chart and its keys', 'OCLab help 3/6: A test of a mean', 'OCLab help 4/6: Sampling plans',
                              'OCLab help 5/6: Tails and the two Finds', 'OCLab help 6/6: Where OCLab comes from'] and h.pages[-1].has('OC curves: two-sided z-test') and h.leftover() == ([], [], []), ht_)
esc = []
for k in range(6):
    h, res, err = run(lambda h, k=k: h.press('Enter').choose(5).press(*(['Enter'] * k + ['Esc'])).press('Right'))
    esc.append(err is None and len([p for p in h.pages if p.texts and p.texts[0].text.startswith('OCLab help ')]) == k + 1 and G(h, 'ocMk') == 112.0)
check('B55 Esc on any help page goes straight back to the chart (the next key moves the marker)', all(esc), esc)
wide = [(t.text, px(t.text)) for p in hp_ for t in p.texts[1:] if px(t.text) > 296]
unk = sorted(set(c for p in hp_ for t in p.texts for c in unknown_glyphs(t.text)))
cnt = [len([t for t in p.texts if 20 < t.y < 215]) for p in hp_]
check('B56 every help line fits its 296 pixels at the glyph widths measured on the Virtual Calculator (the widest is %d pixels), every glyph on the help pages was measured there, and no page has more than 14 lines (%s)'
      % (max(px(t.text) for p in hp_ for t in p.texts[1:]), cnt), not wide and not unk and max(cnt) <= 14, (wide[:3], unk))
credit = ' '.join(t.text for t in hp_[5].texts)
check('B57 the last help page says what was done: HP\'s programs are named (HP-65 Stat Pac 2, programs 28 and 29; HP-67/97 Stat Pac 1, program 20), OCLab "does on the Prime what those programs did", and was "written new, with none of their code"',
      'HP-65 Stat Pac 2' in credit and 'programs 28 and 29' in credit and 'HP-67/97 Stat Pac 1 (program 20)' in credit and 'does on the Prime what those programs did' in credit and 'written new, with none of their code' in credit
      and not re.search(r'\b(reworks|ports|replaces)\b', SRC))
h, res, err = run(lambda h: h.press('Enter').choose(6).press('Right'))
check('B58 "Quit" in the menu ends the program at once (the key queued after it is not used)', err is None and res.startswith('OCLab: ') and len(h.leftover()[0]) == 1, h.leftover())

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm, tight = [], []
for t, f in OV.report().items():
    firm += [(c['a'], c['b']) for c in f['collisions'] if c['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d records)' % len(OV.RECORDS), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t, px(t, int(f)), w) for t, f, w in rep_ if px(t, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the measured glyph widths)' % len(rep_), not cut, cut[:4])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
unk = sorted(set(c for t, f, w, x in dist for c in unknown_glyphs(t)))
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph used was measured there'
      % (len(dist), RUNS[0]), not over and not off and not unk and len(dist) > 400, (over[:4], off[:4], unk))
longi = sorted(set(i for c in ALLC for i in c.items if len(i) > 30))
ctit = sorted(set(c.title for c in ALLC))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d); no form label is longer than 14 characters (%d labels) and no help line longer than 47 (%d lines, the longest %d); '
      'no form title is longer than 31 (%d different titles on the 8 forms); no sentence in a message box is longer than the 131 characters of TDist3D\'s longest (%d different messages, the longest %d)'
      % (len(set(i for c in ALLC for i in c.items)), max(len(i) for c in ALLC for i in c.items), len(labs), len(helps), max(len(x) for x in helps), len(ititles), len(set(ALLM)), max(len(m_) for m_ in ALLM)),
      not longi and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t) for t in ititles) <= 31 and len(ititles) == 7 and max(len(m_) for m_ in ALLM) <= 131,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], sorted(ALLM, key=len)[-1]))
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
_new = os.path.basename(PROG); _cut = sorted(set(t for t, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)' % (len(titles_), max(titles_, key=len), max(len(t) for t in titles_)),
      not _cut and len(titles_) >= 7 and max(len(t) for t in titles_) <= 31, _cut[:4])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
