#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_ConfoundLab_beta_ver01.py -- checks ConfoundLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: a third
variable.  Sixty made-up towns have more crimes where they have more police officers; Hold colors the towns by size, and inside towns of one size
the tie is the "real tie" that a slider sets (0 at first); a second slider sets how strongly town size pulls on both numbers.  A second page shows
the ecological fallacy with five districts of 12 people.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help pages 2, 4 and 5 against verify/round53/source_facts.json.
  A  arithmetic: zfStat against NumPy; zfDrawUV against an exact replica and its three exact properties; zfMake for a grid of pulls and ties
     (inside each size r is exactly the tie; over all towns r is (40 a a + 57 b)/(40 a a + 57)); the numbers of the help pages; the sliders;
     the districts; and both pages as drawn, dot by dot and line by line.
  B  behaviour: every soft key and tap on both pages, the sliders by tap and by drag, the menu, the settings with Cancel and refusals, the seed,
     the five help pages, CF_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_ConfoundLab_beta_ver01.py            (about a minute)
    python3 verify/verify_ConfoundLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'ConfoundLab_beta_ver01.txt')
NAME = 'ConfoundLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts.json'), encoding='utf-8'))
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
    """an exact number's text as zfF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('zfInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of ConfoundLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('ConfoundLab()'); err = None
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
check('S1 the first line is the pragma; the header names ConfoundLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// CONFOUNDLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go\n//   ahead and work on the rest of the programs"' in SRC
      and 'verify_ConfoundLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, zfGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT ConfoundLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of ConfoundLab() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'ConfoundLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only ConfoundLab() and CF_VALS are EXPORTed; the other %d routines begin with zf, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and ConfoundLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['CF_VALS', 'ConfoundLab'] and all(n.startswith('zf') for n in heads if n != 'ConfoundLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'ConfoundLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('cf_vals', 'confoundlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of ConfoundLab\'s %d routines, %d variables of the file, CF_VALS and ConfoundLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'zfMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in zfMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(zf[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('zf'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'zf' + nm) is None or body(SRC, 'zf' + nm).replace('zf', 'fj') != body(flsrc, 'fj' + nm)]
check('S10 the helpers (zfCm the comma routine, zfF, zfPw, zfTW, zfPl, zfNice, zfShare, the waits, the boxes and the pages) are FishLab\'s word '
      'for word but the prefix', not diff_, diff_)
bs, ro = FACTS['bachman_schutt_2024'], FACTS['robinson_1950']
hist = ['Bachman and Schutt (2024) list five criteria for saying', 'that one thing causes another: an association, the right',
        'time order, nonspuriousness, a mechanism, and the context.', 'W. S. Robinson showed it in 1950 with the census of 1930.',
        'State by state, illiteracy and the share of people born', 'abroad had r = " + zfMn + "0.53, as he reported it: more immigrants,',
        'less illiteracy.  Person by person, r was 0.12 the other', 'born there read well.  Hanan Selvin named the fallacy in',
        'Robinson, W. S. (1950). American Sociological Review, 15(3),', '351-357.', 'research in criminology and criminal justice (8th ed.). SAGE.']
check('S11 help pages 2, 4 and 5 say what the two sources say (source_facts.json): Bachman and Schutt\'s five criteria; Robinson, 1950, American '
      'Sociological Review 15(3), 351-357, the census of 1930, r = -0.53 by state as he reported it and 0.12 by person, and Selvin, 1958; and the '
      'header says what was read and what was not',
      all(s_ in SRC for s_ in hist) and all(w_ in bs['criteria'] for w_ in ('association', 'time order', 'nonspuriousness', 'mechanism', 'context'))
      and '15(3), 351-357' in ro['citation'] and '-0.53' in ro['state_level'] and '0.12' in ro['individual_level'] and '1958' in ro['term']
      and '-0.46' in ro['state_level'] and 'the paper\n//   itself was not read' in SRC and 'the book was not opened\n//   again for this program' in SRC,
      [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, RED_, ORNG_, BLK_ = 15560.0, 35900.0, 13107400.0, 16711680.0, 16729344.0, 0.0


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def close(a, b, tol=1e-10): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def drawuv(rng, ng, k):
    U, V = [0.0] * (ng * k), [0.0] * (ng * k)
    for j in range(ng):
        a, b = k * j, k * j + k
        while True:
            mu = mv = 0.0
            for i in range(a, b):
                p = pair(rng); U[i], V[i] = p; mu += p[0] / k; mv += p[1] / k
            uu = uv = 0.0
            for i in range(a, b):
                U[i] -= mu; V[i] -= mv; uu += U[i] * U[i]; uv += U[i] * V[i]
            vv = 0.0
            if uu > 0:
                for i in range(a, b):
                    V[i] -= uv / uu * U[i]; vv += V[i] * V[i]
            if uu > 0.01 and vv > 0.01: break
        t, p2 = ((k - 1) / uu) ** 0.5, ((k - 1) / vv) ** 0.5
        for i in range(a, b): U[i] *= t; V[i] *= p2
    return U, V


def dots(pg, color, r=1, left=True):
    return sorted((int(s.args[0]) + r, int(s.args[1]) + r) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == color and s.args[5] == color
                  and s.args[2] - s.args[0] == 2 * r and s.args[3] - s.args[1] == 2 * r and (not left or s.args[2] < 140))


def segs(pg, color):
    """the lines of one color inside the plot, as pairs one pixel apart: [x1, y1, x2, y2] of each pair's upper line"""
    ls = [[int(a) for a in s.args[:4]] for s in pg.shapes if s.cmd == 'LINE_P' and s.args[4] == color]
    out = []
    for i in range(0, len(ls) - 1, 2):
        if ls[i + 1] != [ls[i][0], ls[i][1] + 1, ls[i][2], ls[i][3] + 1]: return None
        out.append(ls[i])
    return out if len(ls) % 2 == 0 else None


def online(seg, b1, b0, sc): return all(abs(y - (97 - sc * (b0 + b1 * (x - 71) / sc))) <= 1.01 + abs(b1) * 0.51 for x, y in ((seg[0], seg[1]), (seg[2], seg[3])))


h = fresh(seed=1)
gen = np.random.default_rng(3); worst = 0.0; okst = True
for trial in range(120):
    n = int(gen.integers(6, 61)); a_ = int(gen.integers(1, n - 3)); b_ = int(gen.integers(a_ + 2, n + 1))
    x = gen.standard_normal(n) * 3 + (1e5 if trial % 4 == 0 else 0); y = gen.standard_normal(n) + 0.5 * (x - x.mean())
    h.execute('zfStat({%s}, {%s}, %d, %d)' % (','.join(repr(float(v)) for v in x), ','.join(repr(float(v)) for v in y), a_, b_))
    xs, ys = x[a_ - 1:b_], y[a_ - 1:b_]; xd, yd = xs - xs.mean(), ys - ys.mean()
    want = [float(np.corrcoef(xs, ys)[0, 1]), float((xd * yd).sum() / (xd * xd).sum()), float(ys.mean() - (xd * yd).sum() / (xd * xd).sum() * xs.mean()),
            float((xd * xd).sum()), float((yd * yd).sum()), float((xd * yd).sum()), float(xs.min()), float(xs.max())]
    got = [float(G(h, n_)) for n_ in ('zfCR', 'zfCB1', 'zfCB0', 'zfCXX', 'zfCYY', 'zfCXY', 'zfCLo', 'zfCHi')]
    worst = max(worst, max(abs(g_ - w_) / max(1.0, abs(w_)) for g_, w_ in zip(got, want)))
check('A1 zfStat gives the r, the line of best fit, the three sums of squares and products and the smallest and largest x of the points A to B of '
      'two lists, for 120 lists and ranges, a quarter of them 100,000 away from 0 (against NumPy; the largest relative difference %.1e)' % worst,
      worst < 1e-6, worst)

h = fresh(seed=7); rep = _random.Random(); rep.setstate(h.rng.getstate()); okuv, props = True, 0.0
for ng, k in ((3, 20), (5, 12), (3, 20), (5, 12), (2, 3)):
    h.execute('zfDrawUV(%d, %d)' % (ng, k)); U, V = drawuv(rep, ng, k); gu, gv = FL(h, 'zfTU'), FL(h, 'zfTV')
    okuv = okuv and close(gu, U) and close(gv, V)
    for j in range(ng):
        u_, v_ = gu[k * j:k * j + k], gv[k * j:k * j + k]
        props = max(props, abs(sum(u_)), abs(sum(v_)), abs(sum(a * a for a in u_) - (k - 1)), abs(sum(a * a for a in v_) - (k - 1)), abs(sum(a * b for a, b in zip(u_, v_))))
pool = []
for i in range(150):
    h.execute('zfDrawUV(3, 20)'); pool += FL(h, 'zfTU') + FL(h, 'zfTV')
check('A2 zfDrawUV draws the numbers of an exact replica that uses the same random numbers (five calls); inside every group the u\'s and the v\'s '
      'each have a mean of 0 and a sum of squares of (k - 1), and the sum of u times v is 0 (the largest miss %.1e); 18,000 of the numbers have a '
      'standard deviation of %.3f and a Kolmogorov-Smirnov p of %.3f against the normal curve' % (props, np.std(pool), SS.kstest(pool, 'norm').pvalue),
      okuv and props < 1e-9 and abs(np.std(pool) - 0.975) < 0.02 and SS.kstest(pool, 'norm').pvalue > 0.001, (okuv, props))

h = fresh(seed=9); badm = []
for a10 in (0, 1, 7, 13, 20, 30):
    for b100 in (-90, -50, -1, 0, 33, 90):
        setg(h, 'zfA', float(a10)); setg(h, 'zfB', float(b100)); h.execute('zfNew()')
        a_, b_ = a10 / 10, b100 / 100; q_ = (1 - b_ * b_) ** 0.5; U, V = FL(h, 'zfU'), FL(h, 'zfV')
        px_ = [a_ * (i // 20 - 1) + U[i] for i in range(60)]; py_ = [a_ * (i // 20 - 1) + b_ * U[i] + q_ * V[i] for i in range(60)]
        exact = Fr(40 * a10 * a10 * 100 + 57 * b100 * 100, 40 * a10 * a10 * 100 + 5700 * 100) * 100 if True else None
        exact = Fr(100 * (40 * Fr(a10, 10) ** 2 + 57 * Fr(b100, 100))) / (40 * Fr(a10, 10) ** 2 + 57)
        m_ = max(max(abs(v) for v in px_), max(abs(v) for v in py_))
        ok = (close(FL(h, 'zfPX'), px_) and close(FL(h, 'zfPY'), py_) and [int(v) for v in G(h, 'zfRg')] == [b100] * 3 and int(G(h, 'zfRin')) == b100
              and abs(int(G(h, 'zfRall')) - float(exact)) <= 0.5 + 1e-7 and abs(int(G(h, 'zfRall')) - 100 * float(np.corrcoef(px_, py_)[0, 1])) <= 0.5 + 1e-7
              and close(FL(h, 'zfG1'), [b_] * 3, 1e-9) and all(abs(g0 - a_ * g * (1 - b_)) < 1e-9 for g0, g in zip(FL(h, 'zfG0'), (-1, 0, 1)))
              and abs(float(G(h, 'zfSc')) - (19 if m_ * 19 <= 60 else 60 / m_)) < 1e-9
              and close(FL(h, 'zfGLo'), [min(px_[20 * g:20 * g + 20]) for g in range(3)]) and close(FL(h, 'zfGHi'), [max(px_[20 * g:20 * g + 20]) for g in range(3)]))
        if not ok: badm.append((a10, b100, G(h, 'zfRg'), G(h, 'zfRin'), G(h, 'zfRall'), float(exact)))
start = Fr(100 * 40 * 4, 40 * 4 + 57); tryit = Fr(100 * (40 * 9 - Fr(57, 2)), 40 * 9 + 57)
check('A3 the towns, for 36 settings of the pull and the tie, each with new random numbers: x = a g + u and y = a g + b u + (1 - b b)^0.5 v; inside '
      'each size r is exactly the tie, and so is the pooled r; over all 60 towns r is (40 a a + 57 b)/(40 a a + 57) as an exact fraction, and NumPy '
      'agrees; each size\'s line has the slope b; the scale keeps every town within 60 pixels of the middle', not badm, badm[:3])
check('A4 the numbers of the header and of help page 3: at the start (pull 2.0, tie 0) all the towns show r = %s; with a tie of -0.50 and a pull of '
      '3.0 all the towns show r = %s, uphill, and inside every size -0.50, downhill; the districts: inside a district exactly -0.80'
      % (fx(start / 100, 2), fx(tryit / 100, 2)),
      fx(start / 100, 2) == '0.74' and 'towns together then show r = 0.74, though officers do' in SRC and '0.74 for a = 2 and b = 0.' in SRC
      and tryit > 0 and 'together go uphill, and inside every size they go downhill.' in SRC and (int(G(fresh(seed=2), 'zfA')), int(G(fresh(seed=2), 'zfB'))) == (20, 0)
      and 'At the start the pull is 2.0 and the real tie is 0.' in SRC, (float(start), float(tryit)))

bads = []
for x_ in range(0, 320):
    h.execute('zfSetA(%d)' % x_); h.execute('zfSetB(%d)' % x_)
    if int(G(h, 'zfA')) != max(0, min(30, rnd0((x_ - 152) / 5))) or int(G(h, 'zfB')) != max(-90, min(90, rnd0((x_ - 227) * 1.2))): bads.append(x_)
ends = []
for x_ in (152, 227, 302):
    h.execute('zfSetA(%d)' % x_); h.execute('zfSetB(%d)' % x_); ends += [int(G(h, 'zfA')), int(G(h, 'zfB'))]
check('A5 the sliders: a finger at any x from 0 to 319 gives a pull from 0 to 3.0 and a tie from -0.90 to 0.90; the ends and the middle give %s'
      % ends, not bads and ends == [0, -90, 15, 0, 30, 90], (bads[:5], ends))

h = fresh(seed=12); bade = []
for i in range(12):
    h.execute('zfEcoMake()'); ex, ey = FL(h, 'zfEX'), FL(h, 'zfEY'); TU, TV = FL(h, 'zfTU'), FL(h, 'zfTV')
    wx = [1.2 * (i_ // 12 - 2) + 0.7 * TU[i_] for i_ in range(60)]; wy = [1.2 * (i_ // 12 - 2) + 0.7 * (0.6 * TV[i_] - 0.8 * TU[i_]) for i_ in range(60)]
    ok = (close(ex, wx) and close(ey, wy) and (int(G(h, 'zfRd')), int(G(h, 'zfRw')), int(G(h, 'zfRe'))) == (100, -80, 76)
          and close(FL(h, 'zfMX'), [1.2 * d for d in (-2, -1, 0, 1, 2)], 1e-9) and close(FL(h, 'zfMY'), [1.2 * d for d in (-2, -1, 0, 1, 2)], 1e-9)
          and close(FL(h, 'zfD1'), [-0.8] * 5, 1e-9) and abs(100 * float(np.corrcoef(wx, wy)[0, 1]) - 76) <= 0.5)
    if not ok: bade.append((i, G(h, 'zfRd'), G(h, 'zfRw'), G(h, 'zfRe')))
alle = Fr(100 * (Fr(1728, 10) - Fr(49, 100) * Fr(8, 10) * 55), Fr(1728, 10) + Fr(49, 100) * 55)
check('A6 the districts, 12 times: income x = 1.2 d + 0.7 u and thefts y = 1.2 d + 0.7 (0.6 v - 0.8 u); the five averages are exactly 1.2 d, on one '
      'line, so their r is 1.00; inside a district r is exactly -0.80; over all 60 people r is %s as an exact fraction, whatever the random numbers'
      % fx(alle / 100, 2), not bade and fx(alle / 100, 2) == '0.76', bade[:3])

badd = []
for a10, b100 in ((20, 0), (30, -50), (0, 0), (5, 90), (30, 90)):
    h = fresh(seed=20 + a10); setg(h, 'zfA', float(a10)); setg(h, 'zfB', float(b100)); h.execute('zfNew()')
    px_, py_, sc = FL(h, 'zfPX'), FL(h, 'zfPY'), float(G(h, 'zfSc')); pos = [(rnd0(71 + sc * x), rnd0(97 - sc * y)) for x, y in zip(px_, py_)]
    h.execute('zfDraw()'); p1 = h.pages[-1]; t1 = alltext(p1); sb = segs(p1, BLUE)
    ok1 = (dots(p1, BLUE) == sorted(pos) and not dots(p1, GRN_) and sb is not None and len(sb) == 1 and online(sb[0], float(G(h, 'zfB1')), float(G(h, 'zfB0')), sc)
           and 'Pull of town size: ' + fx(Fr(a10, 10), 1) in t1 and 'Real tie inside a size: ' + fx(Fr(b100, 100), 2) in t1
           and 'All 60 towns: r = ' + fx(Fr(int(G(h, 'zfRall')), 100), 2) in t1 and 'Tap Hold to look inside' in t1 and not any(t.startswith('Small towns') for t in t1)
           and all(10 <= x - 1 and x + 1 <= 132 and 36 <= y - 1 and y + 1 <= 158 for x, y in pos))
    knobs = sorted([int(a) for a in s.args[:4]] for s in p1.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and s.args[0] >= 140)
    ok1 = ok1 and knobs == sorted([[152 + 5 * a10 - 3, 45, 152 + 5 * a10 + 3, 57], [rnd0(227 + b100 / 1.2) - 3, 72, rnd0(227 + b100 / 1.2) + 3, 84]])
    setg(h, 'zfHold', 1.0); h.execute('zfDraw()'); p2 = h.pages[-1]; t2 = alltext(p2); ok2 = not dots(p2, BLUE)
    for g, col, nm in ((0, GRN_, 'Small'), (1, ORNG_, 'Medium'), (2, MAG_, 'Large')):
        sg = segs(p2, col); gx = px_[20 * g:20 * g + 20]
        ok2 = (ok2 and dots(p2, col) == sorted(pos[20 * g:20 * g + 20]) and sg is not None and len(sg) == 1
               and online(sg[0], b100 / 100, a10 / 10 * (g - 1) * (1 - b100 / 100), sc)
               and sg[0][0] >= rnd0(71 + sc * min(gx)) - 1 and sg[0][2] <= rnd0(71 + sc * max(gx)) + 1 and 9 <= sg[0][0] < sg[0][2] <= 133
               and '%s towns: r = %s' % (nm, fx(Fr(b100, 100), 2)) in t2)
    last = ('show r = %s, because town size moves both numbers.' if a10 > 0 else 'show r = %s: with no pull, town size changes nothing.') % fx(Fr(int(G(h, 'zfRall')), 100), 2)
    ok2 = ok2 and 'Inside one size: r = ' + fx(Fr(b100, 100), 2) in t2 and 'Inside towns of one size, r = %s.  All 60 towns together' % fx(Fr(b100, 100), 2) in t2 and last in t2
    if not (ok1 and ok2): badd.append((a10, b100, ok1, ok2, t2[-4:], segs(p2, GRN_)))
check('A7 the towns as drawn, for five settings: with town size let go, 60 blue dots at the pixels of the towns, all inside the frame, one blue line '
      'on the line of best fit, the two knobs at the pixels of the pull and the tie, and the r of all towns; with town size held, 20 green, 20 orange '
      'and 20 magenta dots, a line of each color with the slope of the tie that stays inside its own towns, the three r\'s, the pooled r, and the '
      'sentence that fits (with a pull of 0 it says that town size changes nothing)', not badd, badd[:2])

h = fresh(seed=31); bade2 = []
for i in range(4):
    h.execute('zfEcoMake()'); ex, ey, sc = FL(h, 'zfEX'), FL(h, 'zfEY'), float(G(h, 'zfESc')); cols = (BLUE, GRN_, ORNG_, MAG_, BLK_)
    setg(h, 'zfView', 0.0); h.execute('zfEcoDraw()'); p1 = h.pages[-1]; t1 = alltext(p1)
    ok = all(dots(p1, c, 3) == [(rnd0(71 + sc * 1.2 * (k - 2)), rnd0(97 - sc * 1.2 * (k - 2)))] for k, c in enumerate(cols)) and not dots(p1, GRN_, 1)
    sb = segs(p1, BLUE); ok = ok and sb is not None and len(sb) == 1 and online(sb[0], 1.0, 0.0, sc) and 'District averages: r = 1.00' in t1 and 'Each big dot is the' in t1
    setg(h, 'zfView', 1.0); h.execute('zfEcoDraw()'); p2 = h.pages[-1]; t2 = alltext(p2)
    for k, c in enumerate(cols):
        sg = segs(p2, c); pos = sorted((rnd0(71 + sc * x), rnd0(97 - sc * y)) for x, y in zip(ex[12 * k:12 * k + 12], ey[12 * k:12 * k + 12]))
        ok = ok and dots(p2, c) == pos and sg is not None and len(sg) == 1 and online(sg[0], -0.8, 1.2 * (k - 2) * 1.8, sc) and not dots(p2, c, 3)
    ok = ok and 'Inside a district: r = %s0.80' % MINUS in t2 and 'All 60 people: r = 0.76' in t2 and 'pattern.  Mixing them up is called the ecological fallacy.' in t2
    if not ok: bade2.append((i, t1[-3:], t2[-3:]))
check('A8 the districts as drawn, four times: the districts\' view has five big dots of 7 pixels at the averages, each in its color, and the blue line '
      'through them; the people\'s view has 12 small dots of each color at the people\'s pixels and a downhill line of each color with the slope '
      '-0.8; the r\'s on the page are 1.00, -0.80 and 0.76', not bade2, bade2[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K1), h.tap(*K4), h.tap(70, 100)), seed=4)
dr = pages(h, 'zfDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the towns with town size let go; Hold colors them and shows the r\'s inside each size; New draws sixty new towns '
      'with a note; Hold again lets go; the empty soft key and a tap on the plot do nothing',
      'Tap Hold to look inside' in allt[0] and any('Small towns: r = 0.00' in t for t in allt) and any('Sixty new towns.' in t for t in allt)
      and 'Tap Hold to look inside' in allt[-1] and int(G(h, 'zfHold')) == 0 and bool(pages(h, 'zfWelcome')) and not err, (err, allt[-1][-3:]))
gs = []
h, res_, err = run(lambda h: (h.tap(302, 50),), seed=4); gs += [int(G(h, 'zfA')), int(G(h, 'zfB'))]
h, res_, err = run(lambda h: (h.tap(152, 78),), seed=4); gs += [int(G(h, 'zfA')), int(G(h, 'zfB'))]
h, res_, err = run(lambda h: (h.drag([(160, 50), (200, 50), (277, 50)]), h.drag([(230, 78), (260, 78), (277, 78)])), seed=4)
gs += [int(G(h, 'zfA')), int(G(h, 'zfB'))]; ndr = len(pages(h, 'zfDraw')); u1 = FL(h, 'zfU')
h, res_, err = run(lambda h: (h.tap(250, 36), h.tap(250, 64), h.tap(250, 95), h.tap(100, 50)), seed=4); gs += [int(G(h, 'zfA')), int(G(h, 'zfB'))]
check('B2 the sliders: a tap at the right end of the first sets the pull to 3.0; a tap at the left end of the second sets the tie to -0.90; a drag '
      'on each leaves 2.5 and 0.60, with a new frame for each place of the finger (%d frames) and the same random numbers behind the towns; taps '
      'on the two labels, below the sliders and on the plot change nothing (%s)' % (ndr, gs),
      gs == [30, 0, 20, -90, 25, 60, 20, 0] and ndr >= 7 and not err, (gs, ndr, err))
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K1), h.tap(*K2), h.tap(*K3), h.tap(*K4), h.press('Enter'), h.tap(*K5), h.press('Esc'), h.tap(*K6), h.tap(*K3), h.press('Esc')), seed=4)
ep = pages(h, 'zfEcoDraw'); et = [alltext(p) for p in ep]
check('B3 Groups opens the districts\' page with the five averages; People shows the 60 people; New draws new people with a note; the two empty '
      'soft keys do nothing; Enter changes the view; Help and Esc come back; Back and Esc go back to the towns (%d pages)' % len(ep),
      'Each big dot is the' in et[0] and 'Each small dot is a person,' in et[1] and any('New people in the five districts.' in t for t in et)
      and len(ep) >= 7 and len(pages(h, 'zfDraw')) >= 3 and not err, (err, [t[-1] for t in et]))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(3), h.press('Esc'),
                              h.press('Enter'), h.choose(5), h.press('Esc'), h.press('Enter'), h.choose(6)), seed=4)
check('B4 the menu: Esc closes it; Hold town size, or let go (2); New towns (1) with its note; Districts and people (3) and Esc; Help (5) and Esc; '
      'Quit (6) ends the program with its line', int(G(h, 'zfHold')) == 1 and any('Sixty new towns.' in alltext(p) for p in pages(h, 'zfDraw'))
      and bool(pages(h, 'zfEcoDraw')) and res_ == 'ConfoundLab: r of all towns %s; r inside one size 0.00; see CF_VALS' % fx(Fr(int(G(h, 'zfRall')), 100), 2)
      and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.answer(CANCEL), h.press('Enter'), h.choose(4), h.answer([-1]), h.press('Enter'), h.choose(4), h.answer([0.5]),
                              h.press('Enter'), h.choose(4), h.answer([10000])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B5 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'zfSeed')) == 0 and not err, (mb, err))


def seeded(h):
    h.press('Enter'); h.choose(4); h.answer([42]); h.tap(*K1); h.tap(*K3); h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2); h3, r3, e3 = run(lambda h: (h.tap(*K1),), seed=1)
same = lambda a, b: FL(a, 'zfPX') == FL(b, 'zfPX') and FL(a, 'zfPY') == FL(b, 'zfPY') and FL(a, 'zfEX') == FL(b, 'zfEX')
check('B6 the same seed (42) gives the same towns and the same people on two runs whose own seeds differ, with a note; with no seed they differ',
      same(h1, h2) and not same(h1, h3) and r1 == r2 and any('New towns and new people with the new seed.' in alltext(p) for p in pages(h1, 'zfDraw'))
      and not e1 and not e2, (r1, r2))
okh, hp_titles = True, []
for stop in range(1, 6):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 5 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'zfPgEnd' for t in alltext(p) if t.startswith('ConfoundLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'zfDraw')) >= 2
    hp_titles = t_
check('B7 the five help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 5)
h, res_, err = run(lambda h: (h.tap(277, 50), h.tap(187, 78), h.tap(*K1)), seed=6)
tv = [float(x) for x in G(h, 'CF_VALS')]
want = [2.5, round(rnd0((187 - 227) * 1.2) / 100, 2), int(G(h, 'zfRall')) / 100, int(G(h, 'zfRin')) / 100, 1.0, -0.8]
check('B8 CF_VALS holds the pull, the tie, the r of all towns, the r inside one size, the r of the districts\' averages and the r inside the '
      'districts (%s); the program returns "ConfoundLab: r of all towns ...; r inside one size ...; see CF_VALS"' % tv,
      close(tv, want) and want[1] == -0.48 and res_ == 'ConfoundLab: r of all towns %s; r inside one size %s0.48; see CF_VALS' % (fx(Fr(int(G(h, 'zfRall')), 100), 2), MINUS), (tv, want, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for a10, b100 in ((30, -90), (0, -90), (30, 90), (13, -77)):
    setg(hw, 'zfA', float(a10)); setg(hw, 'zfB', float(b100)); hw.execute('zfNew()')
    for hold in (0.0, 1.0): setg(hw, 'zfHold', hold); hw.execute('zfDraw()')
for v_ in (0.0, 1.0): setg(hw, 'zfView', v_); hw.execute('zfEcoDraw()')
setg(hw, 'zfNote', 'The seed could not be set, so the towns are new ones.'); hw.execute('zfDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B9 the pages at their widest numbers were drawn (a pull of 3.0 and a tie of -0.90, held and let go; a pull of 0; both views of the districts): '
      '%d texts' % len(wide_txt), 'Medium towns: r = %s0.90' % MINUS in wide_txt and 'Real tie inside a size: %s0.90' % MINUS in wide_txt
      and any(t.startswith('show r = %s' % MINUS) and 'town size changes nothing' in t for t in wide_txt) and 'Inside a district: r = %s0.80' % MINUS in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['ConfoundLab'], (_cut, titles_))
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
    t_ = mm.strip('"').replace('" + zfMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('zf' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['ConfoundLab: %s; points: you %s, the rule %s; see CF_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['ConfoundLab: no plot guessed; see CF_VALS'] + ['ConfoundLab: %s; %s points; average miss %s; see CF_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['ConfoundLab: r of all towns %s; r inside one size %s; see CF_VALS' % (fx(Fr(a_, 100), 2), fx(Fr(b_, 100), 2)) for a_ in (-90, -100, 0, 100) for b_ in (-90, 0, 90)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what ConfoundLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built at their widest (two r\'s with minus signs; the most lines %d)'
      % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Hold', 'Free', 'New', 'Groups', 'Help', 'Menu', 'People', 'Distr.', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1930', '1950', '1958', '2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'ConfoundLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('ConfoundLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/ConfoundLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



