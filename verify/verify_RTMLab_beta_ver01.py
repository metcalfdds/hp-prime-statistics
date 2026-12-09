#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_RTMLab_beta_ver01.py -- checks RTMLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: regression to the
mean.  Sixty made-up places have their crimes counted in two years; the places with the most crimes in year 1 are picked, and in year 2 their
average is lower though nothing was done.  One slider sets the share of every count that is chance, and another how many places are picked.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help pages 3 and 4 against verify/round53/source_facts_RTMLab.json.
  A  arithmetic: the random numbers against an exact replica; the two years' counts, the picked places and every average for 40 settings; the
     help page's rule (a group keeps the share that is not chance of its distance from the average) by a NumPy simulation; the sliders; and the
     page as drawn, dot by dot, with each of its sentences.
  B  behaviour: every soft key and tap, the sliders by tap and by drag, the menu, the settings with Cancel and refusals, the seed, the four help
     pages, RM_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_RTMLab_beta_ver01.py            (under a minute)
    python3 verify/verify_RTMLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob, itertools, collections
from decimal import Decimal, ROUND_HALF_UP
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
from scipy import stats as SS  # noqa: E402
import numpy as np  # noqa: E402

PROG = os.path.join('programs', 'RTMLab_beta_ver01.txt')
NAME = 'RTMLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = {}
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
LA, LB = (150, 55), (150, 115)          # a tap on list A and on list B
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
def L(h, name): return [int(x) for x in G(h, name)]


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
    """an exact number's text as qkF writes it: rounded once to d decimals, a half away from zero, with commas; the
    minus sign that STRING writes"""
    q = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fr) else Decimal(str(x))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def pl(n, w): return '1 ' + w if n == 1 else fx(Fr(n), 0) + ' ' + w + 's'
def share(k, n): return 'none yet' if n == 0 else '%s of %s (%s%%)' % (fx(Fr(k), 0), fx(Fr(n), 0), fx(Fr(100 * k, n), 1))


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('qkInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of RTMLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('RTMLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]




from math import comb




OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names RTMLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// RTMLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go ahead and work on the rest of the programs"' in SRC
      and 'verify_RTMLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, qkGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT RTMLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of RTMLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 the one field of the one INPUT is a number field, {name,[0]} (%s), a local of its routine' % fnames,
      len(forms) == 1 and fnames == ['seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'RTMLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only RTMLab() and RM_VALS are EXPORTed; the other %d routines begin with qk, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and RTMLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['RM_VALS', 'RTMLab'] and all(n.startswith('qk') for n in heads if n != 'RTMLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'RTMLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('rm_vals', 'rtmlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of RTMLab\'s %d routines, %d variables of the file, RM_VALS and RTMLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'qkMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in qkMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(qk[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('qk'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'qk' + nm) is None or body(SRC, 'qk' + nm).replace('qk', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Pair', 'Hun', 'Frame', 'Dot', 'Seg', 'Track'] if body(SRC, 'qk' + nm) is None or body(SRC, 'qk' + nm).replace('qk', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the normal numbers, the frame, the dots, the lines and the sliders\' tracks '
      'are ConfoundLab\'s', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts_RTMLab.json'), encoding='utf-8'))
ga = FACTS['galton_1886']
hist = ['Francis Galton described this in 1886.  The grown children', 'of very tall parents were tall, but less tall than their',
        'parents.  He called it regression towards mediocrity, and', 'Galton, F. (1886). Regression towards mediocrity in',
        'Institute of Great Britain and Ireland, 15, 246-263.', 'The cure is a comparison group.  Pick the worst places,']
check('S11 help pages 3 and 4 say what the source says (source_facts_RTMLab.json): Galton, 1886, "Regression towards mediocrity in hereditary '
      'stature", volume 15, pages 246-263; the comparison group chosen by chance; and the header says that the paper was not read',
      all(s_ in SRC for s_ in hist) and '15, 246-263' in ga['citation'] and '1886' in ga['citation'] and 'mediocr' in ga['finding'] and 'random' in ga['control']
      and 'the paper itself was not read' in SRC, [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def close(a, b, tol=1e-10): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))
def r1(x): return float(Decimal(repr(x)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def model(T, E1, E2, c, k, mode):
    w1, w2 = (1 - c / 100) ** 0.5, (c / 100) ** 0.5
    y1 = [max(0, rnd0(100 + 20 * (w1 * t + w2 * e))) for t, e in zip(T, E1)]; y2 = [max(0, rnd0(100 + 20 * (w1 * t + w2 * e))) for t, e in zip(T, E2)]
    order = sorted(range(60), key=lambda i: (y1[i] if mode else -y1[i], i))[:k]
    pk = [1 if i in order else 0 for i in range(60)]
    p1, p2 = r1(sum(y1[i] for i in order) / k), r1(sum(y2[i] for i in order) / k); ch = r1(p2 - p1)
    m = max(max(abs(v - 100) for v in y1), max(abs(v - 100) for v in y2))
    return dict(y1=y1, y2=y2, pk=pk, p1=p1, p2=p2, ch=ch, pc=r1(100 * ch / p1) if p1 > 0 else 0.0, a1=r1(sum(y1) / 60), a2=r1(sum(y2) / 60),
                sc=19 if m / 20 * 19 <= 60 else 60 / (m / 20))


def dots(pg, color, r=1):
    return sorted((int(s.args[0]) + r, int(s.args[1]) + r) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == color and s.args[5] == color
                  and s.args[2] - s.args[0] == 2 * r and s.args[3] - s.args[1] == 2 * r and s.args[2] < 140)


def sg(v): return ('+' if v > 0 else '') + fx(v, 1)


h = fresh(seed=5); rep = _random.Random(); rep.setstate(h.rng.getstate()); okd = True; pool = []
for i in range(40):
    h.execute('qkDrawT()'); T, E1, E2 = [], [], []
    for j in range(60):
        p = pair(rep); q = pair(rep); T.append(p[0]); E1.append(p[1]); E2.append(q[0])
    okd = okd and close(FL(h, 'qkT'), T) and close(FL(h, 'qkE1'), E1) and close(FL(h, 'qkE2'), E2); pool += T + E1 + E2
check('A1 the levels and the two years\' luck are the numbers of an exact replica that uses the same random numbers (40 sets of 60 places); the '
      '7,200 numbers have a mean of %.3f, a standard deviation of %.3f and a Kolmogorov-Smirnov p of %.3f against the normal curve'
      % (np.mean(pool), np.std(pool), SS.kstest(pool, 'norm').pvalue), okd and abs(np.mean(pool)) < 0.04 and abs(np.std(pool) - 1) < 0.03
      and SS.kstest(pool, 'norm').pvalue > 0.001, okd)

badm = []; h = fresh(seed=6)
for c in (0, 1, 25, 50, 75, 99, 100):
    for k, mode in ((5, 0), (10, 0), (10, 1), (17, 1), (30, 0), (30, 1)):
        setg(h, 'qkC', float(c)); setg(h, 'qkK', float(k)); setg(h, 'qkMode', float(mode)); h.execute('qkNew()')
        w = model(FL(h, 'qkT'), FL(h, 'qkE1'), FL(h, 'qkE2'), c, k, mode)
        got = dict(y1=[int(v) for v in G(h, 'qkY1')], y2=[int(v) for v in G(h, 'qkY2')], pk=[int(v) for v in G(h, 'qkPk')])
        ok = (got['y1'] == w['y1'] and got['y2'] == w['y2'] and got['pk'] == w['pk'] and abs(float(G(h, 'qkSc')) - w['sc']) < 1e-9
              and all(abs(float(G(h, n_)) - w[k_]) < 1e-9 for n_, k_ in (('qkP1', 'p1'), ('qkP2', 'p2'), ('qkCh', 'ch'), ('qkPc', 'pc'), ('qkA1', 'a1'), ('qkA2', 'a2')))
              and (c > 0 or (got['y1'] == got['y2'] and w['ch'] == 0)))
        if not ok: badm.append((c, k, mode, [float(G(h, n_)) for n_ in ('qkP1', 'qkP2', 'qkCh', 'qkPc')], w['p1'], w['p2'], w['ch'], w['pc']))
ties = fresh(seed=1); setg(ties, 'qkT', [0.0] * 60); setg(ties, 'qkE1', [0.0] * 60); setg(ties, 'qkE2', [1.0] * 60); setg(ties, 'qkK', 7.0); ties.execute('qkMake()')
check('A2 the two years\' counts, the picked places and the averages, for 42 settings of the share that is chance, the places picked and the mode, '
      'each with new places: every count is 100 + 20 times the level and the luck, rounded and never below 0; the picked places are the k with the '
      'most crimes in year 1 (or the fewest), the first of equals (with 60 equal places, places 1 to 7); the averages, the change and its percent '
      'are worked out from one decimal; with no chance at all, year 2 repeats year 1 and the change is 0', not badm and [int(v) for v in G(ties, 'qkPk')] == [1] * 7 + [0] * 53
      and float(G(ties, 'qkCh')) == 14.0, badm[:2])

g = np.random.default_rng(11); keep = []
for c in (0.0, 0.25, 0.5, 0.75, 1.0):
    N = 40000; T = g.standard_normal((N, 60)); E1 = g.standard_normal((N, 60)); E2 = g.standard_normal((N, 60))
    y1 = np.maximum(0, np.rint(100 + 20 * (np.sqrt(1 - c) * T + np.sqrt(c) * E1))); y2 = np.maximum(0, np.rint(100 + 20 * (np.sqrt(1 - c) * T + np.sqrt(c) * E2)))
    idx = np.argsort(-y1, axis=1)[:, :10]; d1 = np.take_along_axis(y1, idx, 1).mean() - 100; d2 = np.take_along_axis(y2, idx, 1).mean() - 100
    keep.append((c, d2 / d1))
check('A3 help page 2\'s rule, by 40,000 sets of 60 places for each of five shares that are chance (NumPy): the 10 places with the most crimes keep '
      'the share that is not chance of their distance from the average (kept: %s), so half of it at 50%%, all of it at 0%% and none of it at 100%%'
      % ', '.join('%.3f at %d%%' % (v, 100 * c) for c, v in keep), all(abs(v - (1 - c)) < 0.01 for c, v in keep)
      and 'of its distance from the average: at 50%, half of it.' in SRC and 'stands d above the average in year 1 is expected (1 - c) d above' in SRC, keep)

bads = []
for x_ in range(0, 320):
    h.execute('qkSetC(%d)' % x_); h.execute('qkSetK(%d)' % x_)
    if int(G(h, 'qkC')) != max(0, min(100, rnd0((x_ - 152) / 1.5))) or int(G(h, 'qkK')) != max(5, min(30, rnd0((x_ - 152) / 6) + 5)): bads.append(x_)
ends = []
for x_ in (152, 227, 302):
    h.execute('qkSetC(%d)' % x_); h.execute('qkSetK(%d)' % x_); ends += [int(G(h, 'qkC')), int(G(h, 'qkK'))]
check('A4 the sliders: a finger at any x from 0 to 319 gives a share from 0%% to 100%% and from 5 to 30 places; the ends and the middle give %s' % ends,
      not bads and ends == [0, 5, 50, 18, 100, 30], (bads[:5], ends))

badd = []; seen = set()
cases = [(50, 10, 0, None), (50, 10, 1, None), (0, 10, 0, None), (100, 30, 1, None), (30, 5, 0, 'up'), (30, 5, 1, 'down'), (80, 22, 0, None)]
for c, k, mode, force in cases:
    h = fresh(seed=40 + c + k); setg(h, 'qkC', float(c)); setg(h, 'qkK', float(k)); setg(h, 'qkMode', float(mode)); h.execute('qkNew()')
    if force:
        setg(h, 'qkE2', [e + (2.0 if force == 'up' else -2.0) for e in FL(h, 'qkE1')]); h.execute('qkMake()')
    w = model(FL(h, 'qkT'), FL(h, 'qkE1'), FL(h, 'qkE2'), c, k, mode); sc = w['sc']
    h.execute('qkDraw()'); p = h.pages[-1]; t = alltext(p)
    pos = [(rnd0(71 + sc * (a - 100) / 20), rnd0(97 - sc * (b - 100) / 20)) for a, b in zip(w['y1'], w['y2'])]
    word = 'fewest' if mode else 'most'; a_ = fx(abs(w['ch']), 1)
    if w['ch'] == 0: l2, l3, kind = 'Nothing was done to them, and their average did not', 'change.', 'none'
    elif mode == 0 and w['ch'] < 0: l2, l3, kind = 'Nothing was done to them, and yet they fell by %s on' % a_, 'average, because part of every high count was bad luck.', 'fell'
    elif mode == 0: l2, l3, kind = 'Nothing was done to them, and this time they rose by %s' % a_, 'on average.  Tap New: most sets of places fall.', 'rose0'
    elif w['ch'] > 0: l2, l3, kind = 'Nothing was done to them, and yet they rose by %s on' % a_, 'average, because part of every low count was good luck.', 'rose'
    else: l2, l3, kind = 'Nothing was done to them, and this time they fell by %s' % a_, 'on average.  Tap New: most sets of places rise.', 'fell1'
    seen.add(kind)
    want = ['Share that is chance: %d%%' % c, 'Places picked: %d' % k, 'Picked, year 1: ' + fx(w['p1'], 1), 'Picked, year 2: ' + fx(w['p2'], 1),
            'Change: %s (%s%%)' % (sg(w['ch']), sg(w['pc'])), 'All 60, year 1: ' + fx(w['a1'], 1), 'All 60, year 2: ' + fx(w['a2'], 1),
            'Magenta: the %d places with the %s crimes in year 1.' % (k, word), l2, l3]
    gl = [[int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'LINE_P' and s.args[4] == GRAY_ and s.args[0] < 140 and s.args[0] != s.args[2] and s.args[1] != s.args[3]]
    ok = (dots(p, MAG_) == sorted(q for q, f in zip(pos, w['pk']) if f) and dots(p, BLUE) == sorted(q for q, f in zip(pos, w['pk']) if not f)
          and dots(p, ORNG_, 3) == [(rnd0(71 + sc * (w['p1'] - 100) / 20), rnd0(97 - sc * (w['p2'] - 100) / 20))] and all(w_ in t for w_ in want)
          and len(gl) == 2 and gl[0][0] - 71 == -(gl[0][1] - 97) and gl[0][2] - 71 == -(gl[0][3] - 97) and gl[0][2] - gl[0][0] >= 120
          and all(10 <= x - 1 and x + 1 <= 132 and 36 <= y - 1 and y + 1 <= 158 for x, y in pos))
    if not ok: badd.append((c, k, mode, [w_ for w_ in want if w_ not in t], gl))
check('A5 the page as drawn, for seven cases: the picked places as magenta dots and the others as blue dots at the pixels of their two counts, all '
      'inside the frame; one big orange dot at the picked places\' two averages; the gray line of no change through the middle at 45 degrees; the '
      'two sliders\' values, the five averages, the change with its sign and its percent; and the sentence that fits each case (they fell; they '
      'rose; this time they rose; this time they fell; no change: %s)' % sorted(seen), not badd and seen == {'fell', 'rose', 'rose0', 'fell1', 'none'}, badd[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K3), h.tap(*K4), h.tap(70, 100), h.tap(*K2)), seed=4)
dr = pages(h, 'qkDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the places with the 10 that had the most crimes picked; New draws sixty new places with a note; Best picks the 10 '
      'with the fewest, and Worst the 10 with the most again; the two empty soft keys and a tap on the plot do nothing',
      'Magenta: the 10 places with the most crimes in year 1.' in allt[0] and any('Sixty new places.' in t for t in allt)
      and any('Magenta: the 10 places with the fewest crimes in year 1.' in t for t in allt) and 'Magenta: the 10 places with the most crimes in year 1.' in allt[-1]
      and int(G(h, 'qkMode')) == 0 and bool(pages(h, 'qkWelcome')) and not err, (err, allt[-1][-3:]))
gs = []
h, res_, err = run(lambda h: (h.tap(302, 50),), seed=4); gs += [int(G(h, 'qkC')), int(G(h, 'qkK'))]
h, res_, err = run(lambda h: (h.tap(302, 78),), seed=4); gs += [int(G(h, 'qkC')), int(G(h, 'qkK'))]
h, res_, err = run(lambda h: (h.drag([(160, 50), (200, 50), (182, 50)]), h.drag([(160, 78), (200, 78), (242, 78)])), seed=4)
gs += [int(G(h, 'qkC')), int(G(h, 'qkK'))]; ndr = len(pages(h, 'qkDraw'))
h, res_, err = run(lambda h: (h.tap(250, 36), h.tap(250, 64), h.tap(250, 95), h.tap(100, 50)), seed=4); gs += [int(G(h, 'qkC')), int(G(h, 'qkK'))]
check('B2 the sliders: a tap at the right end of the first sets the share to 100%%; a tap at the right end of the second picks 30 places; a drag on '
      'each leaves 20%% and 20 places, with a new frame for each place of the finger (%d frames); taps on the two labels, below the sliders and on '
      'the plot change nothing (%s)' % (ndr, gs), gs == [100, 10, 50, 30, 20, 20, 50, 10] and ndr >= 7 and not err, (gs, ndr, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(4), h.press('Esc'),
                              h.press('Enter'), h.choose(5)), seed=4)
check('B3 the menu: Esc closes it; Pick the most, or the fewest (2); New places (1) with its note; Help (4) and Esc; Quit (5) ends the program with '
      'its line', int(G(h, 'qkMode')) == 1 and any('Sixty new places.' in alltext(p) for p in pages(h, 'qkDraw'))
      and res_ == 'RTMLab: the 10 picked places went from %s to %s crimes; see RM_VALS' % (fx(float(G(h, 'qkP1')), 1), fx(float(G(h, 'qkP2')), 1)) and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3), h.answer(CANCEL), h.press('Enter'), h.choose(3), h.answer([-1]), h.press('Enter'), h.choose(3), h.answer([0.5]),
                              h.press('Enter'), h.choose(3), h.answer([10000])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B4 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'qkSeed')) == 0 and not err, (mb, err))


def seeded(h):
    h.press('Enter'); h.choose(3); h.answer([42]); h.tap(*K2)


h1, r1_, e1 = run(seeded, seed=1); h2, r2_, e2 = run(seeded, seed=2); h3, r3_, e3 = run(lambda h: (h.tap(*K2),), seed=1)
check('B5 the same seed (42) gives the same places on two runs whose own seeds differ, with a note; with no seed they differ',
      FL(h1, 'qkY1') == FL(h2, 'qkY1') and FL(h1, 'qkY2') == FL(h2, 'qkY2') and FL(h1, 'qkY1') != FL(h3, 'qkY1') and r1_ == r2_
      and any('New places with the new seed.' in alltext(p) for p in pages(h1, 'qkDraw')) and not e1 and not e2, (r1_, r2_))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'qkPgEnd' for t in alltext(p) if t.startswith('RTMLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'qkDraw')) >= 2
    hp_titles = t_
check('B6 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(182, 50), h.tap(242, 78), h.tap(*K2)), seed=6)
tv = [float(x) for x in G(h, 'RM_VALS')]
want = [20.0, 20.0] + [float(G(h, n_)) for n_ in ('qkP1', 'qkP2', 'qkCh', 'qkA1', 'qkA2')]
check('B7 RM_VALS holds the share that is chance, the places picked, the picked places\' two averages, the change, and the two averages of all 60 '
      'places (%s); the program returns "RTMLab: the 20 picked places went from ... to ... crimes; see RM_VALS"' % tv,
      tv == want and abs(want[4] - (want[3] - want[2])) < 1e-9
      and res_ == 'RTMLab: the 20 picked places went from %s to %s crimes; see RM_VALS' % (fx(want[2], 1), fx(want[3], 1)), (tv, want, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for c, k, mode in ((100, 30, 0), (100, 5, 1), (0, 30, 1), (37, 30, 0)):
    setg(hw, 'qkC', float(c)); setg(hw, 'qkK', float(k)); setg(hw, 'qkMode', float(mode)); hw.execute('qkNew()'); hw.execute('qkDraw()')
setg(hw, 'qkT', [5.0] * 30 + [-5.0] * 30); setg(hw, 'qkC', 0.0); setg(hw, 'qkK', 30.0); setg(hw, 'qkMode', 0.0); hw.execute('qkMake()'); hw.execute('qkDraw()')
setg(hw, 'qkC', 100.0); setg(hw, 'qkE1', [5.0] * 30 + [-5.0] * 30); setg(hw, 'qkE2', [-5.0] * 30 + [5.0] * 30); hw.execute('qkMake()'); hw.execute('qkDraw()')
setg(hw, 'qkNote', 'The seed could not be set, so the places are new ones.'); hw.execute('qkDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B8 the pages at their widest numbers were drawn (100%% chance with 30 places; counts of 200 and of 0; a change of -200.0 and -100.0%%): %d texts'
      % len(wide_txt), 'Share that is chance: 100%' in wide_txt and 'Picked, year 1: 200.0' in wide_txt and 'Change: %s200.0 (%s100.0%%)' % (MINUS, MINUS) in wide_txt
      and 'Nothing was done to them, and yet they fell by 200.0 on' in wide_txt, wide_txt[-12:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['RTMLab'], (_cut, titles_))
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
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; the form\'s label (%s) within 14 characters and its help '
      'line (%d characters) within 47; its title %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 1, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + qkMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('qk' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['RTMLab: %s; points: you %s, the rule %s; see RM_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['RTMLab: no plot guessed; see RM_VALS'] + ['RTMLab: %s; %s points; average miss %s; see RM_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['RTMLab: the %d picked places went from %s to %s crimes; see RM_VALS' % (k_, fx(a_, 1), fx(b_, 1)) for k_ in (5, 30) for a_ in (0.0, 100.0, 199.9) for b_ in (0.0, 100.0, 199.9)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what RTMLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built at their widest (30 places, averages of 199.9; the most lines %d)'
      % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['New', 'Best', 'Worst', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1886', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'RTMLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('RTMLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/RTMLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



