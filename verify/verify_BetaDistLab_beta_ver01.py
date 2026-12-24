#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_BetaDistLab_beta_ver01.py -- checks BetaDistLab beta ver01 (24 Dec 2026, round 140), a candidate for Volume IV: a normal curve and a
beta curve fitted to the same mean and SD of scores that have a lowest and a highest possible value; the binomial and the beta-binomial models
for number-correct scores; and the floor and the ceiling of a test, censored and truncated.

Roger, 24 Dec 2026, asked whether to build it from ChatGPT's note of that day, starting with a review of the existing programs: "Yes".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, the names (case_scan_v3, fleet_names_v2, every other program's words), the fleet's
     helpers and StatDist's incomplete beta word for word, the words "chance" and "share", and the sources (verify/round140/source_facts.json).
  A  arithmetic: the three benchmark values of the design note; the beta curve's two parts against SciPy over the whole range that the form
     allows, and again in a model of the calculator's 12 digits against mpmath; the fit; the form's limits; the percents as text; the
     number-correct scores against SciPy's binomial and beta-binomial; the floor and the ceiling against SciPy's truncated normal and a
     numerical integral; the three pages as drawn, line by line; the student's own scores; and the cost of the long jobs.
  B  behaviour: every soft key, menu item, Cancel, refusal, drag and arrow key on the three pages; Help; BD_VALS and the returned line.
  D  layout, and Z the checked file.

    python3 verify/verify_BetaDistLab_beta_ver01.py            (about two minutes)
    python3 verify/verify_BetaDistLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP, getcontext, localcontext
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
from scipy import stats as SS, integrate as SI  # noqa: E402
import numpy as np  # noqa: E402
import mpmath as mp  # noqa: E402

NAME = 'BetaDistLab_beta_ver01'
PROG = os.path.join('candidates', NAME + '.txt')
if not os.path.exists(PROG): PROG = os.path.join('programs', NAME + '.txt')
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round140', 'source_facts.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
PRE = [(200, 800, 492, 127, 700, 'GRE verbal, 1975-76'), (200, 800, 510, 138, 660, 'GRE quantitative, 1975-76'),
       (400, 1600, 1002, 233.35, 1360, 'GRE V + Q, assumed r = 0.55'), (40, 160, 100, 15, 130, 'IQ scale, an example test'),
       (0, 100, 85, 12, 90, 'an easy quiz (made-up)')]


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
def px(text, font=1): return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)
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
    """a number's text as bdFx writes it: rounded once to d decimals, a half away from zero, with commas and STRING's minus sign"""
    q = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(repr(float(x)))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def num(v):
    """bdNum: a number kept to 2 decimals, without the zeros at its end"""
    q = Decimal(repr(float(v))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    if q == q.to_integral_value(): return fx(float(q), 0)
    if q * 10 == (q * 10).to_integral_value(): return fx(float(q), 1)
    return fx(float(q), 2)


def pct(p, q, d):
    """bdPct"""
    if p <= 0: return '0%'
    if q <= 0: return '100%'
    t = 0.000001 if d == 4 else 0.0001
    if p < t: return 'under ' + fx(100 * t, d) + '%'
    if q < t: return 'over ' + fx(100 - 100 * t, d) + '%'
    if d == 4 and p < 0.001: return fx(100 * p, 4) + '%'
    if d == 4 and q < 0.001: return fx(100 - 100 * q, 4) + '%'
    return fx(100 * p, 2) + '%'


def rnd(v):
    """ROUND(v, 0): a half away from zero"""
    return int(Decimal(repr(float(v))).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def ncdf(c, m, s): return max(1e-300, float(SS.norm.cdf(c, m, s)))      # the program holds a tail that is not 0 at 1E-300
def nsf(c, m, s): return max(1e-300, float(SS.norm.sf(c, m, s)))


def bparts(x, a, b):
    """the beta curve's two parts at x: exact 0 and 1 beyond an end, never 0 between the ends"""
    if x <= 0: return 0.0, 1.0
    if x >= 1: return 1.0, 0.0
    return max(1e-300, float(SS.beta.cdf(x, a, b))), max(1e-300, float(SS.beta.sf(x, a, b)))


def shapes_ab(L, U, m, s):
    W = U - L; mm = (m - L) / W; t = mm * (1 - mm) / (s / W) ** 2 - 1
    return mm * t, (1 - mm) * t


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(app=None):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=1)
    for k_, v_ in (app or {}).items(): h.globals_[k_] = list(v_)
    h.max_screens = 100000
    h.execute('bdInit()'); h.execute('bdSetPre(1)'); h.execute('bdICalc()'); h.execute('bdFCalc()')
    return h


def run(script=None, app=None):
    """a whole run of BetaDistLab(): the opening page takes the first key, then the script; when the script is used up the harness presses Esc
    whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=0)
    for k_, v_ in (app or {}).items(): h.globals_[k_] = list(v_)
    h.max_screens = 8000
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('BetaDistLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]
def scr(h): return [t.text for s_ in h.screens for t in s_.texts]
def boxes(h): return [m.text for m in h.msgboxes]
def close(a, b, tol=1e-9): return len(a) == len(b) and all(abs(float(x) - float(y)) <= tol * max(1.0, abs(float(y))) for x, y in zip(a, b))


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names BetaDistLab beta ver01, its date, Roger\'s word and this script; the welcome page says '
      '"beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// BETADISTLAB - beta ver01' in SRC
      and '// beta ver01 (24 Dec 2026): first version, a candidate for Volume IV.' in SRC and 'programs: "Yes".' in SRC
      and 'verify_BetaDistLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, bdGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT BetaDistLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of BetaDistLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, the code outside strings and comments is ASCII, and so is every string (the minus sign is CHAR(8722))',
      '!=' not in code and all(ord(c) < 128 for c in SRC), sorted(set(c for c in SRC if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the three INPUT forms is a number field, {name,[0]} (%s), a local of its routine' % fnames,
      len(forms) == 3 and fnames == ['ieN', 'ieM', 'ieS', 'ieK', 'feF', 'feC', 'edL', 'edU', 'edM', 'edS', 'edC']
      and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
rest = sorted(p_ for p_ in glob.glob('programs/*.txt') + glob.glob('candidates/*.txt') if os.path.basename(p_) != os.path.basename(PROG))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + rest + [PROG], capture_output=True, text=True)
check('S6 only BetaDistLab() and BD_VALS are EXPORTed; the other %d routines begin with bd, none spelled like a built-in or like another routine '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and BetaDistLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['BD_VALS', 'BetaDistLab'] and all(n.startswith('bd') for n in heads if n != 'BetaDistLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'BetaDistLab')
FLEET = ['Cm', 'Fx', 'Pw', 'TW', 'Nice', 'Drain', 'After', 'WaitAny', 'Say', 'Busy', 'Page', 'Ln', 'PgEnd', 'FrNote']
own_src = SRC
for nm_ in FLEET:
    mm_ = re.search(r'\nbd' + nm_ + r'\(.*?\nEND;', own_src, re.S)
    if mm_: own_src = own_src.replace(mm_.group(0), '\n')
locs = set(v.strip().lower() for l in own_src.split('\n') if re.match(r'  LOCAL ', l) for v in l.split('//')[0].replace('LOCAL', '').rstrip().rstrip(';').split(','))
pars = set(v.strip().lower() for hd in re.findall(r'^[A-Za-z][A-Za-z0-9]*\(([^)]*)\)\s*$', own_src, re.M) for v in hd.split(',') if v.strip())
theirs, theirs2 = {}, {}
for p_ in rest + sorted(glob.glob('extras/*/*.txt')):
    txt_ = re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read()))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', txt_)):
        if w_.lower() in mine or w_.lower() in ('bd_vals', 'betadistlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
    tops_ = set(n_.lower() for n_ in re.findall(r'^(?:EXPORT )?([A-Za-z][A-Za-z0-9_]*)\(', txt_, re.M))
    tops_ |= set(v.strip().lower() for l in txt_.split('\n') if re.match(r'(LOCAL|EXPORT) ', l) and '(' not in l for v in re.sub(r'^(LOCAL|EXPORT) ', '', l).rstrip().rstrip(';').split(','))
    for w_ in (locs | pars) & tops_: theirs2.setdefault(w_, []).append(os.path.basename(p_))
check('S7 none of BetaDistLab\'s %d routines, %d variables of the file, BD_VALS and BetaDistLab is spelled, ignoring case, like any word of the '
      'other %d programs and the extras; and none of its %d locals and parameters is spelled like a routine or a variable of the file of another '
      'program (the locals of the fleet\'s own helpers, which every program carries, are left out)' % (len(heads), len(fvars), len(rest), len(locs | pars)), not theirs and not theirs2, (theirs, theirs2))
msgs = re.findall(r'bdSay\((.*)\);', SRC)
check('S8 MSGBOX is called only in bdSay (%d calls of bdSay), and every refusal says what was not done' % len(msgs),
      SRC.count('MSGBOX(') == 1 and len(msgs) == 4
      and SRC.count('Nothing was changed, because') == 4 and SRC.count('so nothing was changed') == 5 and SRC.count('D1 was not used') == 2, msgs)
called = set(re.findall(r'\b(bd[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('bd'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


msrc = io.open(glob.glob('programs/MeasureLab_beta_ver*.txt')[0], encoding='utf-8').read()
ssrc = io.open(glob.glob('programs/StatDist_beta_ver*.txt')[0], encoding='utf-8').read()
theirname = {'Fx': 'F', 'Say': 'Msg'}
diff_ = [nm for nm in FLEET if body(SRC, 'bd' + nm) is None
         or body(SRC, 'bd' + nm).replace('bdFx', 'bdF').replace('bdSay', 'bdMsg').replace('bd', 'zq') != body(msrc, 'zq' + theirname.get(nm, nm))]
sd_ = {'bdLnGam': ('st_lngamma', {'lgX': 'stX', 'lgY': 'stY', 'lgT': 'tmp', 'lgS': 'ser', 'lgJ': 'stJ', 'lgC': 'cof'}), 'bdStC': ('st_StC', {}),
       'bdBtLn': ('st_BtLn', {}), 'bdBetaCF': ('st_betacf', {})}
for mine_, (theirs_, ren) in sd_.items():
    b_ = body(SRC, mine_)
    if b_ is None: diff_.append(mine_); continue
    for a_, c_ in ren.items(): b_ = re.sub(r'\b%s\b' % a_, c_, b_)
    b_ = b_.replace('bdLnGam', 'st_lngamma').replace('bdStC', 'st_StC').replace('bdBtLn', 'st_BtLn').replace('bdBetaCF', 'st_betacf')
    if b_ != body(ssrc, theirs_): diff_.append(mine_)
check('S10 the small helpers are the fleet\'s word for word but the prefix (MeasureLab\'s), and the log-gamma, Stirling\'s term, the logarithm '
      'behind the beta curve and the continued fraction are StatDist\'s word for word but the names', not diff_, diff_)
quoted = ' '.join(re.findall(r'"([^"\n]*)"', SRC)).lower()
check('S11 no text of the program says "chance" or "share" (the book\'s words are "probability" and "proportion")',
      not re.search(r'\bchances?\b|\bshares?\b', quoted))
g = FACTS['nces_digest_2021_table_327_10']; ld = FACTS['lord_1964']
hs = ['GRE verbal and quantitative, 1975-76: scores from 200 to', '800; verbal mean 492, SD 127; quantitative mean 510, SD 138',
      'Education Statistics 2021, Table 327.10, the row for 1976).', 'Lord, F. M. (1964). True-score theory: The four-parameter',
      'beta model with binomial errors (Research Bulletin RB-64-06).']
check('S12 help pages 3 and 4, the header and the presets give the sources as verify/round140/source_facts.json has them: the 1976 row of Table '
      '327.10 (299,292 examinees, verbal 492 and 127, quantitative 510 and 138, 200 to 800), and Lord (1964), RB-64-06; the header says that only '
      'the abstract of Lord was read, that 0.55 is an assumption and that no real instrument is named; and 233.35 is the rounded square root',
      all(s_ in SRC for s_ in hs) and g['row_1976'] == {'examinees': 299292, 'verbal_mean': 492, 'verbal_sd': 127, 'quantitative_mean': 510, 'quantitative_sd': 138}
      and g['scale_before_2011'] == [200, 800] and '299,292 examinees' in SRC and ld['report_number'] == 'RB-64-06' and ld['year'] == 1964
      and 'the report itself was\n//   not read' in SRC and 'assumption of the design note, not a published figure' in SRC and 'names\n//   no real instrument' in SRC
      and round((127 ** 2 + 138 ** 2 + 2 * 0.55 * 127 * 138) ** 0.5, 2) == 233.35
      and (PRE[0][:5], PRE[1][:5]) == ((200, 800, g['row_1976']['verbal_mean'], g['row_1976']['verbal_sd'], 700),
                                       (200, 800, g['row_1976']['quantitative_mean'], g['row_1976']['quantitative_sd'], 660)))
order_ok = all(b_.rfind('DRAWMENU(') > b_.rfind('BLIT_P(G0') for b_ in [body(SRC, n_) for n_ in ('bdDraw', 'bdIDraw', 'bdFDraw')])
check('S13 on each of the three pages the soft keys are drawn after the page\'s last BLIT_P', order_ok)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()


def tails(a, b, x, y=None):
    r = h.execute('bdTails(%r, %r, %r, %r)' % (float(a), float(b), float(x), float(1 - x if y is None else y)))
    return float(r[0]), float(r[1])


bm = FACTS['design_note_benchmarks']
got = []
for L_, U_, m_, s_, c_, want in bm:
    a_, b_ = shapes_ab(L_, U_, m_, s_)
    got.append((tails(a_, b_, (c_ - L_) / (U_ - L_), (U_ - c_) / (U_ - L_))[0], want, float(SS.beta.cdf((c_ - L_) / (U_ - L_), a_, b_))))
check('A1 the three benchmark values of the design note, each the beta curve\'s part at or below the cutoff with the shapes of the method of '
      'moments: %s' % ', '.join('%.6f' % g_[0] for g_ in got),
      all(abs(g_[0] - g_[1]) < 5e-7 and abs(g_[0] - g_[2]) < 1e-10 for g_ in got) and [w_[5] for w_ in bm] == [0.947726, 0.834578, 0.93419], got)
rng = random.Random(140)
worst, n_grid, nan_ref, bad = 0.0, 0, 0, []
grid = []
for _ in range(1500):
    mm = rng.choice([0.01, 0.02, 0.05, 0.2, 0.5, 0.8, 0.95, 0.99, rng.uniform(0.01, 0.99)])
    t = rng.choice([0.2346, 0.3, 1, 2, 5, 14, 50, 300, 2499, 10 ** rng.uniform(-0.62, 3.39)])
    x = rng.choice([0.0001, 0.001, 0.01, 0.5, 0.99, 0.999, 0.9999, rng.uniform(0, 1), min(0.9999, max(0.0001, rng.gauss(mm, 0.1)))])
    grid.append((mm * t, (1 - mm) * t, x))
for a_, b_, x in grid:
    lo, up = tails(a_, b_, x)
    rl, ru = float(SS.beta.cdf(x, a_, b_)), float(SS.beta.sf(x, a_, b_))
    if rl != rl or ru != ru: nan_ref += 1; continue
    n_grid += 1
    e = max(abs(lo - rl), abs(up - ru))
    rel = abs(min(lo, up) - min(rl, ru)) / min(rl, ru) if min(rl, ru) > 1e-290 else 0.0
    worst = max(worst, e)
    if e > 2e-10 or rel > 1e-7 or abs(lo + up - 1) > 1e-15: bad.append((a_, b_, x, lo, rl, up, ru))
check('A2 bdTails against SciPy for %d points over the shapes that the form allows (the sum of the shapes from 0.2346 to 2,499, the mean from 1%% '
      'to 99%% of the way across): both parts within 2E-10, the smaller part within 1 part in 10 million, the two adding to 1 (the largest '
      'difference %.1e; %d points where SciPy gave no number)' % (n_grid, worst, nan_ref), not bad and n_grid >= 1400, bad[:3])


def D12(prec=12):
    """the routines in decimal arithmetic of 12 digits, each step in the program's order (a model of the calculator's reals)"""
    D = Decimal
    cof = [D('76.1800917295'), D('-86.5053203294'), D('24.0140982408'), D('-1.23173957245'), D('0.00120865097387'), D('-0.00000539523938495')]

    def lngam(x):
        y = x; tmp = x + D('5.5'); tmp = tmp - (x + D('0.5')) * tmp.ln()
        ser = D('1.00000000019')
        for c in cof:
            y = y + 1; ser = ser + c / y
        return -tmp + (D('2.50662827463') * ser / x).ln()

    def stc(z): return (D(1) / 12 - (D(1) / 360 - 1 / (1260 * z * z)) / (z * z)) / z

    def btln(a, b, x, y):
        n = a + b
        if a < 10 and b < 10: return lngam(n) - lngam(a) - lngam(b) + a * x.ln() + b * y.ln()
        if a >= 10 and b >= 10:
            return a * (x * n / a).ln() + b * (y * n / b).ln() + D('0.5') * (a * b / n / D('6.28318530718')).ln() + stc(n) - stc(a) - stc(b)
        if b < 10: a, b, x, y = b, a, y, x
        return a * (x * n).ln() + b * y.ln() + (b - D('0.5')) * (n / b).ln() - a - lngam(a) + stc(n) - stc(b)

    def cf(a, b, x):
        qab, qap, qam = a + b, a + 1, a - 1
        c = D(1); d = 1 - qab * x / qap
        d = 1 / d; hh = d; m = 0
        while m < 300:
            m += 1; m2 = 2 * m
            aa = m * (b - m) * x / ((qam + m2) * (a + m2))
            d = 1 + aa * d; c = 1 + aa / c; d = 1 / d; hh = hh * d * c
            aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
            d = 1 + aa * d; c = 1 + aa / c; d = 1 / d; de = d * c; hh = hh * de
            if abs(de - 1) < D('0.00000000001'): break
        return hh, m

    def tl(a, b, x, y):
        ll = btln(a, b, x, y)
        if x < (a + 1) / (a + b + 2):
            f, m = cf(a, b, x); p = ll.exp() * f / a
            return p, 1 - p, m
        f, m = cf(b, a, y); p = ll.exp() * f / b
        return 1 - p, p, m
    return tl


tl12 = D12()
mp.mp.dps = 40
w12, wrel, maxit, bad12 = 0.0, 0.0, 0, []
pts12 = [(Decimal(repr(round(a_, 6))), Decimal(repr(round(b_, 6))), Decimal(repr(round(x, 6)))) for a_, b_, x in grid[:400]]
for L_, U_, m_, s_, c_, _t in PRE:
    a_, b_ = shapes_ab(L_, U_, m_, s_)
    for cc in (c_, L_ + 1, U_ - 1, (L_ + U_) / 2):
        pts12.append((Decimal(repr(round(a_, 9))), Decimal(repr(round(b_, 9))), Decimal(repr(round((cc - L_) / (U_ - L_), 9)))))
for a_, b_, x in pts12:
    if not (0 < x < 1): continue
    with localcontext() as ctx_:
        ctx_.prec = 12
        lo, up, it = tl12(a_, b_, x, 1 - x)
    rl = mp.betainc(mp.mpf(str(a_)), mp.mpf(str(b_)), 0, mp.mpf(str(x)), regularized=True)
    ru = mp.betainc(mp.mpf(str(b_)), mp.mpf(str(a_)), 0, 1 - mp.mpf(str(x)), regularized=True)
    e = max(abs(float(lo) - float(rl)), abs(float(up) - float(ru)))
    sm, rs = (lo, rl) if rl < ru else (up, ru)
    rel = float(abs(mp.mpf(str(sm)) - rs) / rs) if rs > mp.mpf('1e-400') else 0.0
    w12 = max(w12, e); wrel = max(wrel, rel); maxit = max(maxit, it)
    if e > 5e-9 or rel > 5e-7: bad12.append((str(a_), str(b_), str(x), str(sm), mp.nstr(rs, 12)))
check('A3 the same routines in a model of the calculator\'s 12 digits (decimal arithmetic, each step in the program\'s order) against mpmath for %d '
      'points: both parts within 5E-9 and the smaller part within 5 parts in 10 million, so a percent with 2 or 4 decimals is right (the largest '
      'difference %.1e, the largest relative one %.1e); the fraction never needed more than %d of its 300 passes'
      % (len(pts12), w12, wrel, maxit), not bad12 and maxit < 300, bad12[:3])
okf, det = True, []
for L_, U_, m_, s_, c_, ttl in PRE:
    setg(h, 'bdLow', float(L_)); setg(h, 'bdHigh', float(U_)); setg(h, 'bdMu', float(m_)); setg(h, 'bdSd', float(s_)); setg(h, 'bdCut', float(c_))
    h.execute('bdFit()'); h.execute('bdProb()')
    a_, b_ = shapes_ab(L_, U_, m_, s_)
    W = U_ - L_
    bmn, bsd = L_ + W * SS.beta.mean(a_, b_), W * SS.beta.std(a_, b_)
    v = [float(G(h, n_)) for n_ in ('bdShA', 'bdShB', 'bdNLo', 'bdNUp', 'bdBLo', 'bdBUp', 'bdOutL', 'bdOutU', 'bdWa', 'bdWb', 'bdCa', 'bdCb')]
    x = (c_ - L_) / W
    want = [a_, b_, SS.norm.cdf(c_, m_, s_), SS.norm.sf(c_, m_, s_), SS.beta.cdf(x, a_, b_), SS.beta.sf(x, a_, b_), SS.norm.cdf(L_, m_, s_),
            SS.norm.sf(U_, m_, s_), L_ - W / 5, U_ + W / 5, L_ - W / 5, U_ + W / 5]
    okf = okf and close(v, want, 1e-9) and abs(bmn - m_) < 1e-9 and abs(bsd - s_) < 1e-9
    det.append((ttl, v[:2]))
check('A4 bdFit and bdProb for the five presets: the shapes of the method of moments (a beta curve with those shapes has the mean and the SD '
      'that were entered, by SciPy), the two parts of each curve at the cutoff, the normal curve\'s part outside the scale, the window and the '
      'cutoff\'s limits: %s' % '; '.join('%s a = %.3f, b = %.3f' % (t_, v_[0], v_[1]) for t_, v_ in det), okf, det)


def r2f(v):
    """a typed number as the form keeps it: rounded to 2 decimals, a half away from zero"""
    return float(v) if abs(float(v)) >= 1e15 else float(Decimal(repr(float(v))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def rule(L, U, M, S, C):
    """bdRule, in exact hundredths"""
    r2 = lambda v: Fr(Decimal(repr(r2f(v))))
    L, U, M, S, C = map(r2, (L, U, M, S, C))
    up = lambda f: Fr(-((-f * 100).__floor__()), 100)
    dn = lambda f: Fr((f * 100).__floor__(), 100)
    if L < -1000 or L > 9999: return 'the lowest score must be from -1,000 to 9,999'
    if U < L + 1 or U > 10000: return 'the highest score must be at least 1 above the lowest score, and at most 10,000'
    W = U - L
    a, b = up(L + W / 100), dn(U - W / 100)
    if M < a or M > b: return 'on a scale from %s to %s the mean must be from %s to %s' % (num(L), num(U), num(a), num(b))
    a = up(W / 100)
    b = Fr(int(mp.floor(90 * mp.sqrt(mp.mpf((M - L).numerator) / (M - L).denominator * mp.mpf((U - M).numerator) / (U - M).denominator))), 100)
    if S < a or S > b: return 'with this scale and a mean of %s, the SD must be from %s to %s for a beta curve to fit' % (num(M), num(a), num(b))
    a, b = up(L - W / 5), dn(U + W / 5)
    if C < a or C > b: return 'the cutoff must be from %s to %s, the scores that the plot shows' % (num(a), num(b))
    return ''


cases = [(200, 800, 492, 127, 700), (-1000.01, 800, 0, 1, 0), (10000, 10001, 0, 1, 0), (200, 200.99, 200.5, 0.1, 200.5), (200, 10000.01, 500, 100, 500),
         (200, 800, 205.99, 20, 500), (200, 800, 206, 20, 500), (200, 800, 794, 20, 500), (200, 800, 794.01, 20, 500), (200, 800, 492, 5.99, 700),
         (200, 800, 492, 6, 700), (200, 800, 492, 269.9, 700), (200, 800, 492, 269.91, 700), (200, 800, 492, 127, 79.99), (200, 800, 492, 127, 80),
         (200, 800, 492, 127, 920), (200, 800, 492, 127, 920.01), (0, 1, 0.5, 0.01, 0.5), (0, 1, 0.5, 0.45, -0.2), (0, 1, 0.5, 0.46, 0.5),
         (-1000, 10000, 4500, 110, 4500), (-1000, 10000, 4500, 109.99, 4500), (0, 1.5, 0.7, 0.01, 1), (0, 1.5, 0.7, 0.02, 1), (1e300, 800, 1, 1, 1),
         (200, 800, 1e300, 1, 1), (200, 800, 492, -5, 700), (200, 800, 492, 0, 700), (9999, 10000, 9999.5, 0.2, 9999.5)]
for _ in range(600):
    L_ = round(rng.uniform(-1100, 10050), rng.choice([0, 0, 1, 2])); W_ = round(rng.choice([1, 1.37, 20, 100, 600, 5000, rng.uniform(0.5, 11500)]), 2)
    U_ = round(L_ + W_, 2); M_ = round(L_ + W_ * rng.choice([0.005, 0.01, 0.0101, 0.5, 0.99, 0.995, rng.random()]), 2)
    S_ = round(W_ * rng.choice([0.005, 0.01, 0.011, 0.1, 0.3, 0.45, 0.5, rng.random() * 0.5]), 2)
    C_ = round(L_ + W_ * rng.choice([-0.21, -0.2, 0, 0.5, 1, 1.2, 1.21, rng.uniform(-0.3, 1.3)]), 2)
    cases.append((L_, U_, M_, S_, C_))
badr, kinds = [], set()
for cs in cases:
    gotr = h.execute('bdRule(%r, %r, %r, %r, %r)' % tuple(r2f(v) for v in cs))
    wantr = rule(*cs)
    kinds.add(wantr[:14])
    if gotr != wantr: badr.append((cs, gotr, wantr))
check('A5 bdRule for %d sets of numbers, at each limit and one hundredth past it and at random: the same answer as the rule worked out in exact '
      'hundredths, sentence for sentence, so the limits that a refusal names are the limits that are applied (%d different outcomes)'
      % (len(cases), len(kinds)), not badr and len(kinds) == 6, badr[:3])
pc = [(0, 1), (1, 0), (-1e-15, 1), (1e-7, 1 - 1e-7), (0.00009999, 0.99990001), (0.0001, 0.9999), (0.00099, 0.99901), (0.001, 0.999), (0.5, 0.5),
      (0.94926, 0.05074), (0.999, 0.001), (0.99901, 0.00099), (0.9999, 0.0001), (0.99990001, 0.00009999), (1 - 1e-7, 1e-7), (0.9999999, 1e-7),
      (0.0000005, 0.9999995), (0.000001, 0.999999), (0.000032, 0.999968), (0.999968, 0.000032), (0.99994, 0.00006), (0.123456, 0.876544)]
badp = [(p_, q_, d_, h.execute('bdPct(%r, %r, %d)' % (p_, q_, d_)), pct(p_, q_, d_)) for p_, q_ in pc for d_ in (2, 4)
        if h.execute('bdPct(%r, %r, %d)' % (p_, q_, d_)) != pct(p_, q_, d_)]
allp = [h.execute('bdPct(%r, %r, %d)' % (p_, q_, d_)) for p_, q_ in pc for d_ in (2, 4)]
check('A6 bdPct for %d proportions with 2 and with 4 decimals: "0%%" and "100%%" only for an exact 0 and 1, "under 0.01%%" and "over 99.99%%" '
      '(or "under 0.0001%%" and "over 99.9999%%") where the decimals would print 0 or 100 for a proportion that is neither, and never "0.00%%" or '
      '"100.00%%"; bdNum writes 492, 6.5 and 233.35' % len(pc),
      not badp and '0.00%' not in allp and '100.00%' not in allp and '0.0000%' not in allp and 'under 0.01%' in allp and 'over 99.9999%' in allp
      and [h.execute('bdNum(%r)' % v_) for v_ in (492.0, 6.5, 233.35, -1000.0, 1360.0, 0.1, 9999.99)]
      == ['492', '6.5', '233.35', MINUS + '1,000', '1,360', '0.1', '9,999.99'], badp[:3])
# ---- number-correct scores
badi, worst_i, n_i = [], 0.0, 0
for n_ in (5, 6, 17, 40, 60):
    for pp in (0.05, 0.3, 0.5, 0.65, 0.95):
        mI = round(n_ * pp, 2)
        v_ = mI * (n_ - mI) / n_
        for rr in (0.01, 0.05, 0.3, 0.9):
            sI = (v_ * (1 + rr * (n_ - 1))) ** 0.5
            sI = (int(sI * 100) + 1) / 100 if rr == 0.01 else int(sI * 100) / 100
            for kk in (0, 1, n_ // 2, n_ - 1, n_):
                if h.execute('bdIRule(%r, %r, %r, %r)' % (float(n_), mI, sI, float(kk))) != '': badi.append(('refused', n_, mI, sI, kk)); continue
                for nm_, v2 in (('bdIN', n_), ('bdIM', mI), ('bdIS', sI), ('bdIK', kk)): setg(h, nm_, float(v2))
                h.execute('bdICalc()')
                p_ = mI / n_; r_ = (sI * sI / (n_ * p_ * (1 - p_)) - 1) / (n_ - 1); ab = 1 / r_ - 1
                a_, b_ = p_ * ab, (1 - p_) * ab
                pb = [float(x) for x in G(h, 'bdBinP')]; pbb = [float(x) for x in G(h, 'bdBbP')]
                rb = SS.binom.pmf(range(n_ + 1), n_, p_); rbb = SS.betabinom.pmf(range(n_ + 1), n_, a_, b_)
                e = max(np.max(np.abs(np.array(pb) - rb)), np.max(np.abs(np.array(pbb) - rbb)))
                tu = [float(G(h, x_)) for x_ in ('bdTUb', 'bdTLb', 'bdTUbb', 'bdTLbb')]
                wt = [SS.binom.sf(kk - 1, n_, p_), SS.binom.cdf(kk - 1, n_, p_), SS.betabinom.sf(kk - 1, n_, a_, b_), SS.betabinom.cdf(kk - 1, n_, a_, b_)]
                mb = sum(i * q for i, q in enumerate(pbb)); sb = (sum((i - mb) ** 2 * q for i, q in enumerate(pbb))) ** 0.5
                n_i += 1; worst_i = max(worst_i, e)
                if (e > 1e-12 or not close(tu, wt, 1e-10) or abs(sum(pb) - 1) > 1e-12 or abs(sum(pbb) - 1) > 1e-10 or abs(mb - mI) > 1e-9
                        or abs(sb - sI) > 1e-9 or abs(float(G(h, 'bdIA')) - a_) > 1e-9 * a_ or abs(float(G(h, 'bdISb')) - (n_ * p_ * (1 - p_)) ** 0.5) > 1e-12
                        or min(pb + pbb) < 0):
                    badi.append((n_, mI, sI, kk, e))
check('A7 the number-correct scores for %d tests (5 to 60 items, p from 0.05 to 0.95, an SD at both ends of its range and between, each cutoff): '
      'every binomial and beta-binomial probability within 1E-12 of SciPy\'s (the largest difference %.1e), each list adding to 1, the '
      'beta-binomial with the mean and the SD that were entered, and the four sums at the cutoff as SciPy has them' % (n_i, worst_i),
      not badi and n_i >= 400, badi[:3])
icases = [(4, 2, 1.5, 2), (61, 30, 5, 2), (40.5, 26, 6.5, 32), (40, 1.99, 2, 3), (40, 2, 1.63, 3), (40, 38, 2, 3), (40, 38.01, 2, 3), (40, 26, 3.55, 32),
          (40, 26, 3.56, 32), (40, 26, 18.12, 32), (40, 26, 18.13, 32), (40, 26, 6.5, -1), (40, 26, 6.5, 41), (40, 26, 6.5, 2.5), (40, 26, 6.5, 0),
          (40, 26, 6.5, 40), (5, 0.25, 0.5, 0), (5, 4.75, 1.04, 5), (60, 57, 9.53, 60)]


def irule(n, M, S, K):
    if n < 5 or n > 60 or n != int(n): return 'the number of items must be a whole number from 5 to 60'
    n = int(n); M = Fr(Decimal(repr(M))); S = Fr(Decimal(repr(S)))
    a, b = Fr(-((-Fr(5 * n)).__floor__()), 100), Fr((Fr(95 * n)).__floor__(), 100)
    if M < a or M > b: return 'with %s items the mean must be from %s to %s correct' % (fx(n, 0), num(a), num(b))
    v = M * (n - M) / n
    a = Fr(int(mp.ceil(100 * mp.sqrt(mp.mpf(v.numerator) / v.denominator * (1 + mp.mpf(n - 1) / 100)))), 100)
    b = Fr(int(mp.floor(100 * mp.sqrt(mp.mpf(v.numerator) / v.denominator * (1 + 9 * mp.mpf(n - 1) / 10)))), 100)
    if S < a or S > b:
        return "with %s items and a mean of %s, the SD must be from %s to %s, which is above the binomial model's own SD" % (fx(n, 0), num(M), num(a), num(b))
    if K < 0 or K > n or K != int(K): return 'the cutoff must be a whole number from 0 to %s, the scores that this test can give' % fx(n, 0)
    return ''


badir = [(c_, h.execute('bdIRule(%r, %r, %r, %r)' % tuple(map(float, c_))), irule(*c_)) for c_ in icases
         if h.execute('bdIRule(%r, %r, %r, %r)' % tuple(map(float, c_))) != irule(*c_)]
check('A8 bdIRule for %d sets of numbers at each limit and one step past it, sentence for sentence; the lowest SD that it takes is above the '
      'binomial model\'s own SD in every one of them' % len(icases), not badir and len(set((('items must' in irule(*c_)), ('mean must' in irule(*c_)), ('SD must' in irule(*c_)), ('cutoff must' in irule(*c_))) for c_ in icases)) == 5, badir[:3])
# ---- floor and ceiling
badf, n_f = [], 0
for F_ in range(40, 96):
    for C_ in range(105, 161, 5 if F_ % 5 else 1):
        setg(h, 'bdFl', float(F_)); setg(h, 'bdCe', float(C_)); h.execute('bdFCalc()')
        a_, b_ = (F_ - 100) / 15, (C_ - 100) / 15
        tm, tv = SS.truncnorm.stats(a_, b_, loc=100, scale=15, moments='mv')
        pl, pu = SS.norm.cdf(a_), SS.norm.sf(b_)
        f1 = lambda z: (100 + 15 * z) * SS.norm.pdf(z); f2 = lambda z: (100 + 15 * z) ** 2 * SS.norm.pdf(z)
        e1 = F_ * pl + C_ * pu + SI.quad(f1, a_, b_, epsabs=1e-13, epsrel=1e-13)[0]
        e2 = F_ * F_ * pl + C_ * C_ * pu + SI.quad(f2, a_, b_, epsabs=1e-11, epsrel=1e-13)[0]
        gotf = [float(G(h, x_)) for x_ in ('bdFPl', 'bdFPu', 'bdFZ', 'bdFMt', 'bdFSt', 'bdFMc', 'bdFSc')]
        wantf = [pl, pu, 1 - pl - pu, float(tm), float(tv) ** 0.5, e1, (e2 - e1 * e1) ** 0.5]
        n_f += 1
        if not close(gotf, wantf, 2e-9): badf.append((F_, C_, gotf, wantf))
check('A9 the floor and the ceiling for %d pairs of limits: the proportions beyond each limit, the mean and the SD of the truncated scores '
      '(SciPy\'s truncated normal) and of the censored scores (a numerical integral plus the two piles), each within 2 parts in a billion'
      % n_f, not badf and n_f > 900, badf[:2])


def shp(pg): return [(m_.group(1), [float(x) for x in m_.group(2).split(',')]) for m_ in (re.match(r'(\w+)\((.*)\)$', repr(s_)) for s_ in pg.shapes) if m_]


LRED, BLUE, GRN, ORNG = 0xFF5A5A, 0x003CC8, 0x008C3C, 0xFF4500
okp, detp = True, []
for i_, (L_, U_, m_, s_, c_, ttl) in enumerate(PRE):
    for cc in (c_, L_, U_, L_ - (U_ - L_) / 5, U_ + (U_ - L_) / 5, m_):
        h.execute('bdSetPre(%d)' % (i_ + 1)); setg(h, 'bdCut', float(cc)); h.execute('bdProb()'); setg(h, 'bdView', 0.0); setg(h, 'bdNote', '')
        h.execute('bdDraw()')
        pg = h.pages[-1]; tx = alltext(pg)
        a_, b_ = shapes_ab(L_, U_, m_, s_); W = U_ - L_; x = (cc - L_) / W
        nl, nu = ncdf(cc, m_, s_), nsf(cc, m_, s_); bl, bu = bparts(x, a_, b_)
        out = ncdf(L_, m_, s_) + nsf(U_, m_, s_)
        want = ['BetaDistLab: ' + ttl, 'Blue: normal curve.  Green: beta curve.  Orange: the cutoff.', num(L_), num(U_),
                'Scores from %s to %s.  Mean %s, SD %s.' % (num(L_), num(U_), num(m_), num(s_)),
                'Beta curve: shapes a = %s and b = %s.' % (fx(a_, 3), fx(b_, 3)),
                'At or below %s:  normal %s,  beta %s' % (num(cc), pct(nl, nu, 2), pct(bl, bu, 2)),
                'Above %s:  normal %s,  beta %s' % (num(cc), pct(nu, nl, 2), pct(bu, bl, 2)),
                'Normal curve outside %s to %s (red): %s.' % (num(L_), num(U_), pct(out, 1 - out, 2)),
                'A shape below 1 makes the beta curve pile up at that end.' if min(a_, b_) < 1 else 'No score can be there, and the beta curve puts none there.',
                "A model's estimates, not real counts.  Drag the orange line."]
        sh = shp(pg)
        xa, xb = L_ - W / 5, U_ + W / 5
        top = float(G(h, 'bdPeak'))
        cols = range(10, 311, 2)
        hn = {p_: min(70, rnd(68 * SS.norm.pdf(xa + (p_ - 10) * (xb - xa) / 300, m_, s_) / top)) for p_ in cols}
        red = sorted(a[0] for n, a in sh if n == 'RECT_P' and a[4] == LRED)
        wred = sorted(float(p_) for p_ in cols if not (L_ < xa + (p_ - 10) * (xb - xa) / 300 < U_) and hn[p_] >= 1)
        blue = sorted((a[2], a[3]) for n, a in sh if n == 'LINE_P' and a[4] == BLUE)
        wblue = sorted((float(p_), 106.0 - hn[p_]) for p_ in cols if p_ > 10)
        cutx = sorted(set(a[0] for n, a in sh if n == 'LINE_P' and a[4] == ORNG))
        pxc = max(10, min(310, rnd(10 + 300 * (cc - xa) / (xb - xa))))
        grn = [a for n, a in sh if n == 'LINE_P' and a[4] == GRN]
        ok1 = (tx == want and red == wred and blue == wblue and cutx == [float(pxc), float(pxc + 1)] and len(grn) > 60
               and all(52 <= a[0] and a[2] <= 268 for a in grn))
        okp = okp and ok1
        if not ok1: detp.append((ttl, cc, [t for t in tx if t not in want], [t for t in want if t not in tx], red[:3], wred[:3], cutx, pxc))
check('A10 the main page for the five presets, each at six cutoffs (its own, both ends of the scale, both ends of the window and the mean): every '
      'line of it as worked out here with SciPy, the red columns exactly those outside the scale where the normal curve is a pixel high or more, '
      'the blue curve at the normal curve\'s rounded heights, the green curve only between the lowest and the highest score, and the orange line '
      'at the cutoff', okp, detp[:2])
badm = []
for _ in range(60):
    while True:
        L_ = float(rng.choice([0, 200, -1000, 40, 9000])); W_ = float(rng.choice([1, 20, 100, 600, 1200, 11000])); U_ = min(10000.0, L_ + W_); W_ = U_ - L_
        M_ = round(L_ + W_ * rng.uniform(0.01, 0.99), 2); S_ = round(W_ * rng.uniform(0.01, 0.45), 2); C_ = round(L_ + W_ * rng.uniform(-0.2, 1.2), 2)
        if rule(L_, U_, M_, S_, C_) == '': break
    for nm_, v2 in (('bdLow', L_), ('bdHigh', U_), ('bdMu', M_), ('bdSd', S_), ('bdCut', C_)): setg(h, nm_, v2)
    h.execute('bdFit()'); h.execute('bdProb()'); setg(h, 'bdView', float(_ % 2)); h.execute('bdDraw()')
    tx = alltext(h.pages[-1])
    a_, b_ = shapes_ab(L_, U_, M_, S_); x = (C_ - L_) / W_
    nl, nu = ncdf(C_, M_, S_), nsf(C_, M_, S_); bl, bu = bparts(x, a_, b_)
    out = ncdf(L_, M_, S_) + nsf(U_, M_, S_)
    want = ['At or below %s:  normal %s,  beta %s' % (num(C_), pct(nl, nu, 2), pct(bl, bu, 2)), 'Above %s:  normal %s,  beta %s' % (num(C_), pct(nu, nl, 2), pct(bu, bl, 2)),
            'Normal curve outside %s to %s (red): %s.' % (num(L_), num(U_), pct(out, 1 - out, 2)), 'Beta curve: shapes a = %s and b = %s.' % (fx(a_, 3), fx(b_, 3))]
    edge = any(abs((100 * v_ * 100) % 1 - 0.5) < 1e-6 for v_ in (nl, nu, bl, bu, out))
    if not edge and not all(w_ in tx for w_ in want): badm.append((L_, U_, M_, S_, C_, [w_ for w_ in want if w_ not in tx], tx[4:9]))
check('A11 the main page for 60 sets of numbers drawn at random inside the form\'s limits, in both views: the two lines at the cutoff, the red line '
      'and the shapes as worked out here with SciPy', not badm, badm[:2])
# ---- the other two pages as drawn
for nm_, v2 in (('bdIN', 40), ('bdIM', 26), ('bdIS', 6.5), ('bdIK', 32), ('bdIMade', 1)): setg(h, nm_, float(v2))
h.execute('bdICalc()'); setg(h, 'bdNote', ''); h.execute('bdIDraw()')
pg = h.pages[-1]; tx = alltext(pg)
p_ = 0.65; r_ = (6.5 ** 2 / (40 * p_ * 0.35) - 1) / 39; ab = 1 / r_ - 1
wantI = ['40 items.  Mean 26 correct, SD 6.5.  (Made-up numbers.)', 'Binomial (blue): every student has p = 0.650; its SD is %s.' % fx((40 * p_ * 0.35) ** 0.5, 2),
         'Beta-binomial (green): p differs by student, Beta(%s, %s).' % (fx(p_ * ab, 2), fx(0.35 * ab, 2)),
         '32 or more: binomial %s, beta-binomial %s' % (pct(SS.binom.sf(31, 40, p_), SS.binom.cdf(31, 40, p_), 2), pct(SS.betabinom.sf(31, 40, p_ * ab, 0.35 * ab), SS.betabinom.cdf(31, 40, p_ * ab, 0.35 * ab), 2)),
         'Fewer than 32: binomial %s, beta-binomial %s' % (pct(SS.binom.cdf(31, 40, p_), SS.binom.sf(31, 40, p_), 2), pct(SS.betabinom.cdf(31, 40, p_ * ab, 0.35 * ab), SS.betabinom.sf(31, 40, p_ * ab, 0.35 * ab), 2)),
         'Students differ, so scores spread more than one p allows.', 'Drag the orange line to move the cutoff.  Edit changes the test.']
sh = shp(pg)
bars_b = sorted((a[0], 106 - a[1]) for n, a in sh if n == 'RECT_P' and a[4] == BLUE); bars_g = sorted((a[0], 106 - a[1]) for n, a in sh if n == 'RECT_P' and a[4] == GRN)
rb = SS.binom.pmf(range(41), 40, p_); rbb = SS.betabinom.pmf(range(41), 40, p_ * ab, 0.35 * ab); mx = max(rb.max(), rbb.max())
sw = min(20, 300 // 41); x0 = 10 + (300 - sw * 41) // 2
wb = sorted((float(x0 + k_ * sw), float(rnd(66 * rb[k_] / mx))) for k_ in range(41) if rnd(66 * rb[k_] / mx) >= 1)
wg = sorted((float(x0 + k_ * sw + sw // 2), float(rnd(66 * rbb[k_] / mx))) for k_ in range(41) if rnd(66 * rbb[k_] / mx) >= 1)
cutI = [a[0] for n, a in sh if n == 'LINE_P' and a[4] == ORNG]
check('A12 the page of number-correct scores at its start (40 items, a mean of 26, an SD of 6.5, a cutoff of 32): its seven lines as worked out here '
      'with SciPy (%s; %s), a blue and a green bar for each score at the rounded height of its probability, and the orange line, two pixels wide, at the left of '
      'the bar of 32' % (wantI[3], wantI[4]),
      all(w_ in tx for w_ in wantI) and bars_b == wb and bars_g == wg and cutI == [float(x0 + 32 * sw - 2), float(x0 + 32 * sw - 1)]
      and [t_ for t_ in tx if re.fullmatch(r'\d+', t_)] == ['0', '10', '20', '30', '40'], ([w_ for w_ in wantI if w_ not in tx], tx, cutI))
okF, detF = True, []
for F_, C_ in ((40, 160), (40, 130), (85, 115), (95, 105), (70, 160), (90, 110)):
    for vw in (0, 1):
        setg(h, 'bdFl', float(F_)); setg(h, 'bdCe', float(C_)); setg(h, 'bdFV', float(vw)); h.execute('bdFCalc()'); setg(h, 'bdNote', ''); h.execute('bdFDraw()')
        pg = h.pages[-1]; tx = alltext(pg)
        a_, b_ = (F_ - 100) / 15, (C_ - 100) / 15; pl, pu = SS.norm.cdf(a_), SS.norm.sf(b_)
        tm, tv = SS.truncnorm.stats(a_, b_, loc=100, scale=15, moments='mv')
        f1 = lambda z: (100 + 15 * z) * SS.norm.pdf(z); f2 = lambda z: (100 + 15 * z) ** 2 * SS.norm.pdf(z)
        e1 = F_ * pl + C_ * pu + SI.quad(f1, a_, b_)[0]; e2 = F_ * F_ * pl + C_ * C_ * pu + SI.quad(f2, a_, b_)[0]
        wantF = ['Ability as modeled: a normal curve, mean 100, SD 15.', 'This example test reports scores only from %d to %d.' % (F_, C_),
                 'Below %d: %s of people.   Above %d: %s.' % (F_, pct(pl, 1 - pl, 4), C_, pct(pu, 1 - pu, 4)),
                 'The range of the test is not the range of ability.', "Far tails of a normal curve are a model's guess, not counts."]
        wantF += (['Censored: they are tested, and reported as %d or as %d.' % (F_, C_), 'All reported scores: mean %s, SD %s.' % (fx(e1, 2), fx((e2 - e1 * e1) ** 0.5, 2))] if vw == 0
                  else ['Truncated: they are left out of the data altogether.', 'The scores that remain: mean %s, SD %s.' % (fx(float(tm), 2), fx(float(tv) ** 0.5, 2))])
        sh = shp(pg)
        spikes = sorted((a[0] + 2, 106 - a[1]) for n, a in sh if n == 'RECT_P' and a[4] == ORNG)
        wsp = sorted((float(rnd(10 + 300 * (v_ - 32.5) / 135)), float(min(66, rnd(400 * q_)))) for v_, q_ in ((F_, pl), (C_, pu)) if rnd(400 * q_) >= 1) if vw == 0 else []
        ok1 = all(w_ in tx for w_ in wantF) and spikes == wsp and (len([1 for n, a in sh if n == 'LINE_P' and a[4] == GRN]) > 0) == (vw == 1)
        okF = okF and ok1
        if not ok1: detF.append((F_, C_, vw, [w_ for w_ in wantF if w_ not in tx], spikes, wsp))
check('A13 the page of the floor and the ceiling for six pairs of limits, censored and truncated: its lines as worked out here (with a test from '
      '40 to 160 it says "Below 40: 0.0032% of people" and a reported SD of 15.00; with a ceiling of 130, "Above 130: 2.28%"), an orange bar at '
      'each censored limit of 4 pixels for each 1%, and the green curve of the scores that remain only when truncated', okF, detF[:2])
check('A13b the numbers quoted in that check and in the help: P(above 130) is 2.28%%, P(beyond 160) is 0.0032%%, and with the GRE verbal preset the '
      'normal curve puts %.2f%% outside 200 to 800 and with the easy quiz %.2f%% above 100' % (100 * (SS.norm.cdf(200, 492, 127) + SS.norm.sf(800, 492, 127)), 100 * SS.norm.sf(100, 85, 12)),
      pct(SS.norm.sf(130, 100, 15), 0.9, 4) == '2.28%' and pct(SS.norm.sf(160, 100, 15), 0.9, 4) == '0.0032%')
# ---- the student's own scores
rs = np.random.RandomState(7)
d1 = [float(x) for x in np.clip(np.round(rs.normal(520, 110, 120) / 10) * 10, 200, 800)]
hd = fresh(app={'D1': list(d1)})
r_own = hd.execute('bdOwn()')
mD, sD = round(float(np.mean(d1)) + 1e-12, 2), round(float(np.std(d1, ddof=1)) + 1e-12, 2)
hd.execute('bdDraw()'); t0 = alltext(hd.pages[-1])
k700 = sum(1 for v_ in d1 if v_ <= 700)
setg(hd, 'bdView', 1.0); setg(hd, 'bdLay', 0.0); setg(hd, 'bdNote', ''); hd.execute('bdDraw()'); pgc = hd.pages[-1]; t1 = alltext(pgc)
steps = [a for n, a in shp(pgc) if n == 'LINE_P' and a[4] == 0]
xa, xb = 80.0, 920.0
wsteps, j_, sd1 = [], 0, sorted(d1)
prev = 0
for p_ in range(10, 311):
    s_ = xa + (p_ - 10) * (xb - xa) / 300
    while j_ < len(sd1) and sd1[j_] <= s_: j_ += 1
    hh = rnd(68 * j_ / len(sd1))
    if p_ > 10: wsteps.append([float(p_ - 1), 106.0 - prev, float(p_), 106.0 - hh, 0.0])
    prev = hh
cnt_ok = all(int(hd.execute('bdCount(%r)' % float(c_))) == sum(1 for v_ in d1 if v_ <= c_) for c_ in (80, 199, 200, 205, 500, 700, 800, 920))
check('A14 the student\'s own scores (120 scores in D1): the mean and the sample SD, with (n - 1), kept to 2 decimals (%s and %s, as NumPy has them), '
      'become the two curves\' own; the page says "In D1: %d of 120 scores (%s%%) at or below 700."; the title is "your scores in D1"; the CDF view '
      'draws them as black steps at the rounded heights of the running count, column by column; bdCount counts as a plain count does'
      % (num(mD), num(sD), k700, fx(100 * k700 / 120, 2)),
      r_own == 1 and float(G(hd, 'bdMu')) == mD and float(G(hd, 'bdSd')) == sD and 'BetaDistLab: your scores in D1' in t0
      and 'In D1: %d of 120 scores (%s%%) at or below 700.' % (k700, fx(100 * k700 / 120, 2)) in t0
      and 'Mean and SD are from your 120 scores in D1.  Tap CDF.' in t0 and 'Scores from 200 to 800.  Mean %s, SD %s.' % (num(mD), num(sD)) in t0
      and 'Proportion at or below each score.  Black steps: your scores.' in t1 and steps == wsteps and cnt_ok and list(G(hd, 'bdDat')) == sd1,
      (float(G(hd, 'bdMu')), mD, float(G(hd, 'bdSd')), sD, t0[4:], len(steps), len(wsteps)))


class Counted(Harness):
    nst = 0

    def _stmt(self, s, frame):
        self.nst += 1
        return Harness._stmt(self, s, frame)


def cost(sets, runs, app=None):
    hc = Counted(PROG, idle_key=None, seed=1, home_minus=True)
    for k_, v_ in (app or {}).items(): hc.globals_[k_] = list(v_)
    hc.execute('bdInit()'); hc.execute('bdSetPre(1)'); hc.execute('bdICalc()'); hc.execute('bdFCalc()')
    for k_, v_ in sets: hc.globals_[key(hc, k_)] = float(v_)
    hc.nst = 0
    for r_ in runs: hc.execute(r_)
    return hc.nst


jobs = {'a new fit and the page of the two curves (GRE verbal)': cost([], ['bdSetPre(1)', 'bdDraw()']),
        'the same with the largest shapes (an SD of 1% of the width)': cost([('bdLow', 0), ('bdHigh', 10000), ('bdMu', 5000), ('bdSd', 100), ('bdCut', 5000)], ['bdFit()', 'bdProb()', 'bdDraw()']),
        'the running totals, largest shapes': cost([('bdLow', 0), ('bdHigh', 10000), ('bdMu', 5000), ('bdSd', 100), ('bdCut', 5000), ('bdView', 1)], ['bdFit()', 'bdProb()', 'bdDraw()']),
        'the running totals with 1,000 scores of the student': cost([('bdView', 1)], ['bdOwn()', 'bdDraw()'], app={'D1': [float(200 + (i_ * 37) % 601) for i_ in range(1000)]}),
        'one step of a dragged cutoff': cost([('bdCut', 650)], ['bdDraw()', 'bdSetV(1, 200)', 'bdProb()', 'bdDraw()']) - cost([('bdCut', 650)], ['bdDraw()']),
        'the number-correct scores, 60 items': cost([('bdIN', 60), ('bdIM', 30), ('bdIS', 12), ('bdIK', 40)], ['bdICalc()', 'bdIDraw()']),
        'the floor and the ceiling, truncated': cost([('bdFV', 1)], ['bdFCalc()', 'bdFDraw()'])}
g1 = {k_: v_ * 0.00017 for k_, v_ in jobs.items()}
check('A15 the work of each job in PPL statements, and the time on a G1 at 0.17 ms a statement (a floor): %s; none is over 10 seconds, and a step of '
      'a dragged cutoff is under 1 second' % '; '.join('%s %s statements, %.1f s' % (k_, fx(v_, 0), g1[k_]) for k_, v_ in jobs.items()),
      max(g1.values()) <= 10 and g1['one step of a dragged cutoff'] < 1.0, jobs)

# ================================================================ B. behaviour
print('=== B. behaviour')
h0, res0, err0 = run()
want0 = 'BetaDistLab: at or below 700, normal 94.93%, beta 94.77%; see BD_VALS'
a1, b1 = shapes_ab(200, 800, 492, 127)
v0 = [float(x) for x in G(h0, 'BD_VALS')]
welcome = alltext(pages(h0, 'bdWelcome')[0])
check('B1 a run with the opening page and then Esc: the opening page asks the question and names the supplied example (GRE verbal scores of '
      '1975-76, from 200 to 800, a cutoff of 700); the main page opens on that preset; Esc ends the program, which returns "%s" and leaves '
      'BD_VALS = {200, 800, 492, 127, 700, a, b, 0.949268, 0.947726, 0.018396}' % want0,
      res0 == want0 and not err0 and close(v0, [200, 800, 492, 127, 700, a1, b1, SS.norm.cdf(700, 492, 127), SS.beta.cdf(5 / 6, a1, b1),
                                             SS.norm.cdf(200, 492, 127) + SS.norm.sf(800, 492, 127)], 1e-9)
      and 'Can a normal curve fit scores that have a lowest' in welcome and 'The first example is supplied: GRE verbal scores' in welcome
      and 'of 1975-76, on a scale from 200 to 800.' in welcome and 'Read the two percents at the cutoff of 700, and' in welcome
      and 'beta ver01' in welcome and 'Any key or tap = start' in welcome and 'BetaDistLab: GRE verbal, 1975-76' in alltext(pages(h0, 'bdDraw')[0]),
      (res0, err0, v0))
okb, seen = True, []
for i_ in range(1, 6):
    hh, res_, err = run(lambda hh, i_=i_: (hh.tap(*K1), hh.choose(i_)))
    L_, U_, m_, s_, c_, ttl = PRE[i_ - 1]
    tx = alltext(pages(hh, 'bdDraw')[-1])
    okb = okb and not err and 'BetaDistLab: ' + ttl in tx and float(G(hh, 'bdPre')) == i_ and [float(x) for x in G(hh, 'BD_VALS')][:5] == [L_, U_, m_, s_, c_] \
        and any("The preset's numbers are in place.  Its percents are estimates." in alltext(p) for p in pages(hh, 'bdDraw'))
    seen.append(res_)
hh, res_, err = run(lambda hh: (hh.tap(*K1), hh.choose(0)))
okb = okb and res_ == want0 and len(hh.chooses) == 1 and hh.chooses[0].title == 'Presets' and len(hh.chooses[0].items) == 5
check('B2 Preset: each of its five items puts its numbers and its title on the page, with a note that its percents are estimates (%s); Cancel '
      'changes nothing' % seen[1:], okb and len(set(seen)) == 5, seen)
# ---- Edit
ref = [((-1001, 800, 492, 127, 700), 'the lowest score must be from -1,000 to 9,999'),
       ((200, 200.5, 200.2, 0.1, 200.2), 'the highest score must be at least 1 above the lowest score, and at most 10,000'),
       ((200, 800, 205, 127, 700), 'on a scale from 200 to 800 the mean must be from 206 to 794'),
       ((200, 800, 492, 5, 700), 'with this scale and a mean of 492, the SD must be from 6 to 269.9 for a beta curve to fit'),
       ((200, 800, 492, 270, 700), 'with this scale and a mean of 492, the SD must be from 6 to 269.9 for a beta curve to fit'),
       ((200, 800, 492, 127, 950), 'the cutoff must be from 80 to 920, the scores that the plot shows'),
       (([1, 2], 800, 492, 127, 700), None)]
oke, shown_e = True, []
for vals, clause in ref[:6]:
    hh, res_, err = run(lambda hh, vals=vals: (hh.tap(*K2), hh.answer(list(vals), CANCEL)))
    bx = boxes(hh)
    oke = oke and not err and bx == ['Nothing was changed, because ' + clause + '.'] and res_ == want0 and len(hh.inputs) == 2 and rule(*vals) == clause
    shown_e += bx
hh, res_, err = run(lambda hh: (hh.tap(*K2), hh.answer(CANCEL)))
oke = oke and res_ == want0 and not boxes(hh) and len(hh.inputs) == 1
inp = hh.inputs[0]
check('B3 Edit: Cancel changes nothing; each of the five rules, broken alone, is refused with its own sentence, which names the limits, nothing '
      'changes, and the form comes back (%d different boxes); the form has five number fields (%s)' % (len(set(shown_e)), inp.labels),
      oke and len(set(shown_e)) == 5 and inp.title == 'Scores on a bounded scale' and inp.labels == ['Lowest:', 'Highest:', 'Mean:', 'SD:', 'Cutoff:'], shown_e)
hh, res_, err = run(lambda hh: (hh.tap(*K2), hh.answer([0, 50, 31.456, 9.999, 40.004])))
tx = [t for p in pages(hh, 'bdDraw') for t in alltext(p)]
a2, b2 = shapes_ab(0, 50, 31.46, 10)
check('B4 Edit with 0, 50, 31.456, 9.999 and 40.004: the numbers are kept to 2 decimals (31.46, 10 and 40) and the page says so; the title becomes '
      '"your numbers"; the shapes are those of the rounded numbers; the program returns %r' % res_,
      not err and 'Numbers are kept to 2 decimals, so yours were rounded.' in tx and 'BetaDistLab: your numbers' in tx
      and 'Scores from 0 to 50.  Mean 31.46, SD 10.' in tx and 'Beta curve: shapes a = %s and b = %s.' % (fx(a2, 3), fx(b2, 3)) in tx
      and res_ == 'BetaDistLab: at or below 40, normal %s, beta %s; see BD_VALS' % (pct(SS.norm.cdf(40, 31.46, 10), 0.5, 2), pct(SS.beta.cdf(0.8, a2, b2), 0.5, 2))
      and [float(x) for x in G(hh, 'BD_VALS')][:5] == [0, 50, 31.46, 10, 40], (res_, err, tx[-8:]))
hh, res_, err = run(lambda hh: (hh.tap(*K2), hh.answer([None, None, None, None, 600])))
tx = alltext(pages(hh, 'bdDraw')[-1])
check('B5 Edit with only the cutoff changed (600): the preset\'s title and numbers stay, and only the two lines at the cutoff change',
      not err and 'BetaDistLab: GRE verbal, 1975-76' in tx and float(G(hh, 'bdPre')) == 1
      and 'At or below 600:  normal %s,  beta %s' % (pct(SS.norm.cdf(600, 492, 127), 0.5, 2), pct(SS.beta.cdf(2 / 3, a1, b1), 0.5, 2)) in tx, tx)
# ---- the views
hh, res_, err = run(lambda hh: (hh.tap(*K3), hh.tap(*K3)))
ms = [s_.menu for s_ in hh.screens if s_.menu]
subs = [alltext(p)[1] for p in pages(hh, 'bdDraw')]
check('B6 soft key 3 turns the curves into the running totals and back: its label is CDF, then Curves, then CDF; the line under the title changes '
      'with it; and the numbers do not change', not err and res_ == want0
      and [m_[2] for m_ in ms] == ['CDF', 'Curves', 'CDF'] and subs == ['Blue: normal curve.  Green: beta curve.  Orange: the cutoff.',
                                                                          'Each curve: the proportion of scores at or below a score.',
                                                                          'Blue: normal curve.  Green: beta curve.  Orange: the cutoff.'], (ms, subs))
h_ = fresh(); setg(h_, 'bdView', 1.0); h_.execute('bdDraw()'); shc = shp(h_.pages[-1])
gl = sorted((a[2], 106 - a[3]) for n, a in shc if n == 'LINE_P' and a[4] == GRN)
wgl = sorted((float(p_), float(rnd(68 * (SS.beta.cdf(min(1, max(0, (80 + (p_ - 10) * 840 / 300 - 200) / 600)), a1, b1))))) for p_ in range(20, 311, 10))
bl_ = sorted((a[2], 106 - a[3]) for n, a in shc if n == 'LINE_P' and a[4] == BLUE)
wbl = sorted((float(p_), float(rnd(68 * SS.norm.cdf(80 + (p_ - 10) * 840 / 300, 492, 127)))) for p_ in range(12, 311, 2))
redc = sorted((a[0], a[1], a[2], a[3]) for n, a in shc if n == 'RECT_P' and a[4] == 0xFF0000)
check('B7 the running totals of the GRE verbal preset: the green curve at the rounded heights of the beta curve\'s running total at every tenth '
      'column, the blue one at the normal curve\'s at every second column, and a red mark at each end of the scale for what the normal curve has '
      'counted too early (1.07%%) and has still to count (0.77%%): %s' % redc,
      gl == wgl and bl_ == wbl and redc == [(52.0, 105.0, 54.0, 106.0), (266.0, 38.0, 268.0, 39.0)], (gl[:4], wgl[:4], redc))
# ---- a finger on the plot, and the arrows
hh, res_, err = run(lambda hh: (hh.drag([(150, 80), (200, 80), (231, 80), (300, 80)]), hh.press('Left'), hh.press('Right'), hh.press('Right')))
cuts = [t for p in pages(hh, 'bdDraw') for t in alltext(p) if t.startswith('At or below')]
stp = float(G(hh, 'bdStep'))
drag_c = [round((80 + (x_ - 10) * 840 / 300) / 5) * 5 for x_ in (150, 200, 231, 300)]
check('B8 a finger on the plot moves the cutoff in steps of 5 for a scale 600 wide: dragged across the columns 150, 200, 231 and 300 it stands at '
      '%s; then the left arrow takes 5 off and the right arrow adds 5 (%s); the two percents follow each time'
      % (drag_c, [c_.split(':')[0] for c_ in cuts]), not err and stp == 5 and drag_c == [470, 610, 700, 890]
      and [c_.split(':')[0] for c_ in cuts] == ['At or below 700', 'At or below 470', 'At or below 610', 'At or below 700', 'At or below 890',
                                               'At or below 890', 'At or below 885', 'At or below 890', 'At or below 895']
      and res_ == 'BetaDistLab: at or below 895, normal %s, beta %s; see BD_VALS' % (pct(SS.norm.cdf(895, 492, 127), SS.norm.sf(895, 492, 127), 2), '100%'), (cuts, res_))
hh, res_, err = run(lambda hh: (hh.drag([(308, 60), (310, 60)]), [hh.press('Right') for _ in range(4)], hh.drag([(12, 60), (10, 60)]), [hh.press('Left') for _ in range(3)]))
cuts = [t.split(':')[0] for p in pages(hh, 'bdDraw') for t in alltext(p) if t.startswith('At or below')]
check('B9 the cutoff stops at the ends of the plot\'s window, 80 and 920, by finger and by arrow (%s ... %s); there the beta curve says 100%% and 0%% '
      'and the normal curve does not' % (cuts[2], cuts[-1]), not err and 'At or below 920' in cuts and cuts[-1] == 'At or below 80'
      and 'At or below 925' not in cuts and 'At or below 75' not in cuts and res_ == 'BetaDistLab: at or below 80, normal 0.06%, beta 0%; see BD_VALS', (cuts, res_))
# ---- number-correct scores
hh, res_, err = run(lambda hh: (hh.tap(*K4), hh.tap(*K1), hh.answer(CANCEL), hh.press('Left'), hh.press('Right'), hh.press('Right'),
                                 hh.drag([(100, 70), (150, 70)]), hh.tap(*K6)))
it = [t for p in pages(hh, 'bdIDraw') for t in alltext(p) if ' or more: binomial' in t]
check('B10 Items opens the page of number-correct scores with its own soft keys (Edit, Help, Back); Cancel at its form changes nothing; the left '
      'and right arrows move the cutoff by one score and a finger on a bar puts it there (%s); Back returns to the main page, which is drawn again'
      % [t.split(' or')[0] for t in it], not err and res_ == want0 and [t.split(' or')[0] for t in it] == ['32', '32', '31', '32', '33', '12', '19', '19']
      and ('Edit', '', '', '', 'Help', 'Back') in MENUS and len(pages(hh, 'bdDraw')) == 2 and float(G(hh, 'bdIK')) == 19, (it, res_, err))
iref = [((4, 2, 1.5, 2), 'the number of items must be a whole number from 5 to 60'), ((40, 1, 2, 3), 'with 40 items the mean must be from 2 to 38 correct'),
        ((40, 26, 3, 32), "with 40 items and a mean of 26, the SD must be from 3.56 to 18.12, which is above the binomial model's own SD"),
        ((40, 26, 6.5, 41), 'the cutoff must be a whole number from 0 to 40, the scores that this test can give')]
oki, shown_i = True, []
for vals, clause in iref:
    hh, res_, err = run(lambda hh, vals=vals: (hh.tap(*K4), hh.tap(*K1), hh.answer(list(vals), CANCEL), hh.press('Esc')))
    bx = boxes(hh)
    oki = oki and not err and bx == ['Nothing was changed, because ' + clause + '.'] and irule(*vals) == clause and [float(G(hh, n_)) for n_ in ('bdIN', 'bdIM', 'bdIS', 'bdIK')] == [40, 26, 6.5, 32]
    shown_i += bx
hh, res_, err = run(lambda hh: (hh.tap(*K4), hh.press('Enter'), hh.answer([20, 12.004, 4.126, 15]), hh.press('Esc')))
tx = [t for p in pages(hh, 'bdIDraw') for t in alltext(p)]
check('B11 the form of the test: each of its four rules, broken alone, is refused with its own sentence and the form comes back; with 20 items, a '
      'mean of 12.004, an SD of 4.126 and a cutoff of 15 the numbers are kept to 2 decimals and the page says so, and "(Made-up numbers.)" is gone; '
      'Esc returns to the main page', oki and len(set(shown_i)) == 4 and not err and res_ == want0
      and '20 items.  Mean 12 correct, SD 4.13.' in tx and 'Numbers are kept to 2 decimals, so yours were rounded.' in tx
      and '40 items.  Mean 26 correct, SD 6.5.  (Made-up numbers.)' in tx and any(t.startswith('15 or more: binomial') for t in tx), (shown_i, tx[-9:], res_))
# ---- the menu
hh, res_, err = run(lambda hh: (hh.tap(*K6), hh.choose(0), hh.press('Enter'), hh.choose(3), hh.tap(*K6), hh.choose(1), hh.choose(5), hh.tap(*K6), hh.choose(2), hh.answer(CANCEL),
                                 hh.tap(*K6), hh.choose(4), hh.tap(*K6), hh.tap(*K6), hh.choose(7), hh.press('Esc'), hh.tap(*K6), hh.choose(8)))
mn = [c_ for c_ in hh.chooses if c_.title == 'BetaDistLab']
check('B12 Menu (soft key 6 or Enter) has eight items, all in sight: %s; Cancel leaves the page as it was, each item does its job (the running '
      'totals, a preset, the form, the number-correct scores, Help), and Quit ends the program' % mn[0].items,
      not err and len(mn) == 7 and len(mn[0].items) == 8 and mn[0].items == ['Presets', 'Edit the numbers', 'Curves or running totals', 'Number-correct scores',
                                                                               'Floor and ceiling', 'Your own scores (list D1)', 'Help', 'Quit']
      and res_.startswith('BetaDistLab: at or below 90, normal') and len(pages(hh, 'bdIDraw')) == 1 and 'Help: reading the result' in scr(hh),
      (res_, err, len(mn)))
# ---- floor and ceiling
hh, res_, err = run(lambda hh: (hh.tap(*K6), hh.choose(5), hh.tap(*K1), hh.tap(*K1), hh.tap(*K2), hh.answer(CANCEL), hh.tap(*K2), hh.answer([39, 160], [40.5, 160], [40, 104], [40, 160.5], [70, 130]),
                                 hh.drag([(60, 70), (100, 70)]), hh.drag([(250, 70), (220, 70)]), hh.press('Esc')))
fp = pages(hh, 'bdFDraw'); ftx = [alltext(p) for p in fp]
fm = [s_.menu[0] for s_ in hh.screens if s_.menu and s_.menu[-1] == 'Back' and s_.menu[1] == 'Edit']
fb = boxes(hh)
dF = [rnd(32.5 + (x_ - 10) * 135 / 300) for x_ in (60, 100)]; dC = [rnd(32.5 + (x_ - 10) * 135 / 300) for x_ in (250, 220)]
check('B13 Menu, Floor and ceiling: the page opens censored with a test from 40 to 160; soft key 1 shows it truncated and censored again (its '
      'label Trunc, Censor, Trunc); Cancel at the form changes nothing; a floor of 39 and of 40.5 and a ceiling of 104 and of 160.5 are each refused '
      'with a sentence and the form comes back; 70 and 130 are taken; a finger on the left half of the plot moves the floor (%s) and on the right '
      'half the ceiling (%s); Esc returns to the main page' % (dF, dC),
      not err and res_ == want0 and fm[:3] == ['Trunc', 'Censor', 'Trunc'] and 'This example test reports scores only from 40 to 160.' in ftx[0]
      and 'Censored: they are tested, and reported as 40 or as 160.' in ftx[0] and 'Truncated: they are left out of the data altogether.' in ftx[1]
      and fb == ['Nothing was changed, because the floor must be a whole number from 40 to 95.'] * 2 + ['Nothing was changed, because the ceiling must be a whole number from 105 to 160.'] * 2
      and any('This example test reports scores only from 70 to 130.' in t for t in ftx) and [float(G(hh, 'bdFl')), float(G(hh, 'bdCe'))] == [float(dF[-1]), float(dC[-1])]
      and dF == [55, 73] and dC == [141, 127] and 'Drag a limit, or tap Edit.  Try a ceiling of 130.' in ftx[0], (fm, fb, ftx[-1][:8], res_))
# ---- the student's own scores: every refusal
own = [({}, 'List D1 could not be read, so nothing was changed. Open the Statistics 1Var app once, and put your scores in D1.'),
       ({'D1': [500.0]}, 'List D1 must hold from 2 to 1,000 scores, and it holds 1, so nothing was changed.'),
       ({'D1': []}, 'List D1 must hold from 2 to 1,000 scores, and it holds 0, so nothing was changed.'),
       ({'D1': [500.0] * 1001}, 'List D1 must hold from 2 to 1,000 scores, and it holds 1,001, so nothing was changed.'),
       ({'D1': [500.0, 'abc', 600.0]}, 'Value 2 of list D1 is not a plain number, so nothing was changed.'),
       ({'D1': [500.0, 600.0, 801.0]}, 'Value 3 of list D1 is outside the scale on the page, 200 to 800, so nothing was changed. Set the scale with Edit first.'),
       ({'D1': [500.0, 500.0, 500.0]}, 'D1 was not used: its scores have an SD of 0, and with this scale and a mean of 500, the SD must be from 6 to 270 for a beta curve to fit.'),
       ({'D1': [200.0, 200.0, 200.0, 210.0]}, 'D1 was not used: its scores have a mean of 202.5, and on a scale from 200 to 800 the mean must be from 206 to 794.'),
       ({'D1': [200.0, 800.0]}, 'D1 was not used: its scores have an SD of 424.26, and with this scale and a mean of 500, the SD must be from 6 to 270 for a beta curve to fit.')]
oko, shown_o = True, []
for app_, want_ in own:
    hh, res_, err = run(lambda hh: (hh.tap(*K6), hh.choose(6)), app=app_)
    bx = boxes(hh)
    oko = oko and not err and bx == [want_] and res_ == want0
    shown_o += bx
hh, res_, err = run(lambda hh: (hh.tap(*K6), hh.choose(6), hh.tap(*K3), hh.tap(*K2), hh.answer([None, None, 500, None, None])), app={'D1': list(d1)})
tx = [t for p in pages(hh, 'bdDraw') for t in alltext(p)]
check('B14 Menu, Your own scores: a D1 that cannot be read, is too short (1 score, none) or too long (1,001), holds a text, holds a score outside the '
      'scale, or has a mean or an SD that no beta curve fits (all scores equal; nearly all at one end; half at each end) is refused, each with its '
      'own sentence (%d different ones) and nothing changes; a good list is taken, CDF shows its steps, and when Edit then changes the mean the '
      'page says that the scores were set aside' % len(set(shown_o)),
      oko and len(set(shown_o)) == 9 and not err and 'BetaDistLab: your scores in D1' in tx and 'Proportion at or below each score.  Black steps: your scores.' in tx
      and 'Your D1 scores were set aside, because the numbers changed.' in tx and 'BetaDistLab: your numbers' in tx and float(G(hh, 'bdDN')) == 0, (shown_o, tx[-12:], err))
# ---- Help
okh, titles = True, []
for stop in range(0, 7):
    hh, res_, err = run(lambda hh, s=stop: (hh.tap(*K5), [hh.press('Enter') for _ in range(s)], hh.press('Esc')))
    t_ = [t for t in scr(hh) if t.startswith('BetaDistLab help') or t == 'Help: reading the result']
    okh = okh and not err and res_ == want0 and len(t_) == stop + 1 and len(pages(hh, 'bdDraw')) == 2
    titles = t_
hh, res_, err = run(lambda hh: (hh.tap(*K5), hh.press('Enter'), hh.press('Right'), hh.press('Left'), hh.press('Left'), hh.tap(160, 120), hh.press('Esc')))
nav = [t.split(':')[0][-3:] for p in hh.pages for t in alltext(p) if t.startswith('BetaDistLab help')]
hh2, res2, err2 = run(lambda hh: (hh.tap(*K5), [hh.press('Enter') for _ in range(7)]))
hh3, res3, err3 = run(lambda hh: (hh.tap(*K4), hh.tap(*K5), hh.press('Esc'), hh.press('Esc'), hh.tap(*K6), hh.choose(5), hh.tap(*K5), hh.press('Esc'), hh.press('Esc')))
sub_help = [t for p in hh3.pages for t in alltext(p) if t.startswith('BetaDistLab help')]
check('B15 Help from the main page: a first page on reading the result, then six pages in order (%s), each left by Esc back to the main page; the '
      'right arrow, Enter or a tap goes on, the left arrow goes back and stops at page 1 (%s); after page 6 Help ends; from the page of '
      'number-correct scores Help opens at page 4, and from the floor and the ceiling at page 5' % ([t_[17:20] for t_ in titles[1:]], nav),
      okh and len(titles) == 7 and titles[0] == 'Help: reading the result' and nav == ['1/6', '2/6', '1/6', '1/6', '2/6'] and not err and not err2 and res2 == want0
      and not err3 and [t_[17:20] for t_ in sub_help] == ['4/6', '5/6'], (titles, nav, sub_help))
# ---- the pages at their widest numbers, for part D
hw = fresh()
wides = [(-1000, 10000, -890, 110, -3200, 0), (-1000, 10000, 9890, 110, 12200, 1), (8888.88, 9999.99, 9444.44, 444.44, 9444.44, 0), (0, 10000, 5000, 100, 5000, 1),
         (0, 1, 0.5, 0.45, 0.5, 0), (-1000, -999, -999.5, 0.01, -999.5, 0), (0, 100, 1, 2.5, 50, 0), (0, 100, 99, 2.5, 50, 1)]
for L_, U_, M_, S_, C_, vw in wides:
    assert rule(L_, U_, M_, S_, C_) == '', (L_, U_, M_, S_, C_, rule(L_, U_, M_, S_, C_))
    for nm_, v2 in (('bdLow', L_), ('bdHigh', U_), ('bdMu', M_), ('bdSd', S_), ('bdCut', C_), ('bdView', vw)): setg(hw, nm_, float(v2))
    hw.execute('bdFit()'); hw.execute('bdProb()'); hw.execute('bdDraw()')
for note_ in ('Rounded to 2 decimals, and your D1 scores were set aside.', 'Mean and SD are from your 1,000 scores in D1.  Tap CDF.'):
    setg(hw, 'bdNote', note_); hw.execute('bdDraw()')
for nI, mI, sI, kI in ((60, 57, 9.53, 60), (60, 3, 2.13, 0), (5, 0.25, 0.5, 5), (60, 30, 28.48, 59), (59, 30, 5, 30), (51, 25, 5, 25), (19, 9, 3, 9)):
    assert irule(nI, mI, sI, kI) == '', (nI, mI, sI, kI, irule(nI, mI, sI, kI))
    for nm_, v2 in (('bdIN', nI), ('bdIM', mI), ('bdIS', sI), ('bdIK', kI), ('bdIMade', 0)): setg(hw, nm_, float(v2))
    hw.execute('bdICalc()'); hw.execute('bdIDraw()')
for F_, C_ in ((40, 160), (95, 105), (88, 158), (40, 105), (95, 160), (91, 109)):
    for vw in (0, 1):
        setg(hw, 'bdFl', float(F_)); setg(hw, 'bdCe', float(C_)); setg(hw, 'bdFV', float(vw)); hw.execute('bdFCalc()'); hw.execute('bdFDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B16 the pages at their widest numbers were drawn (a scale from -1,000 to 10,000 with a cutoff of -3,200 and of 12,200; shapes of about '
      '2,499; 60 items with a cutoff of 60; a floor of 95 and a ceiling of 105): %d texts' % len(wide_txt),
      any(t.startswith('At or below %s3,200:  normal under 0.01%%,  beta 0%%' % MINUS) for t in wide_txt) and 'Above 12,200:  normal under 0.01%,  beta 0%' in wide_txt
      and any(t.startswith('Beta curve: shapes a = 1,249.500 and b = 1,249.500.') for t in wide_txt) and any(t.startswith('60 or more: binomial') for t in wide_txt)
      and 'This example test reports scores only from 95 to 105.' in wide_txt, [t for t in wide_txt if t.startswith('At or below') or t.startswith('Above')][:6])

# ================================================================ D. layout
print('=== D. layout over every screen above')
frl = re.findall(r'"([^"]*)"', re.search(r'bdFrNote\("Help: reading the result", \{(.*?)\}', SRC, re.S).group(1))
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm') and x.get('text', '') not in frl]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens). '
      'The first page of Help is drawn on the screen itself, over the page before it, and text_overlap_v1 keeps that page\'s plot frame, so a line of it '
      'that the tool reports across that frame is left out here: bdFrNote first paints the whole screen white, and the frame is gone'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm and 'RECT_P(G0, 0, 0, 319, 239, RGB(255,255,255));' in body(SRC, 'bdFrNote').split('TEXTOUT_P')[0], firm[:5])
rep_ = sorted(set((x[0], x[3], x[4]) for v in LF.clipped(OV.RECORDS).values() for x in v))
cut = [(t_, px(t_, int(f)), w) for t_, f, w in rep_ if px(t_, int(f)) > w]
check('D2 no number cut short by its width argument (label_fit_v1 reports %d texts at its estimate; none is wider than its width argument at the '
      'measured glyph widths)' % len(rep_), not cut, cut[:4])
_new = os.path.basename(PROG)
_cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == _new))
titles_ = sorted(Harness.shown_titles.get(_new, ()))
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['BetaDistLab', 'Presets'], (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 300, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; the forms\' labels (%s) within 14 characters and their help '
      'lines (%d characters at most) within 47; their titles %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 3, (longi, labs, helps, ititles))
M_ = MINUS
widest_boxes = ['Nothing was changed, because on a scale from %s1,000 to 9,999.99 the mean must be from %s888.88 to 9,888.88.' % (M_, M_),
                'Nothing was changed, because with this scale and a mean of %s8,888.88, the SD must be from 108.88 to 4,888.88 for a beta curve to fit.' % M_,
                'Nothing was changed, because the cutoff must be from %s3,188.88 to 12,188.88, the scores that the plot shows.' % M_,
                "Nothing was changed, because with 60 items and a mean of 28.88, the SD must be from 28.88 to 28.88, which is above the binomial model's own SD.",
                'Value 1,000 of list D1 is outside the scale on the page, %s1,000 to 9,999.99, so nothing was changed. Set the scale with Edit first.' % M_,
                'D1 was not used: its scores have an SD of 4,888.88, and with this scale and a mean of %s8,888.88, the SD must be from 108.88 to 4,888.88 for a beta curve to fit.' % M_,
                'D1 was not used: its scores have a mean of %s8,888.88, and on a scale from %s1,000 to 9,999.99 the mean must be from %s888.88 to 9,888.88.' % (M_, M_, M_)]
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d different boxes shown above (the most lines %d), and '
      'the %d boxes whose numbers can be wider, each set with its numbers at their widest (the most lines %d)'
      % (len(shown), max(len(mb_lines(b_)) for b_ in shown), len(widest_boxes), max(len(mb_lines(b_)) for b_ in widest_boxes)),
      all(len(mb_lines(b_)) <= 5 for b_ in shown + widest_boxes) and len(shown) >= 20, [b_ for b_ in shown + widest_boxes if len(mb_lines(b_)) > 5])
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['BetaDistLab: at or below %s, normal %s, beta %s; see BD_VALS' % (c_, a_, b_) for c_ in ('700', M_ + '3,188.88', '12,188.88', '0.5')
         for a_ in ('94.93%', 'under 0.01%', 'over 99.99%', '0%', '100%') for b_ in ('94.77%', 'under 0.01%', 'over 99.99%', '0%', '100%')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what BetaDistLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built over every case (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Preset', 'Edit', 'CDF', 'Curves', 'Items', 'Help', 'Menu', 'Back', 'Trunc', 'Censor']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1964', '1975', '1976', '2021', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join(os.path.dirname(PROG), NAME + '_checked.zip')
    if not os.path.exists(zp): zp = os.path.join('verify', 'round140', 'checked', NAME + '_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read(NAME + '.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 %s holds the file that the Virtual Calculator wrote back after Check, collected before anything ran: its source is this program '
          'character for character, and it has a compiled block' % zp, ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
