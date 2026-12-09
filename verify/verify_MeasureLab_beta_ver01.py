#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_MeasureLab_beta_ver01.py -- checks MeasureLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: reliability
and validity as twenty shots at a target, with one slider for how far the aim is off the bullseye and one for the spread of the shots; and a
second page on which a measure that is not reliable weakens the r between two traits.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help pages 3 and 4 against verify/round53/source_facts_MeasureLab.json.
  A  arithmetic: zqOrtho against an exact replica and its exact properties; the shots for every aim and spread; the four sliders; the true
     scores and the scores as measured for a grid of true r's and reliabilities (the r as measured is the true r times the reliability); the
     numbers of the help pages; and both pages as drawn, dot by dot, with each of their sentences.
  B  behaviour: every soft key and tap on both pages, the sliders by tap and by drag, the menu, the settings with Cancel and refusals, the seed,
     the four help pages, MS_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_MeasureLab_beta_ver01.py            (under a minute)
    python3 verify/verify_MeasureLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'MeasureLab_beta_ver01.txt')
NAME = 'MeasureLab_beta_ver01'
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
    """an exact number's text as zqF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('zqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of MeasureLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('MeasureLab()'); err = None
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
check('S1 the first line is the pragma; the header names MeasureLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// MEASURELAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go\n//   ahead and work on the rest of the programs"' in SRC
      and 'verify_MeasureLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, zqGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT MeasureLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of MeasureLab() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'MeasureLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only MeasureLab() and MS_VALS are EXPORTed; the other %d routines begin with zq, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and MeasureLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['MS_VALS', 'MeasureLab'] and all(n.startswith('zq') for n in heads if n != 'MeasureLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'MeasureLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('ms_vals', 'measurelab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of MeasureLab\'s %d routines, %d variables of the file, MS_VALS and MeasureLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'zqMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in zqMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(zq[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('zq'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'zq' + nm) is None or body(SRC, 'zq' + nm).replace('zq', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Pair', 'Stat', 'Hun', 'Frame', 'Dot', 'Track'] if body(SRC, 'zq' + nm) is None or body(SRC, 'zq' + nm).replace('zq', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the normal numbers, zqStat, the frame, the dots and the sliders\' tracks are '
      'ConfoundLab\'s', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts_MeasureLab.json'), encoding='utf-8'))
sp = FACTS['spearman_1904']
hist = ['Charles Spearman wrote about this in 1904, and showed how', 'Spearman, C. (1904). The proof and measurement of association',
        'between two things. American Journal of Psychology, 15(1),', '72-101.']
check('S11 help pages 3 and 4 give the source as source_facts_MeasureLab.json has it: Spearman, 1904, American Journal of Psychology 15(1), 72-101; '
      'and the header says that the paper was not read and that the rule is derived there',
      all(s_ in SRC for s_ in hist) and '15(1), 72-101' in sp['citation'] and '1904' in sp['citation'] and 'the paper itself was not read' in SRC
      and 'derived in this header and checked by the verify script' in SRC, [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def close(a, b, tol=1e-10): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def ortho(rng, K, N):
    O = [0.0] * (K * N)
    for j in range(K):
        a = N * j
        while True:
            t = 0.0
            for i in range(N):
                p = pair(rng); O[a + i] = p[0]; t += p[0] / N
            for i in range(N): O[a + i] -= t
            for m in range(j):
                b = N * m; t = 0.0
                for i in range(N): t += O[a + i] * O[b + i]
                t /= (N - 1)
                for i in range(N): O[a + i] -= t * O[b + i]
            ss = 0.0
            for i in range(N): ss += O[a + i] * O[a + i]
            if ss > 0.01: break
        t = ((N - 1) / ss) ** 0.5
        for i in range(N): O[a + i] *= t
    return O


def dots(pg, color, r=1):
    return sorted((int(s.args[0]) + r, int(s.args[1]) + r) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == color and s.args[5] == color
                  and s.args[2] - s.args[0] == 2 * r and s.args[3] - s.args[1] == 2 * r and s.args[2] < 140)


h = fresh(seed=5); rep = _random.Random(); rep.setstate(h.rng.getstate()); oko, miss = True, 0.0
for K, N in ((2, 20), (4, 60), (2, 20), (4, 60), (3, 5)):
    h.execute('zqOrtho(%d, %d)' % (K, N)); O = ortho(rep, K, N); g_ = FL(h, 'zqO'); oko = oko and close(g_, O)
    vs = [g_[N * j:N * j + N] for j in range(K)]
    for j in range(K):
        miss = max(miss, abs(sum(vs[j])), abs(sum(a * a for a in vs[j]) - (N - 1)))
        for m in range(j): miss = max(miss, abs(sum(a * b for a, b in zip(vs[j], vs[m]))))
check('A1 zqOrtho leaves the lists of an exact replica that uses the same random numbers (five calls); every list has a mean of 0 and a sum of '
      'squares of (N - 1), and every pair of lists has a sum of products of 0 (the largest miss %.1e)' % miss, oko and miss < 1e-9, (oko, miss))

h = fresh(seed=6); bads = []
for d in range(0, 26):
    for s in (1, 3, 5, 6, 10, 15):
        setg(h, 'zqD', float(d)); setg(h, 'zqS', float(s)); h.execute('zqNewShots()'); sx, sy, O2 = FL(h, 'zqSX'), FL(h, 'zqSY'), FL(h, 'zqO2')
        cx, cy = sum(sx) / 20, sum(sy) / 20; sdx = (sum((v - cx) ** 2 for v in sx) / 19) ** 0.5; sdy = (sum((v - cy) ** 2 for v in sy) / 19) ** 0.5
        m_ = max(3.0, max(abs(v) for v in sx + sy)); sc = 20 if m_ * 20 <= 60 else 60 / m_
        ok = (close(sx, [0.08 * d + s / 10 * O2[i] for i in range(20)]) and close(sy, [0.06 * d + s / 10 * O2[20 + i] for i in range(20)])
              and abs((cx * cx + cy * cy) ** 0.5 - d / 10) < 1e-9 and abs(sdx - s / 10) < 1e-9 and abs(sdy - s / 10) < 1e-9
              and (int(G(h, 'zqRel')), int(G(h, 'zqVal'))) == (1 if s <= 5 else 0, 1 if d <= 3 else 0) and abs(float(G(h, 'zqSc')) - sc) < 1e-9)
        if not ok: bads.append((d, s))
check('A2 the shots, for every aim from 0 to 2.5 rings and six spreads, each with new shots: the middle of the 20 shots is exactly as far from the '
      'bullseye as the aim says, and their standard deviation across and up is exactly the spread; the shots are called reliable when the spread is '
      '0.5 or less and valid when the aim is 0.3 or less off, as help page 2 says; the scale keeps every shot within 60 pixels of the bullseye',
      not bads and 'IF zqS <= 5 THEN zqRel := 1; END;' in SRC and 'IF zqD <= 3 THEN zqVal := 1; END;' in SRC
      and '0.5 rings or less, and valid when their middle is 0.3 rings' in SRC, bads[:4])

badv = []
for x_ in range(0, 320):
    for w_ in (1, 2, 3, 4): h.execute('zqSetV(%d, %d)' % (w_, x_))
    want = [max(0, min(25, rnd0((x_ - 152) / 6))), max(1, min(15, rnd0((x_ - 152) * 14 / 150) + 1)), max(0, min(90, rnd0((x_ - 152) * 0.6))),
            max(10, min(100, rnd0((x_ - 152) * 0.6) + 10))]
    if [int(G(h, n_)) for n_ in ('zqD', 'zqS', 'zqRho', 'zqRy')] != want: badv.append((x_, want))
ends = []
for x_ in (152, 227, 302):
    for w_ in (1, 2, 3, 4): h.execute('zqSetV(%d, %d)' % (w_, x_))
    ends.append([int(G(h, n_)) for n_ in ('zqD', 'zqS', 'zqRho', 'zqRy')])
check('A3 the four sliders: a finger at any x from 0 to 319 gives an aim from 0 to 2.5, a spread from 0.1 to 1.5, a true r from 0 to 0.90 and a '
      'reliability from 0.10 to 1.00; the ends and the middle give %s' % ends, not badv and ends == [[0, 1, 0, 10], [13, 8, 45, 55], [25, 15, 90, 100]], (badv[:3], ends))

h = fresh(seed=8); badn = []
for rho in (0, 10, 33, 50, 60, 90):
    for ry in (10, 25, 50, 60, 99, 100):
        setg(h, 'zqRho', float(rho)); setg(h, 'zqRy', float(ry)); h.execute('zqNewPeople()'); O4 = FL(h, 'zqO4'); p_ = rho / 100; q_ = (1 - p_ * p_) ** 0.5
        n_ = ((100 - ry) / ry) ** 0.5; ax = O4[:60]; ay = [p_ * O4[i] + q_ * O4[60 + i] for i in range(60)]
        bx = [ax[i] + n_ * O4[120 + i] for i in range(60)]; by = [ay[i] + n_ * O4[180 + i] for i in range(60)]
        m_ = max(abs(v) for v in ax + ay + bx + by); exact = Fr(rho * ry, 100)
        ok = (close(FL(h, 'zqAX'), ax) and close(FL(h, 'zqAY'), ay) and close(FL(h, 'zqBX'), bx) and close(FL(h, 'zqBY'), by) and int(G(h, 'zqRtr')) == rho
              and abs(int(G(h, 'zqRo')) - float(exact)) <= 0.5 + 1e-7 and abs(100 * float(np.corrcoef(bx, by)[0, 1]) - float(exact)) < 1e-7
              and abs(float(G(h, 'zqSc2')) - (19 if m_ * 19 <= 60 else 60 / m_)) < 1e-9 and (ry < 100 or (bx == ax and by == ay))
              and abs(np.var(ax, ddof=1) / np.var(bx, ddof=1) - ry / 100) < 1e-9)
        if not ok: badn.append((rho, ry, G(h, 'zqRtr'), G(h, 'zqRo'), float(exact)))
check('A4 noise, for 36 settings of the true r and the reliability, each with new people: the true scores have exactly the true r; the share of a '
      'measured score\'s variance that is true score is exactly the reliability; the r as measured is the true r times the reliability (NumPy: to 7 '
      'decimals of a hundredth), which is help page 3\'s example, 0.60 times 0.60 = 0.36; with a reliability of 1.00 the scores as measured are the '
      'true scores', not badn and Fr(60 * 60, 100) == 36 and 'is 0.36.  So a weak r in a study may be a strong tie that' in SRC
      and (int(G(fresh(seed=3), 'zqRho')), int(G(fresh(seed=3), 'zqRy')), int(G(fresh(seed=3), 'zqD')), int(G(fresh(seed=3), 'zqS'))) == (60, 60, 15, 5), badn[:3])

badd = []; seen = set()
for d, s in ((15, 5), (0, 3), (2, 12), (25, 15), (3, 5), (4, 6)):
    h = fresh(seed=30 + d); setg(h, 'zqD', float(d)); setg(h, 'zqS', float(s)); h.execute('zqNewShots()'); sx, sy, sc = FL(h, 'zqSX'), FL(h, 'zqSY'), float(G(h, 'zqSc'))
    h.execute('zqDraw()'); p = h.pages[-1]; t = alltext(p); rel, val = s <= 5, d <= 3; seen.add((rel, val))
    arcs = sorted(int(sh.args[2]) for sh in p.shapes if sh.cmd == 'ARC_P' and [int(a) for a in sh.args[:2]] == [71, 97])
    sent = {(True, True): 'bullseye.  The measure is reliable and valid, like a scale', (True, False): 'bullseye.  The measure is reliable and not valid, like a',
            (False, True): 'any one reading can be far off: it is not reliable.', (False, False): 'bullseye.  The measure is neither reliable nor valid.'}[(rel, val)]
    ok = (dots(p, BLUE) == sorted((rnd0(71 + sc * x), rnd0(97 - sc * y)) for x, y in zip(sx, sy)) and dots(p, RED_, 2) == [(71, 97)]
          and dots(p, ORNG_, 3) == [(rnd0(71 + sc * 0.08 * d), rnd0(97 - sc * 0.06 * d))] and arcs == [rnd0(k * sc) for k in (1, 2, 3) if k * sc <= 62]
          and 'Aim off the bullseye: ' + fx(Fr(d, 10), 1) in t and 'Spread of the shots: ' + fx(Fr(s, 10), 1) in t
          and 'Reliable: ' + ('yes' if rel else 'no') in t and 'Valid: ' + ('yes' if val else 'no') in t and sent in t
          and all(10 <= x - 1 and x + 1 <= 132 and 36 <= y - 1 and y + 1 <= 158 for x, y in dots(p, BLUE)))
    if not ok: badd.append((d, s, arcs, sc, t[-5:]))
check('A5 the target as drawn, for six cases that cover the four verdicts: the rings that fit inside the frame, each one ring wide; a red dot on '
      'the bullseye; 20 blue shots at their pixels, all inside the frame; a big orange dot at their middle; the two sliders\' values; "Reliable" and '
      '"Valid" with yes or no; and the sentence of the case', not badd and len(seen) == 4, badd[:2])

badp = []
for rho, ry in ((60, 60), (90, 10), (0, 100), (45, 55)):
    h = fresh(seed=50 + rho); setg(h, 'zqRho', float(rho)); setg(h, 'zqRy', float(ry)); h.execute('zqNewPeople()'); sc = float(G(h, 'zqSc2'))
    for view, col, xs, ys, word in ((0, BLUE, 'zqAX', 'zqAY', 'Blue: the true scores.'), (1, MAG_, 'zqBX', 'zqBY', 'Magenta: as measured.')):
        setg(h, 'zqView', float(view)); h.execute('zqNoiseDraw()'); p = h.pages[-1]; t = alltext(p)
        ok = (dots(p, col) == sorted((rnd0(71 + sc * x), rnd0(97 - sc * y)) for x, y in zip(FL(h, xs), FL(h, ys))) and not dots(p, MAG_ if view == 0 else BLUE)
              and 'True r: ' + fx(Fr(rho, 100), 2) in t and 'Reliability: ' + fx(Fr(ry, 100), 2) in t and 'r of the true scores: ' + fx(Fr(rho, 100), 2) in t
              and 'r as measured: ' + fx(Fr(int(G(h, 'zqRo')), 100), 2) in t and word in t
              and 'the true r times the reliability: %s %s %s = %s.' % (fx(Fr(rho, 100), 2), chr(215), fx(Fr(ry, 100), 2), fx(Fr(int(G(h, 'zqRo')), 100), 2)) in t
              and all(10 <= x - 1 and x + 1 <= 132 and 36 <= y - 1 and y + 1 <= 158 for x, y in dots(p, col)))
        if not ok: badp.append((rho, ry, view, t[-4:]))
check('A6 the page of noise as drawn, for four settings and both views: 60 blue dots at the true scores\' pixels, or 60 magenta dots at the measured '
      'scores\' pixels, all inside the frame at one scale; the two sliders\' values; the two r\'s; and the line that multiplies the true r by the '
      'reliability, whose answer is the r as measured on the same page', not badp, badp[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K3), h.tap(*K4), h.tap(70, 100)), seed=4)
dr = pages(h, 'zqDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the target with the aim 1.5 rings off and a spread of 0.5: reliable, not valid; New draws twenty new shots with a '
      'note; the two empty soft keys and a tap on the target do nothing', 'Reliable: yes' in allt[0] and 'Valid: no' in allt[0]
      and any('Twenty new shots.' in t for t in allt) and bool(pages(h, 'zqWelcome')) and not err, (err, allt[-1][-3:]))
gs = []
h, res_, err = run(lambda h: (h.tap(152, 50),), seed=4); gs += [int(G(h, 'zqD')), int(G(h, 'zqS'))]
h, res_, err = run(lambda h: (h.tap(302, 78),), seed=4); gs += [int(G(h, 'zqD')), int(G(h, 'zqS'))]
h, res_, err = run(lambda h: (h.drag([(242, 50), (200, 50), (170, 50)]), h.drag([(195, 78), (230, 78), (259, 78)])), seed=4)
gs += [int(G(h, 'zqD')), int(G(h, 'zqS'))]; ndr = len(pages(h, 'zqDraw')); o2 = FL(h, 'zqO2')
h, res_, err = run(lambda h: (h.tap(250, 36), h.tap(250, 64), h.tap(250, 95), h.tap(100, 50)), seed=4); gs += [int(G(h, 'zqD')), int(G(h, 'zqS'))]
check('B2 the target\'s sliders: a tap at the left end of the first puts the aim on the bullseye; a tap at the right end of the second sets a spread '
      'of 1.5; a drag on each leaves 0.3 and 1.1, with a new frame for each place of the finger (%d frames); taps on the two labels, below the '
      'sliders and on the target change nothing (%s)' % (ndr, gs), gs == [0, 5, 15, 15, 3, 11, 15, 5] and ndr >= 7 and not err, (gs, ndr, err))
h, res_, err = run(lambda h: (h.tap(*K2), h.tap(*K1), h.tap(*K2), h.tap(*K3), h.tap(*K4), h.press('Enter'), h.tap(302, 50), h.drag([(160, 78), (200, 78), (302, 78)]),
                              h.tap(*K5), h.press('Esc'), h.tap(*K6), h.tap(*K2), h.press('Esc')), seed=4)
np_ = pages(h, 'zqNoiseDraw'); nt = [alltext(p) for p in np_]
check('B3 Noise opens the second page with the true scores in blue; Seen shows the scores as measured; New draws sixty new people with a note; the '
      'two empty soft keys do nothing; Enter changes the view; a tap sets the true r to 0.90 and a drag sets the reliability to 1.00, and the r as '
      'measured is then 0.90; Help and Esc come back; Target and Esc go back to the target (%d pages)' % len(np_),
      'Blue: the true scores.' in nt[0] and 'Magenta: as measured.' in nt[1] and any('Sixty new people.' in t for t in nt)
      and (int(G(h, 'zqRho')), int(G(h, 'zqRy')), int(G(h, 'zqRo'))) == (90, 100, 90) and len(np_) >= 9 and len(pages(h, 'zqDraw')) >= 3 and not err, (err, [t[-1] for t in nt][-3:]))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(2), h.press('Esc'), h.press('Enter'), h.choose(4),
                              h.press('Esc'), h.press('Enter'), h.choose(5)), seed=4)
check('B4 the menu: Esc closes it; New shots (1) with its note; Noise weakens a tie (2) and Esc; Help (4) and Esc; Quit (5) ends the program with '
      'its line', any('Twenty new shots.' in alltext(p) for p in pages(h, 'zqDraw')) and bool(pages(h, 'zqNoiseDraw'))
      and res_ == 'MeasureLab: reliable yes, valid no; true r 0.60, measured r 0.36; see MS_VALS' and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3), h.answer(CANCEL), h.press('Enter'), h.choose(3), h.answer([-1]), h.press('Enter'), h.choose(3), h.answer([0.5]),
                              h.press('Enter'), h.choose(3), h.answer([10000])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B5 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'zqSeed')) == 0 and not err, (mb, err))


def seeded(h):
    h.press('Enter'); h.choose(3); h.answer([42]); h.tap(*K2); h.tap(*K1)


h1, r1_, e1 = run(seeded, seed=1); h2, r2_, e2 = run(seeded, seed=2); h3, r3_, e3 = run(lambda h: (h.tap(*K2),), seed=1)
same = lambda a, b: FL(a, 'zqSX') == FL(b, 'zqSX') and FL(a, 'zqBX') == FL(b, 'zqBX') and FL(a, 'zqBY') == FL(b, 'zqBY')
check('B6 the same seed (42) gives the same shots and the same people on two runs whose own seeds differ, with a note; with no seed they differ',
      same(h1, h2) and not same(h1, h3) and r1_ == r2_ and any('New shots and new people with the new seed.' in alltext(p) for p in pages(h1, 'zqDraw'))
      and not e1 and not e2, (r1_, r2_))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'zqPgEnd' for t in alltext(p) if t.startswith('MeasureLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'zqDraw')) >= 2
    hp_titles = t_
check('B7 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(164, 50), h.tap(302, 78), h.tap(*K2), h.tap(182, 50), h.tap(227, 78), h.press('Esc')), seed=6)
tv = [float(x) for x in G(h, 'MS_VALS')]
check('B8 MS_VALS holds the aim, the spread, reliable, valid, the true r, the reliability and the r as measured (%s); the program returns '
      '"MeasureLab: reliable no, valid yes; true r 0.18, measured r 0.10; see MS_VALS"' % tv,
      close(tv, [0.2, 1.5, 0, 1, 0.18, 0.55, int(G(h, 'zqRo')) / 100]) and int(G(h, 'zqRo')) == 10
      and res_ == 'MeasureLab: reliable no, valid yes; true r 0.18, measured r 0.10; see MS_VALS', (tv, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
for d, s in ((25, 15), (0, 1), (25, 1), (0, 15), (13, 8)):
    setg(hw, 'zqD', float(d)); setg(hw, 'zqS', float(s)); hw.execute('zqNewShots()'); hw.execute('zqDraw()')
for rho, ry in ((90, 100), (90, 10), (0, 10)):
    setg(hw, 'zqRho', float(rho)); setg(hw, 'zqRy', float(ry)); hw.execute('zqNewPeople()')
    for v_ in (0.0, 1.0): setg(hw, 'zqView', v_); hw.execute('zqNoiseDraw()')
setg(hw, 'zqNote', 'The seed could not be set, so the shots are new ones.'); hw.execute('zqDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B9 the pages at their widest numbers were drawn (the aim 2.5 off with a spread of 1.5; a true r of 0.90 with a reliability of 1.00 and of '
      '0.10): %d texts' % len(wide_txt), 'Aim off the bullseye: 2.5' in wide_txt and 'Spread of the shots: 1.5' in wide_txt
      and 'the true r times the reliability: 0.90 %s 1.00 = 0.90.' % chr(215) in wide_txt and 'r as measured: 0.09' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['MeasureLab'], (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 100, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; the form\'s label (%s) within 14 characters and its help '
      'line (%d characters) within 47; its title %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 1, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + zqMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('zq' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['MeasureLab: %s; points: you %s, the rule %s; see MS_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['MeasureLab: no plot guessed; see MS_VALS'] + ['MeasureLab: %s; %s points; average miss %s; see MS_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['MeasureLab: reliable %s, valid %s; true r %s, measured r %s; see MS_VALS' % (a_, b_, fx(Fr(c_, 100), 2), fx(Fr(d_, 100), 2))
         for a_ in ('yes', 'no') for b_ in ('yes', 'no') for c_ in (0, 90) for d_ in (0, 90)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what MeasureLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built over every case (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['New', 'Noise', 'Help', 'Menu', 'Seen', 'True', 'Target']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1904', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'MeasureLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('MeasureLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/MeasureLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



