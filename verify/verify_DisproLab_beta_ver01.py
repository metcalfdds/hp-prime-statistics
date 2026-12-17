#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_DisproLab_beta_ver01.py -- checks DisproLab beta ver01 (17 Dec 2026, round 91), a candidate: how to measure
disproportionality.  Two groups (a table of rates and ratios, a test of proportionality, bars, the Lorenz curve), OJJDP's
Relative Rate Index stage by stage, and rates adjusted for age (direct, indirect, Mantel-Haenszel).

Roger, 17 Dec 2026: "Is there some sort of weighted statistical analysis in Crim Justice for problems like:  Group A is 10% of
the population but accounts for 50% of the crime" and "Can we make it an interactive Stata or Python program or, hey, one of our
Statisticles?"

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the four Home settings, ASCII code, LOCAL lines, typed fields, exports and prefixes, routines
     defined before use, the comma routine word for word, the words "chance" and "share" nowhere on a screen.
  A  arithmetic: every number of the three topics against python/disprolab.py (which python/test_disprolab.py checks against
     SciPy, statsmodels, exact fractions and simulation), at the examples and at thousands of random settings; the pages'
     texts at the examples, character for character; the bars, the Lorenz curve and the forest plot pixel for pixel.
  B  behaviour: every soft key and key on every page, the three forms with Cancel and every refusal, the menu, the examples,
     the settings, the six help pages, DP_VALS and the returned line.
  D  layout: text_overlap_v1, label_fit_v1, the glyph widths measured on the Virtual Calculator, the dialogs, the message
     boxes, the returned line, the soft keys, screen_text_v1, and commas.

    python3 verify/verify_DisproLab_beta_ver01.py            (a few minutes)
"""
import os, sys, io, re, json, time, math, random, warnings, subprocess
from decimal import Decimal, ROUND_HALF_UP
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(REPO, 'python'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
import disprolab as R  # noqa: E402

PROG = os.path.join('candidates', 'DisproLab_beta_ver01.txt')
NAME = 'DisproLab_beta_ver01'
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
def setg(h, name, v): h.globals_[key(h, name)] = v
def FL(h, name): return [float(x) for x in G(h, name)]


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
    """x rounded once to d decimals, a half away from zero, with commas and the minus sign that STRING writes"""
    q = Decimal(repr(float(x)))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def pw(v):
    k = math.floor(math.log10(v))
    if 10 ** k > v: k -= 1
    if 10 ** (k + 1) <= v: k += 1
    return k


def sig(v, n):
    """dqSig's text; None where the program writes the Prime's scientific form"""
    if v == 0: return '0'
    a = abs(v)
    if a >= 1e9 or a < 1e-4: return None
    k = pw(a)
    d = max(0, n - 1 - k)
    r = float(Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if d > 0 and abs(r) >= 10 ** (k + 1): d -= 1
    return fx(v, d)


def pct(v): return fx(100 * v, 1) + '%'


def trim(v, d):
    t = str(Decimal(repr(float(v))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if d > 0:
        t = t.rstrip('0').rstrip('.')
    return t


def pstr(p):
    if p < 0.0001: return 'p < 0.0001'
    if 0.9999 < p < 1: return 'p > 0.9999'
    return 'p = ' + str(Decimal(repr(p)).quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP))


def rel(a, b, tol=1e-9):
    if b is None: return a == -1
    return abs(a - b) <= tol * max(1.0, abs(b))


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('dqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of DisproLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits (Esc on a topic's table quits)"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('DisproLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]


def set2(h, NA, a, NB, b, unit=1000, alpha=0.05):
    for n_, v_ in (('dqNA', NA), ('dqA', a), ('dqNB', NB), ('dqB', b), ('dqUnit', unit), ('dqAlpha', alpha)):
        setg(h, n_, float(v_))


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names DisproLab beta ver01, the date, Roger\'s words and this script; the welcome page '
      'shows "beta ver01"', lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// DISPROLAB - beta ver01' in SRC
      and '17 Dec 2026' in SRC and 'hey, one of our' in SRC and 'verify_DisproLab_beta_ver01.py' in SRC and '"beta ver01"' in SRC)
m_ = re.search(r'EXPORT DisproLab\(\)\nBEGIN\n((?:  LOCAL[^\n]*\n)+)  ([^\n]*)', SRC)
check('S2 the first statement of DisproLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m_) and m_.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code))
loc = [l for l in lines if l.strip().startswith('LOCAL ')]
toolong = [l for l in loc if len(l.strip()[6:].rstrip(';').split(',')) > 6]
# a LOCAL line must stand at the top of its routine (after BEGIN or another LOCAL) or at file level
misplaced = []
for i, l in enumerate(lines):
    if l.strip().startswith('LOCAL ') and l.startswith('  '):
        prev = lines[i - 1].strip()
        if not (prev == 'BEGIN' or prev.startswith('LOCAL ')): misplaced.append(i + 1)
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc), not toolong and not misplaced,
      (toolong, misplaced))
inputs = re.findall(r'INPUT\(\{(.*?)\},\s*(?:"|dqAgNm)', SRC, re.S)
fields = [f for blk in inputs for f in re.findall(r'\{(\w+),\[0\]\}', blk)]
plain = [blk for blk in inputs if re.search(r'\{\s*\w+\s*,(?!\[0\])', blk)]
check('S5 the 4 INPUT calls have %d fields, every one a number field {name,[0]}' % len(fields),
      len(inputs) == 4 and len(fields) == 24 and not plain, (len(inputs), len(fields), plain))
exports = re.findall(r'^EXPORT (\w+)', SRC, re.M)
routines = re.findall(r'^(\w+)\(([^)]*)\)\s*\nBEGIN', SRC, re.M)
rnames = [r_[0] for r_ in routines]
builtins = set(l.strip().lower() for l in open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8')
               if l.strip() and not l.startswith('#'))
check('S6 only DisproLab() and DP_VALS are EXPORTed; the other %d routines begin with dq, none spelled like a built-in or the program\'s name' % len(rnames),
      exports == ['DP_VALS', 'DisproLab'] and all(n_.startswith('dq') for n_ in rnames)
      and not [n_ for n_ in rnames if n_.lower() in builtins or n_.lower() == 'disprolab'], (exports, rnames))
filevars = [v.strip() for l in lines if l.startswith('LOCAL ') for v in l[6:].rstrip(';').split(',')]
low = {}
dup = []
for n_ in rnames + filevars + ['DP_VALS', 'DisproLab']:
    if n_.lower() in low and low[n_.lower()] != n_: dup.append((n_, low[n_.lower()]))
    low[n_.lower()] = n_
check('S7 no two of the %d routines and %d variables of the file are spelled alike when case is ignored, and none is a built-in'
      % (len(rnames), len(filevars)), not dup and not [v for v in filevars if v.lower() in builtins], dup)
calls = {}
for i, l in enumerate(lines):
    for n_ in rnames:
        if re.search(r'\b%s\(' % n_, l.split('//')[0]) and not re.match(r'^%s\(' % n_, l):
            calls.setdefault(n_, i)
defline = {n_: next(i for i, l in enumerate(lines) if re.match(r'^%s\(' % n_, l)) for n_ in rnames}
late = [n_ for n_, i in calls.items() if defline[n_] > i]
unused = [n_ for n_ in rnames if n_ not in calls]
check('S8 every routine is called somewhere and every routine called is defined above its first call (%d routines)' % len(rnames),
      not late and not unused, (late, unused))
ref = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read().strip()
body = SRC[SRC.index('dqCm(cmS)'):]
body = body[:body.index('\nEND;') + 5]
check('S9 the comma routine dqCm is tools/comma_helper_reference_v1.txt word for word but the name', body.replace('dqCm(', 'HELPER(', 1) == ref)
strings = re.findall(r'"([^"\n]*)"', SRC)
bad_words = [s_ for s_ in strings if re.search(r'\bchances?\b|\bshares?\b', s_, re.I)]
check('S10 no text in quotation marks says "chance" or "share" (%d texts)' % len(strings), not bad_words, bad_words)
msgs = re.findall(r'dqMsg\((".*?")\);', SRC)
check('S11 MSGBOX is called only in dqMsg, and every one of the %d message boxes says that nothing was changed' % len(msgs),
      SRC.count('MSGBOX(') == 1 and len(msgs) >= 10 and all('so nothing was changed.' in m_ for m_ in msgs), msgs)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
h.execute('dqCalcAll()')
r = R.two_groups(10000, 500, 90000, 500)
MAP2 = [('dqPA', 'pA'), ('dqPB', 'pB'), ('dqCA', 'cA'), ('dqCB', 'cB'), ('dqDIA', 'DIA'), ('dqDIB', 'DIB'), ('dqRA', 'rA'), ('dqRB', 'rB'),
        ('dqRR', 'RR'), ('dqRRL', 'RR_lo'), ('dqRRH', 'RR_hi'), ('dqRD', 'RD'), ('dqRDL', 'RD_lo'), ('dqRDH', 'RD_hi'), ('dqXA', 'expected_A'),
        ('dqXS', 'excess'), ('dqPAF', 'PAF'), ('dqEA', 'EA'), ('dqEB', 'EB'), ('dqX2', 'chi2'), ('dqPV', 'p'), ('dqZ1', 'zstat'), ('dqGini', 'gini')]
bad = [(p_, float(G(h, p_)), r[q_]) for p_, q_ in MAP2 if not rel(float(G(h, p_)), r[q_], 1e-12 if q_ != 'p' else 1e-6)]
check('A1 the example 10% of people, 50% of counts: all 23 numbers of the two groups equal disprolab.py\'s (DI 5, rate ratio 9, '
      'CI 7.951 to 10.19, chi-square 1,777.8, PAF 4/9, Gini 0.4)', not bad, bad)
rng = random.Random(9117)
bad = []
for i in range(1500):
    NA = rng.randint(1, 10 ** rng.randint(1, 9)); NB = rng.randint(1, 10 ** rng.randint(1, 9))
    a = rng.randint(1, NA); b = rng.randint(1, NB)
    unit = rng.choice([100, 1000, 10000, 100000]); alpha = rng.choice([0.001, 0.01, 0.025, 0.05, 0.1, 0.2, 0.0123])
    set2(h, NA, a, NB, b, unit, alpha); h.execute('dqCalc2()')
    r = R.two_groups(NA, a, NB, b, unit=unit, alpha=alpha)
    for p_, q_ in MAP2:
        g_ = float(G(h, p_)); w_ = r[q_]
        if q_ == 'p':
            ok_ = abs(g_ - w_) <= 1e-6 * max(w_, 1e-300) or (w_ < 1e-200 and g_ < 1e-200)
        elif q_ in ('excess', 'PAF', 'RD', 'RD_lo', 'RD_hi', 'zstat', 'gini'):
            ok_ = abs(g_ - w_) <= 1e-7 * max(1.0, abs(w_), r['rA'] if q_.startswith('RD') else 0, a if q_ == 'excess' else 0)
        else:
            ok_ = rel(g_, w_, 1e-9)
        if not ok_: bad.append((NA, a, NB, b, p_, g_, w_))
check('A2 1,500 random settings of the two groups (people 1 to 1,000,000,000, counts 1 to the people, four rate bases, seven alphas): '
      'all 23 numbers equal disprolab.py\'s', not bad, bad[:4])

stg = R.EXAMPLE_STAGES
h = fresh(); h.execute('dqCalcAll()')
rows = R.stages(*stg)
bad = []
for k, rw in enumerate(rows):
    for p_, q_ in (('dqStRA', 'rA'), ('dqStRB', 'rB'), ('dqStRI', 'RRI'), ('dqStLo', 'lo'), ('dqStHi', 'hi')):
        if not rel(FL(h, p_)[k], rw[q_], 1e-12): bad.append((k, p_, FL(h, p_)[k], rw[q_]))
check('A3 the stages of the example: the six rates of each group, RRIs and CIs equal disprolab.py\'s (RRIs 9.00, 1.14, 1.50, 1.17, 0.964, 1.56; '
      'the CIs of the first four leave out 1)', not bad and [round(x, 3) for x in FL(h, 'dqStRI')] == [9.0, 1.143, 1.5, 1.167, 0.964, 1.556], bad)
bad = []; nnone = 0
for i in range(1200):
    pA = rng.randint(1, 10 ** rng.randint(1, 9)); pB = rng.randint(1, 10 ** rng.randint(1, 9))
    allA, allB = [pA], [pB]
    for (nm, base, bn, mult) in R.STAGES:
        za, zb = rng.random() < 0.08, rng.random() < 0.08
        allA.append(0 if za else rng.randint(0, allA[base])); allB.append(0 if zb else rng.randint(0, allB[base]))
    alpha = rng.choice([0.001, 0.05, 0.2])
    setg(h, 'dqSA', [float(v) for v in allA]); setg(h, 'dqSB', [float(v) for v in allB]); setg(h, 'dqAlpha', alpha)
    h.execute('dqCalcSt()')
    for k, rw in enumerate(R.stages(pA, pB, allA[1:], allB[1:], alpha=alpha)):
        for p_, q_ in (('dqStRA', 'rA'), ('dqStRB', 'rB'), ('dqStRI', 'RRI'), ('dqStLo', 'lo'), ('dqStHi', 'hi')):
            nnone += rw[q_] is None
            if not rel(FL(h, p_)[k], rw[q_], 1e-9): bad.append((allA, allB, k, p_, FL(h, p_)[k], rw[q_]))
check('A4 1,200 random sets of stages, with zeros at random (%d numbers not defined): every rate, RRI and CI equals disprolab.py\'s, and -1 '
      'stands where disprolab.py has none' % nnone, not bad and nnone > 200, bad[:3])

h = fresh(); h.execute('dqCalcAll()')
A = R.adjusted(R.EXAMPLE_STRATA)
MAPA = [('dqCrA', A['crude']['rA']), ('dqCrB', A['crude']['rB']), ('dqDsA', A['direct_A']), ('dqDsB', A['direct_B']), ('dqExp', A['expected_A']),
        ('dqSIR', A['SIR']), ('dqSIL', A['SIR_lo']), ('dqSIH', A['SIR_hi']), ('dqMH', A['MH']), ('dqMHL', A['MH_lo']), ('dqMHH', A['MH_hi'])]
bad = [(p_, float(G(h, p_)), w_) for p_, w_ in MAPA if not rel(float(G(h, p_)), w_, 1e-8)]
bad += [(k, FL(h, 'dqAgRR')[k], A['rows'][k]['RR']) for k in range(3) if not rel(FL(h, 'dqAgRR')[k], A['rows'][k]['RR'], 1e-12)]
check('A5 the ages of the example: crude 22.6 and 10.8, direct 15.94 and 11.36, expected 164, SIR 1.378 (1.204 to 1.570), Mantel-Haenszel '
      '1.381 (1.194 to 1.598), as disprolab.py has them', not bad and abs(float(G(h, 'dqExp')) - 164) < 1e-9, bad)
bad = []
for i in range(800):
    st_ = []
    for k in range(3):
        NA = rng.randint(1, 10 ** rng.randint(1, 9)); NB = rng.randint(1, 10 ** rng.randint(1, 9))
        st_.append((NA, rng.randint(0, NA) if rng.random() > 0.1 else 0, NB, rng.randint(0, NB) if rng.random() > 0.1 else 0))
    if sum(s[1] for s in st_) == 0 or sum(s[3] for s in st_) == 0: continue
    unit = rng.choice([100, 1000, 100000]); alpha = rng.choice([0.001, 0.05, 0.2])
    for n_, j in (('dqAgNA', 0), ('dqAgA', 1), ('dqAgNB', 2), ('dqAgB', 3)):
        setg(h, n_, [float(s[j]) for s in st_])
    setg(h, 'dqUnit', float(unit)); setg(h, 'dqAlpha', alpha)
    h.execute('dqCalcAg()')
    A = R.adjusted(st_, unit=unit, alpha=alpha)
    MAPA = [('dqCrA', A['crude']['rA']), ('dqCrB', A['crude']['rB']), ('dqDsA', A['direct_A']), ('dqDsB', A['direct_B']),
            ('dqExp', A['expected_A']), ('dqSIR', A['SIR']), ('dqSIL', A['SIR_lo']), ('dqSIH', A['SIR_hi']), ('dqMH', A['MH']),
            ('dqMHL', A['MH_lo']), ('dqMHH', A['MH_hi'])]
    for p_, w_ in MAPA:
        if not rel(float(G(h, p_)), w_, 1e-7): bad.append((st_, p_, float(G(h, p_)), w_))
    for k in range(3):
        if not rel(FL(h, 'dqAgRR')[k], A['rows'][k]['RR'], 1e-9): bad.append((st_, 'RR', k))
check('A6 800 random sets of three age groups (zeros at random): crude, direct, expected, SIR and its CI, Mantel-Haenszel and its CI, and the '
      'ratio of each age group equal disprolab.py\'s (the SIR\'s limits within 1E-7: SciPy\'s chi-square quantiles against bisection)', not bad, bad[:3])
bad = []
h = fresh()
for O in [1, 2, 3, 10, 226, 999, 1000, 1001, 5000, 10 ** 6, 10 ** 9]:
    for alpha in [0.001, 0.05, 0.2]:
        setg(h, 'dqAlpha', alpha); setg(h, 'dqZ', R.z_for(alpha))
        got = [float(v) for v in h.execute('dqPois(%d)' % O)]
        lo, hi = R.poisson_limits(O, alpha)
        if not (rel(got[0], lo, 1e-8) and rel(got[1], hi, 1e-8)): bad.append((O, alpha, got, lo, hi))
check('A7 dqPois: the exact limits up to 1,000 counts and Byar\'s above, at 33 counts and alphas, equal disprolab.py\'s', not bad, bad[:3])

# ---- the pages' texts, character for character ----
h = fresh(); h.execute('dqCalcAll()'); h.execute('dqTbl()')
got = alltext(h.pages[-1])
r = R.two_groups(10000, 500, 90000, 500)
want = ['DisproLab: two groups', 'Rates per 1,000 people;  ' + chr(945) + ' = 0.05', 'Group A', 'Group B',
        'People', '10,000', '90,000', 'Proportion of people', '0.100', '0.900', 'Count', '500', '500', 'Proportion of counts', '0.500', '0.500',
        'Rate per 1,000', '50.00', '5.556', 'DI (counts / people)', '5.000', '0.5556',
        'Rate ratio A / B = 9.000', '   95% CI 7.951 to 10.19', 'Rate difference A ' + MINUS + ' B = 44.44 per 1,000', '   95% CI 40.03 to 48.85',
        "Group A at Group B's rate: 55.56 counts, not 500", 'Excess: 444.4 of 1,000 counts, 44.4% (the PAF)']
check('A8 the Table page of the example, text for text: %d texts' % len(want), got == want, [x for x in zip(got, want) if x[0] != x[1]][:4] or (len(got), len(want)))
h.execute('dqTest()')
got = alltext(h.pages[-1])
want = ['DisproLab: in proportion?', "Expected counts if each group's counts matched its people",
        'H' + chr(8320) + ": each group's proportion of the counts equals", 'its proportion of the people (DI = 1).', 'H' + chr(8321) + ': the proportions differ.',
        'Observed', 'Expected', '(O' + MINUS + 'E)' + chr(178) + '/E', 'Group A', '500', '100.0', '1,600', 'Group B', '500', '900.0', '177.8',
        'Total', '1,000', '1,000', '1,778', chr(967) + chr(178) + ' = 1,778 with 1 df,  p < 0.0001',
        chr(945) + ' = 0.05,  critical value 3.841', 'The same test as z for one proportion: z = 42.16,', 'and z' + chr(178) + ' = ' + chr(967) + chr(178) + '.',
        'REJECT H' + chr(8320) + ' because the counts are not in proportion', 'to the people, and ACCEPT H' + chr(8321) + '.']
check('A9 the Test page of the example, text for text: REJECT H0, and z = 42.16 whose square is the chi-square', got == want and abs(r['zstat'] ** 2 - r['chi2']) < 1e-6,
      [x for x in zip(got, want) if x[0] != x[1]][:4] or (len(got), len(want)))
set2(h, 10000, 100, 90000, 900); h.execute('dqCalcAll()'); h.execute('dqTest()')
got = alltext(h.pages[-1])
check('A10 the example "Counts in proportion": chi-square 0, p = 1.0000, and DO NOT REJECT H0 in two lines that name both hypotheses',
      chr(967) + chr(178) + ' = 0 with 1 df,  p = 1.0000' in got and 'DO NOT REJECT H' + chr(8320) + ' because there is not enough evidence' in got
      and 'that the counts are out of proportion; do not accept H' + chr(8321) + '.' in got, got[-6:])
# a sweep of random tables: every number the Table page writes equals its replica
bad = []
for i in range(300):
    NA = rng.randint(1, 10 ** rng.randint(1, 9)); NB = rng.randint(1, 10 ** rng.randint(1, 9))
    a = rng.randint(1, NA); b = rng.randint(1, NB); unit = rng.choice([100, 1000, 100000]); alpha = rng.choice([0.001, 0.05, 0.0123])
    set2(h, NA, a, NB, b, unit, alpha); h.execute('dqCalcAll()'); h.execute('dqTbl()')
    got = alltext(h.pages[-1]); r = R.two_groups(NA, a, NB, b, unit=unit, alpha=alpha)
    lvl = trim(100 * (1 - alpha), 2)
    exp_ = [('Rate ratio A / B = ', r['RR'], 4), ('   %s%% CI ' % lvl, r['RR_lo'], 4)]
    for pre, v, n in exp_:
        s_ = sig(v, n)
        if s_ is None: continue
        if not any(t.startswith(pre + s_) for t in got): bad.append((NA, a, NB, b, pre, s_, [t for t in got if t.startswith(pre)]))
    if sig(r['rA'], 4) and sig(r['rA'], 4) not in got: bad.append((NA, a, NB, b, 'rA', sig(r['rA'], 4)))
    if fx(NA, 0) not in got or fx(b, 0) not in got: bad.append((NA, b, 'people or count'))
check('A11 300 random tables (three rate bases, three alphas): the rate ratio, its lower limit, rate A, the people and the counts on the Table '
      'page equal the replica of dqSig and dqF, with the level of the CI from alpha (99.9, 95, 98.77)', not bad, bad[:3])

# ---- the bars and the Lorenz curve, pixel for pixel ----
h = fresh(); h.execute('dqCalcAll()'); h.execute('dqBars()')
pg = h.pages[-1]
bars = [s.args[:6] for s in pg.shapes if s.cmd == 'RECT_P' and len(s.args) >= 6 and s.args[4] == s.args[5] and s.args[3] == 181]
want = [[66, 182 - 13, 96, 181], [100, 182 - 65, 130, 181], [196, 182 - 117, 226, 181], [230, 182 - 65, 260, 181]]
check('A12 the Bars page of the example: four bars, 130 pixels for 100%%, 13 for A\'s 10%% of the people, 65 for its 50%% of the counts, 117 '
      'for B\'s 90%%: %s' % [b_[:4] for b_ in bars], [[int(round(v)) for v in b_[:4]] for b_ in bars] == want
      and 'DI = 5.000' in alltext(pg) and 'DI = 0.5556' in alltext(pg) and '10.0%' in alltext(pg) and '90.0%' in alltext(pg), bars)
h.execute('dqLor()')
pg = h.pages[-1]
poly = [s.args for s in pg.shapes if s.cmd == 'FILLPOLY_P']
corner = [s.args[:4] for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == s.args[5] and abs(s.args[2] - s.args[0]) == 4]
check('A13 the Lorenz curve of the example: the bow is the triangle (30, 190), (170, 50), (156, 120), the corner at B\'s 90%% of the people '
      'and 50%% of the counts; Gini = 0.400 = 0.500 - 0.100: %s' % corner,
      poly and [[int(v) for v in p_] for p_ in poly[0][0]] == [[30, 190], [170, 50], [156, 120]]
      and [[int(v) for v in c_] for c_ in corner] == [[154, 118, 158, 122]] and 'Gini = 0.400' in alltext(pg)
      and MINUS + ' 0.100 = 0.400.' in alltext(pg), (poly, corner))
set2(h, 90000, 90, 10000, 100); h.execute('dqCalcAll()'); h.execute('dqLor()')
txt = alltext(h.pages[-1])
check('A14 with Group A\'s rate the lower (90 in 90,000 against 100 in 10,000), the Lorenz page puts Group A first',
      txt.index('Group A:') < txt.index('Group B:'), txt)

# ---- the stages' pages ----
h = fresh(); h.execute('dqCalcAll()'); h.execute('dqStTbl()')
got = alltext(h.pages[-1])
want_rows = [['Arrests', '50.0', '5.56', '9.00', '7.96 to 10.2'], ['Referrals', '80.0', '70.0', '1.14', '1.06 to 1.23'],
             ['Detentions', '30.0', '20.0', '1.50', '1.16 to 1.94'], ['Petitions', '70.0', '60.0', '1.17', '1.05 to 1.30'],
             ['Adjudications', '64.3', '66.7', '0.964', '0.847 to 1.10'], ['Placements', '22.2', '14.3', '1.56', '0.954 to 2.54']]
flat = [x for r_ in want_rows for x in r_]
i0 = got.index('Arrests')
reds = [t.text for t in h.pages[-1].texts if t.hex.upper() == '#FF0000']
check('A15 the stages\' Table page of the example, row for row; the first four RRIs and their names in red, the last two in black; the worked '
      'line "Arrests: 50.00 / 5.556 = 9.000"', got[i0:i0 + 30] == flat and 'Arrests: 50.00 / 5.556 = 9.000' in got
      and set(['Arrests', 'Referrals', 'Detentions', 'Petitions', '9.00', '1.14', '1.50', '1.17']) <= set(reds) and 'Placements' not in reds,
      (got[i0:i0 + 30], reds))
h.execute('dqStPlot()')
pg = h.pages[-1]
ticks = [t.text for t in pg.texts if t.y == 186]
dots = [s.args[:4] for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == s.args[5] and abs(s.args[2] - s.args[0]) == 4]


def lx(v, a=-1, b=4): return 84 + int(Decimal(repr(222 * max(0, min(1, (math.log(v) / math.log(2) - a) / (b - a))))).quantize(Decimal(1), rounding=ROUND_HALF_UP))


want_dots = [[lx(v) - 2, 26 + 24 * (k + 1) - 2] for k, v in enumerate(R.stages(*stg))  for v in [v['RRI']]]
check('A16 the forest plot of the example: ticks 1/2 to 16 on a log scale with base 2; each stage\'s dot at its RRI (%s)'
      % [int(d[0]) + 2 for d in dots], ticks == ['1/2', '1', '2', '4', '8', '16'] and [[int(d[0]), int(d[1])] for d in dots] == want_dots, (ticks, dots, want_dots))
h = fresh()
setg(h, 'dqSA', [100.0, 10, 0, 0, 0, 0, 0]); setg(h, 'dqSB', [100.0, 10, 5, 0, 5, 5, 5])
h.execute('dqCalcAll()'); h.execute('dqStTbl()'); t1 = alltext(h.pages[-1]); h.execute('dqStPlot()'); t2 = alltext(h.pages[-1])
check('A17 stages with zeros: a stage with no count in A shows RRI 0 and "--" for its CI; a base of 0 or a rate of 0 in B shows "--"; the plot '
      'says "RRI = 0 (no count in A)" and "not defined"', 'RRI = 0 (no count in A)' in t2 and 'not defined' in t2 and t1.count('--') >= 5, (t1, t2))

# ---- the ages' pages ----
h = fresh(); h.execute('dqCalcAll()'); h.execute('dqAgTbl()')
got = alltext(h.pages[-1])
want = ['DisproLab: adjusted for age', 'Rates per 1,000 people, in three age groups', 'Rate A', 'Rate B', 'Ratio',
        'Younger ages', '40.00', '30.00', '1.33', 'Middle ages', '15.00', '10.00', '1.50', 'Older ages', '3.000', '2.000', '1.50',
        'Crude (all ages)', '22.60', '10.80', '2.09', 'Direct (standardized)', '15.94', '11.36', '1.40',
        'Direct: both groups together are the standard.', "Indirect: at B's rates, Group A expects 164.0 counts.", 'SIR = 226 / 164.0 = 1.378',
        '   95% CI 1.204 to 1.570', 'Mantel-Haenszel rate ratio = 1.381', '   95% CI 1.194 to 1.598', 'Crude ratio 2.09;  Mantel-Haenszel 1.38.']
check('A18 the ages\' Table page of the example, text for text: the crude ratio 2.09 falls to 1.40 (direct), 1.378 (SIR) and 1.381 '
      '(Mantel-Haenszel)', got == want, [x for x in zip(got, want) if x[0] != x[1]][:4] or (len(got), len(want)))
h.execute('dqAgPlot()')
pg = h.pages[-1]
abars = sorted([[int(v) for v in s.args[:4]] for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == s.args[5] and int(s.args[3]) in (111, 202)])
mx = 40.0
want = sorted([[58 + 70 * k - 15, 111 - max(1, round(64 * ra / mx)), 58 + 70 * k - 1, 111] for k, ra in enumerate([40.0, 15.0, 3.0])]
              + [[58 + 70 * k + 1, 111 - max(1, round(64 * rb / mx)), 58 + 70 * k + 15, 111] for k, rb in enumerate([30.0, 10.0, 2.0])]
              + [[278 - 15, 111 - round(64 * 22.6 / mx), 277, 111], [279, 111 - round(64 * 10.8 / mx), 293, 111]]
              + [[58 + 70 * k - 15, 202 - round(55 * f), 58 + 70 * k - 1, 202] for k, f in enumerate([0.4, 0.4, 0.2])]
              + [[58 + 70 * k + 1, 202 - round(55 * f), 58 + 70 * k + 15, 202] for k, f in enumerate([0.2, 0.4, 0.4])])
check('A19 the ages\' Plot page of the example: 8 bars of rates against the largest, 40 (64 pixels), and 6 bars of each group\'s people by age '
      '(55 pixels for 100%%: A 40%%, 40%%, 20%%; B 20%%, 40%%, 40%%)', abars == want, (abars, want))

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K4), h.tap(*K5), h.tap(*K2), h.press('Right'), h.press('Right'), h.press('Left'), h.press('Esc'),
                              h.tap(100, 100), h.tap(*K5), h.press('Esc')), seed=4)
seq = [p.func for p in h.pages]
check('B1 the opening page, then the Table; Test, Bars, Lorenz and Table by the soft keys; Right, Right, Left; Esc back to the Table; a tap on '
      'the page does nothing; Esc on the Table ends the program with its line (%s)' % res_,
      seq[:12] == ['dqWelcome', 'dqTbl', 'dqTest', 'dqBars', 'dqLor', 'dqTbl', 'dqTest', 'dqBars', 'dqTest', 'dqTbl', 'dqTbl', 'dqLor']
      and seq[-1] == 'dqTbl' and res_ == 'DisproLab: rate ratio 9.000, 95% CI 7.951 to 10.19; see DP_VALS' and not err, (seq, res_, err))
h, res_, err = run(lambda h: (h.tap(*K1), h.answer(CANCEL), h.tap(*K1), h.answer([0, 500, 90000, 500]), h.tap(*K1), h.answer([1.5, 1, 90000, 500]),
                              h.tap(*K1), h.answer([10000, 500, 1000000001, 500]), h.tap(*K1), h.answer([10000, 0, 90000, 500]),
                              h.tap(*K1), h.answer([10000, 10001, 90000, 500]), h.tap(*K1), h.answer([10000, 500, 90000, 2.5]),
                              h.tap(*K1), h.answer([20000, 400, 80000, 600])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
want_mb = ['Each population must be a whole number from 1 to 1,000,000,000, so nothing was changed.'] * 3 + [
    "Group A's count must be a whole number from 1 to Group A's population, 10,000, so nothing was changed."] * 2 + [
    "Group B's count must be a whole number from 1 to Group B's population, 90,000, so nothing was changed."]
tb = pages(h, 'dqTbl')
check('B2 Data on the two groups: Cancel changes nothing; a population of 0, 1.5 or 1,000,000,001 and a count of 0, above its population or '
      '2.5 are each refused with a sentence, and nothing changes; then 20,000 / 400 and 80,000 / 600 are taken, with a note (%d boxes)' % len(mb),
      mb == want_mb and [float(G(h, n_)) for n_ in ('dqNA', 'dqA', 'dqNB', 'dqB')] == [20000, 400, 80000, 600]
      and 'New numbers for the two groups.' in alltext(tb[-1]) and len(tb) >= 8 and not err, (mb, err))
good = [10000, 90000, 500, 500, 400, 350, 120, 70, 280, 210, 180, 140, 40, 20]


refusals = []
for i_, v_ in ((0, 0), (1, 2.5), (2, 10001), (5, 501), (6, 401), (7, 351), (8, 401), (11, 211), (12, 181), (13, 141), (12, 0.5)):
    vv = list(good); vv[i_] = v_
    h, res_, err = run(lambda h, vv=vv: (h.press('Enter'), h.choose(2), h.tap(*K1), h.answer(vv)), seed=4)
    refusals.append((i_, [m_.text for m_ in h.msgboxes], [float(x) for x in G(h, 'dqSA')] == [float(x) for x in good[0::2]], err))
want_r = {0: "Each group's people must be a whole number from 1 to 1,000,000,000, so nothing was changed.",
          1: "Each group's people must be a whole number from 1 to 1,000,000,000, so nothing was changed.",
          2: "Group A's arrests must be a whole number from 0 to its people, 10,000, so nothing was changed.",
          5: "Group B's referrals must be a whole number from 0 to its arrests, 500, so nothing was changed.",
          6: "Group A's detentions must be a whole number from 0 to its referrals, 400, so nothing was changed.",
          7: "Group B's detentions must be a whole number from 0 to its referrals, 350, so nothing was changed.",
          8: "Group A's petitions must be a whole number from 0 to its referrals, 400, so nothing was changed.",
          11: "Group B's adjudications must be a whole number from 0 to its petitions, 210, so nothing was changed.",
          12: "Group A's placements must be a whole number from 0 to its adjudications, 180, so nothing was changed.",
          13: "Group B's placements must be a whole number from 0 to its adjudications, 140, so nothing was changed."}
okr = all(m_ == [want_r[i_]] and same and not e_ for i_, m_, same, e_ in refusals)
check('B3 Data on the stages: 11 values against the stage that feeds them (people of 0 and 2.5, arrests above the people, referrals above the '
      'arrests, detentions and petitions above the referrals, adjudications above the petitions, placements above the adjudications or of 0.5) '
      'are each refused with a sentence that names the group, the stage and its base, and nothing changes', okr, [r_ for r_ in refusals if r_[1] != [want_r[r_[0]]]][:3])
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(2), h.tap(*K1), h.answer(CANCEL), h.tap(*K1),
                              h.answer([20000, 80000, 1000, 800, 900, 700, 300, 100, 600, 500, 400, 300, 100, 50]), h.tap(*K3), h.tap(*K5),
                              h.press('Esc'), h.tap(*K2), h.tap(*K3), h.press('Esc'), h.press('Esc')), seed=4)
seq = [p.func for p in h.pages]
check('B4 the stages: Cancel changes nothing; new numbers are taken with a note; Plot, Help (from help page 4, Esc back), Table, Plot, and Esc '
      'from the plot to the table, then Esc ends the program', [float(x) for x in G(h, 'dqSA')] == [20000, 1000, 900, 300, 600, 400, 100]
      and any('New numbers for the stages.' in alltext(p) for p in pages(h, 'dqStTbl')) and 'dqStPlot' in seq
      and any(t.startswith('DisproLab help 4/6') for p in pages(h, 'dqPgEnd') for t in alltext(p))
      and not any(t.startswith('DisproLab help 3/6') for p in pages(h, 'dqPgEnd') for t in alltext(p)) and seq[-1] == 'dqStTbl' and not err, (seq, err))
agood = [[4000, 160, 18000, 540], [4000, 60, 36000, 360], [2000, 6, 36000, 72]]
outs = []
for step, bad_ in ((1, [0, 160, 18000, 540]), (2, [4000, 4001, 36000, 360]), (3, [2000, 6, 36000, 36001]), (2, [4000, 60, 0.5, 360])):
    def sc(h, step=step, bad_=bad_):
        h.press('Enter'); h.choose(3); h.tap(*K1)
        for k in range(1, step): h.answer(agood[k - 1])
        h.answer(bad_)
    h, res_, err = run(sc, seed=4)
    outs.append(([m_.text for m_ in h.msgboxes], [float(x) for x in G(h, 'dqAgA')] == [160.0, 60.0, 6.0], err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3), h.tap(*K1), h.answer([4000, 0, 18000, 540]), h.answer([4000, 0, 36000, 360]),
                              h.answer([2000, 0, 36000, 72])), seed=4)
outs.append(([m_.text for m_ in h.msgboxes], [float(x) for x in G(h, 'dqAgA')] == [160.0, 60.0, 6.0], err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3), h.tap(*K1), h.answer(agood[0]), h.answer(CANCEL)), seed=4)
outs.append(([m_.text for m_ in h.msgboxes], [float(x) for x in G(h, 'dqAgA')] == [160.0, 60.0, 6.0], err))
want_o = [["Each group's people in the younger age group must be a whole number from 1 to 1,000,000,000, so nothing was changed."],
          ["Each count in the middle age group must be a whole number from 0 to its group's people there, so nothing was changed."],
          ["Each count in the older age group must be a whole number from 0 to its group's people there, so nothing was changed."],
          ["Each group's people in the middle age group must be a whole number from 1 to 1,000,000,000, so nothing was changed."],
          ["Each group needs a count above 0 in at least one age group, so nothing was changed."], []]
check('B5 Data on the ages, three forms: a refusal on the first, second or third form, a fractional population, no count in A at any age, and '
      'Cancel on the second form each change nothing', [o[0] for o in outs] == want_o and all(o[1] and not o[2] for o in outs), outs)
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3), h.tap(*K1), h.answer([5000, 100, 15000, 300]), h.answer([3000, 30, 30000, 300]),
                              h.answer([2000, 4, 45000, 90]), h.tap(*K3), h.tap(*K5), h.press('Esc'), h.press('Esc')), seed=4)
check('B6 the ages: three forms taken, with a note; Plot; Help opens on help page 5', [float(x) for x in G(h, 'dqAgA')] == [100.0, 30.0, 4.0]
      and [float(x) for x in G(h, 'dqAgNB')] == [15000.0, 30000.0, 45000.0] and any('New numbers for the age groups.' in alltext(p) for p in pages(h, 'dqAgTbl'))
      and bool(pages(h, 'dqAgPlot')) and any(t.startswith('DisproLab help 5/6') for p in pages(h, 'dqPgEnd') for t in alltext(p)) and not err, err)
ex_ = []
for i_ in range(1, 6):
    h, res_, err = run(lambda h, i_=i_: (h.press('Enter'), h.choose(4), h.choose(i_), h.press('Esc')), seed=4)
    ex_.append(([float(G(h, n_)) for n_ in ('dqNA', 'dqA', 'dqNB', 'dqB', 'dqUnit')], h.pages[2].func if len(h.pages) > 2 else None,
                alltext(h.pages[2])[1] if len(h.pages) > 2 else None, err))
check('B7 Load an example: the three examples of two groups (the third with rates per 100,000) and the examples of the stages and of the ages, '
      'each on its Table page with its note', [e[0] for e in ex_[:3]] == [[10000, 500, 90000, 500, 1000], [10000, 100, 90000, 900, 1000],
                                                                         [150000, 900, 850000, 2100, 100000]]
      and [e[1] for e in ex_] == ['dqTbl', 'dqTbl', 'dqTbl', 'dqStTbl', 'dqAgTbl'] and ex_[2][2] == 'The example is loaded, with rates per 100,000 people.'
      and all(e[2].startswith('The example is loaded') for e in ex_) and not any(e[3] for e in ex_), ex_)
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(5), h.answer(CANCEL), h.press('Enter'), h.choose(5), h.answer([500, 0.05]),
                              h.press('Enter'), h.choose(5), h.answer([1000, 0.5]), h.press('Enter'), h.choose(5), h.answer([1000, 0.0005]),
                              h.press('Enter'), h.choose(5), h.answer([100000, 0.001])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
tb = alltext(pages(h, 'dqTbl')[-1])
check('B8 Settings: Cancel changes nothing; a base of 500 and alphas of 0.5 and 0.0005 are refused; then rates per 100,000 and alpha 0.001, with '
      'a note and a 99.9% CI', mb == ['Rates must be per 100, 1,000, 10,000 or 100,000 people, so nothing was changed.',
                                       'Alpha must be from 0.001 to 0.2, so nothing was changed.', 'Alpha must be from 0.001 to 0.2, so nothing was changed.']
      and 'Rates per 100,000 people;  ' + chr(945) + ' = 0.001.' in tb and any(t.startswith('   99.9% CI ') for t in tb)
      and 'Rate per 100,000' in tb and not err, (mb, tb[:3], err))
okh, hp_titles = True, []
for stop in range(1, 7):
    h, res_, err = run(lambda h, s=stop: (h.press('Enter'), h.choose(6), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 6 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'dqPgEnd' for t in alltext(p) if t.startswith('DisproLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'dqTbl')) >= 2 and not err
    hp_titles = t_
check('B9 the six help pages from the Menu, in order, each left by Esc back to the Table: %s' % hp_titles, okh and len(hp_titles) == 6)
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(3), h.press('Enter'),
                              h.choose(1), h.press('Enter'), h.choose(7)), seed=4)
seq = [p.func for p in h.pages]
check('B10 the Menu: Cancel stays; Stage by stage; Adjusted for age; Two groups; Quit ends the program with its line',
      seq == ['dqWelcome', 'dqTbl', 'dqTbl', 'dqStTbl', 'dqAgTbl', 'dqTbl'] and res_.startswith('DisproLab: rate ratio 9.000') and not err, (seq, res_))
h, res_, err = run(None, seed=4)
dv = [float(x) for x in G(h, 'DP_VALS')]
r = R.two_groups(10000, 500, 90000, 500); A = R.adjusted(R.EXAMPLE_STRATA)
want = [r['DIA'], r['rA'], r['rB'], r['RR'], r['RR_lo'], r['RR_hi'], r['RD'], r['chi2'], r['p'], r['PAF'], r['gini'], A['MH']]
check('B11 DP_VALS holds A\'s DI, the two rates, RR and its CI, RD, chi-square, p, the PAF, the Gini and the Mantel-Haenszel rate ratio (%s)'
      % [round(x, 4) for x in dv], len(dv) == 12 and all(rel(x, y, 1e-6) or (y < 1e-100 and x < 1e-100) for x, y in zip(dv, want)), (dv, want))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for NA, a, NB, b, unit, alpha in ((999999999, 987654321, 999999998, 876543210, 100000, 0.0123), (1000000000, 1, 1, 1, 100000, 0.001),
                                  (1, 1, 1000000000, 1, 100, 0.2), (999999999, 999999999, 1, 1, 100000, 0.001),
                                  (123456789, 98765432, 987654321, 87654321, 10000, 0.025), (7, 3, 9, 1, 100, 0.001),
                                  (1000000000, 999999999, 1000000000, 1, 100000, 0.001)):
    set2(hw, NA, a, NB, b, unit, alpha); hw.execute('dqCalcAll()')
    for pg_ in ('dqTbl()', 'dqTest()', 'dqBars()', 'dqLor()'): hw.execute(pg_)
for SA, SB in (([1e9, 1e9, 1e9, 1e9, 1e9, 1e9, 1e9], [1e9, 1, 1, 1, 1, 1, 1]), ([1e9, 1, 1, 1, 1, 1, 1], [1e9, 1e9, 1e9, 1e9, 1e9, 1e9, 1e9]),
               ([7, 3, 2, 1, 2, 1, 1], [999999999, 987654321, 876543210, 765432109, 876543210, 765432109, 654321098]),
               ([100, 0, 0, 0, 0, 0, 0], [100, 0, 0, 0, 0, 0, 0])):
    setg(hw, 'dqSA', [float(v) for v in SA]); setg(hw, 'dqSB', [float(v) for v in SB]); setg(hw, 'dqAlpha', 0.001)
    hw.execute('dqCalcAll()'); hw.execute('dqStTbl()'); hw.execute('dqStPlot()')
for strata, unit in (([(1e9, 987654321, 1e9, 1), (1e9, 987654321, 1e9, 1), (1e9, 987654321, 1e9, 1)], 100000),
                     ([(1, 1, 1e9, 999999999), (1, 1, 1e9, 999999999), (1, 0, 1e9, 999999999)], 100000),
                     ([(999999999, 123456789, 999999999, 987654321), (7, 0, 9, 0), (999999999, 1, 999999999, 1)], 10000)):
    for n_, j in (('dqAgNA', 0), ('dqAgA', 1), ('dqAgNB', 2), ('dqAgB', 3)):
        setg(hw, n_, [float(s[j]) for s in strata])
    setg(hw, 'dqUnit', float(unit)); setg(hw, 'dqAlpha', 0.0123)
    hw.execute('dqCalcAll()'); hw.execute('dqAgTbl()'); hw.execute('dqAgPlot()')
for nt_ in ('New numbers for the two groups.', 'The example is loaded, with rates per 100,000 people.',
            'Rates per 100,000 people;  ' + chr(945) + ' = 0.0123.'):
    setg(hw, 'dqNote', nt_); hw.execute('dqTbl()'); hw.execute('dqStTbl()'); hw.execute('dqAgTbl()')
setg(hw, 'dqNote', '')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B12 the pages at their widest numbers were drawn (populations of 1,000,000,000, counts of 987,654,321, rates per 100,000, alpha 0.0123 '
      'and 0.001, stages and ages at both ends): %d texts' % len(wide_txt), '987,654,321' in wide_txt and len(wide_txt) > 900, len(wide_txt))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(6), [h.press('Enter') for _ in range(6)]), seed=4)

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm, nfirm = [], 0
ROWH = {1: 11, 2: 14, 3: 18}
for t_, f in OV.report().items():
    for c_ in f['collisions']:
        if not c_['firm']: continue
        nfirm += 1
        for a_, b_ in c_['examples'][:3]:
            ax0, bx0 = c_['ax'], c_['bx']
            ax1, bx1 = ax0 + px(a_, c_['af']), bx0 + px(b_, c_['bf'])
            if ax0 < bx1 and bx0 < ax1 and abs(c_['ay'] - c_['by']) < max(ROWH[c_['af']], ROWH[c_['bf']]):
                firm.append((a_, b_, c_['ax'], c_['ay'], c_['bx'], c_['by']))
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm'] and x['x'] + px(x['text']) > 320]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row closer than 11 pixels to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d '
      'different screens; its %d firm collisions at its own widths measured again at the glyph widths of the Virtual Calculator, as Lessons '
      'Learned section 17 says)' % (sum(len(r_['screens']) for r_ in OV.RECORDS.values()), nfirm), not firm, firm[:8])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t_, px(t_, int(f)), w) for t_, f, w in rep_ if px(t_, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the '
      'measured glyph widths)' % len(rep_), not cut, cut[:6])
_new = os.path.basename(PROG)
_cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['DisproLab', 'Load an example'], (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
# text in the Prime's scientific form is not measured (its small capital E is not among the measured glyphs)
sci = [d_ for d_ in over + off if chr(7431) in d_[0]]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not [d_ for d_ in over + off if d_ not in sci] and not [c_ for c_ in unk if c_ != chr(7431)] and not wid and len(dist) > 300,
      ([d_ for d_ in over if d_ not in sci][:6], [d_ for d_ in off if d_ not in sci][:6], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; every form\'s label (%d) within 14 characters and its help '
      'line (at most %d characters) within 47; its titles %s within 31' % (len(labs), max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 6, (longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47], ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"')
    t_ = re.sub(r'" \+ [^"]+ \+ "', '999,999,999', t_)
    t_ = t_.replace('"', '')
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source with each number at 999,999,999 '
      '(the most lines %d); and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = []
for rr in ('9.000', '10.19', '0.0001000', '1,234.567', '999,999,999', '1.00' + chr(7431) + MINUS + '15', '1.23' + chr(7431) + '15'):
    for lv in ('95', '99.9', '98.77'):
        sweep.append('DisproLab: rate ratio %s, %s%% CI %s to %s; see DP_VALS' % (rr, lv, rr, rr))
sweep = [s_.replace(chr(7431), 'E') for s_ in sweep]      # the box's width of the small capital E is not measured; E stands for it
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what DisproLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d lines at its widest numbers (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance", which fit, at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Data', 'Table', 'Test', 'Bars', 'Lorenz', 'Menu', 'Plot', 'Help']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0, st_.stdout[-600:])
years = {'1953', '1985', '1987', '2009', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years and chr(7431) not in t_)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
