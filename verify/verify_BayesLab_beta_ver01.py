#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_BayesLab_beta_ver01.py -- checks BayesLab beta ver01 (28 Nov 2026): a prior, the data and the posterior for
a proportion, for a mean with sigma known, and for two proportions, with both tails at a marker.

Roger, 28 Nov 2026: "yes lets start working on these extra programs for our advanced section"; and of every screen
that prints a tail area: "report both".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the four Home settings, ASCII code, the forms' number fields, no "1 - CDF",
     and every number that a comment claims (32 nodes, 65 points a curve, six help pages).
  A  arithmetic against SciPy, statsmodels and brute force: the Gauss-Legendre table; both tails of a Beta curve from
     the F curve; the limits; the curves' heights; the posterior by brute-force multiplication of prior and
     likelihood; the credible interval and Wilson's; the mean with sigma known; the chance that p1 > p2 against
     QUADPACK and against simulation; the page Show every number; the small helpers.
     IN THE HARNESS THE F AND NORMAL COMMANDS ARE SCIPY'S OWN FUNCTIONS, so agreement with SciPy here shows that the
     program's formulas are right, not that the Prime's commands are: the calculator's own FISHER_CDF, FISHER_ICDF
     and FISHER were read on the Virtual Calculator by diagnostics/FProbe_beta1b.txt (verify/round25/), and the
     numbers on BayesLab's screens there by verify/round25/vc_numbers.py.
  B  behaviour: every soft key, button and key, every form with its Cancel and each of its refusals (nothing
     changes), every menu with its Esc, the drag, the typed marker, the zoom to both ends, the page Show every number
     for each study, the five examples, the six help pages.
  D  layout: text_overlap_v1 and label_fit_v1 over every screen drawn above; every text inside its width argument
     at the glyph widths measured on the Virtual Calculator; menu titles within 31 characters and items within 30;
     form labels and help lines; what the program returns inside the Program Catalog's box.

    python3 verify/verify_BayesLab_beta_ver01.py            (about three minutes)
"""
import os, sys, io, re, json, math, time, itertools, warnings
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
from scipy import stats, integrate  # noqa: E402
from scipy.special import betaln  # noqa: E402
trapz = getattr(np, 'trapezoid', None) or np.trapz      # NumPy 2 renamed it

PROG = os.path.join('programs', 'BayesLab_beta_ver01.txt')          # in candidates/ until round 30 (29 Nov 2026)
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
BS, BF, BR = (46, 180), (118, 180), (178, 180)          # the buttons + Success, + Failure, Reset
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
    """the program loaded and started (byInit), for calling its routines one at a time"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    h.max_screens = 6000
    h.execute('byInit()')
    return h


ALLC, ALLI, ALLM, ERRS, RUNS = [], [], [], [], [0]
def boxes(h): return [' '.join(m.lines) for m in h.msgboxes]


def run(script=None, seed=0, angle=None):
    """a whole run of BayesLab(): the opening page takes the first key, then the script; when the script is used up
    the harness presses Esc, which leaves a page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if angle: h.app_angle = angle
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('BayesLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(boxes(h)); RUNS[0] += 1
    if err: ERRS.append(err)
    return h, res, err


def menus(h): return [list(a[0]) if len(a) == 1 and isinstance(a[0], list) else list(a) for c, a in h.log if c == 'DRAWMENU']
def at(pg, x, y): return [t.text for t in pg.texts if t.x == x and t.y == y]
def one(pg, x, y):
    v = at(pg, x, y)
    return v[0] if len(v) == 1 else v
def panel(pg): return [(t.y, t.x, t.text) for t in pg.texts if t.x >= 204 and t.font == 1 and 38 <= t.y <= 212]
def notes(pg): return [t.text for t in pg.texts if t.x == 6 and t.y in (193, 205)]


# ---------------------------------------------------------------- the program's formats, in Python
def p4(v):
    if v == 0: return '0.0000'
    if v == 1: return '1.0000'
    if v < 0.00005: return '< 0.0001'
    if v >= 0.99995: return '> 0.9999'
    return '%.4f' % v


def t4(v):
    """a worked-out tail, which the program keeps strictly between 0 and 1 (byCl): SciPy's 1.0 for a tail of 1 - 1E-17 reads "> 0.9999" """
    return p4(min(1 - 1e-12, max(1e-300, v)))


def pe(v):
    v = min(1 - 1e-12, max(1e-300, v))
    s = p4(v)
    return s if s[0] in '<>' else '= ' + s


def qd(v): return 4 if (v <= 0 or v >= 1) else (6 if (v < 0.01 or v > 0.99) else 4)
def q(v, d): return '%.*f' % (d, round(v, d))
def iv(a, b):
    d = max(qd(a), qd(b)); return q(a, d) + ' to ' + q(b, d)


def tnum(v):
    """byT: up to six decimals, the zeros at the end taken off, commas"""
    s = ('%.6f' % v).rstrip('0').rstrip('.') if '.' in ('%.6f' % v) else '%d' % v
    a, _, b = s.partition('.')
    a = '{:,}'.format(int(a)) if a.lstrip('-') else a
    return a + ('.' + b if b else '')


def betas(a, b): return 'Beta(%s, %s)' % (tnum(a), tnum(b))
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


# ---------------------------------------------------------------- references
def wilson(k, n, level):
    from statsmodels.stats.proportion import proportion_confint
    lo, hi = proportion_confint(k, n, alpha=1 - level, method='wilson')
    return max(0.0, lo), min(1.0, hi)


def pgt_ref(a1, b1, a2, b2):
    """P(p1 > p2) for two Beta posteriors by QUADPACK in the angle t, p = sin(t)^2, where both curves are smooth; it
    shares no code with the program's 32 nodes (the density carries SciPy's own constant, and the range is the whole
    quarter turn)"""
    hp = math.pi / 2
    def dens(th):
        th = min(hp - 1e-15, max(1e-15, th))
        return math.exp((2 * a1 - 1) * math.log(math.sin(th)) + (2 * b1 - 1) * math.log(math.cos(th)) - betaln(a1, b1) + math.log(2))
    f = lambda th: stats.beta.cdf(math.sin(th) ** 2, a2, b2) * dens(th)
    t1, t2 = math.asin(math.sqrt(a1 / (a1 + b1))), math.asin(math.sqrt(a2 / (a2 + b2)))
    return integrate.quad(f, 0, hp, limit=800, epsabs=1e-13, epsrel=1e-12, points=sorted(set([t1, t2])))[0]


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma that every program carries, and the header names BayesLab beta ver01 and its date',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// BAYESLAB - beta ver01' in SRC and '// beta ver01 (28 Nov 2026): first version' in SRC)
m = re.search(r'EXPORT BayesLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of BayesLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'), m.group(2) if m else None)
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), and no LOCAL stands inside an IF, a FOR or a WHILE' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc),
      [l for l in loc if len(l.split('//')[0].split(',')) > 6 or not re.match(r'(  )?LOCAL ', l)][:3])
fields = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
check('S5 every field of every INPUT is a number field, {name,[0]} (%d forms, %d fields)' % (len(fields), sum(f.count('[0]') for f in fields)),
      len(fields) == 7 and sum(f.count('[0]') for f in fields) == 15 and all(re.fullmatch(r'(\{[A-Za-z]+,\[0\]\},?)+', f) for f in fields), fields)
bad = re.findall(r'1\s*-\s*(?:NORMALD_CDF|STUDENT_CDF|CHISQUARE_CDF|BINOMIAL_CDF|FISHER_CDF|byTails|byLoT|byUpT|byGt|byLt)', code)
ones = sorted(set(re.findall(r'\b1 - (?:[0-9.]+E-?[0-9]+|[A-Za-z0-9]+(?:\([^()]*\))?)', code)))
ALLOWED = {'1 - btX': 'the far side of a value of p, inside an F ratio', '1 - bcM': 'the far side of a curve\'s mean', '1 - bcX': 'the far side of a point of a curve',
           '1 - 1E-12': 'the 12-digit ceiling', '1 - glX': 'a square, in the Gauss-Legendre weights', '1 - poP': 'the sample\'s share of failures (Wilson)',
           '1 - shP': 'the pooled share of failures (the z-test)', '1 - byDW': 'the prior\'s weight, for the bar', '1 - 2': 'the window pushed back from 1',
           '1 - byQuant(byQB, byQA, poQ)': 'an upper limit as 1 minus a LOWER limit of the mirror image, which is small', '1 - byQuant(byRB, byRA, poQ)': 'the same for group 2'}
check('S6 no tail is worked out as 1 minus the other tail: no "1 - <CDF>" and no "1 - <a tail>" anywhere; the %d kinds of "1 - x" in the code are each one of: %s'
      % (len(ones), '; '.join(sorted(set(ALLOWED.values())))), not bad and set(ones) <= set(ALLOWED), (bad, [o for o in ones if o not in ALLOWED]))
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore') if l.strip() and not l.startswith('#'))
check('S7 only BayesLab() and the list BY_POST are EXPORTed; the other %d routines all begin with by, none is spelled like the program\'s own name or like a built-in when case is ignored' % len(heads),
      exports == ['BY_POST', 'BayesLab'] and all(n.startswith('by') for n in heads) and len(set(n.lower() for n in heads)) == len(heads)
      and 'bayeslab' not in [n.lower() for n in heads] and not [n for n in heads if n.lower() in names_b], (exports, [n for n in heads if n.lower() in names_b]))
help_pages = re.findall(r'byPage\("BayesLab help (\d)/(\d): ([^"]+)"', SRC)
check('S8 the numbers that the comments claim: 32 nodes (the lists are filled 1 to 32 and mirrored at 33 - i from 16 roots), 65 points a curve and three curves (3 x 65 = 195), '
      'a fall of e^34 for the range of the average, and six help pages numbered 1/6 to 6/6',
      SRC.count('MAKELIST(0, glI, 1, 32, 1)') == 2 and 'FOR glI FROM 1 TO 16 DO' in SRC and 'byGX(33 - glI) := glX;' in SRC and 'FOR pgI FROM 1 TO 32 DO' in SRC
      and SRC.count('MAKELIST(0, ivI, 1, 195, 1)') == 1 and 'FOR bcI FROM 0 TO 64 DO' in SRC and 'FOR nvI FROM 0 TO 64 DO' in SRC and SRC.count('<= -34 THEN') == 2
      and [(a, b) for a, b, c in help_pages] == [(str(i), '6') for i in range(1, 7)], help_pages)
msgs = re.findall(r'MSGBOX\((.*?)\);', SRC)
check('S9 every MSGBOX that refuses a typed value (%d of them) says in the same sentence that nothing was changed, or that the marker was not moved' % len(msgs),
      len(msgs) == 14 and all(re.search(r'nothing was changed|was not moved', mm) for mm in msgs), [mm[:80] for mm in msgs if not re.search(r'nothing was changed|was not moved', mm)])

check('S11 Wilson\'s interval ends exactly at 1 when every trial succeeds and exactly at 0 when none does: the calculator\'s 12 digits gave 0.99999999999 for 1 of 1 on the Virtual Calculator (28 Nov 2026), '
      'which printed the interval with six decimals, and the harness, at 16 digits, cannot show it',
      'IF byK1 == byN1 THEN byWHi := 1; END;' in SRC and 'IF byK1 == 0 THEN byWLo := 0; END;' in SRC)

if '--no-zip' not in sys.argv:
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog  # noqa: E402
    import zipfile  # noqa: E402
    _chk = zipfile.ZipFile(os.path.join('verify', 'round30', 'checked', 'BayesLab_beta_ver01_checked.zip')).read('BayesLab_beta_ver01.hpprgm')
    _text, _, _start, _end = kitprog.read(_chk)
    check('S10 the checked file in its zip, verify/round30/checked/BayesLab_beta_ver01_checked.zip (beside the source in candidates/ until round 30; BayesLab_beta_ver01.hpprgm, %s bytes), holds this source character for character and the block that the Virtual Calculator compiled at Check' % format(len(_chk), ','),
          kitprog.normalize_source(_text).rstrip() == kitprog.normalize_source(SRC).rstrip() and bool(kitprog.has_compiled_block(_chk, _start)))

# ================================================================ A. arithmetic
print('=== A. arithmetic against SciPy')
h = fresh()
h.execute('byGLInit()')
gx, gw = np.polynomial.legendre.leggauss(32)
ex, ew = max(abs(a - b) for a, b in zip(G(h, 'byGX'), gx)), max(abs(a - b) for a, b in zip(G(h, 'byGW'), gw))
check('A1 the 32 Gauss-Legendre nodes and weights that byGLInit works out are NumPy\'s (largest differences %.1e and %.1e)' % (ex, ew), ex < 1e-13 and ew < 1e-13)

# shapes that the forms allow: a prior of 0.5 to 500 in steps of 0.5, and up to 10,000 cases
SHAPES = [(0.5, 0.5), (1, 1), (1.5, 1), (1, 2.5), (8, 4), (8, 14), (0.5, 20.5), (20.5, 0.5), (49, 169), (67, 151), (340, 532), (37, 33), (689.5, 183.5),
          (1, 3000), (1000.5, 1.5), (5000.5, 5000.5), (0.5, 10000.5), (10000.5, 0.5), (2500, 7501), (10500, 500), (500.5, 10500.5), (2, 2), (30, 30), (500, 500)]
XS = [1e-7, 1e-4, 0.001, 0.01, 0.05, 0.2, 0.3897, 0.5, 0.6667, 0.791, 0.9, 0.99, 0.999, 1 - 1e-7]
worst, wabs, ntail = (0, None), 0, 0
for a, b in SHAPES:
    for x in XS:
        h.execute('byTails(%r, %r, %r)' % (a, b, x))
        lo, up = G(h, 'byLoT'), G(h, 'byUpT')
        rl, ru = stats.beta.cdf(x, a, b), stats.beta.sf(x, a, b)
        for got, ref in ((lo, rl), (up, ru)):
            ntail += 1
            if 1e-290 < ref < 1 - 1e-11:
                e = abs(got - ref) / ref
                if e > worst[0]: worst = (e, (a, b, x, got, ref))
            else:
                wabs = max(wabs, abs(got - min(1 - 1e-12, max(1e-300, ref))))
h.execute('byTails(8, 4, 0)'); e0 = (G(h, 'byLoT'), G(h, 'byUpT'))
h.execute('byTails(8, 4, 1)'); e1 = (G(h, 'byLoT'), G(h, 'byUpT'))
h.execute('byTails(8, 4, -0.2)'); e2 = (G(h, 'byLoT'), G(h, 'byUpT'))
check('A2 both tails of a Beta curve from the F curve (byTails): %d tails at %d pairs of a and b up to 10,500 and %d values of p from 0.0000001 to 0.9999999 agree with SciPy\'s beta.cdf and beta.sf, '
      'largest RELATIVE error %.1e (a tail below 1E-290 or above 1 - 1E-11 is held at the program\'s floor and ceiling, largest difference %.1e); at p = 0 and below the tails are 0 and 1, at p = 1 they are 1 and 0'
      % (ntail, len(SHAPES), len(XS), worst[0], wabs), worst[0] < 1e-9 and wabs < 1e-11 and e0 == (0, 1) and e1 == (1, 0) and e2 == (0, 1), (worst, wabs, e0, e1, e2))
worst = (0, None)
for a, b in SHAPES:
    for qq in (0.005, 0.025, 0.05, 0.5):
        got = h.execute('byQuant(%r, %r, %r)' % (a, b, qq)); ref = stats.beta.ppf(qq, a, b)
        gu = 1 - h.execute('byQuant(%r, %r, %r)' % (b, a, qq)); ru = stats.beta.isf(qq, a, b)
        e = max(abs(got - ref), abs(gu - ru))
        if e > worst[0]: worst = (e, (a, b, qq, got, ref, gu, ru))
check('A3 the limits (byQuant): the value of p with a chance of 0.005, 0.025, 0.05 or 0.5 below it, and the upper limit as 1 minus the lower limit of the mirror image, agree with beta.ppf and beta.isf at all %d pairs (largest difference %.1e)'
      % (len(SHAPES), worst[0]), worst[0] < 1e-10, worst)

# the curves' heights: slot 1 over several windows
worst, nends, npts = (0, None), 0, 0
WINDOWS = [(0.5, 0.5), (0.4, 0.08), (0.1, 0.1), (0.9, 0.1), (0.0005, 0.0005), (0.9995, 0.0005), (0.6, 0.25)]
for a, b in SHAPES:
    for ct, w in WINDOWS:
        S(h, 'byCt', float(ct)); S(h, 'byW', float(w)); S(h, 'byMode', 1.0)
        h.execute('byWin()')
        x0, x1 = G(h, 'byX0'), G(h, 'byX1')
        h.execute('byBetaCv(1, %r, %r)' % (a, b))
        cy = G(h, 'byCY')[:65]
        for i in range(65):
            x = x1 if i == 64 else x0 + (x1 - x0) * i / 64
            ref = stats.beta.pdf(x, a, b); npts += 1
            if x <= 0 or x >= 1:
                nends += 1
                sh = a if x <= 0 else b
                want = 1e99 if sh < 1 else (ref if sh == 1 else 0.0)
                e = abs(cy[i] - want) / max(1.0, abs(want))
            elif ref > 1e-290:
                e = abs(cy[i] - ref) / ref
            else:
                e = abs(cy[i] - ref)
            if e > worst[0]: worst = (e, (a, b, ct, w, i, x, cy[i], ref))
check('A4 a Beta curve\'s height at 65 points (byBetaCv: the F command\'s height at the mean, carried to the other points in logarithms): %s heights at %d pairs of a and b in %d windows agree with beta.pdf, '
      'largest RELATIVE error %.1e; at the %d points that stand at p = 0 or p = 1 the height is 0 (a or b above 1), beta.pdf\'s number (equal to 1) or 1E99, off any scale (below 1)'
      % (format(npts, ','), len(SHAPES), len(WINDOWS), worst[0], nends), worst[0] < 1e-9 and nends > 100, worst)
S(h, 'byMode', 2.0); worst = 0
for mu, sd, ct, w in ((100, 5, 100, 20), (106, 3, 100, 20), (-9999.5, 0.0001, -9999.5, 0.001), (0, 1000, 0, 5000), (104.41, 2.572, 100, 15)):
    S(h, 'byCt', float(ct)); S(h, 'byW', float(w)); h.execute('byWin()')
    h.execute('byNormCv(2, %r, %r)' % (mu, sd))
    cy = G(h, 'byCY')[65:130]; x0, x1 = G(h, 'byX0'), G(h, 'byX1')
    for i in range(65):
        ref = stats.norm.pdf(x0 + (x1 - x0) * i / 64, mu, sd)
        worst = max(worst, abs(cy[i] - ref) / ref if ref > 1e-290 else abs(cy[i] - ref))
check('A5 a normal curve\'s height at 65 points (byNormCv) agrees with norm.pdf in five windows, largest relative error %.1e' % worst, worst < 1e-10)

# the posterior by brute force: prior times likelihood, made to have an area of 1 (the area by QUADPACK)
worst = (0, None)
for (a0, b0), (k, n) in itertools.product([(1, 1), (0.5, 0.5), (2.5, 7), (30, 30)], [(7, 10), (0, 5), (5, 5), (339, 870), (1, 40)]):
    f = lambda x: stats.beta.pdf(x, a0, b0) * stats.binom.pmf(k, n, x)
    g = lambda x: stats.binom.pmf(k, n, x)
    pk = sorted(set([min(0.999, max(0.001, (a0 + k) / (a0 + b0 + n))), min(0.999, max(0.001, k / n))]))
    zf = integrate.quad(f, 0, 1, points=pk, limit=400, epsabs=0, epsrel=1e-11)[0]
    zg = integrate.quad(g, 0, 1, points=pk, limit=400, epsabs=0, epsrel=1e-11)[0]
    for x in np.linspace(0.01, 0.99, 99):
        for got, ref in ((f(x) / zf, stats.beta.pdf(x, a0 + k, b0 + n - k)), (g(x) / zg, stats.beta.pdf(x, k + 1, n - k + 1))):
            if ref > 1e-200:
                e = abs(got - ref) / ref
                if e > worst[0]: worst = (e, (a0, b0, k, n, x, got, ref))
check('A6 the two facts that the program rests on, by brute force: a prior Beta(a, b) times the binomial likelihood of k successes in n trials, made to have an area of 1 (the area by QUADPACK), is Beta(a + k, b + n - k); '
      'and the likelihood alone, made to have an area of 1, is Beta(k + 1, n - k + 1) (20 cases, 99 values of p each; largest relative difference %.1e)' % worst[0], worst[0] < 1e-7, worst)

# byPost, a proportion
worst, nq = (0, None), 0
for (a0, b0), (k, n), lv in itertools.product([(1, 1), (0.5, 0.5), (2.5, 7), (30, 30), (500, 500), (0.5, 500)], [(0, 0), (7, 10), (0, 5), (5, 5), (339, 870), (1, 40), (10000, 10000), (0, 10000), (4999, 10000)], (1, 2, 3)):
    level = (0.90, 0.95, 0.99)[lv - 1]
    for nm, v in (('byMode', 1), ('byA0', a0), ('byB0', b0), ('byK1', k), ('byN1', n), ('byLv', lv)): S(h, nm, float(v))
    h.execute('byPost()'); nq += 1
    a, b = a0 + k, b0 + n - k
    ref = [a, b, stats.beta.ppf((1 - level) / 2, a, b), stats.beta.isf((1 - level) / 2, a, b), n / (a0 + b0 + n)]
    got = [G(h, 'byQA'), G(h, 'byQB'), G(h, 'byCLo'), G(h, 'byCHi'), G(h, 'byDW')]
    if n > 0:
        ref += list(wilson(k, n, level)); got += [G(h, 'byWLo'), G(h, 'byWHi')]
    e = max(abs(x - y) for x, y in zip(got, ref))
    if e > worst[0]: worst = (e, (a0, b0, k, n, lv, got, ref))
check('A7 the posterior of a proportion (byPost): at %d combinations of prior, data and level, a and b, the equal-tailed credible interval (beta.ppf and beta.isf), the data\'s weight n / (a + b + n) '
      'and Wilson\'s confidence interval (statsmodels\' proportion_confint, method "wilson") agree, largest difference %.1e' % (nq, worst[0]), worst[0] < 1e-10, worst)

# byPost, a mean
worst, nq = (0, None), 0
for (m0, s0, flat), (xb, n, sg), lv in itertools.product([(100, 5, 0), (100, 5, 1), (0, 1000, 0), (-250.5, 0.01, 0), (9999, 0.2, 0)], [(106, 25, 15), (106, 1, 15), (-9000, 10000, 1000), (0.004, 400, 0.0001), (9998.7, 16, 0.5)], (1, 2, 3)):
    level = (0.90, 0.95, 0.99)[lv - 1]; z = stats.norm.isf((1 - level) / 2)
    for nm, v in (('byMode', 2), ('byM0', m0), ('byS0', s0), ('byFlat', flat), ('byXb', xb), ('byNm', n), ('bySg', sg), ('byLv', lv)): S(h, nm, float(v))
    h.execute('byPost()'); nq += 1
    se = sg / math.sqrt(n)
    if flat: pm, ps, dw = xb, se, 1.0
    else:
        # by brute force where the grid can hold both curves; by the textbook's weighted mean otherwise
        w0, w1 = 1 / s0 ** 2, n / sg ** 2
        pm, ps, dw = (w0 * m0 + w1 * xb) / (w0 + w1), math.sqrt(1 / (w0 + w1)), w1 / (w0 + w1)
    ref = [pm, ps, dw, pm - z * ps, pm + z * ps, xb - z * se, xb + z * se]
    got = [G(h, 'byPM'), G(h, 'byPS'), G(h, 'byDW'), G(h, 'byCLo'), G(h, 'byCHi'), G(h, 'byWLo'), G(h, 'byWHi')]
    e = max(abs(x - y) / max(1.0, abs(y)) for x, y in zip(got, ref))
    if e > worst[0]: worst = (e, (m0, s0, flat, xb, n, sg, lv, got, ref))
xs = np.linspace(60, 150, 200001)
pr = stats.norm.pdf(xs, 100, 5) * stats.norm.pdf(106, xs, 15 / 5); pr /= trapz(pr, xs)
bm = trapz(xs * pr, xs); bsd = math.sqrt(trapz((xs - bm) ** 2 * pr, xs))
for nm, v in (('byMode', 2), ('byM0', 100), ('byS0', 5), ('byFlat', 0), ('byXb', 106), ('byNm', 25), ('bySg', 15), ('byLv', 2)): S(h, nm, float(v))
h.execute('byPost()')
check('A8 the posterior of a mean with σ known (byPost): at %d combinations the posterior mean and SD, the data\'s weight, the credible interval and the z-interval agree with the weighted mean of the textbooks '
      '(largest relative difference %.1e); and for a prior of mean 100 and SD 5 with 25 scores that average 106 (σ = 15), multiplying the prior by the likelihood on 200,001 values of μ gives the same mean and SD (%.6f, %.6f against %.6f, %.6f)'
      % (nq, worst[0], bm, bsd, G(h, 'byPM'), G(h, 'byPS')), worst[0] < 1e-11 and abs(bm - G(h, 'byPM')) < 1e-8 and abs(bsd - G(h, 'byPS')) < 1e-8 and abs(G(h, 'byDm') - 2) < 1e-12, worst)

# the chance that p1 > p2
PG = [(0.5, 0.5), (1, 1), (0.5, 20.5), (20.5, 0.5), (1, 30), (1, 3000), (49, 169), (67, 151), (8, 14), (3, 9), (340, 532), (689, 183), (5000.5, 5000.5), (5010.5, 4990.5), (1.5, 1.5),
      (300.5, 700.5), (2, 50), (40, 12), (100, 1), (0.5, 10000.5), (9999.5, 1.5), (2.5, 0.5), (1.5, 4), (1000, 1000), (0.5, 1), (1, 0.5), (10500, 500), (500.5, 10500.5)]
worst, sums, npair = (0, None), 0, 0
for (a1, b1), (a2, b2) in itertools.product(PG, PG):
    for nm, v in (('byQA', a1), ('byQB', b1), ('byRA', a2), ('byRB', b2)): S(h, nm, float(v))
    h.execute('byPgt()'); npair += 1
    gt, lt = G(h, 'byGt'), G(h, 'byLt'); ref = pgt_ref(a1, b1, a2, b2)
    e = max(abs(gt - min(1 - 1e-12, max(1e-300, ref))), abs(lt - min(1 - 1e-12, max(1e-300, 1 - ref))))
    sums = max(sums, abs(gt + lt - 1))
    if e > worst[0]: worst = (e, (a1, b1, a2, b2, gt, lt, ref))
for nm, v in (('byQA', 49), ('byQB', 169), ('byRA', 67), ('byRB', 151)): S(h, nm, float(v))
h.execute('byPgt()'); rossi = (G(h, 'byGt'), G(h, 'byLt'))
rng = np.random.default_rng(20261128)
sim = float(np.mean(rng.beta(49, 169, 4000000) > rng.beta(67, 151, 4000000)))
for nm, v in (('byQA', 8), ('byQB', 4), ('byRA', 8), ('byRB', 4)): S(h, nm, float(v))
h.execute('byPgt()'); same = (G(h, 'byGt'), G(h, 'byLt'))
check('A9 the chance that p₁ > p₂ and the chance that p₁ < p₂ (byPgt, 32 Gauss-Legendre nodes over the sharper posterior in the angle t): %d pairs of posteriors, from Beta(0.5, 0.5) to Beta(10,500, 500), '
      'agree with QUADPACK\'s integral of SciPy\'s own curves, largest difference %.1e; the two chances add up to 1 within %.1e; for the Rossi data with flat priors they are %.5f and %.5f '
      '(4,000,000 simulated pairs give %.5f); and two equal posteriors give 0.5 and 0.5' % (npair, worst[0], sums, rossi[0], rossi[1], sim),
      worst[0] < 2e-7 and sums < 2e-7 and abs(rossi[0] - 0.02499) < 5e-6 and abs(rossi[1] - 0.97501) < 5e-6 and abs(sim - rossi[0]) < 4e-4 and abs(same[0] - 0.5) < 1e-9 and abs(same[1] - 0.5) < 1e-9, (worst, sums, rossi, sim, same))
dg = []
for ang, fac in (('deg', 180 / math.pi), ('grad', 200 / math.pi)):
    S(h, 'byAU', fac); h.app_angle = ang
    for nm, v in (('byQA', 49), ('byQB', 169), ('byRA', 67), ('byRB', 151)): S(h, nm, float(v))
    S(h, 'byGX', []); S(h, 'byGW', [])
    h.execute('byPgt()'); dg.append((G(h, 'byGt'), G(h, 'byLt')))
h.app_angle = None; S(h, 'byAU', 1.0)
check('A10 with the current app set to Degrees or to Gradians (which the Home setting does not override), the nodes and the chance that p₁ > p₂ come out the same, because the program measures the angle unit (byAU)',
      all(abs(g[0] - rossi[0]) < 1e-10 and abs(g[1] - rossi[1]) < 1e-10 for g in dg), dg)

# the small helpers
st = [(h.execute('byStep(%r, -1)' % v), h.execute('byStep(%r, 1)' % v)) for v in (0.5, 0.2, 0.1, 0.05, 0.08, 0.25, 0.0002, 40, 15, 0.125)]
check('A11 the ladder: Closer and Wider step a half-width along 1, 2, 5 (0.5 to 0.2 and 1; 0.2 to 0.1 and 0.5; 0.08, which is off the ladder, to 0.05 and 0.1; 0.25 and 0.125, which the automatic window can give, to 0.2 and 0.5, and to 0.1 and 0.2)',
      np.allclose(st, [(0.2, 1), (0.1, 0.5), (0.05, 0.2), (0.02, 0.1), (0.05, 0.1), (0.2, 0.5), (0.0001, 0.0005), (20, 50), (10, 20), (0.1, 0.2)]), st)
fm = [h.execute('byQd(%r)' % v) for v in (0, 0.005, 0.01, 0.5, 0.99, 0.995, 1)]
tx = [h.execute('byIv(0.39034, 0.89074)'), h.execute('byIv(0.00005, 0.0251)'), h.execute('byBetaS(10500.5, 0.5)'), h.execute('byBetaS(8, 4)'), h.execute('byPct(0.8333333)'), h.execute('byPct(1)'), h.execute('byPct(0)')]
pes = [h.execute('byPE(%r)' % v) for v in (0, 1, 0.00004, 0.99996, 0.11328, 0.5)]
check('A12 the formats: a value of p has four decimals, or six within 0.01 of an end; both ends of an interval carry the same count ("0.3903 to 0.8907", "0.000050 to 0.025100"); '
      '"Beta(10,500.5, 0.5)" has its comma; a share reads "83.3%"; a chance after P(...) reads "= 0.1133", and "< 0.0001" or "> 0.9999" where four decimals cannot show it',
      fm == [4, 6, 4, 4, 4, 6, 4] and tx == ['0.3903 to 0.8907', '0.000050 to 0.025100', 'Beta(10,500.5, 0.5)', 'Beta(8, 4)', '83.3%', '100.0%', '0.0%']
      and pes == ['= 0.0000', '= 1.0000', '< 0.0001', '> 0.9999', '= 0.1133', '= 0.5000'], (fm, tx, pes))

# ================================================================ B. behaviour
print('=== B. behaviour')
SHD = 0xAACDFF


def xpix(v, x0, x1): return int(12 + (v - x0) / (x1 - x0) * 188 + 0.5)
def ups(k, f): return lambda h: h.press(*(['Up'] * k + ['Down'] * f))
def then(*fs):
    def go(h):
        for f in fs: f(h)
        return h
    return go
def menu(n): return lambda h: h.press('Enter').choose(n)
def prior_own(ans): return lambda h: h.tap(*K1).choose(3).answer(ans)
def data(ans): return lambda h: h.tap(*K2).answer(ans)
def state(h): return tuple(G(h, n) for n in ('byMode', 'byA0', 'byB0', 'byK1', 'byN1', 'byK2', 'byN2', 'byM0', 'byS0', 'byFlat', 'bySg', 'byXb', 'byNm', 'byLv'))


# ---- B1 the start, the first chart, the end
h, res, err = run()
wel, chart = h.pages[0], h.pages[-1]
check('B1 BayesLab() opens on its page ("BayesLab", "beta ver01", "Any key or tap to begin"), a key shows the chart, and Esc ends the program with no error and nothing left unused',
      err is None and wel.has('BayesLab') and wel.find('beta ver01') is not None and wel.has('Any key or tap to begin') and h.leftover() == ([], [], []) and not h.warnings, (err, h.warnings, h.leftover()))
check('B2 the first chart: "A proportion: prior to posterior", "Data: none yet.  Tap + Success or + Failure.", the legend "prior Beta(1, 1)", "no data yet", "posterior", the three buttons + Success, + Failure and Reset, '
      'and the soft keys Prior, Data, Level, Closer, Wider, Menu',
      chart.has('A proportion: prior to posterior') and one(chart, 6, 16) == 'Data: none yet.  Tap + Success or + Failure.' and one(chart, 16, 28) == 'prior Beta(1, 1)' and one(chart, 162, 28) == 'no data yet'
      and one(chart, 232, 28) == 'posterior' and [t.text for t in chart.texts if t.y == 175] == ['+ Success', '+ Failure', 'Reset'] and menus(h)[-1] == ['Prior', 'Data', 'Level', 'Closer', 'Wider', 'Menu'],
      (chart.lines()[:8], menus(h)[-1:]))
check('B3 with a flat prior and no data the posterior is the prior: "Beta(1, 1)", "mean 0.5000", "95% credible:" 0.0250 to 0.9750, "95% Wilson CI:" "no data yet", "Data\'s weight" 0.0%; at the marker, p = 0.500, '
      '"below" 0.5000 beside "above" 0.5000; and BY_POST holds {1, 1, 0.5, 0.025, 0.975, 0.5, 0.5}',
      panel(chart) == [(40, 206, 'Posterior'), (52, 206, 'Beta(1, 1)'), (64, 206, 'mean 0.5000'), (78, 206, '95% credible:'), (90, 206, '0.0250 to 0.9750'), (104, 206, '95% Wilson CI:'), (116, 206, 'no data yet'),
                       (130, 206, "Data's weight"), (142, 206, '0.0%'), (156, 206, 'At the marker,'), (168, 206, 'p = 0.500'), (180, 206, 'below'), (180, 264, 'above'), (192, 206, '0.5000'), (192, 264, '0.5000')]
      and np.allclose(G(h, 'BY_POST'), [1, 1, 0.5, 0.025, 0.975, 0.5, 0.5], atol=1e-12), (panel(chart), G(h, 'BY_POST')))
bl = box_lines('BayesLab_beta_ver01', res)
check('B4 the line that BayesLab returns, %r (%d characters), fits the five lines of the Program Catalog\'s box (%d lines at 26 characters, under the name BayesLab_beta_ver01)' % (res, len(res), len(bl)),
      res == 'BayesLab: a proportion, posterior Beta(1, 1), mean 0.5000; see BY_POST' and len(bl) <= 5, bl)

# ---- B5 one case at a time: the keys and the buttons
h, res, err = run(ups(7, 3))
pg = h.pages[1:]
sm = [one(p, 6, 16) for p in pg]
post = [one(p, 206, 52) for p in pg]
c = h.pages[-1]
lo, hi = stats.beta.ppf(0.025, 8, 4), stats.beta.isf(0.025, 8, 4); wl, wh = wilson(7, 10, 0.95)
check('B5 the Up key adds a success and the Down key a failure, one case at a time: after Up 7 times and Down 3 times the data read "Data: 1 success in 1 trial", ... "Data: 7 successes in 10 trials", '
      'the posterior goes Beta(2, 1), Beta(3, 1) ... Beta(8, 1), Beta(8, 2), Beta(8, 3), Beta(8, 4), and each press leaves a note for one frame ("One more success: the blue / curve moved towards 1.", "One more failure: the blue / curve moved towards 0.")',
      err is None and sm[1] == 'Data: 1 success in 1 trial' and sm[2] == 'Data: 2 successes in 2 trials' and sm[-1] == 'Data: 7 successes in 10 trials'
      and post == ['Beta(1, 1)'] + ['Beta(%d, 1)' % i for i in range(2, 9)] + ['Beta(8, 2)', 'Beta(8, 3)', 'Beta(8, 4)']
      and notes(pg[1]) == ['One more success: the blue', 'curve moved towards 1.'] and notes(pg[-1]) == ['One more failure: the blue', 'curve moved towards 0.']
      and notes(pg[0]) == ['Drag the red marker.  The Up', 'and Down keys add a case too.'], (sm, post, notes(pg[1]), notes(pg[-1])))
want = [(40, 206, 'Posterior'), (52, 206, 'Beta(8, 4)'), (64, 206, 'mean 0.6667'), (78, 206, '95% credible:'), (90, 206, iv(lo, hi)), (104, 206, '95% Wilson CI:'), (116, 206, iv(wl, wh)),
        (130, 206, "Data's weight"), (142, 206, '83.3%'), (156, 206, 'At the marker,'), (168, 206, 'p = 0.500'), (180, 206, 'below'), (180, 264, 'above'),
        (192, 206, p4(stats.beta.cdf(0.5, 8, 4))), (192, 264, p4(stats.beta.sf(0.5, 8, 4)))]
check('B6 after 7 successes in 10 trials with a flat prior the numbers at the right are SciPy\'s: Beta(8, 4), mean 0.6667, 95%% credible %s, 95%% Wilson CI %s, Data\'s weight 83.3%%, and at p = 0.500 the chance below, %s, beside the chance above, %s; '
      'BY_POST holds the same numbers in full' % (iv(lo, hi), iv(wl, wh), p4(stats.beta.cdf(0.5, 8, 4)), p4(stats.beta.sf(0.5, 8, 4))),
      panel(c) == want and np.allclose(G(h, 'BY_POST'), [8, 4, 8 / 12, lo, hi, stats.beta.cdf(0.5, 8, 4), stats.beta.sf(0.5, 8, 4)], atol=1e-12), (panel(c), want, G(h, 'BY_POST')))
h, res, err = run(lambda h: h.tap(*BS).tap(*BS).tap(*BF).tap(*BR).tap(*BF))
pg = h.pages[1:]
check('B7 the three buttons under the chart do the same by touch: + Success twice and + Failure once give "Data: 2 successes in 3 trials" and Beta(3, 2); Reset clears the data and keeps the prior '
      '("The data were cleared, so the / posterior is the prior again."); + Failure then gives "Data: 0 successes in 1 trial" and Beta(1, 2)',
      err is None and [one(p, 6, 16) for p in pg] == ['Data: none yet.  Tap + Success or + Failure.', 'Data: 1 success in 1 trial', 'Data: 2 successes in 2 trials', 'Data: 2 successes in 3 trials',
                                                      'Data: none yet.  Tap + Success or + Failure.', 'Data: 0 successes in 1 trial']
      and one(pg[3], 206, 52) == 'Beta(3, 2)' and notes(pg[4]) == ['The data were cleared, so the', 'posterior is the prior again.'] and one(pg[5], 206, 52) == 'Beta(1, 2)' and h.leftover() == ([], [], []),
      ([one(p, 6, 16) for p in pg], notes(pg[4])))
h, res, err = run(then(data({'dtK': 9999, 'dtN': 10000}), lambda h: h.press('Up').tap(*BF)))
check('B8 the data hold 10,000 cases at most: with 9,999 successes in 10,000 trials another success or failure is refused with the note "The data hold 10,000 cases, / the most that BayesLab takes." and nothing changes',
      err is None and (G(h, 'byK1'), G(h, 'byN1')) == (9999, 10000) and notes(h.pages[-1]) == ['The data hold 10,000 cases,', 'the most that BayesLab takes.']
      and one(h.pages[-1], 6, 16) == 'Data: 9,999 successes in 10,000 trials', (G(h, 'byK1'), G(h, 'byN1'), notes(h.pages[-1])))

# ---- B9 the curves and the shading, drawn from the kept list
h, res, err = run(then(prior_own({'prA': 2.5, 'prB': 7}), ups(7, 3)))
c = h.pages[-1]
cy = G(h, 'byCY'); xs = np.linspace(0, 1, 65)
dev = max(max(abs(cy[i] - stats.beta.pdf(xs[i], 2.5, 7)), abs(cy[65 + i] - stats.beta.pdf(xs[i], 8, 4)), abs(cy[130 + i] - stats.beta.pdf(xs[i], 9.5, 10))) for i in range(65))
ym = G(h, 'byYM'); top = max(max(stats.beta.pdf(xs, 2.5, 7)), max(stats.beta.pdf(xs, 8, 4)), max(stats.beta.pdf(xs, 9.5, 10)))
cl, chh = stats.beta.ppf(0.025, 9.5, 10), stats.beta.isf(0.025, 9.5, 10)
cols = sorted(s_.args[0] for s_ in c.shapes if s_.cmd == 'LINE_P' and len(s_.args) == 5 and int(s_.args[4]) == SHD)
ypost = lambda v: max(47, min(149, int(150 - (v / ym) * 104 + 0.5)))
tops = {int(s_.args[0]): int(s_.args[1]) for s_ in c.shapes if s_.cmd == 'LINE_P' and len(s_.args) == 5 and int(s_.args[4]) == SHD}
xm = xpix(0.5, 0, 1)
dots = [s_.args for s_ in c.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 5 and s_.args[2] - s_.args[0] == 4 and s_.args[3] - s_.args[1] == 4]
check('B9 with the prior Beta(2.5, 7) and 7 successes in 10 trials the chart keeps three curves at 65 points each: the prior Beta(2.5, 7), the data alone Beta(8, 4) and the posterior Beta(9.5, 10), all SciPy\'s beta.pdf '
      '(largest difference %.1e); the top of the chart stands for 1.06 times the tallest point; the credible interval %s is shaded one pixel column at a time from pixel %d to pixel %d, each column from the posterior curve down; '
      'and the dot on the red marker stands on the posterior curve' % (dev, iv(cl, chh), xpix(cl, 0, 1), xpix(chh, 0, 1)),
      err is None and dev < 1e-9 and abs(ym - 1.06 * top) < 1e-9 and cols == list(range(xpix(cl, 0, 1), xpix(chh, 0, 1) + 1)) and G(h, 'byUse') == [1, 1, 1]
      and abs(tops[xm] - ypost(stats.beta.pdf(0.5, 9.5, 10))) <= 1 and len(dots) == 1 and abs(dots[0][1] + 2 - ypost(stats.beta.pdf(0.5, 9.5, 10))) <= 1 and dots[0][0] + 2 == xm,
      (dev, ym, top, cols[:2], cols[-2:], xpix(cl, 0, 1), xpix(chh, 0, 1), tops.get(xm), dots))

# ---- B10 the marker: keys, finger, typed
xv = lambda x_: round((x_ - 12) / 188, 3)
h, res, err = run(lambda h: h.press('Right', 'Right', 'Left').drag([(100, 100), (120, 100), (150, 101)]).tap(60, 90))
mks = [one(p, 206, 168) for p in h.pages[1:]]
mks = [m_ for i_, m_ in enumerate(mks) if i_ == 0 or m_ != mks[i_ - 1]]
check('B10 Right, Right, Left move the marker by one step of 0.05 (0.500, 0.550, 0.600, 0.550); a finger on the chart takes the marker with it (%s at pixels 100, 120, 150), and a tap at pixel 60 moves it to %s'
      % ([xv(100), xv(120), xv(150)], xv(60)), err is None and mks == ['p = 0.500', 'p = 0.550', 'p = 0.600', 'p = 0.550'] + ['p = %.3f' % xv(v) for v in (100, 120, 150, 60)], mks)
h, res, err = run(then(ups(7, 3), lambda h: h.tap(250, 120).answer({'tmV': 0.25}).tap(250, 60).answer(CANCEL).tap(250, 150).answer({'tmV': 1.5}).tap(100, 10).tap(100, 200).tap(250, 30)))
inp = h.inputs
check('B11 a tap on the numbers at the right opens the form "The marker" ("Proportion p:"); 0.25 moves the marker, and the two chances there are SciPy\'s (%s below, %s above); Cancel moves nothing; 1.5 is refused with the chart\'s range in the sentence (%r) '
      'and moves nothing; a tap on the title, on the note under the buttons or above the numbers does nothing' % (p4(stats.beta.cdf(0.25, 8, 4)), p4(stats.beta.sf(0.25, 8, 4)), boxes(h)[0] if boxes(h) else None),
      err is None and len(inp) == 3 and inp[0].title == 'The marker' and inp[0].labels == ['Proportion p:'] and G(h, 'byMk') == 0.25 and len(boxes(h)) == 1
      and boxes(h)[0] == 'The chart runs from 0.000 to 1.000, so the marker was not moved.  The Wider key shows more.' and h.leftover() == ([], [], [])
      and at(h.pages[-1], 206, 192) == [p4(stats.beta.cdf(0.25, 8, 4))] and at(h.pages[-1], 264, 192) == [p4(stats.beta.sf(0.25, 8, 4))], (boxes(h), G(h, 'byMk'), h.leftover(), at(h.pages[-1], 206, 192)))

# ---- B12 Closer and Wider, to both ends
h, res, err = run(lambda h: h.tap(*K4))
check('B12 Closer zooms about the marker: from the whole scale the window becomes 0.3 to 0.7 around p = 0.500, the marker stays where it was, and the window is the student\'s from then on (the program no longer moves it)',
      err is None and (G(h, 'byX0'), G(h, 'byX1'), G(h, 'byMk'), G(h, 'byAw')) == (0.3, 0.7, 0.5, 0), (G(h, 'byX0'), G(h, 'byX1'), G(h, 'byMk'), G(h, 'byAw')))
def taps(pt, n):
    def go(h):
        for _ in range(n): h.tap(*pt)
        return h
    return go
h, res, err = run(taps(K4, 12))
ws = G(h, 'byW'); mkt = [t for t in h.pages[-1].texts if t.x == 206 and t.y == 168][0]
check('B13 Closer steps the half-width down the 1-2-5 ladder from 0.5 to 0.0002 (10 presses) and then stops with the note "The chart cannot go / any closer than this."; at that width the marker reads %r, %d pixels wide, inside the 112 pixels at the right'
      % (mkt.text, px(mkt.text, 1)), err is None and abs(ws - 0.0002) < 1e-15 and notes(h.pages[-1]) == ['The chart cannot go', 'any closer than this.'] and not h.pages[-3].has('The chart cannot go')
      and px(mkt.text, 1) <= 112 and mkt.text == 'p = 0.500000', (ws, notes(h.pages[-1]), mkt.text))
h, res, err = run(lambda h: h.press(*(['Plus'] * 3 + ['Minus'] * 4)))
check('B14 the + and − keys do the same as Closer and Wider: three presses of + give a half-width of 0.05, three of − bring the whole scale back, and a fourth leaves the note "The chart already shows / every value from 0 to 1."',
      err is None and (G(h, 'byX0'), G(h, 'byX1'), G(h, 'byW')) == (0, 1, 0.5) and notes(h.pages[-1]) == ['The chart already shows', 'every value from 0 to 1.'] and not h.pages[-2].has('The chart already shows')
      and abs(G(run(lambda h: h.press('Plus', 'Plus', 'Plus'))[0], 'byW') - 0.05) < 1e-15, (G(h, 'byX0'), G(h, 'byX1'), notes(h.pages[-1])))
h, res, err = run(lambda h: h.tap(250, 120).answer({'tmV': 0.95}).tap(*K4).tap(*K4))
check('B15 near an end of the scale the window is pushed back inside 0 to 1: with the marker at 0.95, Closer gives 0.6 to 1 and Closer again 0.8 to 1, and the marker stays at 0.95',
      err is None and np.allclose((G(h, 'byX0'), G(h, 'byX1'), G(h, 'byMk')), (0.8, 1.0, 0.95), atol=1e-12) and one(h.pages[-2], 206, 168) == 'p = 0.950', (G(h, 'byX0'), G(h, 'byX1'), G(h, 'byMk')))

# ---- B16 the prior
h, res, err = run(lambda h: h.tap(*K1).choose(0).tap(*K1).choose(3).answer(CANCEL))
c0 = h.chooses[0]
check('B16 Prior opens the menu "The prior for the proportion" (Flat: Beta(1, 1) / Jeffreys: Beta(0.5, 0.5) / My own a and b); Esc changes nothing, and Cancel on the form "My own prior: Beta(a, b)" changes nothing',
      err is None and c0.title == 'The prior for the proportion' and c0.items == ['Flat: Beta(1, 1)', 'Jeffreys: Beta(0.5, 0.5)', 'My own a and b'] and h.inputs[0].title == 'My own prior: Beta(a, b)'
      and h.inputs[0].labels == ['a:', 'b:'] and state(h) == state(run()[0]) and h.leftover() == ([], [], []), (c0.title, c0.items, state(h)))
h, res, err = run(then(ups(7, 3), lambda h: h.tap(*K1).choose(2)))
c = h.pages[-1]; lo, hi = stats.beta.ppf(0.025, 7.5, 3.5), stats.beta.isf(0.025, 7.5, 3.5)
check('B17 the Jeffreys prior, Beta(0.5, 0.5), with 7 successes in 10 trials gives Beta(7.5, 3.5), mean %s, 95%% credible %s and Data\'s weight 90.9%%; the legend reads "prior Beta(0.5, 0.5)"; the prior\'s two ends, which run off any scale, '
      'are kept as 1E99 and are not counted in the height of the chart' % (q(7.5 / 11, 4), iv(lo, hi)),
      err is None and one(c, 206, 52) == 'Beta(7.5, 3.5)' and one(c, 206, 64) == 'mean ' + q(7.5 / 11, 4) and one(c, 206, 90) == iv(lo, hi) and one(c, 206, 142) == '90.9%' and one(c, 16, 28) == 'prior Beta(0.5, 0.5)'
      and G(h, 'byCY')[0] == 1e99 and G(h, 'byCY')[64] == 1e99 and G(h, 'byYM') < 10, (panel(c)[:9], G(h, 'byYM')))
REF_OWN = [({'prA': 0.4, 'prB': 2}, 'a and b must each be from 0.5 to 500, so nothing was changed.'), ({'prA': 2, 'prB': 501}, 'a and b must each be from 0.5 to 500, so nothing was changed.'),
           ({'prA': 0, 'prB': 0}, 'a and b must each be from 0.5 to 500, so nothing was changed.'), ({'prA': -3, 'prB': 2}, 'a and b must each be from 0.5 to 500, so nothing was changed.'),
           ({'prA': 1.3, 'prB': 2}, "a and b must be whole numbers or end in .5, because the calculator's F commands need that, so nothing was changed."),
           ({'prA': 2, 'prB': 2.25}, "a and b must be whole numbers or end in .5, because the calculator's F commands need that, so nothing was changed.")]
base = state(run(ups(7, 3))[0]); okk = []
for ans, msg in REF_OWN:
    h, res, err = run(then(ups(7, 3), prior_own(ans)))
    okk.append(err is None and boxes(h) == [msg] and state(h) == base and h.leftover() == ([], [], []))
h, res, err = run(then(ups(7, 3), prior_own({'prA': 500, 'prB': 0.5})))
check('B18 My own a and b: 0.4, 501, 0 and −3 are refused ("a and b must each be from 0.5 to 500, so nothing was changed."), 1.3 and 2.25 are refused because the F commands need whole or half numbers, and nothing changes; '
      '500 and 0.5, the two ends of the range, are taken and give Beta(507, 3.5)', all(okk) and err is None and one(h.pages[-1], 206, 52) == 'Beta(507, 3.5)' and (G(h, 'byA0'), G(h, 'byB0')) == (500, 0.5), (okk, boxes(h)))

# ---- B19 the data, typed
h, res, err = run(lambda h: h.tap(*K2).answer(CANCEL))
i0 = h.inputs[0]
check('B19 Data opens the form "The data: k successes in n" ("Successes k:", "Trials n:", with the ranges in the help lines); Cancel changes nothing',
      err is None and i0.title == 'The data: k successes in n' and i0.labels == ['Successes k:', 'Trials n:'] and i0.helps == ['A whole number from 0 to n', 'A whole number from 0 to 10,000']
      and state(h) == state(run()[0]), (i0.title, i0.labels, i0.helps))
MN = 'The trials must be a whole number from 0 to 10,000, so nothing was changed.'
MK = 'The successes must be a whole number from 0 to the number of trials, so nothing was changed.'
okk = []
for ans, msg in (({'dtK': 5, 'dtN': 10001}, MN), ({'dtK': 0, 'dtN': -1}, MN), ({'dtK': 5, 'dtN': 10.5}, MN), ({'dtK': 11, 'dtN': 10}, MK), ({'dtK': -1, 'dtN': 10}, MK), ({'dtK': 2.5, 'dtN': 10}, MK)):
    h, res, err = run(then(ups(2, 1), data(ans)))
    okk.append(err is None and boxes(h) == [msg] and (G(h, 'byK1'), G(h, 'byN1')) == (2, 3) and h.leftover() == ([], [], []))
h, res, err = run(data({'dtK': 339, 'dtN': 870}))
c = h.pages[-1]; a_, b_ = 340, 532; mn = a_ / (a_ + b_); sd = math.sqrt(a_ * b_ / ((a_ + b_) ** 2 * (a_ + b_ + 1)))
x0, x1 = G(h, 'byX0'), G(h, 'byX1')
check('B20 the form refuses 10,001 trials, −1 trials, 10.5 trials, 11 successes in 10 trials, −1 successes and 2.5 successes, each with its sentence, and nothing changes; 339 of 870 is taken: Beta(340, 532), mean %s, '
      'and the program moves the window to %s to %s, which holds the posterior\'s mean and six of its standard deviations each way (%.4f to %.4f) between round numbers' % (q(mn, 4), tnum(x0), tnum(x1), mn - 6 * sd, mn + 6 * sd),
      all(okk) and err is None and one(c, 206, 52) == 'Beta(340, 532)' and one(c, 206, 64) == 'mean ' + q(mn, 4) and x0 <= mn - 6 * sd and x1 >= mn + 6 * sd and (x1 - x0) <= 2.25 * 12 * sd
      and abs(x0 / 0.05 - round(x0 / 0.05)) < 1e-9 and abs(x1 / 0.05 - round(x1 / 0.05)) < 1e-9 and one(c, 6, 16) == 'Data: 339 successes in 870 trials', (okk, x0, x1, panel(c)[:3]))

# ---- B21 the level
h, res, err = run(then(ups(7, 3), lambda h: h.tap(*K3).choose(0).tap(*K3).choose(1)))
c = h.pages[-1]; cz = h.chooses[0]
h2, res2, err2 = run(then(ups(7, 3), lambda h: h.tap(*K3).choose(3)))
c2 = h2.pages[-1]
check('B21 Level opens the menu "Level of the two intervals" (90%% / 95%% / 99%%); Esc changes nothing; 90%% gives "90%% credible:" %s and "90%% Wilson CI:" %s, and 99%% gives %s and %s, all SciPy\'s and statsmodels\''
      % (iv(stats.beta.ppf(0.05, 8, 4), stats.beta.isf(0.05, 8, 4)), iv(*wilson(7, 10, 0.90)), iv(stats.beta.ppf(0.005, 8, 4), stats.beta.isf(0.005, 8, 4)), iv(*wilson(7, 10, 0.99))),
      err is None and err2 is None and cz.title == 'Level of the two intervals' and cz.items == ['90%', '95%', '99%'] and one(h.pages[-2], 206, 78) == '95% credible:'
      and [one(c, 206, y_) for y_ in (78, 90, 104, 116)] == ['90% credible:', iv(stats.beta.ppf(0.05, 8, 4), stats.beta.isf(0.05, 8, 4)), '90% Wilson CI:', iv(*wilson(7, 10, 0.90))]
      and [one(c2, 206, y_) for y_ in (78, 90, 104, 116)] == ['99% credible:', iv(stats.beta.ppf(0.005, 8, 4), stats.beta.isf(0.005, 8, 4)), '99% Wilson CI:', iv(*wilson(7, 10, 0.99))],
      ([one(c, 206, y_) for y_ in (78, 90, 104, 116)], [one(c2, 206, y_) for y_ in (78, 90, 104, 116)]))

# ---- B22 the menu
h, res, err = run(lambda h: h.press('Enter').choose(0).tap(*K6).choose(8))
cm = h.chooses[0]
check('B22 Enter and soft key 6 open the menu "BayesLab" with eight items, all in sight (A proportion / A mean (σ known) / Two proportions / Type the marker\'s value / Show every number / Load an example / Help / Quit); Esc changes nothing; Quit ends the program',
      err is None and cm.title == 'BayesLab' and cm.items == ['A proportion', 'A mean (σ known)', 'Two proportions', "Type the marker's value", 'Show every number', 'Load an example', 'Help', 'Quit']
      and len(h.chooses) == 2 and h.chooses[1].items == cm.items and h.leftover() == ([], [], []) and res.startswith('BayesLab: a proportion'), (cm.items, h.leftover()))
h, res, err = run(then(ups(7, 3), menu(4), lambda h: h.answer({'tmV': 0.75})))
check('B23 Menu, Type the marker\'s value opens the same form as a tap on the numbers, and 0.75 moves the marker', err is None and h.inputs[0].title == 'The marker' and G(h, 'byMk') == 0.75 and one(h.pages[-1], 206, 168) == 'p = 0.750')

# ---- B24 Show every number: a proportion
h, res, err = run(then(prior_own({'prA': 2.5, 'prB': 7}), ups(7, 3), menu(5)))
sp = [p for p in h.pages if p.has('Every number: a proportion')][0]
a_, b_ = 9.5, 10; mn = a_ / (a_ + b_); sd = math.sqrt(a_ * b_ / ((a_ + b_) ** 2 * (a_ + b_ + 1)))
wl, wh = wilson(7, 10, 0.95)
want = ['Every number: a proportion', 'Prior: Beta(2.5, 7), which counts as much as 9.5 cases', 'Data: 7 successes in 10 trials, proportion 0.7000', 'Posterior: Beta(9.5, 10)',
        'mean %s, median %s, SD %s' % (q(mn, 4), q(stats.beta.median(a_, b_), 4), q(sd, 4)), 'most believable value (the mode) ' + q((a_ - 1) / (a_ + b_ - 2), 4),
        '95% credible interval (equal tails):  ' + iv(stats.beta.ppf(0.025, a_, b_), stats.beta.isf(0.025, a_, b_)), '95% Wilson confidence interval:  ' + iv(wl, wh),
        "Data's weight in the posterior mean: 51.3%", 'At the marker, p = 0.500:', 'P(p < 0.500) %s     P(p > 0.500) %s' % (pe(stats.beta.cdf(0.5, a_, b_)), pe(stats.beta.sf(0.5, a_, b_))),
        'The list BY_POST holds a, b, the mean, the credible', 'interval and these two chances.', 'tap or key = back to the chart']
check('B24 Menu, Show every number, for a proportion (prior Beta(2.5, 7), 7 successes in 10 trials): the prior with the cases that it counts as much as, the data with the sample\'s proportion, the posterior Beta(9.5, 10) with its mean, median, SD and mode, '
      'both intervals, the data\'s weight, and at the marker the chance below beside the chance above, every number SciPy\'s: %s' % want[4:8], err is None and [t.text for t in sp.texts] == want, [t.text for t in sp.texts])
h, res, err = run(then(lambda h: h.tap(*K1).choose(2), menu(5)))
sp = [p for p in h.pages if p.has('Every number: a proportion')][0]
check('B25 the same page with the Jeffreys prior and no data: "which counts as much as 1 case", "Data: none yet", "the curve has no single peak inside the scale", and "A confidence interval needs data."',
      err is None and sp.has('Prior: Beta(0.5, 0.5), which counts as much as 1 case') and sp.has('Data: none yet') and sp.has('the curve has no single peak inside the scale') and sp.has('A confidence interval needs data.')
      and not sp.has('1 cases'), [t.text for t in sp.texts])

# ---- B26 help
h, res, err = run(lambda h: h.press('Enter').choose(7).press('Enter', 'Enter', 'Enter', 'Enter', 'Enter', 'Enter'))
hp = [p for p in h.pages if p.texts[0].text.startswith('BayesLab help')]
ttl = [p.texts[0].text for p in hp]; foot = [p.texts[-1].text for p in hp]
check('B26 Help shows six pages, each headed "BayesLab help n/6: <topic>", each with a footer that says what a key does, and the sixth goes back to the chart: %s' % ttl,
      err is None and ttl == ['BayesLab help 1/6: What the curves are', 'BayesLab help 2/6: The chart and its keys', 'BayesLab help 3/6: The prior', 'BayesLab help 4/6: Two kinds of interval',
                              'BayesLab help 5/6: A mean, and two proportions', 'BayesLab help 6/6: How the numbers are made']
      and foot == ['%d/6, tap or key = next page, Esc = back' % i for i in range(1, 6)] + ['6/6, tap or key = back to the chart'] and h.pages[-1].has('A proportion: prior to posterior') and h.leftover() == ([], [], []), (ttl, foot))
okk = []
for kk in range(1, 6):
    h, res, err = run(lambda h: h.press('Enter').choose(7).press(*(['Enter'] * (kk - 1) + ['Esc', 'Right'])))
    hp = [p for p in h.pages if p.texts[0].text.startswith('BayesLab help')]
    okk.append(err is None and len(hp) == kk and one(h.pages[-1], 206, 168) == 'p = 0.550')
check('B27 Esc on any of the first five help pages goes straight back to the chart, which then answers its keys as before (the Right key moves the marker)', all(okk), okk)
allhelp = [t for p in run(lambda h: h.press('Enter').choose(7).press(*(['Enter'] * 6)))[0].pages if p.texts[0].text.startswith('BayesLab help') for t in p.texts]
keys_named = ['Prior =', 'Data =', 'Level =', 'Closer, Wider', '+ Success, + Failure', 'Reset =', 'Left, Right keys', 'Menu (or Enter)', 'Esc = leave BayesLab']
check('B28 the help names every soft key, button and key that the chart answers (%s), and no line of the help is wider than the 296 pixels of its page at the measured glyph widths (the widest is %d)'
      % (', '.join(keys_named), max(px(t.text, t.font) for t in allhelp)), all(any(k_ in t.text for t in allhelp) for k_ in keys_named) and max(px(t.text, t.font) for t in allhelp) <= 296,
      sorted(((px(t.text, t.font), t.text) for t in allhelp), reverse=True)[:3])

# ---- B29 the examples
h, res, err = run(lambda h: h.press('Enter').choose(6).choose(0))
ce = h.chooses[1]
check('B29 Menu, Load an example opens "Load an example" (A coin: 7 heads in 10 tosses / The same coin, a strong prior / Grand juries (Castaneda 1977) / Rossi: re-arrest, aid or none / Made-up scores (a mean)); Esc changes nothing',
      err is None and ce.title == 'Load an example' and ce.items == ['A coin: 7 heads in 10 tosses', 'The same coin, a strong prior', 'Grand juries (Castaneda 1977)', 'Rossi: re-arrest, aid or none', 'Made-up scores (a mean)']
      and state(h) == state(run()[0]), ce.items)
def example(n): return lambda h: h.press('Enter').choose(6).choose(n)
h, res, err = run(example(1)); c1 = h.pages[-1]
h2, res2, err2 = run(example(2)); c2 = h2.pages[-1]
lo, hi = stats.beta.ppf(0.025, 37, 33), stats.beta.isf(0.025, 37, 33)
check('B30 example 1, the made-up coin: 7 successes in 10 trials with a flat prior, Beta(8, 4), and the note "Made up: a coin shows 7 heads / in 10 tosses.  Is p = 0.5?"; example 2, the same coin with the prior Beta(30, 30): '
      'Beta(37, 33), mean %s, 95%% credible %s beside the same Wilson interval as before, Data\'s weight 14.3%%, and the note "The prior Beta(30, 30) counts / as much as 60 tosses."' % (q(37 / 70, 4), iv(lo, hi)),
      err is None and err2 is None and one(c1, 206, 52) == 'Beta(8, 4)' and notes(c1) == ['Made up: a coin shows 7 heads', 'in 10 tosses.  Is p = 0.5?'] and one(c2, 206, 52) == 'Beta(37, 33)'
      and one(c2, 206, 64) == 'mean ' + q(37 / 70, 4) and one(c2, 206, 90) == iv(lo, hi) and one(c2, 206, 116) == one(c1, 206, 116) == iv(*wilson(7, 10, 0.95)) and one(c2, 206, 142) == '14.3%'
      and notes(c2) == ['The prior Beta(30, 30) counts', 'as much as 60 tosses.'] and one(c2, 16, 28) == 'prior Beta(30, 30)', (panel(c2)[:9], notes(c2)))
h, res, err = run(example(3)); c = h.pages[-1]
lo, hi = stats.beta.ppf(0.025, 340, 532), stats.beta.isf(0.025, 340, 532)
check('B31 example 3, Castaneda v. Partida (1977): 339 successes in 870 trials with a flat prior, Beta(340, 532), mean 0.3899, 95%% credible %s; the window is 0.35 to 0.85 and the marker stands at p = 0.791, the county\'s share, '
      'where the chance below reads "> 0.9999" beside the chance above, "< 0.0001" (SciPy: the chance above is %.1e, and BY_POST keeps it in full); the note reads "Castaneda (1977): 339 of 870. / The county was 79.1%%."'
      % (iv(lo, hi), stats.beta.sf(0.791, 340, 532)),
      err is None and one(c, 6, 16) == 'Data: 339 successes in 870 trials' and one(c, 206, 52) == 'Beta(340, 532)' and one(c, 206, 90) == iv(lo, hi) and (G(h, 'byX0'), G(h, 'byX1'), G(h, 'byMk')) == (0.35, 0.85, 0.791)
      and one(c, 206, 168) == 'p = 0.791' and one(c, 206, 192) == '> 0.9999' and one(c, 264, 192) == '< 0.0001' and notes(c) == ['Castaneda (1977): 339 of 870.', 'The county was 79.1%.']
      and abs(G(h, 'BY_POST')[6] / stats.beta.sf(0.791, 340, 532) - 1) < 1e-9, (panel(c), G(h, 'byX0'), G(h, 'byX1'), G(h, 'BY_POST')))

# ---- B32 a mean with sigma known
def mean_(): return lambda h: h.press('Enter').choose(2)
h, res, err = run(mean_()); c = h.pages[-1]
w0, w1 = 1 / 25, 25 / 225; pm = (w0 * 100 + w1 * 106) / (w0 + w1); ps = math.sqrt(1 / (w0 + w1)); dw = w1 / (w0 + w1); z = stats.norm.isf(0.025)
x0, x1, mk = G(h, 'byX0'), G(h, 'byX1'), G(h, 'byMk')
want = [(40, 206, 'Posterior'), (52, 206, 'mean %.2f' % pm), (64, 206, 'SD %.3f' % ps), (78, 206, '95% credible:'), (90, 206, '%.2f to %.2f' % (pm - z * ps, pm + z * ps)), (104, 206, '95% z-interval:'),
        (116, 206, '%.2f to %.2f' % (106 - z * 3, 106 + z * 3)), (130, 206, "Data's weight"), (142, 206, '%.1f%%' % (100 * dw)), (156, 206, 'At the marker,'), (168, 206, 'μ = %.1f' % mk), (180, 206, 'below'), (180, 264, 'above'),
        (192, 206, p4(stats.norm.cdf(mk, pm, ps))), (192, 264, p4(stats.norm.sf(mk, pm, ps)))]
check('B32 Menu, A mean (σ known): "A mean: prior to posterior", "Data: x̄ = 106, n = 25, σ = 15", the legend "prior: mean 100, SD 5"; the numbers at the right are the textbook\'s: mean %.2f, SD %.3f, 95%% credible %.2f to %.2f, 95%% z-interval %.2f to %.2f, '
      'Data\'s weight %.1f%%; the window, %s to %s, has round ends and holds the posterior, the data\'s own curve and the prior\'s middle; at the marker the chance below stands beside the chance above; BY_POST holds {mean, SD, the two limits, the two chances}'
      % (pm, ps, pm - z * ps, pm + z * ps, 106 - z * 3, 106 + z * 3, 100 * dw, tnum(x0), tnum(x1)),
      err is None and c.has('A mean: prior to posterior') and one(c, 6, 16) == 'Data: ' + chr(57344) + ' = 106, n = 25, σ = 15' and one(c, 16, 28) == 'prior: mean 100, SD 5' and panel(c) == want
      and x0 <= pm - 4 * ps and x1 >= pm + 4 * ps and x0 <= 100 - 5 and x1 >= 106 + 9 and x0 == round(x0) and x1 == round(x1) and (x1 - x0) <= 40
      and np.allclose(G(h, 'BY_POST'), [pm, ps, pm - z * ps, pm + z * ps, stats.norm.cdf(mk, pm, ps), stats.norm.sf(mk, pm, ps)], atol=1e-10) and G(h, 'byUse') == [1, 1, 1], (panel(c), want, x0, x1, one(c, 6, 16)))
bar = [s_.args for s_ in c.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6 and s_.args[1] == 172 and s_.args[3] == 186]
cut = int(12 + 188 * (1 - dw) + 0.5)
check('B33 under the chart of a mean a bar is cut where the prior\'s weight ends and the data\'s begins: the gray part runs from pixel 12 to pixel %d of 200 (the prior\'s %.1f%%), with "prior" written in the gray part and "data" in the green part; the three buttons of A proportion are not drawn'
      % (cut, 100 * (1 - dw)), len(bar) == 2 and [b_[2] for b_ in bar] == [200, cut] and at(c, 16, 174) == ['prior'] and at(c, cut + 4, 174) == ['data'] and not c.has('+ Success') and not c.has('Reset'), (bar, cut))
cy = G(h, 'byCY'); xs = np.linspace(x0, x1, 65)
dev = max(max(abs(cy[i] - stats.norm.pdf(xs[i], 100, 5)), abs(cy[65 + i] - stats.norm.pdf(xs[i], 106, 3)), abs(cy[130 + i] - stats.norm.pdf(xs[i], pm, ps))) for i in range(65))
check('B34 the three curves of a mean are norm.pdf\'s: the prior (mean 100, SD 5), the data alone (mean 106, SD 15/√25 = 3) and the posterior (largest difference %.1e)' % dev, dev < 1e-12)
h, res, err = run(then(mean_(), lambda h: h.tap(*K1).choose(0).tap(*K1).choose(2).answer(CANCEL)))
cp = h.chooses[1]; ip = h.inputs[0]
check('B35 Prior, for a mean, opens "The prior for the mean" (Flat: no prior knowledge / Normal: a mean and an SD); Esc changes nothing; Normal opens the form "A normal prior for the mean" ("Prior mean:", "Prior SD:"), and Cancel changes nothing',
      err is None and cp.title == 'The prior for the mean' and cp.items == ['Flat: no prior knowledge', 'Normal: a mean and an SD'] and ip.title == 'A normal prior for the mean' and ip.labels == ['Prior mean:', 'Prior SD:']
      and ip.helps == ['What you expect: from −10,000 to 10,000', 'How unsure you are: from 0.0001 to 1,000'] and state(h)[1:] == state(run()[0])[1:], (cp.items, ip.labels, ip.helps))
h, res, err = run(then(mean_(), lambda h: h.tap(*K1).choose(1))); c = h.pages[-1]
bar = [s_.args for s_ in c.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6 and s_.args[1] == 172 and s_.args[3] == 186]
check('B36 a flat prior for a mean: the posterior is the data\'s own curve (mean 106.00, SD 3.000), the credible interval and the z-interval are the same numbers (%.2f to %.2f), Data\'s weight is 100.0%%, the legend reads "prior: flat, not drawn", '
      'no prior curve is kept, and the bar is all "data"' % (106 - z * 3, 106 + z * 3),
      err is None and one(c, 206, 52) == 'mean 106.00' and one(c, 206, 64) == 'SD 3.000' and one(c, 206, 90) == one(c, 206, 116) == '%.2f to %.2f' % (106 - z * 3, 106 + z * 3) and one(c, 206, 142) == '100.0%'
      and one(c, 16, 28) == 'prior: flat, not drawn' and G(h, 'byUse') == [0, 1, 1] and len(bar) == 1 and at(c, 16, 174) == ['data'], (panel(c)[:9], G(h, 'byUse'), bar, at(c, 16, 174)))
def prior_n(ans): return then(mean_(), lambda h: h.tap(*K1).choose(2).answer(ans))
REFP = [({'prA': 10001, 'prB': 5}, 'The prior mean must be from −10,000 to 10,000, so nothing was changed.'), ({'prA': -10000.5, 'prB': 5}, 'The prior mean must be from −10,000 to 10,000, so nothing was changed.'),
        ({'prA': 100, 'prB': 0}, 'The prior SD must be from 0.0001 to 1,000, so nothing was changed.'), ({'prA': 100, 'prB': 1001}, 'The prior SD must be from 0.0001 to 1,000, so nothing was changed.'),
        ({'prA': 100, 'prB': -2}, 'The prior SD must be from 0.0001 to 1,000, so nothing was changed.'),
        ({'prA': 5000, 'prB': 0.01}, "That SD is too small beside a mean of 5,000 for the calculator's 12 digits, so nothing was changed.")]
base = state(run(mean_())[0]); okk = []
for ans, msg in REFP:
    h, res, err = run(prior_n(ans)); okk.append(err is None and boxes(h) == [msg] and state(h) == base and h.leftover() == ([], [], []))
h, res, err = run(prior_n({'prA': 90, 'prB': 2})); c = h.pages[-1]
w0, w1 = 1 / 4, 25 / 225; pm2 = (w0 * 90 + w1 * 106) / (w0 + w1); ps2 = math.sqrt(1 / (w0 + w1))
check('B37 the form refuses a prior mean of 10,001 or −10,000.5, a prior SD of 0, 1,001 or −2, and an SD of 0.01 beside a mean of 5,000 (too small for 12 digits), each with its sentence, and nothing changes; a prior of mean 90 and SD 2 is taken: '
      'posterior mean %.2f, SD %.3f, Data\'s weight %.1f%%' % (pm2, ps2, 100 * w1 / (w0 + w1)),
      all(okk) and err is None and one(c, 206, 52) == 'mean %.2f' % pm2 and one(c, 206, 64) == 'SD %.3f' % ps2 and one(c, 206, 142) == '%.1f%%' % (100 * w1 / (w0 + w1)) and one(c, 16, 28) == 'prior: mean 90, SD 2', (okk, panel(c)[:9]))
h, res, err = run(then(mean_(), lambda h: h.tap(*K2).answer(CANCEL))); idt = h.inputs[0]
check('B38 Data, for a mean, opens the form "The data: a sample mean" ("x̄ (the mean):", "n:", "σ (known):", with the ranges in the help lines); Cancel changes nothing',
      err is None and idt.title == 'The data: a sample mean' and idt.labels == [chr(57344) + ' (the mean):', 'n:', 'σ (known):']
      and idt.helps == ['The sample mean: from −10,000 to 10,000', 'The sample size: a whole number, 1 to 10,000', 'The known standard deviation: 0.0001 to 1,000'] and state(h) == base, (idt.labels, idt.helps))
def data_m(ans): return then(mean_(), lambda h: h.tap(*K2).answer(ans))
MM = 'The sample mean must be from −10,000 to 10,000, so nothing was changed.'; MS = 'The sample size must be a whole number from 1 to 10,000, so nothing was changed.'
MD = 'The standard deviation must be from 0.0001 to 1,000, so nothing was changed.'
REFD = [({'dtA': -10001, 'dtN': 25, 'dtB': 15}, MM), ({'dtA': 10000.01, 'dtN': 25, 'dtB': 15}, MM), ({'dtA': 106, 'dtN': 0, 'dtB': 15}, MS), ({'dtA': 106, 'dtN': 2.5, 'dtB': 15}, MS), ({'dtA': 106, 'dtN': 10001, 'dtB': 15}, MS),
        ({'dtA': 106, 'dtN': 25, 'dtB': 0}, MD), ({'dtA': 106, 'dtN': 25, 'dtB': 1000.5}, MD),
        ({'dtA': 5000, 'dtN': 25, 'dtB': 0.01}, "That standard deviation is too small beside a mean of 5,000 for the calculator's 12 digits, so nothing was changed.")]
okk = []
for ans, msg in REFD:
    h, res, err = run(data_m(ans)); okk.append(err is None and boxes(h) == [msg] and state(h) == base and h.leftover() == ([], [], []))
h, res, err = run(data_m({'dtA': 98.6, 'dtN': 400, 'dtB': 0.7})); c = h.pages[-1]
w0, w1 = 1 / 25, 400 / 0.49; pm3 = (w0 * 100 + w1 * 98.6) / (w0 + w1); ps3 = math.sqrt(1 / (w0 + w1))
check('B39 the form refuses a sample mean of −10,001 or 10,000.01, a sample size of 0, 2.5 or 10,001, a σ of 0 or 1,000.5, and a σ of 0.01 beside a mean of 5,000, each with its sentence, and nothing changes; '
      'x̄ = 98.6, n = 400, σ = 0.7 is taken: posterior mean %.4f, SD %.5f (three significant digits of the SD decide the decimals), and the window moves to hold the posterior' % (pm3, ps3),
      all(okk) and err is None and one(c, 206, 52) == 'mean %.4f' % pm3 and one(c, 206, 64) == 'SD %.5f' % ps3 and G(h, 'byX0') <= pm3 - 4 * ps3 and G(h, 'byX1') >= pm3 + 4 * ps3
      and one(c, 6, 16) == 'Data: ' + chr(57344) + ' = 98.6, n = 400, σ = 0.7', (okk, panel(c)[:9], G(h, 'byX0'), G(h, 'byX1')))
h, res, err = run(then(mean_(), lambda h: h.press('Up').tap(*BS).tap(*BR).press('Down')))
check('B40 in A mean the Up and Down keys add no case and say why ("A case is added one at a time / only in A proportion (Menu)."), and a tap where the buttons of A proportion stand does nothing',
      err is None and state(h) == base and notes(h.pages[-1]) == ['A case is added one at a time', 'only in A proportion (Menu).'] and h.leftover() == ([], [], [])
      and notes(h.pages[2]) == ['Drag the red marker, or press', 'the Left and Right keys.'], (state(h), [notes(p) for p in h.pages[1:]]))
h, res, err = run(then(mean_(), lambda h: h.tap(250, 120).answer({'tmV': 108}).tap(250, 120).answer({'tmV': 500}).press('Left'))); c = h.pages[-1]
check('B41 the marker of a mean: the form reads "Mean μ:"; 108 moves it; 500 is refused with the window in the sentence (%r); the Left key then moves it one step; the two chances are norm.cdf\'s' % (boxes(h)[0] if boxes(h) else None),
      err is None and h.inputs[0].labels == ['Mean μ:'] and boxes(h) == ['The chart runs from %s to %s, so the marker was not moved.  The Wider key shows more.' % ('%.1f' % x0, '%.1f' % x1)]
      and G(h, 'byMk') == 108 - G(h, 'byAs') and one(c, 206, 192) == p4(stats.norm.cdf(G(h, 'byMk'), pm, ps)) and one(c, 264, 192) == p4(stats.norm.sf(G(h, 'byMk'), pm, ps)), (boxes(h), G(h, 'byMk'), G(h, 'byAs')))
h, res, err = run(then(mean_(), taps(K4, 24)))
wn = G(h, 'byW'); mkt = [t for t in h.pages[-1].texts if t.x == 206 and t.y == 168][0]
h2, res2, err2 = run(then(mean_(), taps(K5, 16)))
check('B42 Closer on a mean stops when the half-width would pass seven digits below the size of the center (it stops at %s around %s, with "The chart cannot go / any closer than this."), where the marker reads %r in %d pixels; '
      'Wider stops at a half-width of 100,000 with "The chart cannot go / any wider than this."' % (tnum(wn), tnum(G(h, 'byCt')), mkt.text, px(mkt.text, 1)),
      err is None and err2 is None and notes(h.pages[-1]) == ['The chart cannot go', 'any closer than this.'] and 1.5e-7 * max(1, abs(G(h, 'byCt'))) <= wn < 5e-7 * max(1, abs(G(h, 'byCt'))) * 1.01 and px(mkt.text, 1) <= 112
      and G(h2, 'byW') == 100000 and notes(h2.pages[-1]) == ['The chart cannot go', 'any wider than this.'], (wn, G(h, 'byCt'), mkt.text, G(h2, 'byW'), notes(h2.pages[-1])))
h, res, err = run(then(mean_(), menu(5)))
sp = [p for p in h.pages if p.has('Every number: a mean')][0]
mk = G(h, 'byMk')
want = ['Every number: a mean', 'Prior: normal, mean 100, SD 5', 'Data: ' + chr(57344) + ' = 106, n = 25, σ = 15', 'standard error of ' + chr(57344) + ' = 3.000', 'Posterior: normal', 'mean %.2f, SD %.3f' % (pm, ps),
        '95% credible interval:', '%.2f to %.2f' % (pm - z * ps, pm + z * ps), '95% z-interval, from the data alone:', '%.2f to %.2f' % (106 - z * 3, 106 + z * 3), "Data's weight in the posterior mean: %.1f%%" % (100 * dw),
        'At the marker, μ = %.1f:' % mk, 'P(μ < marker) %s     P(μ > marker) %s' % (pe(stats.norm.cdf(mk, pm, ps)), pe(stats.norm.sf(mk, pm, ps))), 'tap or key = back to the chart']
check('B43 Show every number, for a mean: the prior, the data with the standard error, the posterior, both intervals, the data\'s weight, and at the marker both chances side by side: %s' % want[5:13],
      err is None and [t.text for t in sp.texts] == want and res == 'BayesLab: a mean, posterior mean %.2f, SD %.3f; see BY_POST' % (pm, ps), ([t.text for t in sp.texts], res))
h, res, err = run(then(mean_(), lambda h: h.tap(*K1).choose(1), menu(5)))
sp = [p for p in h.pages if p.has('Every number: a mean')][0]
check('B44 the same page with a flat prior reads "Prior: flat (no prior knowledge)", and the two intervals are the same', err is None and sp.has('Prior: flat (no prior knowledge)') and at(sp, 12, 122) == at(sp, 12, 148))

# ---- B45 two proportions
def two_(): return lambda h: h.press('Enter').choose(3)
h, res, err = run(two_()); c = h.pages[-1]
check('B45 Menu, Two proportions, with no data yet: "Two proportions: which is larger?", "Data: 0 of 0 and 0 of 0", the legend prior Beta(1, 1), group 1, group 2; each group\'s posterior is the prior, and the chance that p₁ < p₂ is 0.5000 beside the chance that p₁ > p₂, 0.5000',
      err is None and c.has('Two proportions: which is larger?') and one(c, 6, 16) == 'Data: 0 of 0 and 0 of 0' and [one(c, x_, 28) for x_ in (16, 162, 232)] == ['prior Beta(1, 1)', 'group 1', 'group 2']
      and [one(c, 206, y_) for y_ in (52, 64, 90, 102)] == ['Beta(1, 1)', 'mean 0.5000', 'Beta(1, 1)', 'mean 0.5000'] and [one(c, 262, y_) for y_ in (182, 194)] == ['0.5000', '0.5000']
      and [one(c, 206, y_) for y_ in (170, 182, 194)] == ['Chance that', 'p₁ < p₂', 'p₁ > p₂'] and res == 'BayesLab: two proportions, P(p1 > p2) = 0.5000, P(p1 < p2) = 0.5000; see BY_POST', (panel(c), res))
h, res, err = run(then(two_(), lambda h: h.tap(*K2).answer(CANCEL))); i2 = h.inputs[0]
base3 = state(run(two_())[0])
check('B46 Data, for two proportions, opens the form "The data: two groups" (Group 1, k: / Group 1, n: / Group 2, k: / Group 2, n:); Cancel changes nothing',
      err is None and i2.title == 'The data: two groups' and i2.labels == ['Group 1, k:', 'Group 1, n:', 'Group 2, k:', 'Group 2, n:'] and state(h) == base3
      and i2.helps == ["Group 1's successes: 0 to its n", "Group 1's trials: a whole number, 0 to 10,000", "Group 2's successes: 0 to its n", "Group 2's trials: a whole number, 0 to 10,000"], (i2.labels, i2.helps))
def data2(k1, n1, k2, n2): return then(two_(), lambda h: h.tap(*K2).answer({'dtK': k1, 'dtN': n1, 'dtA': k2, 'dtB': n2}))
M2N = "Each group's trials must be a whole number from 0 to 10,000, so nothing was changed."; M2K = "Each group's successes must be a whole number from 0 to that group's trials, so nothing was changed."
okk = []
for args, msg in (((5, 10001, 5, 10), M2N), ((5, 10, 5, -1), M2N), ((5, 10.5, 5, 10), M2N), ((5, 10, 5, 10.5), M2N), ((11, 10, 5, 10), M2K), ((5, 10, 11, 10), M2K), ((-1, 10, 5, 10), M2K), ((5, 10, 2.5, 10), M2K)):
    h, res, err = run(data2(*args)); okk.append(err is None and boxes(h) == [msg] and state(h) == base3 and h.leftover() == ([], [], []))
h, res, err = run(data2(48, 216, 66, 216)); c = h.pages[-1]
gt = pgt_ref(49, 169, 67, 151); mk = G(h, 'byMk'); x0, x1 = G(h, 'byX0'), G(h, 'byX1')
want = [(40, 216, 'Group 1'), (52, 206, 'Beta(49, 169)'), (64, 206, 'mean ' + q(49 / 218, 4)), (78, 216, 'Group 2'), (90, 206, 'Beta(67, 151)'), (102, 206, 'mean ' + q(67 / 218, 4)),
        (170, 206, 'Chance that'), (182, 206, 'p₁ < p₂'), (182, 262, p4(1 - gt)), (194, 206, 'p₁ > p₂'), (194, 262, p4(gt)),
        (118, 206, 'At p = %.3f:' % mk), (130, 218, 'below'), (130, 268, 'above'), (142, 218, t4(stats.beta.cdf(mk, 49, 169))), (142, 268, t4(stats.beta.sf(mk, 49, 169))),
        (154, 218, t4(stats.beta.cdf(mk, 67, 151))), (154, 268, t4(stats.beta.sf(mk, 67, 151)))]
check('B47 the form refuses 10,001, −1 and 10.5 trials in either group, and 11 successes in 10 trials, −1 and 2.5 successes in either group, each with its sentence, and nothing changes; 48 of 216 and 66 of 216 are taken (the Rossi data): '
      'Beta(49, 169) and Beta(67, 151), the chance that p₁ < p₂, %s, beside the chance that p₁ > p₂, %s (QUADPACK), and at the marker, p = %.3f, the chance below beside the chance above for each group (SciPy); the window, %s to %s, holds both posteriors; '
      'BY_POST holds {49, 169, 67, 151, %.5f, %.5f}' % (p4(1 - gt), p4(gt), mk, tnum(x0), tnum(x1), gt, 1 - gt),
      all(okk) and err is None and sorted(panel(c)) == sorted(want) and x0 <= 49 / 218 - 6 * 0.0283 and x1 >= 67 / 218 + 6 * 0.0312 and x0 >= 0 and x1 <= 0.7
      and np.allclose(G(h, 'BY_POST'), [49, 169, 67, 151, gt, 1 - gt], atol=2e-7), (okk, sorted(panel(c)), sorted(want), x0, x1, G(h, 'BY_POST')))
bar = [s_.args for s_ in c.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6 and s_.args[1] == 172 and s_.args[3] == 186]
cut = int(12 + 188 * (1 - gt) + 0.5)
dots = [s_.args for s_ in c.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 5 and s_.args[2] - s_.args[0] == 4 and s_.args[3] - s_.args[1] == 4]
cy = G(h, 'byCY'); xs = np.linspace(x0, x1, 65)
dev = max(max(abs(cy[i] - stats.beta.pdf(xs[i], 1, 1)), abs(cy[65 + i] - stats.beta.pdf(xs[i], 67, 151)), abs(cy[130 + i] - stats.beta.pdf(xs[i], 49, 169))) for i in range(65))
check('B48 the bar under the chart of two proportions is cut in the proportion of the two chances: its left part, for p₁ < p₂, ends at pixel %d of 200, and "p₁ < p₂" is written in the part that is wide enough; the chart keeps the prior and the two posteriors '
      '(beta.pdf, largest difference %.1e), and a dot stands on each posterior at the marker' % (cut, dev),
      len(bar) == 2 and [b_[2] for b_ in bar] == [200, cut] and at(c, 16, 174) == ['p₁ < p₂'] and not at(c, cut + 4, 174) and dev < 1e-9 and len(dots) == 2, (bar, cut, at(c, 16, 174), dev, dots))
h, res, err = run(then(data2(48, 216, 66, 216), menu(5)))
sp = [p for p in h.pages if p.has('Every number: two proportions')][0]
from statsmodels.stats.proportion import proportions_ztest  # noqa: E402
zz, pz = proportions_ztest([48, 66], [216, 216], alternative='smaller')
want = ['Every number: two proportions', 'Prior for both groups: Beta(1, 1)', 'Group 1: 48 of 216, posterior Beta(49, 169)',
        'mean %s, 95%% credible %s' % (q(49 / 218, 4), iv(stats.beta.ppf(0.025, 49, 169), stats.beta.isf(0.025, 49, 169))), 'Group 2: 66 of 216, posterior Beta(67, 151)',
        'mean %s, 95%% credible %s' % (q(67 / 218, 4), iv(stats.beta.ppf(0.025, 67, 151), stats.beta.isf(0.025, 67, 151))), 'How sure is it which proportion is the larger one?',
        'P(p₁ < p₂) %s     P(p₁ > p₂) %s' % (pe(1 - gt), pe(gt)), 'For comparison, the z-test of two proportions:', 'z = %s;  P(Z < z) %s,  P(Z > z) %s' % (commas(zz, 3), pe(pz), pe(1 - pz)),
        'At the marker, p = %.3f:' % mk, 'group 1: below %s, above %s' % (t4(stats.beta.cdf(mk, 49, 169)), t4(stats.beta.sf(mk, 49, 169))),
        'group 2: below %s, above %s' % (t4(stats.beta.cdf(mk, 67, 151)), t4(stats.beta.sf(mk, 67, 151))), 'tap or key = back to the chart']
check('B49 Show every number, for two proportions (the Rossi data): each group with its posterior, mean and credible interval; the two chances side by side; the pooled z-test of two proportions with both of its tails '
      '(statsmodels: z = %.3f, lower tail %.4f, which TTestLabG prints as z = −1.965); and both tails at the marker for each group: %s' % (zz, pz, want[7:10]), err is None and [t.text for t in sp.texts] == want, [t.text for t in sp.texts])
h, res, err = run(then(two_(), menu(5)))
sp = [p for p in h.pages if p.has('Every number: two proportions')][0]
h2, res2, err2 = run(then(data2(0, 20, 0, 30), menu(5)))
sp2 = [p for p in h2.pages if p.has('Every number: two proportions')][0]
check('B50 with no data, or with no success in either group, the z-test cannot be worked out, and the page says so instead of dividing by zero ("the test needs data in both groups, with some / successes and some failures")',
      err is None and err2 is None and sp.has('the test needs data in both groups, with some') and sp.has('successes and some failures') and sp2.has('the test needs data in both groups, with some') and not sp2.find('z = '), [t.text for t in sp2.texts])
h, res, err = run(then(two_(), lambda h: h.tap(*K1).choose(0).tap(*K1).choose(2).press('Up').tap(*BF)))
check('B51 Prior, for two proportions, opens "The prior, for both groups" with the same three choices; Jeffreys gives both groups Beta(0.5, 0.5); the Up key and a tap where the buttons stand add no case',
      err is None and h.chooses[1].title == 'The prior, for both groups' and h.chooses[1].items == ['Flat: Beta(1, 1)', 'Jeffreys: Beta(0.5, 0.5)', 'My own a and b'] and (G(h, 'byA0'), G(h, 'byB0')) == (0.5, 0.5)
      and (G(h, 'byN1'), G(h, 'byN2')) == (0, 0) and [one(h.pages[-1], 206, y_) for y_ in (52, 90)] == ['Beta(0.5, 0.5)', 'Beta(0.5, 0.5)'], (h.chooses[1].title, G(h, 'byA0'), G(h, 'byN1')))
h, res, err = run(example(4)); c = h.pages[-1]
h5, res5, err5 = run(example(5)); c5 = h5.pages[-1]
check('B52 example 4, Rossi, Berk and Lenihan (1980), loads the same data as B47 with the note "Rossi (1980), re-arrested: 48 of / 216 with aid, 66 of 216 without."; example 5, the made-up scores, loads the mean of B32 with the note '
      '"Made-up scores: the prior says / 100, and 25 scores average 106."',
      err is None and err5 is None and one(c, 6, 16) == 'Data: 48 of 216 and 66 of 216' and one(c, 262, 182) == p4(1 - gt) and notes(c) == ['Rossi (1980), re-arrested: 48 of', '216 with aid, 66 of 216 without.']
      and one(c5, 206, 52) == 'mean %.2f' % pm and notes(c5) == ['Made-up scores: the prior says', '100, and 25 scores average 106.'], (notes(c), notes(c5)))
h, res, err = run(then(ups(7, 3), two_(), lambda h: h.press('Enter').choose(1)))
check('B53 the studies share what they can: 7 successes in 10 trials typed in A proportion are group 1 of Two proportions ("Data: 7 of 10 and 0 of 0"), and going back to A proportion finds them again',
      err is None and one(h.pages[-2], 6, 16) == 'Data: 7 of 10 and 0 of 0' and one(h.pages[-1], 6, 16) == 'Data: 7 successes in 10 trials' and one(h.pages[-1], 206, 52) == 'Beta(8, 4)', (one(h.pages[-2], 6, 16), one(h.pages[-1], 6, 16)))
h, res, err = run(data2(48, 216, 66, 216), angle='deg')
check('B54 a whole run with the current app set to Degrees gives the same two chances for the Rossi data (%s and %s)' % (p4(1 - gt), p4(gt)), err is None and np.allclose(G(h, 'BY_POST')[4:], [gt, 1 - gt], atol=2e-7), G(h, 'BY_POST'))

# ---- B55 the largest and the longest numbers that the forms take (the layout checks below read these screens)
big = []
h, res, err = run(then(prior_own({'prA': 500, 'prB': 499.5}), data({'dtK': 10000, 'dtN': 10000}), menu(5), lambda h: h.press('Enter').tap(*K4).tap(*K4).tap(*K4)))
big.append(err is None and one(h.pages[-1], 206, 52) == 'Beta(10,500, 499.5)' and one(h.pages[-1], 6, 16) == 'Data: 10,000 successes in 10,000 trials'); r1 = res
h, res, err = run(then(lambda h: h.tap(*K1).choose(2), data({'dtK': 0, 'dtN': 10000}), menu(5)))
lo, hi = stats.beta.ppf(0.025, 0.5, 10000.5), stats.beta.isf(0.025, 0.5, 10000.5)
big.append(err is None and one(h.pages[-1], 206, 52) == 'Beta(0.5, 10,000.5)' and one(h.pages[-1], 206, 90) == iv(lo, hi) and one(h.pages[-1], 206, 64) == 'mean ' + q(0.5 / 10001, 6))
h, res, err = run(then(two_(), lambda h: h.tap(*K1).choose(3).answer({'prA': 499.5, 'prB': 500}), lambda h: h.tap(*K2).answer({'dtK': 10000, 'dtN': 10000, 'dtA': 0, 'dtB': 10000}), menu(5)))
big.append(err is None and one(h.pages[-1], 262, 182) == '< 0.0001' and one(h.pages[-1], 262, 194) == '> 0.9999' and one(h.pages[-1], 6, 16) == 'Data: 10,000 of 10,000 and 0 of 10,000'); r3 = res
h, res, err = run(then(mean_(), lambda h: h.tap(*K1).choose(2).answer({'prA': -10000, 'prB': 0.1}), lambda h: h.tap(*K2).answer({'dtA': -9999.123456, 'dtN': 10000, 'dtB': 999.123456}), menu(5), lambda h: h.press('Enter').tap(*K4)))
ln_ = one(h.pages[-1], 6, 16)
big.append(err is None and ln_ == 'Data: ' + chr(57344) + ' = ' + MINUS + '9,999.123456, n = 10,000, σ = 999.123456' and px(ln_, 1) <= 310 and one(h.pages[-1], 16, 28) == 'prior'); r2 = res
h, res, err = run(then(mean_(), lambda h: h.tap(*K2).answer({'dtA': -9999.999, 'dtN': 10000, 'dtB': 0.1}), lambda h: h.tap(*K1).choose(1), menu(5)))
big.append(err is None and one(h.pages[-1], 206, 52) == 'mean ' + MINUS + '9,999.99900' and one(h.pages[-1], 206, 64) == 'SD 0.001000'); r2b = res
bls = [box_lines('BayesLab_beta_ver01', r_) for r_ in (r1, r2, r2b, r3)]
check('B55 the largest numbers that the forms take run without an error and are shown whole: a prior Beta(500, 499.5) with 10,000 successes in 10,000 trials; Jeffreys with 0 successes in 10,000 trials (mean %s, 95%% credible %s, six decimals near an end of the scale); '
      'two groups of 10,000 with every success in one of them ("< 0.0001" beside "> 0.9999"); a mean near −10,000 with nine or ten digits in each number (the longest line of data that the form allows, %d characters and %d pixels of the 310, where the legend names the prior only as "prior"). '
      'The lines that BayesLab returns then are %d to %d characters long and fit the five lines of the catalog\'s box (%s)' % (q(0.5 / 10001, 6), iv(lo, hi), len(ln_), px(ln_, 1), min(len(r_) for r_ in (r1, r2, r2b, r3)), max(len(r_) for r_ in (r1, r2, r2b, r3)), [len(b_) for b_ in bls]),
      all(big) and all(len(b_) <= 5 for b_ in bls), (big, r1, r2, r2b, r3))

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm, tight = [], []
for t, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)' % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t, px(t, int(f)), w) for t, f, w in rep_ if px(t, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the measured glyph widths)' % len(rep_), not cut, cut[:4])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
unk = sorted(set(c_ for t, f, w, x in dist for c_ in unknown_glyphs(t)))
check('D4 every text drawn above (%d different ones, on %d runs of the whole program) is no wider than its width argument and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph used was measured there'
      % (len(dist), RUNS[0]), not over and not off and not unk and len(dist) > 400, (over[:4], off[:4], unk))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item is longer than 30 characters (%d different items, the longest %d); no form label is longer than 14 characters (%d labels) and no help line longer than 47 (%d lines, the longest %d); '
      'no form title is longer than 31 (%d different titles on the 7 forms); no sentence in a message box is longer than the 131 characters of TDist3D\'s longest (%d different messages, the longest %d)'
      % (len(set(i for c_ in ALLC for i in c_.items)), max(len(i) for c_ in ALLC for i in c_.items), len(labs), len(helps), max(len(x) for x in helps), len(ititles), len(set(ALLM)), max(len(m_) for m_ in ALLM)),
      not longi and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47 and max(len(t) for t in ititles) <= 31 and len(ititles) == 6 and max(len(m_) for m_ in ALLM) <= 131,
      (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], sorted(ALLM, key=len)[-1]))
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
_new = os.path.basename(PROG); _cut = sorted(set(t for t, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%d different titles above; the longest is %r, %d characters)' % (len(titles_), max(titles_, key=len), max(len(t) for t in titles_)),
      not _cut and len(titles_) >= 6 and max(len(t) for t in titles_) <= 31, _cut[:4])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
