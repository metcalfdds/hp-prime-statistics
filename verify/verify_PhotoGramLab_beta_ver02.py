#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_PhotoGramLab_beta_ver02.py -- checks PhotoGramLab beta ver02 (23 Dec 2026), a candidate for the third volume:
the height of a person in one photo from a thing of known size, the horizon and the row where the uprights meet, with its
margin of error, the sources of bias, a class study, how many people a height fits, a page for the student's own photo,
and, new in this version, a map of a scene from a baseline or from two fixed points.

Roger, 23 Dec 2026: "yes, add the scene-mapping page to PhotoGramLab".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names
     (case_scan_v3 --strict, fleet_names_v2), every routine called, the helpers that are TankLab's, and the numbers taken
     from the sources (verify/round131/source_facts.json).
  A  arithmetic, against a camera written here as a 3 x 4 matrix (numpy), which shares no code with the program: where
     points fall; the height from exact rows; the paper's equation (2) with the matrix's own vanishing line and point;
     the numbers of the page Math worked by hand; the budget against derivatives and against 200,000 random repeats;
     the class study, the curves and the intervals against SciPy; where two lines meet against exact fractions.
  B  behaviour: every soft key and key of every page, every Cancel and every refusal, the seed, Esc in the long job,
     PG_VALS and what the program returns.
  M  the scene map: places against where two circles meet, the two worked figures of the OSAC standard, the margins against
     derivatives worked out on paper and against 200,000 random repeats of 600 markers, the ellipse as it is drawn, the scale,
     dragging, arrows, every form with every refusal, the distance between two markers, the 500 repeats, the plotting task,
     and PG_MAP.
  D  layout: overlaps, clipped texts at the glyph widths measured on the Virtual Calculator, the dialogs, the message
     boxes, the returned line, the soft keys, commas, tools/screen_text_v1.py.
  Z  the checked file: PhotoGramLab_beta_ver02_checked.zip holds this source, Checked.

    python3 verify/verify_PhotoGramLab_beta_ver02.py            (a few minutes)
    python3 verify/verify_PhotoGramLab_beta_ver02.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402
from scipy import stats as SS  # noqa: E402

NAME = 'PhotoGramLab_beta_ver02'
PROG = next(p for p in (os.path.join(d, NAME + '.txt') for d in ('candidates', 'programs', os.path.join('archive', 'programs'))) if os.path.exists(p))
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round131', 'source_facts.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS, PM, TI = chr(8722), chr(177), chr(215)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
UP, DOWN, LEFT, RIGHT, ENTER, ESC = 2, 12, 7, 8, 30, 4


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
def fl(v): return [float(x) for x in v]
def arg(v): return '{' + ','.join(repr(float(x)) for x in v) + '}'


def fx(x, d):
    """a number's text as hjF writes it: rounded a half away from zero after 12 digits, commas, STRING's minus sign"""
    q = Decimal('%.12g' % float(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    a, _, b = str(abs(q)).partition('.')
    a = re.sub(r'(?<=\d)(?=(\d{3})+$)', ',', a)
    return (MINUS if q < 0 else '') + a + ('.' + b if b else '')


def r12(x, d): return float(Decimal('%.12g' % float(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
def fs(x): return next(fx(x, d) for d in (0, 1, 2) if d == 2 or r12(x, d) == r12(x, 2))
def sg(x): return ('+' if r12(x, 1) > 0 else '') + fx(x, 1)


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def note(h):
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes)
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))


def fresh(seed=1):
    h = Harness(PROG, idle_key=ESC, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('hjInit()')
    return h


def K(i): return ('tap', 26 + 53 * (i - 1), 228)


def run(ev=(), seed=3, app=None):
    """a whole run of PhotoGramLab(): the opening page takes Enter, then the events: a number is a key, ('tap', x, y) a tap,
    ('drag', [...]) a drag, ('pick', n) a CHOOSE answer, ('form', [...]) or ('form', CANCEL) an INPUT answer, ('any', k) a
    key during a job; when they are used up the harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=ESC, home_minus=True, seed=seed)
    h.max_screens = 6000
    for k_, v_ in (app or {}).items(): h.globals_[k_] = [x if isinstance(x, str) else float(x) for x in v_]
    h.press(ENTER)
    for e in ev:
        if isinstance(e, int): h.press(e)
        elif e[0] == 'tap': h.tap(e[1], e[2])
        elif e[0] == 'drag': h.drag(e[1], lift=True)
        elif e[0] == 'pick': h.choose(e[1])
        elif e[0] == 'form': h.answer(e[1])
        elif e[0] == 'any': h.press(e[1], anytime=True)
    try: res = h.execute('PhotoGramLab()'); err = None
    except Exception as x: res, err = None, '%s: %s' % (type(x).__name__, str(x)[:400])
    note(h); RUNS[0] += 1
    if err: ERRS.append((ev, err))
    if res is not None: RETS.append(res)
    h.res, h.err = res, err
    return h


def pages(h, func): return [p for p in h.pages if p.func == func]
def tx(pg): return [t.text for t in pg.texts]
def last(h, func): return tx(pages(h, func)[-1])
def boxes(h): return [m_.text for m_ in h.msgboxes]


# ---- the camera of this script: a matrix ----
CAMS = {1: (260.0, 18.0), 2: (300.0, 22.0), 3: (150.0, 0.0)}


def cam(hc, deg):
    t = np.radians(deg); r = np.array([1.0, 0, 0]); f = np.array([0, np.cos(t), -np.sin(t)]); d = np.array([0, -np.sin(t), -np.cos(t)])
    inner = np.array([[170.0, 0, 100], [0, 170.0, 80], [0, 0, 1]]); R = np.vstack([r, d, f])
    return inner @ np.hstack([R, (-R @ np.array([0, 0, hc])).reshape(3, 1)])


def see(P, X, Y, Z):
    q = P @ np.array([X, Y, Z, 1.0]); return float(q[0] / q[2]), float(q[1] / q[2])


def horizon(P): return np.cross(P[:, 0], P[:, 1])          # the image of the floor's line at infinity
def hrow(P):
    l = horizon(P); return float(-(l[0] * 100 + l[2]) / l[1])
def vrow(P):
    v = P[:, 2]; return 0.0 if abs(v[2]) < 1e-12 else float(v[1] / v[2])


def shr(b, t, h, V): return (b - t) / (b - h) * ((V - h) / (V - t) if V else 1.0)
def height(L, ref, row=0.0):
    if ref == 1: c = L[6] / shr(L[2], L[3], L[4], L[5])
    else: c = L[6] * (row - L[4]) / (L[3] - L[2]) * (np.sqrt((L[5] - 80) / (L[5] - L[4])) if L[5] else 1.0)
    return c * shr(L[1], L[0], L[4], L[5])


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
flat = re.sub(r'\s*\n//\s*', ' ', SRC)
check('S1 the first line is the pragma; the header names PhotoGramLab beta ver02 and its date; the opening page says "beta ver02"',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// PHOTOGRAMLAB - beta ver02' in SRC and '// beta ver02 (23 Dec 2026): the scene map (Menu)' in SRC and '// beta ver01 (23 Dec 2026): first version.' in SRC
      and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, hjGRAY, 64);' in SRC and not re.findall(r'beta ver0[3-9]', SRC))
m = re.search(r'EXPORT PhotoGramLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement after PhotoGramLab()\'s LOCAL line sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=", and the whole file is ASCII', '!=' not in code and all(ord(c) < 128 for c in SRC), sorted(set(c for c in SRC if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC); fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the %d INPUTs is a number field, {name,[0]} (%d fields)' % (len(forms), len(fnames)),
      len(forms) == code.count('INPUT(') and len(fnames) == sum(f.count('[0]') for f in forms) == sum(f.count('{') for f in forms))
exports = re.findall(r'\w+', ' '.join(re.findall(r'^EXPORT ([\w, ]+)', SRC, re.M))); heads = re.findall(r'^(?:EXPORT )?([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
cs3 = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', PROG], capture_output=True, text=True)
others = [p for p in sorted(glob.glob('programs/*.txt') + glob.glob('candidates/*.txt')) if 'PhotoGramLab' not in p]
fn2 = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + others + [PROG], capture_output=True, text=True)
check('S6 only PhotoGramLab(), PG_VALS and PG_MAP are EXPORTed; the other %d routines begin with hj; case_scan_v3 --strict finds nothing; fleet_names_v2 over the '
      'fleet finds no clash (%s)' % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['PG_VALS', 'PG_MAP', 'PhotoGramLab'] and all(n.startswith('hj') for n in heads if n != 'PhotoGramLab') and len(set(n.lower() for n in heads)) == len(heads)
      and cs3.returncode == 0 and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (cs3.stdout[-300:], fn2.stdout[-300:]))
theirs = {}
for p in others:
    w = set(x.lower() for x in re.findall(r'\bhj\w*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p, encoding='utf-8', errors='ignore').read())), re.I))
    if w: theirs[os.path.basename(p)] = sorted(w)[:3]
check('S7 no other program has a name that begins with hj, so PhotoGramLab\'s are its own', not theirs, theirs)
called = set(re.findall(r'\b(hj[A-Za-z0-9]*)\(', code)); defined = set(n for n in heads if n != 'PhotoGramLab')
early = [n for n in defined if re.search(r'\b' + n + r'\(', code).start() != re.search(r'(?m)^' + n + r'\(', code).start()]
check('S8 every one of the %d routines is called somewhere, and stands above its first call' % len(defined), defined <= called and not early, (defined - called, early))
check('S9 MSGBOX is called only in hjMsg, INPUT\'s result is always kept and tested, and hjAfter follows every dialog',
      code.count('MSGBOX(') == 1 and len(re.findall(r'\w+ := INPUT\(', code)) == code.count('INPUT(')
      and all('hjAfter();' in SRC[i.start():i.start() + 900] for i in re.finditer(r'(?:INPUT|CHOOSE)\(', SRC)))
tk = io.open(sorted(glob.glob('programs/TankLab_beta_ver*.txt'))[-1], encoding='utf-8').read(); diff_ = []


def body(src, pre, nm):
    mm = re.search(r'\n' + pre + nm + r'\(.*?\nEND;', src, re.S)
    return re.sub(r'//[^\n]*|\s+', '', mm.group(0)).replace('kq', 'hj').lower() if mm else ''


for nm in ['Cm', 'F', 'Pl', 'Drain', 'After', 'Msg', 'Page', 'Ln', 'PgEnd']:
    a_, b_ = body(SRC, 'hj', nm), body(tk, 'kq', nm)
    if nm == 'Page': a_ = a_.replace('pat', 'pgt').replace('pac', 'pgc').replace('paf', 'pgf')      # its parameters have other names here
    if not a_ or a_ != b_: diff_.append((nm, a_[:300], b_[:300]))
check('S10 the helpers hjCm, hjF, hjPl, hjDrain, hjAfter, hjMsg, hjPage, hjLn and hjPgEnd are TankLab\'s but for the prefix', not diff_, diff_[:2])
w_, m_ = FACTS['fryar_2021']['women'], FACTS['fryar_2021']['men']
sdw, sdm = [(q['p95'] - q['p5']) / (2 * SS.norm.ppf(0.95)) for q in (w_, m_)]
worst = max(abs(SS.norm.ppf(p / 100, q['mean'], s) - q['p%d' % p]) for q, s in ((w_, 6.9), (m_, 7.5)) for p in (5, 10, 15, 25, 50, 75, 85, 90, 95))
check('S11 the averages 161.3 and 175.3 are the report\'s, and its 5th and 95th percentiles give SDs of %.2f and %.2f ("6.9" and "7.5"); the normal curves '
      'meet the other percentiles within %.2f cm' % (sdw, sdm, worst),
      w_['mean'] == 161.3 and m_['mean'] == 175.3 and round(sdw, 1) == 6.9 and round(sdm, 1) == 7.5 and worst < 0.5
      and 'NORMALD_CDF(175.3, 7.5, ftB)' in SRC and 'NORMALD_CDF(161.3, 6.9, ftB)' in SRC and '"175.3 cm, and women, 161.3 cm, aged 20 and over (CDC,"' in SRC)
cz = FACTS['criminisi_2000']
check('S12 the header quotes the paper as source_facts.json records it: %s +/- %s cm for a person of %s cm' % (cz['fig16_height'], cz['fig16_3sd'], cz['fig16_truth']),
      'a person of %d cm measured as %s +/- %s cm, three SDs, in its Figure 16' % (cz['fig16_truth'], cz['fig16_height'], cz['fig16_3sd']) in flat)

# ================================================================ A. arithmetic
print('=== A. arithmetic, against a camera written as a matrix')
rng = random.Random(7); bad = []; worst = 0
for c, (hc, dg) in CAMS.items():
    h = fresh(); h.execute('hjCamera(%d)' % c); P = cam(hc, dg)
    for _ in range(200):
        X, Y, Z = rng.uniform(-200, 200), rng.uniform(250, 600), rng.uniform(0, 210)
        h.execute('hjProj(%r,%r,%r)' % (X, Y, Z)); a = see(P, X, Y, Z); worst = max(worst, abs(G(h, 'hjXo') - a[0]), abs(G(h, 'hjYo') - a[1]))
        if abs(h.execute('hjYofR(%r)' % see(P, 0, Y, 0)[1]) - Y) > 1e-6: bad.append(('row', c, Y))
    ex = [G(h, 'hjHzE') - hrow(P), G(h, 'hjVuE') - vrow(P), G(h, 'hjDB') - see(P, 60, 600, 0)[1], G(h, 'hjDT') - see(P, 60, 600, 203.2)[1],
          G(h, 'hjDRt') - see(P, 150, 600, 203.2)[0], G(h, 'hjTL') - see(P, -121.92, 356.16, 0)[0], G(h, 'hjTT') - see(P, 121.92, 356.16, 0)[0]]
    if max(abs(v) for v in ex) > 1e-7 or abs(G(h, 'hjTR') - see(P, 0, 356.16, 0)[1]) > 0.0500001: bad.append((c, ex))
check('A1 hjProj, hjYofR, the horizon, the row where the uprights meet, the door and the tiles agree with the matrix for the three cameras '
      '(600 points; the largest difference %.1e px)' % worst, not bad and worst < 1e-7, bad[:3])
worst, w2, n = 0, 0, 0
for _ in range(300):
    hc, dg = rng.uniform(100, 350), rng.choice([0.0, rng.uniform(2, 30)]); P = cam(hc, dg); Hh, V = hrow(P), vrow(P)
    Y, X, Hp = rng.uniform(300, 600), rng.uniform(-120, 120), rng.uniform(140, 205); Yd, Hd = rng.uniform(300, 700), rng.uniform(60, 220)
    L = [see(P, X, Y, Hp)[1], see(P, X, Y, 0)[1], see(P, 90, Yd, 0)[1], see(P, 90, Yd, Hd)[1], Hh, V, Hd]
    if L[1] - Hh < 5 or L[2] - Hh < 5: continue
    n += 1; worst = max(worst, abs(h.execute('hjHt(%s,1)' % arg(L)) - Hp))
    if V:
        # the paper's equation (2), 1 - d(x',c) d(x,v)/(d(x,c) d(x',v)), with the points, the vanishing line and the vanishing point of the matrix
        a_, b_ = np.array(see(P, X, Y, 0)), np.array(see(P, X, Y, Hp)); vv = P[:, 2] / P[2, 2]; u = (a_ - vv[:2]) / np.linalg.norm(a_ - vv[:2])
        cc = np.cross(np.cross(np.append(a_, 1), vv), horizon(P)); cc = cc[:2] / cc[2]; d = lambda p, q: float(np.dot(p - q, u))
        eq2 = 1 - d(b_, cc) * d(a_, vv[:2]) / (d(a_, cc) * d(b_, vv[:2]))
        w2 = max(w2, abs(eq2 - h.execute('hjShr(%r,%r,%r,%r)' % (L[1], L[0], Hh, V))), abs(eq2 - Hp / hc))
check('A2 from exact rows the program gets the exact height (%d random cameras, places, people and references; the largest error %.1e cm), and its proportion is '
      'the paper\'s equation (2) worked from the matrix\'s vanishing line and point (%.1e)' % (n, worst, w2), worst < 1e-6 and w2 < 1e-9 and n > 250)
worst = 0
for c, (hc, dg) in CAMS.items():
    h = fresh(); h.execute('hjCamera(%d)' % c); P = cam(hc, dg); setg(h, 'hjTR', see(P, 0, 356.16, 0)[1])
    for _ in range(50):
        Y, X, Hp = rng.uniform(300, 580), rng.uniform(-100, 10), rng.uniform(150, 200)
        L = [see(P, X, Y, Hp)[1], see(P, X, Y, 0)[1], see(P, -121.92, 356.16, 0)[0], see(P, 121.92, 356.16, 0)[0], hrow(P), vrow(P), 243.84]
        worst = max(worst, abs(h.execute('hjHt(%s,2)' % arg(L)) - Hp))
check('A3 the same with the four tiles as the reference (150 people, three cameras; the largest error %.1e cm)' % worst, worst < 1e-6)


def place(h, c, ref, d=(0, 0, 0, 0)):
    """the marks at the nearest whole pixel, moved by d"""
    P = cam(*CAMS[c]); q = [see(P, G(h, 'hjPX'), G(h, 'hjPY'), G(h, 'hjTrue'))[1], see(P, G(h, 'hjPX'), G(h, 'hjPY'), 0)[1]]
    q += [see(P, 60, 600, 0)[1], see(P, 60, 600, 203.2)[1]] if ref == 1 else [see(P, -121.92, 356.16, 0)[0], see(P, 121.92, 356.16, 0)[0]]
    q = [float(round(a + b)) for a, b in zip(q, d)]
    M = fl(G(h, 'hjM')); mv = fl(G(h, 'hjMv')); M[0], M[1] = q[0], q[1]; mv[0] = mv[1] = 1.0
    for i in (0, 1): M[2 * ref + i] = q[2 + i]; mv[2 * ref + i] = 1.0
    setg(h, 'hjM', M); setg(h, 'hjMv', mv); h.execute('hjCalc()'); return q


bad, errs, inside, n, frac = [], {}, 0, 0, []
for c in CAMS:
    for ref in (1, 2):
        h = fresh(seed=10 * c + ref); setg(h, 'hjRef', float(ref)); h.execute('hjCamera(%d)' % c); h.execute('hjSet0()'); P = cam(*CAMS[c])
        H1, V1, TR = r12(hrow(P), 1), r12(vrow(P), 1), r12(see(P, 0, 356.16, 0)[1], 1); es = []; S_ = 203.2 if ref == 1 else 243.84
        for i in range(60):
            q = place(h, c, ref); T = G(h, 'hjTrue'); frac.append((q[1] - q[0]) / 160)
            sp = r12(shr(q[1], q[0], H1, V1), 4)
            if ref == 1: hcE = r12(S_ / r12(shr(q[2], q[3], H1, V1), 4), 1); nv = r12(S_ * (q[1] - q[0]) / (q[2] - q[3]), 1)
            else: hcE = r12(S_ * (TR - H1) / (q[3] - q[2]) * r12(np.sqrt((V1 - 80) / (V1 - H1)) if V1 else 1.0, 4), 1); nv = r12(S_ * (q[1] - q[0]) / (q[3] - q[2]), 1)
            E = r12(hcE * sp, 1); L = q + [H1, V1, S_]; sds = [.5] * 5 + [30.0 if V1 else 0.0, .5]; cs = []
            for j in range(7):
                a, b = list(L), list(L); a[j] -= sds[j] / 1000; b[j] += sds[j] / 1000
                cs.append(abs(height(b, ref, TR) - height(a, ref, TR)) * 500 if sds[j] else 0.0)
            sh = np.sqrt(sum(v * v for v in cs)); got = (G(h, 'hjE'), G(h, 'hjHcE'), G(h, 'hjSp'), G(h, 'hjNv')); n += 1
            if max(abs(a - b) for a, b in zip(got, (E, hcE, sp, nv))) > 1e-9: bad.append((c, ref, i, got, (E, hcE, sp, nv)))
            if max(abs(a - b) for a, b in zip(fl(G(h, 'hjC')), cs)) > 0.0151 or abs(G(h, 'hjSH') - sh) > 0.012: bad.append(('budget', c, ref, fl(G(h, 'hjC')), cs, sh))
            es.append(E - T); inside += abs(E - T) <= h.execute('hjMg()') + 1e-9
            if not (150 <= T <= 200 and -100 <= G(h, 'hjPX') <= 10 and q[0] >= 0 and q[1] <= 152): bad.append(('scene', T, q))
            h.execute('hjNew()')
        errs[(c, ref)] = (round(float(np.mean(es)), 2), round(float(np.std(es, ddof=1)), 2))
check('A4 %d made photos (three cameras, two references, marks on the nearest whole pixel): the height, the camera\'s height, the proportion and the pixel '
      'height are what the numbers on the screen give by hand, and the seven changes and the SD are the derivatives\' within the rounding' % n, not bad, bad[:2])
check('A5 the real height is inside the 95%% margin in %.1f%% of those photos (rounding to a pixel is a smaller error than the SD of 0.5 pixel that the margin '
      'assumes), and the body fills %.0f to %.0f%% of the photo\'s height (SWGDE\'s example: at least 25%%)' % (100 * inside / n, 100 * min(frac), 100 * max(frac)),
      inside / n > 0.95 and min(frac) >= 0.25, errs)
print('     average error and SD, by camera and reference: %s' % errs)
npr = np.random.default_rng(4); h = fresh(); out = []


def mc(L, sds, n=200000):
    Z = np.array(L)[:, None] + npr.standard_normal((7, n)) * np.array(sds)[:, None]
    f = (lambda b, t: (b - t) / (b - Z[4]) * (Z[5] - Z[4]) / (Z[5] - t)) if L[5] else (lambda b, t: (b - t) / (b - Z[4]))
    return float((Z[6] / f(Z[2], Z[3]) * f(Z[1], Z[0])).std())


for L, s4 in (([73, 144, 96, 42, 24.8, 603.2, 203.2], [.5, .5, 30, .5]), ([544, 1141, 769, 336, 198, 4826, 203.2], [3, 5, 300, .5]), ([60, 130, 122, 65, 80, 0, 203.2], [.5, .5, 30, .5]),
              ([73, 144, 96, 42, 24.8, 603.2, 203.2], [2, 2, 40, 5]), ([544, 1141, 769, 336, 198, 4826, 203.2], [20, 25, 300, 10])):
    h.execute('hjBud(%s,1,%s)' % (arg(L), arg(s4)))
    out.append((G(h, 'hjSH'), mc([float(v) for v in L], [s4[0]] * 4 + [s4[1], s4[2] if L[5] else 0, s4[3]])))
check('A6 the budget\'s SD against 200,000 random repeats of the same errors: %s cm; within 3%%' % '; '.join('%.2f and %.2f' % o for o in out), all(abs(a / b - 1) < 0.03 for a, b in out), out)
h = fresh(seed=9); z = [h.execute('hjNorm()') for _ in range(3000)]; ks = SS.kstest(z, 'norm')
check('A7 hjNorm draws from the normal curve (3,000 numbers: average %.3f, SD %.3f, Kolmogorov-Smirnov p = %.2f)' % (np.mean(z), np.std(z), ks.pvalue), ks.pvalue > 0.01)
h = fresh(seed=2); place(h, 1, 1); h.press(ENTER, anytime=False); h.pages.clear(); h.tap(293, 228); h.execute('hjMany(hjIn(),hjRef,hjSD)'); note(h); t = tx(pages(h, 'hjMany')[0])
mm = re.search(r'average ([\d.]+) cm, SD ([\d.]+) cm', ' '.join(t)); mw = re.search(r'SDs: ([\d.]+)%', ' '.join(t)); E0 = height(fl(h.execute('hjIn()')), 1)
check('A8 Many measures the photo 500 times: average %s against %.1f, SD %s against the formula\'s %.2f, %s%% within 1.96 SDs' % (mm.group(1), E0, mm.group(2), G(h, 'hjSH'), mw.group(1)),
      'The same photo, measured 500 times' in t and abs(float(mm.group(1)) - E0) < 0.4 and abs(float(mm.group(2)) / G(h, 'hjSH') - 1) < 0.1 and 92 <= float(mw.group(1)) <= 98 and len(G(h, 'hjSm')) == 0, t)
h = fresh(); P = cam(260, 18); bad = []
for r in (97, 110, 126, 140, 156):
    v = h.execute('hjWalkN(%d)' % r); Y = G(h, 'hjPY'); a, b = see(P, -60, Y, 178)[1], see(P, -60, Y, 0)[1]
    if abs(b - r) > 1e-8 or abs(v - 203.2 * (b - a) / (see(P, 60, 600, 0)[1] - see(P, 60, 600, 203.2)[1])) > 1e-8: bad.append(r)
h = run([ENTER, ('pick', 1)] + [DOWN] * 3 + [('tap', 100, 174), ('drag', [(50, 120), (50, 100), (50, 60)]), UP, K(5), ESC, K(6)]); wp = pages(h, 'hjWalk')
dist = [float(next(t for t in tx(p) if 'm away' in t).split()[0]) for p in wp]
near = [int(re.search(r'= ([\d,]+) cm', next(t for t in tx(p) if t.startswith('By pixels alone'))).group(1)) for p in wp]
check('A9 Near and far: at five rows the pixel height is the matrix\'s; on the page the person walks (%.1f to %.1f m), the pixel height goes from %d to %d cm, and the '
      'height with perspective stays 178; the photo\'s own person comes back' % (min(dist), max(dist), min(near), max(near)),
      not bad and all(any('178 cm at every distance' in t for t in tx(p)) for p in wp) and len(wp) >= 7 and max(near) > 280 and min(near) < 185 and G(h, 'hjTrue') == G(run([]), 'hjTrue') and not h.err, (bad, dist, near))
bad = []; h = fresh()
for x, y, k in ((0, 0, .04), (100, 80, .04), (200, 160, .15), (30, 120, .1)):
    w = 80 + (y - 80) * (1 - k * ((x - 100) ** 2 + (y - 80) ** 2) / (100.0 ** 2 + 80 ** 2))
    if abs(h.execute('hjLens(%d,%d,%r)' % (x, y, k)) - w) > 1e-9: bad.append((x, y, k))


def sim(on, am, c, n=4000):
    """this script's own simulation of the page Sources of error"""
    hc, dg = CAMS[c]; P = cam(hc, dg); H_, V = hrow(P), vrow(P); base = round(see(P, 0, 600, 0)[1]) + 9; e = []; g = lambda: rng.gauss(0, .5)
    k = on[4] * am[4] / 100; bend = lambda q: 80 + (q[1] - 80) * (1 - k * ((q[0] - 100) ** 2 + (q[1] - 80) ** 2) / 16400); t_ = np.radians(dg); z0 = on[3] * am[3]
    for _ in range(n):
        T, X, q = rng.randint(1500, 2000) / 10, rng.randint(-100, 10), (rng.randint(base, 151) - 80) / 170
        Y = hc * (np.cos(t_) - q * np.sin(t_)) / (np.sin(t_) + q * np.cos(t_))
        L = [bend(see(P, X, Y, z0 + T + on[0] * am[0] - on[1] * am[1])) + g(), bend(see(P, X, Y, z0)) + g(), bend(see(P, 60, 600, 0)) + g(), bend(see(P, 60, 600, 203.2 - on[2] * am[2])) + g(),
             H_ + g(), (V + rng.gauss(0, 30)) if V else 0.0, 203.2 + g()]
        e.append(height(L, 1) - T)
    return np.mean(e), np.std(e, ddof=1)


res = []
for c, on in ((1, [0, 0, 0, 0, 0]), (1, [1, 0, 0, 0, 0]), (1, [0, 1, 0, 0, 0]), (1, [0, 0, 1, 0, 0]), (1, [0, 0, 0, 1, 0]), (1, [0, 0, 0, 0, 1]), (3, [1, 1, 1, 1, 1]), (2, [1, 0, 1, 0, 1])):
    h = fresh(seed=c + sum(on)); h.execute('hjCamera(%d)' % c); setg(h, 'hjOn', [float(v) for v in on]); e = []
    for _ in range(15): h.execute('hjSrcRun()'); e += fl(G(h, 'hjEr'))
    a, s = sim(on, fl(G(h, 'hjAm')), c); res.append((on, np.mean(e), a, np.std(e, ddof=1), s))
    if abs(np.mean(e) - a) > 4 * s * np.sqrt(1 / len(e) + 1 / 4000) or abs(np.std(e, ddof=1) / s - 1) > 0.15: bad.append(res[-1])
check('A10 Sources of error: with each source on, 600 of the program\'s photos have the bias and the SD of 4,000 photos of this script\'s own simulation (biases %s)'
      % '; '.join('%s: %.1f and %.1f' % (''.join(map(str, r[0])), r[1], r[2]) for r in res), not bad, bad[:2])
KM = FACTS['class_example']['real']; KE = FACTS['class_example']['estimates']


def study_ok(t, E, M, kw=0):
    """the sentences that the class page should have and has not"""
    d = np.array(E) - np.array(M); n = len(d); a, s = d.mean(), d.std(ddof=1); tt = r12(SS.t.ppf(.975, n - 1), 3); c, p = tt * s / np.sqrt(n), tt * s * np.sqrt(1 + 1 / n); T = ' '.join(t)
    w = ['%d people.  Bias, the average error: %s cm.  SD: %s cm' % (n, ('+' if r12(a, 2) > 0 else '') + fx(a, 2), fx(s, 2)), '95%% t-interval for the bias: %s to %s cm (t = %s)' % (sg(a - c), sg(a + c), fx(tt, 3))]
    if s > 0 and 0 in (r12(a - c, 1), r12(a + c, 1)): w.append('0 is at the edge of it: too close to call a bias.')
    else: w.append('0 is not in it: these estimates run too high.' if a - c > 0 else '0 is not in it: these estimates run too low.' if a + c < 0 else '0 is in it: these people do not show a bias.')
    if not kw: w.append('One more person: estimate %s %s %s %s cm, 95%% (the band)' % ('+' if r12(a, 2) < 0 else MINUS, fx(abs(a), 2), PM, fx(p, 1)))
    else:
        q = r12(kw - r12(a, 2), 1); w += ['less the bias: %s %s %s cm, 95%%' % (fx(q, 1), PM, fx(p, 1)), 'So from %s to %s cm' % (fx(q - r12(p, 1), 1), fx(q + r12(p, 1), 1))]
    return [x for x in w if x not in T]


h = fresh(); bad = []
if fl(G(h, 'hjKM')) != KM or max(abs(a - b) for a, b in zip(fl(G(h, 'hjKE')), KE)) > 1e-9: bad.append('data')
sets = [(KE, KM)]
for n_, s_ in ((3, 1), (4, 30), (12, .4), (50, 4), (100, 6), (12, 3), (20, 2)):
    M = [round(rng.uniform(80, 220), 1) for _ in range(n_)]; b_ = rng.choice([-3, 0, 2.5, -8]); sets.append(([round(m_ + b_ + rng.gauss(0, s_), 1) for m_ in M], M))
# the last ones: intervals that end within 0.05 of 0, and errors that are all the same
sets += [([170.0, 171, 172], [170.0, 170, 170]), ([171.5, 172.5, 173.5], [170.0, 170, 170]), ([171.45, 172.45, 173.45], [170.0, 170, 170]), ([168.5, 167.5, 166.5], [170.0, 170, 170]), ([171.0, 173, 175], [170.0, 172, 174]), ([170.0, 173, 175], [170.0, 173, 175]), ([60.0, 240, 60, 240], [240.0, 60, 240, 60])]
for E, M in sets:
    for kw in (0, 180.0):
        setg(h, 'hjKE', [float(v) for v in E]); setg(h, 'hjKM', [float(v) for v in M]); setg(h, 'hjKW', float(kw)); setg(h, 'hjKN', 'your lists D1 and D2'); h.execute('hjClassDr()')
        b_ = study_ok(last(h, 'hjClassDr'), E, M, kw); bad += [(len(E), b_)] if b_ else []
check('A11 the class study: the average, SD, t, both intervals and the sentence are SciPy\'s for the example and %d other sets, with and without a new estimate' % (len(sets) - 1), not bad, bad[:2])
h = fresh(); bad = []
for a, mg, p in ((178, 4, 100000), (150, .1, 100), (210, 40, 100000000), (130, 40, 5000), (161.3, 1.5, 1000000), (199.9, 3.3, 20000), (178.25, 3.33, 5000), (170, 3.05, 5000)):
    setg(h, 'hjFE', float(a)); setg(h, 'hjFM', float(mg)); setg(h, 'hjFP', float(p)); h.execute('hjFitDraw()'); T = ' '.join(last(h, 'hjFitDraw'))
    men, wom = [SS.norm.cdf(a + mg, u, s) - SS.norm.cdf(a - mg, u, s) for u, s in ((175.3, 7.5), (161.3, 6.9))]; k = r12(p * (men + wom) / 2, 0)
    for w in ('From %s to %s cm (%s %s %s):' % (fs(a - mg), fs(a + mg), fs(a), PM, fs(mg)), 'Men: %s%%' % fx(100 * men, 1), 'Women: %s%%' % fx(100 * wom, 1), 'Of %s adults, half of them women, %s fit' % (fx(p, 0), fx(k, 0)) + ('s.' if k == 1 else '.')):
        if w not in T: bad.append((a, mg, w))
check('A12 How many people fit: the interval, both percents and the count are SciPy\'s normal curves (8 settings)', not bad, bad[:3])
h = fresh(); h.pages.clear(); h.press(ESC); h.execute('hjOwnPg()'); T = ' '.join(last(h, 'hjOwnPg')); L = fl(G(h, 'hjOwn')); P = cam(260, 18)
a4, b4 = r12(shr(L[2], L[3], L[4], L[5]), 4), r12(shr(L[1], L[0], L[4], L[5]), 4)
ex = [8 * v for v in (see(P, -50, 330, 178)[1], see(P, -50, 330, 0)[1], see(P, 60, 600, 0)[1], see(P, 60, 600, 203.2)[1], hrow(P), vrow(P))]
check('A13 the example of Your own photo is the first camera at eight times the size, a person of 178.0 cm 330 cm away, each row rounded (%s), and the page works out '
      '%s cm, and %s cm by pixels alone' % ([int(v) for v in L[:6]], fx(203.2 * b4 / a4, 1), fx(203.2 * (L[1] - L[0]) / (L[2] - L[3]), 1)),
      [round(v) for v in ex] == [int(v) for v in L[:6]] and 'Height = 203.2 %s %s/%s = %s cm' % (TI, fx(b4, 4), fx(a4, 4), fx(203.2 * b4 / a4, 1)) in T and '177.9 ' + PM + ' ' in T
      and 'By pixels alone: 280.2 cm' in T and '(5 ft 10.0 in)' in T, ([round(v, 1) for v in ex], T[-500:]))
bad = []
for c_ in [rng.uniform(100, 250) for _ in range(300)] + [182.88, 152.4, 182.7, 213.36]:
    i_ = Decimal('%.12g' % (c_ / 2.54)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP); got = h.execute('hjFt(%r)' % c_)
    if got != '%d ft %s in' % (i_ // 12, i_ % 12): bad.append((c_, got))
check('A14 feet and inches: 304 heights, among them 182.88 cm = 6 ft 0.0 in; 12.0 in never shows', not bad, bad[:3])
bad, n = [], 0
for _ in range(60):
    q = [rng.randint(0, 1600) for _ in range(8)]
    if (q[0], q[1]) == (q[2], q[3]) or (q[4], q[5]) == (q[6], q[7]): continue
    a, b, c, d, e, f, g_, k_ = map(Fr, q); den = (c - a) * (k_ - f) - (d - b) * (g_ - e)
    if abs(den) < 2000: continue
    s = ((e - a) * (k_ - f) - (f - b) * (g_ - e)) / den; X, Y = a + s * (c - a), b + s * (d - b)
    if abs(Y) > 10 ** 6 or abs(X) > 10 ** 6: continue
    h = fresh(); h.answer([float(v) for v in q[:4]]); h.answer([float(v) for v in q[4:]]); h.choose(1); h.execute('hjMeet()'); note(h); n += 1
    if not h.chooses or h.chooses[-1].title != 'They meet at row %s' % fx(Y, 1) or h.chooses[-1].items[0] != 'No change; column %s' % fx(X, 1): bad.append((q, float(X), float(Y), h.chooses and h.chooses[-1].title))
check('A15 Meet finds the point where two lines cross, against exact fractions (%d random pairs)' % n, not bad and n > 50, bad[:2])

# ================================================================ B. behaviour
print('=== B. behaviour')
st = lambda h: (G(h, 'hjCam'), G(h, 'hjRef'), G(h, 'hjSeed'), G(h, 'hjNo'), fl(G(h, 'hjM')), fl(G(h, 'hjMv')), G(h, 'hjTrue'))
h0 = run([]); check('B1 the opening page, then the first photo with four marks to place; Esc quits', len(pages(h0, 'hjWelcome')) == 1 and '4 marks to place.  Then the height is worked out.' in last(h0, 'hjDraw')
                    and h0.res == 'PhotoGramLab: 0 photos checked; see PG_VALS' and fl(G(h0, 'PG_VALS')) == [0] * 6, h0.res)
P = cam(260, 18)
pr = lambda h: [round(see(P, G(h, 'hjPX'), G(h, 'hjPY'), G(h, 'hjTrue'))[1]), round(see(P, G(h, 'hjPX'), G(h, 'hjPY'), 0)[1])]
q = pr(h0) + [round(see(P, 60, 600, 0)[1]), round(see(P, 60, 600, 203.2)[1])]; T = G(h0, 'hjTrue')
plc = [('drag', [(60, 18 + q[0] + 9), (60, 18 + q[0])]), K(2), ('tap', 60, 18 + q[1]), K(2), ('tap', 60, 18 + q[2]), K(2), ('tap', 60, 18 + q[3])]
h = run(plc); E = G(h, 'hjE'); v = fl(G(h, 'PG_VALS'))
check('B2 a drag places the head, Mark goes to the next mark and taps place the others: %s cm for a person of %s; PG_VALS has the height, the SD and the pixel height' % (fx(E, 1), fx(T, 1)),
      [int(x) for x in G(h, 'hjM')[:4]] == q and G(h, 'hjOK') == 1 and any(t.startswith('Height: %s cm (' % fx(E, 1)) for t in last(h, 'hjDraw')) and abs(E - T) < 5 and v[:3] == [E, G(h, 'hjSH'), G(h, 'hjNv')] and v[3:] == [0, 0, 0] and not h.err, (q, G(h, 'hjM'), v))
h = run(plc[:1] + [UP, UP, DOWN, RIGHT, LEFT, LEFT, UP]); check('B3 the up and down arrows move the mark by 1 pixel, left and right go to another mark (from the head back to the door\'s top)',
      G(h, 'hjM')[0] == q[0] - 1 and G(h, 'hjAct') == 4 and G(h, 'hjM')[3] == 5, (G(h, 'hjM'), G(h, 'hjAct')))
h = run([('tap', 250, 84 + 13 * i + 4) for i in range(4)]); acts = [next(t for t in p.texts if t.x == 212 and t.hex == '#C800C8').text.split(':')[0] for p in pages(h, 'hjDraw')]
check('B4 a tap on a mark\'s line at the right picks it: %s' % acts, acts[1:5] == ['Head', 'Feet', 'Door foot', 'Door top'], acts)
h = run(plc + [K(3)]); t = last(h, 'hjDraw'); v = fl(G(h, 'PG_VALS'))
check('B5 Check shows the real height and the error; PG_VALS counts the photo; the returned line: "%s"' % h.res,
      'Yours %s, real height %s cm: error %s cm' % (fx(E, 1), fx(T, 1), sg(E - T)) in t and v[3] == 1 and abs(v[4] - (E - T)) < 1e-9 and v[5] == 0
      and h.res == 'PhotoGramLab: 1 photo checked, average error %s cm; see PG_VALS' % sg(E - T), (t, v))
h = run(plc + [K(3), UP, K(3)]); nt = [x for p in pages(h, 'hjDraw') for x in tx(p) if x.startswith('This photo is checked')]
check('B6 in a checked photo an arrow and Check change nothing and a note says to tap New', len(nt) == 2 and [int(x) for x in G(h, 'hjM')[:4]] == q and len(G(h, 'hjLE')) == 1, nt)
nt = [[x for p in pages(run(a), 'hjDraw') for x in tx(p) if x.startswith('Place the marks first')] for a in ([K(3)], [K(4)], [ENTER, ('pick', 2)], plc[:3] + [K(4)])]
check('B7 Check, Math and Margin of error before the marks are placed: a note says how many are left', [x[0] if x else '' for x in nt] == ['Place the marks first: 4 still to place.'] * 3 + ['Place the marks first: 2 still to place.'], nt)
h = run(plc + [K(3), K(1)]); mv = fl(G(h, 'hjMv')); check('B8 New: another person, the door\'s marks stay and the head and feet wait for theirs', G(h, 'hjNo') == 2 and mv[:4] == [0, 0, 1, 1] and [int(x) for x in G(h, 'hjM')[2:4]] == q[2:] and G(h, 'hjSt') == 1)
bad = []
for nm, ev, f in (('head down past the feet', [('drag', [(60, 30), (60, 177)])], lambda M: M[0] == 153), ('feet up past the horizon', [K(2), ('drag', [(60, 150), (60, 18)])], lambda M: M[1] == 30),
                  ('door foot above the horizon', [K(2), K(2), ('drag', [(60, 150), (60, 20)])], lambda M: M[2] == 30), ('door top below the door foot', [K(2), K(2), K(2), ('drag', [(60, 30), (60, 177)])], lambda M: M[3] == 151)):
    h = run(ev); nn = [x for p in pages(h, 'hjDraw') for x in tx(p) if x.startswith('No farther')]
    if not (f(G(h, 'hjM')) and nn and not h.err): bad.append((nm, G(h, 'hjM'), nn))
h = run([UP] * 6); bad += [] if G(h, 'hjM')[0] == 0 else [G(h, 'hjM')]
check('B9 marks stop before an impossible place (a top 5 rows above its foot, a foot 5 rows below the horizon, the photo\'s edges), and a note says why', not bad, bad)
TILE = [ENTER, ('pick', 8), ('pick', 5)]
h = run(TILE); Pq = pr(h); tl, tr = round(see(P, -121.92, 356.16, 0)[0]), round(see(P, 121.92, 356.16, 0)[0])
h = run(TILE + [('tap', 60, 18 + Pq[0]), K(2), ('tap', 60, 18 + Pq[1]), K(2), ('tap', 4 + tl, 150), K(2), ('tap', 4 + tr, 150), LEFT, RIGHT, RIGHT, K(4), ENTER, K(3)]); T2 = G(h, 'hjTrue')
check('B10 the tiles as the reference: columns are marked by taps, moved by the left and right arrows, and the height is %s for a person of %s' % (fx(G(h, 'hjE'), 1), fx(T2, 1)),
      G(h, 'hjRef') == 2 and [int(x) for x in G(h, 'hjM')[4:6]] == [tl, tr + 1] and abs(G(h, 'hjE') - T2) < 7 and any('243.84' in x for x in last(h, 'hjPgEnd')) and not h.err, (G(h, 'hjM'), tl, tr, h.err))
h = run(TILE + [K(2), K(2), ('drag', [(10, 100), (207, 100)]), UP, DOWN, DOWN, ('drag', [(200, 100), (5, 100)])]); check('B11 the tile marks keep 10 columns between them; up and down go to another mark', G(h, 'hjM')[5] - G(h, 'hjM')[4] == 10 and not h.err, G(h, 'hjM'))
bad = []
for i, w in ((1, (1, 1)), (2, (2, 1)), (3, (3, 1)), (4, (1, 1)), (5, (1, 2))):
    h = run([ENTER, ('pick', 8), ('pick', i)])
    if (G(h, 'hjCam'), G(h, 'hjRef')) != w or G(h, 'hjNo') != 1 or not any('A new set of photos: place all four marks.' in tx(p) for p in pages(h, 'hjDraw')): bad.append(i)
check('B12 Settings: three cameras and two references, each with a new set of photos and a note', not bad, bad)


def trio(sd, s0):
    h = fresh(seed=sd); setg(h, 'hjSeed', float(s0)); h.execute('hjSet0()'); o = []
    for i in range(5):
        o.append((G(h, 'hjTrue'), G(h, 'hjPX'), G(h, 'hjPY')))
        if sd == 2: h.execute('hjSrcRun()')
        h.execute('hjNew()')
    return o


a, b, c = trio(1, 321), trio(2, 321), trio(1, 322); h = run([ENTER, ('pick', 8), ('pick', 6), ('form', [321])])
check('B13 the seed: 321 gives the same five people whatever is done between the photos, 322 gives others, 0 gives new ones, and the form sets it', a == b and a != c and len(set(a)) == 5 and G(h, 'hjSeed') == 321 and (G(h, 'hjTrue'), G(h, 'hjPX'), G(h, 'hjPY')) == a[0] and trio(1, 0) != trio(3, 0), (a, b))


def refuse(nm, pre, good, cases, state):
    """one field at a time out of range: one box with the field's range that says nothing was changed, and the state as before"""
    b_ = []; base = state(run(list(pre) + [('form', CANCEL)]))
    for i, vals, words in cases:
        for v_ in vals:
            f = list(good); f[i] = v_; h = run(list(pre) + [('form', f)]); b = boxes(h)
            if not (len(b) == 1 and all(w in b[0] for w in words) and 'othing was changed' in b[0] and state(h) == base and not h.err): b_.append((nm, i, v_, b, h.err))
    return b_


bad = refuse('seed', [ENTER, ('pick', 8), ('pick', 6)], [5], [(0, (-1, 10000, 2.5, 1e6), ('whole number from 0 to 9,999',))], st)
SETSD = plc + [ENTER, ('pick', 2), K(2)]; sdst = lambda h: fl(G(h, 'hjSD'))
h = run(SETSD + [('form', CANCEL)]); lims = [float(re.search(r'to ([\d,.]+\d)[,;]', x).group(1).replace(',', '')) for x in h.inputs[-1].helps]
wl = [min(q[1] - q[0], q[2] - q[3]) / 10, (min(q[1], q[2]) - 24.8) / 10, (603.2 - max(q[1], q[2])) / 10, 20.3]
bad += refuse('SDs', SETSD, [.5, .5, 30, .5], [(i, (-.1, lims[i] + .1, 1e6), ('SD of ' + ['a mark', 'the horizon', 'the meeting row', "the reference's size"][i], 'from 0 to ')) for i in range(4)], sdst)
h = run(SETSD + [('form', [0, 0, 0, 0])]); bad += [] if 'must be above 0' in boxes(h)[-1] and sdst(h) == [.5, .5, 30, .5] else ['all 0']
h = run(SETSD + [('form', lims)]); bad += [] if sdst(h) == lims and not h.msgboxes else ['largest', lims, sdst(h)]
check('B14 refusals: the seed; the four SDs, whose upper limits are a tenth of the length that each one blurs (%s); all four 0; the largest allowed are taken' % lims,
      not bad and all(abs(int(10 * a + 1e-9) / 10 - b) < 1e-9 for a, b in zip(wl, lims)), (bad[:3], wl, lims))
MRG = plc + [ENTER, ('pick', 2)]
h = run(MRG + [K(5), ESC, K(1), K(1), K(6), ESC]); pm = pages(h, 'hjMany')
check('B15 Margin of error: Help opens its page 4, Many measures 500 times, Again does it once more, Back goes back', len(pm) == 2 and all(any('measured 500 times' in x for x in tx(p)) for p in pm) and tx(pm[0]) != tx(pm[1])
      and any('help 4/14' in x for p in pages(h, 'hjPgEnd') for x in tx(p)) and not h.err, (len(pm), [tx(p)[0] for p in pm], h.err))
h = run(MRG + [K(1), ('any', ESC)]); pm = pages(h, 'hjMany'); check('B16 Esc stops the 500 repeats, and the page says how many were done', any('Stopped by Esc after' in x for p in pm for x in tx(p)) and not h.err, [tx(p)[:1] for p in pm])
SR = [ENTER, ('pick', 3)]
h = run(SR + [('tap', 100, 27 + 15 * i) for i in range(5)] + [K(1), 42, 43, 44, 37, 38, K(3), K(5), ESC, K(6)]); sp = pages(h, 'hjSrcDraw')
check('B17 Sources of error: taps and the keys 1 to 5 switch the five sources, Again makes 40 new photos, All off switches all off, Help opens page 5', len(sp) >= 13 and fl(G(h, 'hjOn')) == [0] * 5 and any('Only the random errors' in x for p in sp for x in tx(p))
      and any('help 5/14' in x for p in pages(h, 'hjPgEnd') for x in tx(p)) and not h.err, (len(sp), h.err))
amst = lambda h: fl(G(h, 'hjAm'))
bad = refuse('sizes', SR + [K(2)], [3, 4, 2, 10, 4], [(i, (-1, u + 1, 1e6), ('from 0 to %d,' % u,)) for i, u in enumerate((15, 30, 20, 50, 15))], amst)
h = run(SR + [K(2), ('form', [15, 30, 20, 50, 15])]); bad += [] if amst(h) == [15, 30, 20, 50, 15] and not h.err else ['largest']
check('B18 the sizes of the sources: Cancel, 15 refusals with the range, and the largest sizes taken', not bad, bad[:3])
CL = [ENTER, ('pick', 4)]; D = {'D1': [161.0, 172, 181.5, 168], 'D2': [160.0, 171, 178, 169], 'C1': [150.0, 160, 170], 'C2': [151.0, 161, 169]}; bad = []
for pick, app, a, b in ((3, D, 'D1', 'D2'), (4, D, 'C1', 'C2')):
    h = run(CL + [K(1), ('pick', pick)], app=app); bad += study_ok(last(h, 'hjClassDr'), D[a], D[b]) + ([] if 'your lists %s and %s' % (a, b) in ' '.join(last(h, 'hjClassDr')) else ['name'])
for nm, pick, app, w in (('empty', 3, None, 'is empty'), ('one empty', 3, {'D1': [], 'D2': [160.0]}, 'is empty'), ('unequal', 3, {'D1': [160.0] * 4, 'D2': [160.0] * 3}, 'D1 has 4 numbers and D2 has 3'), ('two', 4, {'C1': [160.0] * 2, 'C2': [160.0] * 2}, '3 to 100 people; these hold 2'),
                         ('101', 3, {'D1': [160.0] * 101, 'D2': [160.0] * 101}, 'these hold 101'), ('49', 3, {'D1': [49.0, 160, 170], 'D2': [160.0] * 3}, 'from 50 to 250'), ('251', 3, {'D1': [160.0] * 3, 'D2': [160.0, 160, 251]}, 'from 50 to 250'),
                         ('a word', 3, {'D1': [160.0, 'a', 170], 'D2': [160.0] * 3}, 'must be a number'), ('no photos', 2, None, 'At least 3 checked photos')):
    h = run(CL + [K(1), ('pick', pick)], app=app)
    if not (len(h.msgboxes) == 1 and w in boxes(h)[0] and 'a made-up class of 12' in ' '.join(last(h, 'hjClassDr')) and not h.err): bad.append((nm, boxes(h), h.err))
h = run(CL + [K(1), ('pick', 3)], app={'D1': [160.0] * 100, 'D2': [159.0 + i % 3 for i in range(100)]}); bad += [] if '100 people.' in ' '.join(last(h, 'hjClassDr')) else ['100']
check('B19 Class study: the lists D1/D2 and C1/C2 are read and worked out; an empty list, unequal lists, 2 and 101 people, 49 and 251 cm, a word and too few photos are refused with the reason', not bad, bad[:3])
bad = refuse('new estimate', CL + [K(2)], [180], [(0, (49, 251, 0, -5, 1e6), ('from 50 to 250 cm',))], lambda h: (G(h, 'hjKW'),))
h = run(CL + [K(2), ('form', [181.25]), K(1), ('pick', 0), K(5), ESC, K(1), ('pick', 1)]); t = [' '.join(tx(p)) for p in pages(h, 'hjClassDr')]
check('B20 New: a new estimate is worked out with the bias and the margin (181.25), Esc in the menu of data keeps it, the refusals name 50 to 250', not bad and 'Estimate 181.25, less the bias: ' in t[1] and 'Estimate 181.25' in t[2] and G(h, 'hjKW') == 0 and not h.err, (bad[:2], t[1][-300:]))
h = fresh(seed=4)
for _ in range(103):
    place(h, 1, 1); h.execute('hjCheck()'); nt = G(h, 'hjNote'); h.execute('hjNew()')
h.execute('hjVals()'); d_ = np.array(fl(G(h, 'hjLE'))) - np.array(fl(G(h, 'hjLM'))); v = fl(G(h, 'PG_VALS')); h.choose(2); h.execute('hjClassDt()'); h.execute('hjClassDr()'); note(h)
check('B21 103 photos checked: the list keeps the first 100 and a note says so; PG_VALS\' average %.3f and SD %.3f are NumPy\'s; the class page takes them' % (v[4], v[5]),
      len(d_) == 100 and 'keeps the first 100' in nt and abs(v[4] - d_.mean()) < 1e-9 and abs(v[5] - d_.std(ddof=1)) < 1e-9 and not study_ok(last(h, 'hjClassDr'), fl(G(h, 'hjLE')), fl(G(h, 'hjLM'))), nt)
FT = [ENTER, ('pick', 5)]; fst = lambda h: (G(h, 'hjFE'), G(h, 'hjFM'), G(h, 'hjFP'))
bad = refuse('fit', FT + [K(1)], [178, 4, 100000], [(0, (129, 211, -5, 0), ('from 130 to 210',)), (1, (0, 41, -1, .05), ('from 0.1 to 40',)), (2, (99, 100000001, 1000.5, -5), ('whole number from 100 to 100,000,000',))], fst)
h = run(FT + [K(1), ('form', [210, 40, 100000000]), K(2), K(5), ESC, K(6)]); bad += [] if fst(h) == (210, 40, 100000000) and any('The photo has no height yet.' in tx(p) for p in pages(h, 'hjFitDraw')) else [fst(h)]
h = run(plc + FT + [K(2)]); bad += [] if fst(h)[:2] == (G(h, 'hjE'), h.execute('hjMg()')) else [fst(h)]
check('B22 How many people fit: Cancel, 12 refusals with the range, the ends taken, Photo takes the height of the photo in sight or says that there is none', not bad, bad[:3])
OW = [ENTER, ('pick', 6)]; ost = lambda h: fl(G(h, 'hjOwn')) + fl(G(h, 'hjOS'))
def own(f1, f2): return run(OW + [K(1), ('form', f1), ('form', f2)])
g1, g2 = [198, 4826, 203.2], [769, 336, 1141, 544]; base = ost(h0); bad = []
for f1, f2, w in (([198, 4826, 9], g2, 'from 10 to 1,000 cm'), ([198, 4826, 1001], g2, 'from 10 to 1,000 cm'), ([760, 4826, 200], g2, 'horizon must be 10 rows'), ([198, 1000, 200], g2, 'uprights must meet'), ([198, 250, 200], g2, 'uprights must meet'),
                  (g1, [336, 769, 1141, 544], "reference's top must be"), (g1, [769, 760, 1141, 544], "reference's top must be"), ([0, 0, 1000], [1000000, 999980, 1000000, 0], 'above 100 m'), ([0, 0, 10], [1000000, 0, 1000000, 999980], 'below 1 cm'), ([0, 0, 1000], [1000000, 950000, 1000000, 0], 'above 100 m'), (g1, [769, 336, 544, 1141], 'head must be'), ([198, 2e6, 200], g2, 'Every row must be'), ([-2e6, 4826, 200], g2, 'Every row must be')):
    h = own(f1, f2)
    if not (len(h.msgboxes) == 1 and w in boxes(h)[0] and 'Nothing was changed' in boxes(h)[0] and ost(h) == base and not h.err): bad.append((f1, f2, boxes(h), h.err))
for ev in ([('form', CANCEL)], [('form', g1), ('form', CANCEL)]):
    h = run(OW + [K(1)] + ev)
    if ost(h) != base or h.msgboxes: bad.append('cancel')
check('B23 Your own photo: Cancel in either form, and 13 impossible photos refused with the reason, leave everything as it was', not bad, bad[:3])
bad = []; n = 0
for _ in range(60):
    hc, dg = rng.uniform(120, 400), rng.choice([0.0, rng.uniform(5, 28), rng.uniform(5, 28), -rng.uniform(5, 12)]); C_ = cam(hc, dg); Y, Yd = rng.uniform(300, 600), rng.uniform(300, 650); Hp, Hd = rng.uniform(150, 200), round(rng.uniform(80, 220), 1)
    R_ = [round(8 * v, 1) for v in (hrow(C_), vrow(C_), see(C_, 90, Yd, 0)[1], see(C_, 90, Yd, Hd)[1], see(C_, -50, Y, 0)[1], see(C_, -50, Y, Hp)[1])]
    if min(R_[2], R_[4]) - R_[0] < 100 or min(R_[2] - R_[3], R_[4] - R_[5]) < 60: continue
    h = own([R_[0], R_[1], Hd], R_[2:]); got = re.search(r'/([\d.]+) = ([\d,.]+) cm', ' '.join(last(h, 'hjOwnPg'))); n += 1
    if not got or abs(float(got.group(2).replace(',', '')) - Hp) > 0.6 or h.err: bad.append((hc, dg, Hp, R_, got and got.group(0), boxes(h)))
check('B24 %d photos of random cameras, level, looking down and looking up, eight times the size: the page gives the real height within 0.6 cm from rows rounded to 0.1' % n, not bad and n >= 25, bad[:2])
h = own([198, 4826, 203.2], [230, 210, 1141, 544]); check('B25 rows close together lower the SDs that no longer fit, and a box says so', len(h.msgboxes) == 1 and 'were lowered' in boxes(h)[0] and G(h, 'hjOS')[0] == 2 and not h.err, (boxes(h), G(h, 'hjOS')))
bad = []; MT = OW + [K(2)]; A1, A2 = [0, 1000, 400, 600], [1600, 1000, 1200, 600]
for f1, f2, pk, w, chg in ((A1, A2, 2, None, None), (A1, [1600, 1000, 1000, 400], 0, None, None), (A1, [1600, 1000, 1000, 400], 1, None, None), ([0, 900, 600, 300], [1600, 900, 1000, 300], 2, None, 4), ([700, 100, 710, 1000], [900, 100, 890, 1000], 3, None, 5),
                           ([0, 0, 100, 100], [50, 0, 150, 100], None, 'parallel', None), ([5, 5, 5, 5], [1, 2, 3, 4], None, 'must be different', None), ([0, 0, 1, 2e6], [1, 2, 3, 4], None, 'Every column and row', None),
                           ([0, 700, 100, 710], [1600, 700, 1500, 710], 2, 'horizon must be', None), ([0, 0, 500, 500], [1000, 0, 500, 500], 3, 'uprights must meet', None), ([0, 0, 100, 900000], [1000, 0, 990, 900000], None, 'so far away', None)):
    h = run(MT + [('form', f1), ('form', f2)] + ([('pick', pk)] if pk is not None else [])); o = ost(h); moved = [i for i in range(len(o)) if o[i] != base[i]]
    if h.err or (w and not (len(h.msgboxes) == 1 and w in boxes(h)[0] and not moved)) or (chg is not None and moved != [chg]) or (w is None and chg is None and pk in (0, 1) and moved): bad.append((f1, f2, pk, boxes(h), [c_.title for c_ in h.chooses], moved, h.err))
for ev in ([('form', CANCEL)], [('form', A1), ('form', CANCEL)]):
    h = run(MT + ev); bad += [] if ost(h) == base else ['cancel']
check('B26 Meet: the point becomes the horizon\'s or the uprights\' row, or changes nothing; parallel lines, one point twice, a row too far away and rows that do not fit are refused; Cancel in either form', not bad, bad[:3])
h = run(OW + [K(3), ('form', [5, 6, 200, 1]), K(4), K(6), K(5), ESC, K(6)]); check('B27 Your own photo: SDs, Many, Help (page 8) and Back', fl(G(h, 'hjOS')) == [5, 6, 200, 1] and len(pages(h, 'hjMany')) == 1 and any('help 8/14' in x for p in pages(h, 'hjPgEnd') for x in tx(p)) and not h.err, h.err)
okh, ttl = True, []
for stop in range(1, 15):
    h = run([K(5)] + [RIGHT] * (stop - 1) + [ESC if stop < 14 else ENTER]); ttl = [x for p in pages(h, 'hjPgEnd') for x in tx(p) if x.startswith('PhotoGramLab help')]; okh = okh and len(ttl) == stop and len(pages(h, 'hjDraw')) == 2
check('B28 the 14 help pages in order, each left by Esc for the main page: %s' % [x.split(': ')[1] for x in ttl], okh and len(ttl) == 14, ttl)
h = run([ENTER, ('pick', 0), ENTER, ('pick', 8), ('pick', 0), ENTER, ('pick', 8), ('pick', 7)]); check('B29 the menu: Esc closes it, Settings and Quit opens the settings, whose last item ends the program', len(h.chooses) == 5 and h.chooses[2].items[-1] == 'Quit PhotoGramLab' and h.res and len(h.chooses[0].items) == 8 and not h.err)
h = run(plc + [('tap', 230, 200), ('tap', 300, 60), 14, 50, 20]); check('B30 taps outside the photo and the lines, and keys without a use, change nothing', [int(x) for x in G(h, 'hjM')[:4]] == q and not h.err)
h = Harness(PROG, idle_key=ESC, home_minus=True, seed=1, angle='deg'); h.execute('hjInit()'); a = (G(h, 'hjHzE'), G(h, 'hjVuE'), G(h, 'hjDT')); h = fresh()
check('B31 the scene is the same when the calculator is set to degrees', a == (G(h, 'hjHzE'), G(h, 'hjVuE'), G(h, 'hjDT')))
# many repeats with an SD that no longer fits the marks
h = fresh(); place(h, 1, 1); setg(h, 'hjSD', [50.0, .5, 30, .5]); h.execute('hjMany(hjIn(),hjRef,hjSD)'); note(h)
ok = len(h.msgboxes) == 1 and 'more than a tenth' in boxes(h)[0] and not pages(h, 'hjMany'); bad = []
for ev in (plc + [ENTER, ('pick', 2), K(2), ('form', [.001, 0, 0, 0]), K(1), K(6)], OW + [K(1), ('form', [600, 0, 203.2]), ('form', [1000, 500, 1100, 700]), K(3), ('form', [0, 0, 300, 0]), K(4), K(6)]):
    h = run(ev)
    if h.err or len(h.msgboxes) != 1 or 'below 0.1 cm' not in boxes(h)[0] or pages(h, 'hjMany'): bad.append((boxes(h), h.err))
check('B32 Many refuses an SD that is more than a tenth of its length, and SDs that move the height by less than 0.1 cm (a mark\'s SD of 0.001, or only the uprights\' SD when they are parallel)', ok and not bad, bad)

# ---- the pages at their widest numbers, for part D ----
hw = fresh()
for c in (1, 2, 3):
    for ref in (1, 2):
        setg(hw, 'hjRef', float(ref)); hw.execute('hjCamera(%d)' % c); hw.execute('hjSet0()'); place(hw, c, ref); setg(hw, 'hjNo', 9999.0); setg(hw, 'hjLE', [200.0] * 100); setg(hw, 'hjLM', [150.0] * 100)
        for a in (1, 2, 3, 4): setg(hw, 'hjAct', float(a)); hw.execute('hjDraw()')
        hw.press(ESC); hw.execute('hjMath()'); hw.press(ESC); hw.execute('hjMargin()'); setg(hw, 'hjSt', 2.0); hw.execute('hjDraw()')
M_ = fl(G(hw, 'hjM')); setg(hw, 'hjRef', 1.0); hw.execute('hjCamera(1)'); setg(hw, 'hjMv', [1.0] * 6)
for M in ([0, 159, 159, 154], [0, 159, 30, 25], [100, 159, 30, 0], [154, 159, 159, 0]):      # impossible photos that a student can still mark
    for s in (1.0, 2.0):
        setg(hw, 'hjSt', s); setg(hw, 'hjM', [float(v) for v in M] + M_[4:]); hw.execute('hjCalc()'); hw.execute('hjDraw()'); hw.press(ESC); hw.execute('hjMath()'); hw.press(ESC); hw.execute('hjMargin()')
setg(hw, 'hjAm', [15.0, 30, 20, 50, 15]); setg(hw, 'hjOn', [1.0] * 5); setg(hw, 'hjEr', [-120.0 + 6 * i for i in range(40)]); hw.execute('hjSrcDraw()')
for L, s4 in (([-1000000, 1000000, 1000000, 800000, -1000000, 0, 1000], [20000, 200000, 1000, 100]), ([-999999.99, 999999.99, 999999.99, -999999.99, -999999.99, 0, 999.99], [99999.99, 99999.99, 0, 99.99]), ([100000, 900000, 900000, 100000, 50000, 1000000, 1000], [9999.99, 9999.99, 9999.99, 100]), ([10, 1000000, 500010, 400000, 0, 0, 1000], [1, 1, 1, 1])):
    setg(hw, 'hjOwn', [float(v) for v in L]); setg(hw, 'hjOS', [float(v) for v in s4]); setg(hw, 'hjOwX', 0.0); hw.press(ESC); hw.execute('hjOwnPg()')
note(hw); wide = [x for p in hw.pages for x in tx(p) if x.startswith('Height') and ',' in x]
check('B33 the pages at their widest numbers were drawn, among them "%s"' % (wide[0] if wide else ''), len(wide) >= 1)

# ================================================================ M. the scene map
print('=== M. the scene map')
F2 = json.load(open(os.path.join(HERE, 'round132', 'source_facts.json'), encoding='utf-8')); OS = F2['osac_2023_n_0003']
MP = [ENTER, ('pick', 7)]; MORE = lambda n: [K(4), ('pick', n)]
RAD = np.pi / 180
state = lambda h: (G(h, 'hjZL'), fl(G(h, 'hjZM')), fl(G(h, 'hjZU')), fl(G(h, 'hjZV')), list(G(h, 'hjZN')), fl(G(h, 'hjZS')))


def scene(h, L_, M, U, V, S_=(1, 2), act=1, own=False):
    for k_, v_ in (('hjZL', float(L_)), ('hjZM', fl(M)), ('hjZU', fl(U)), ('hjZV', fl(V)), ('hjZN', [''] * len(M)), ('hjZS', fl(S_)), ('hjZI', float(act)), ('hjZE', 0.0 if own else 1.0)): setg(h, k_, v_)
    h.execute('hjMpFit()'); h.execute('hjMpCalc()')


def circles(a, b, L_):
    """where the circle of radius a around (0, 0) meets the circle of radius b around (L, 0): the line from A to B turned by the angle of the law of cosines"""
    c = (a * a + L_ * L_ - b * b) / (2 * a * L_)
    if not -1 < c < 1: return None
    z = a * np.exp(1j * np.arccos(c)); return z.real, z.imag


def place2(m, u, v, L_, lean=0.0):
    if m == 1: return u + v * np.sin(np.arctan(lean)), v * np.cos(np.arctan(lean))
    return circles(u, v, L_)


def shown2(m, u, v, L_):
    """the place by the rounded steps of the page Math"""
    if m == 1: return r12(u, 1), r12(v, 1), u
    x = r12((u * u - v * v + L_ * L_) / (2 * L_), 2); return r12(x, 1), r12(np.sqrt(u * u - x * x), 1), x


def jac(m, u, v, L_, S_):
    """SD times derivative of (along, off) for each reading, from formulas worked out on paper"""
    if m == 1: return np.array([[S_[0], 0], [0, S_[0]], [v * S_[1] * RAD, 0]])
    x, y = circles(u, v, L_); dx = [u / L_, -v / L_, 0.5 - (u * u - v * v) / (2 * L_ * L_)]
    return np.array([[S_[0] * dx[0], S_[0] * (u - x * dx[0]) / y], [S_[0] * dx[1], -S_[0] * x * dx[1] / y], [S_[0] * dx[2], -S_[0] * x * dx[2] / y]])


h = fresh(); inch = 2.54
b_, t_ = OS['baseline'], OS['triangulation']; r1 = h.execute('hjMpAt(1,%r,%r,1000,0)' % (b_['along_in'] * inch, b_['off_in'] * inch)); q3 = [r12(t_[k_] * inch, 1) for k_ in ('from_a_in', 'from_b_in', 'a_to_b_in')]
r2 = h.execute('hjMpPl(2,%r,%r,%r)' % tuple(q3)); w2 = circles(*[float(t_[k_]) for k_ in ('from_a_in', 'from_b_in', 'a_to_b_in')])
check('M1 the two worked figures of the OSAC standard: the baseline point %s; the triangulated one, typed in cm, falls %.1f cm along and %.1f cm off, which is %.1f and %.1f inches' % (b_['as_printed'], r2[0], r2[1], r2[0] / inch, r2[1] / inch),
      abs(r1[0] / inch - 372) < 1e-9 and abs(r1[1] / inch - 119) < 1e-9 and abs(r2[0] / inch - w2[0]) < .06 and abs(r2[1] / inch - w2[1]) < .06, (fl(r1), fl(r2), w2))
bad = []; n = 0
for _ in range(500):
    L_ = round(rng.uniform(100, 10000), 1); m = rng.choice([1, 2])
    if m == 1: u, v = round(rng.uniform(0, L_), 1), round(rng.uniform(0, 10000), 1)
    else: u, v = round(rng.uniform(1, min(10000, 2 * L_)), 1), round(rng.uniform(1, min(10000, 2 * L_)), 1)
    w = place2(m, u, v, L_); g = fl(h.execute('hjMpAt(%d,%r,%r,%r,0)' % (m, u, v, L_))); msg = h.execute('hjMpBad(%d,%r,%r,%r)' % (m, u, v, L_))
    if w is None: bad += [] if msg.startswith('These two tapes cannot meet') and g[1] == -1 else [(m, u, v, L_, msg)]; continue
    n += 1
    if m == 2 and w[1] < 5: continue
    s_ = shown2(m, u, v, L_); p_ = fl(h.execute('hjMpPl(%d,%r,%r,%r)' % (m, u, v, L_)))
    if msg or np.hypot(g[0] - w[0], g[1] - w[1]) > 1e-6 or np.abs(np.array(p_) - np.array(s_)).max() > 1e-9 or (w[1] > .2 * L_ and np.hypot(p_[0] - w[0], p_[1] - w[1]) > .2): bad.append((m, u, v, L_, g, w, p_, s_))
check('M2 the place from two readings, against where two circles meet and against the page\'s rounded steps (%d places that exist, %d pairs of tapes that cannot meet)' % (n, 500 - n), not bad and n > 250, bad[:2])
lean = max(np.hypot(*(np.array(fl(h.execute('hjMpAt(1,%r,%r,500,%r)' % (u, v, t)))) - np.array(place2(1, u, v, 500, t)))) for u, v, t in ((100, 200, .03), (0, 900, -.2), (400, 10, .5)))
check('M3 a right angle that leans moves the marker along a circle around the foot of the second tape', lean < 1e-9, lean)
bad = []; cases = []; rg = np.random.default_rng(132)
while len(cases) < 600:
    L_ = round(10 ** rng.uniform(2, 4), 1); m = rng.choice([1, 2]); S_ = (rng.choice([.1, .5, 1, 1, 2, 5, 10]), rng.choice([.1, .5, 1, 2, 2, 5, 10])); y = L_ * 10 ** rng.uniform(-2.3, .3); x = L_ * (rng.uniform(0, 1) if m == 1 else rng.uniform(-.5, 1.5))
    if len(cases) >= 400: L_ = round(10 ** rng.uniform(2, 3.3), 1); y = min(9900, L_ * 10 ** rng.uniform(.3, 2)); x = L_ * rng.uniform(0, 1) if m == 1 else max(-9000, min(9000, L_ * rng.uniform(-8, 9)))      # far off, and to a side: a long, thin ellipse
    u, v = (round(x, 1), round(min(y, 10000), 1)) if m == 1 else (round(float(np.hypot(x, y)), 1), round(float(np.hypot(L_ - x, y)), 1))
    if h.execute('hjMpBad(%d,%r,%r,%r)' % (m, u, v, L_)): continue
    scene(h, L_, [m], [u], [v], S_); c_ = fl(G(h, 'hjZC'))
    if G(h, 'hjZQ') == 1: cases.append(None); continue
    J = jac(m, u, v, L_, S_); V_ = J.T @ J; d_ = np.array(fl(G(h, 'hjZD'))).reshape(3, 2)
    if np.abs(d_ - J).max() > .0051 + 2e-3 * np.abs(J).max() or abs(c_[0] - r12(np.sqrt((d_[:, 0] ** 2).sum()), 2)) > 1e-9 or abs(c_[1] - r12(np.sqrt((d_[:, 1] ** 2).sum()), 2)) > 1e-9 or np.abs(np.array([c_[2], c_[3], c_[4]]) - [V_[0, 0], V_[1, 1], V_[0, 1]]).max() > 5e-3 * V_.max(): bad.append((m, u, v, L_, S_, c_, V_))
    e = rg.standard_normal((4, 200000)); A_ = u + S_[0] * e[0]; B_ = v + S_[0] * e[1]
    if m == 1: X = A_ + B_ * np.sin(np.arctan(S_[1] * RAD * e[3])); Y = B_ * np.cos(np.arctan(S_[1] * RAD * e[3]))
    else: LL = L_ + S_[0] * e[2]; X = (A_ ** 2 - B_ ** 2 + LL ** 2) / (2 * LL); Y = np.where(A_ ** 2 > X ** 2, np.sqrt(np.maximum(A_ ** 2 - X ** 2, 0)), -1e9)
    w = place2(m, u, v, L_); D = np.vstack([X - w[0], Y - w[1]]); VI = np.linalg.inv([[c_[2], c_[4]], [c_[4], c_[3]]])
    cases.append((100 * ((D * (VI @ D)).sum(0) <= SS.chi2.ppf(.95, 2)).mean(), 100 * (abs(D[0]) <= 1.96 * np.sqrt(c_[2])).mean(), 100 * (abs(D[1]) <= 1.96 * np.sqrt(c_[3])).mean(), m, u, v, L_, S_))
ell = [z_ for z_ in cases if z_]; e1, e2 = min(z_[0] for z_ in ell), max(z_[0] for z_ in ell)
check('M4 the table of the page Math against derivatives worked out on paper, and the matrix behind the ellipse (%d random markers)' % len(ell), not bad and len(ell) > 150, bad[:2])
check('M5 200,000 repeats of each: the ellipse holds the right place %.1f%% to %.1f%% of the time (average %.1f%%), the two single margins %.1f%% to %.1f%%; at %d more of the 600 the program gives no margin; the last 200 are 2 to 100 times as far off as A is from B'
      % (e1, e2, np.mean([z_[0] for z_ in ell]), min(min(z_[1:3]) for z_ in ell), max(max(z_[1:3]) for z_ in ell), len(cases) - len(ell)),
      92 <= e1 and e2 <= 96 and min(min(z_[1:3]) for z_ in ell) > 91.5 and max(max(z_[1:3]) for z_ in ell) < 97.5, sorted(ell)[:2])
check('M6 the 95%% point for two numbers at once is %.8f SDs, as in the ellipse and in JCGM 102 (2.45); the 500 repeats use its square, %.8f' % (np.sqrt(SS.chi2.ppf(.95, 2)), SS.chi2.ppf(.95, 2)),
      '2.44774683' in SRC and '5.99146454711' in SRC and abs(np.sqrt(SS.chi2.ppf(.95, 2)) - 2.44774683) < 1e-8 and abs(SS.chi2.ppf(.95, 2) - 5.99146454711) < 1e-10 and round(2.44774683, 2) == F2['jcgm_102_2011']['k_two'])
bad = []
for an in ('rad', 'deg'):
    h = Harness(PROG, idle_key=ESC, home_minus=True, seed=1, angle=an); h.execute('hjInit()')
    for u, v in ((319, 376), (530, 318), (300, 210), (1000, 600)):
        g = h.execute('hjMpX(%d,%d)' % (u, v)); w = np.degrees(np.arccos((u * u + v * v - 250000) / (2 * u * v))); w = r12(min(w, 180 - w), 0); bad += [] if g == w else [(an, u, v, g, w)]
setg(h, 'hjZL', 100.0); dg = [h.execute('hjMpDg(%d,%d)' % z_) for z_ in ((4000, 4000), (2000, 2000), (60, 80))]; bad += [] if dg == ['1 degree', '3 degrees', '90 degrees'] else [dg]
check('M7 the angle at which two tapes cross, in radians and in degrees, and its words (1 degree, 3 degrees)', not bad, bad)


# ---- the drawing: the ellipse, the scale, the grid ----
def seglist(h, colour): return [[float(x) for x in s_.args[:4]] for s_ in h.screens[-1].shapes if s_.cmd == 'LINE_P' and s_.args[-1] == G(h, colour)]


bad = []; h = fresh(); LM = 0
for m, u, v, S_ in ((1, 250, 300, (1, 2)), (1, 250, 60, (1, 2)), (2, 319, 376, (1, 2)), (2, 530, 318, (3, 2)), (2, 900, 700, (1, 2)), (1, 100, 100, (5, .5))):
    scene(h, 500, [m], [u], [v], S_); h.press(ESC); h.execute('hjMpDraw()'); box = [s_ for s_ in seglist(h, 'hjMAG') if min(s_[0], s_[2]) > 211][:24]; c_ = fl(G(h, 'hjZC'))
    z_ = min(14.7 / np.sqrt(c_[2]), 10.2 / np.sqrt(c_[3])); VI = np.linalg.inv([[c_[2], c_[4]], [c_[4], c_[3]]]); pt = np.array([s_[2:] for s_ in box]) - [272, 48]; k_ = np.sqrt((pt * (pt @ VI)).sum(1)); far = np.abs(k_ - 2.4477 * z_) * k_ / np.hypot(*(pt @ VI).T); LM = max(LM, far.max())
    if len(box) != 24 or far.max() > .75 or min(p_[0] for p_ in box) < 212 or max(p_[0] for p_ in box) > 311 or min(p_[1] for p_ in box) < 18 or max(p_[1] for p_ in box) > 77 or abs(np.abs(pt[:, 0]).max() - 2.4477 * z_ * np.sqrt(c_[2])) > 1.2: bad.append((m, u, v, far))
check('M8 the ellipse in the box: all 24 corners lie within %.2f pixel of the 95%% curve of the matrix, inside the box' % LM, not bad, bad[:3])
bad = []; h = fresh(); sc = [1, 2, 3, 4, 5, 10, 20, 30, 40, 50, 100, 200, 300, 400, 500, 1000]
for _ in range(200):
    L_ = round(10 ** rng.uniform(2, 4), 1); M, U, V = [], [], []
    for j_ in range(rng.randint(1, 6)):
        m = rng.choice([1, 2]); y = L_ * 10 ** rng.uniform(-2, .5); x = L_ * rng.uniform(0, 1) if m == 1 else L_ * rng.uniform(-1, 2)
        u, v = (round(x, 1), round(min(y, 10000), 1)) if m == 1 else (round(float(np.hypot(x, y)), 1), round(float(np.hypot(L_ - x, y)), 1))
        if not h.execute('hjMpBad(%d,%r,%r,%r)' % (m, u, v, L_)): M.append(m); U.append(u); V.append(v)
    if not M: continue
    scene(h, L_, M, U, V); A_, O_ = fl(G(h, 'hjZA')), fl(G(h, 'hjZO')); R_, X_, Y_ = G(h, 'hjZR'), G(h, 'hjZX'), G(h, 'hjZY'); lo, hi = min(A_ + [0]), max(A_ + [L_]); need = next((s_ for s_ in sc if (hi - lo) / s_ <= 184 and max(O_) / s_ <= 126), 1000)
    cs = [X_ + r12(a_ / R_, 0) for a_ in A_ + [0, L_]]; rs = [Y_ + r12(o_ / R_, 0) for o_ in O_]
    if R_ != need or min(cs) < 8 or max(cs) > 200 or max(rs) > 162 or not 20 <= G(h, 'hjZG') / R_ <= 50: bad.append((L_, M, U, V, R_, need, cs, rs, G(h, 'hjZG')))
check('M9 the scale is the smallest one in the list that fits, A, B and all markers are inside the map, and the grid\'s step is 20 to 50 pixels (200 random scenes)', not bad, bad[:1])

# ---- the page itself ----
EX = [(1, 120, 85, 'cup'), (2, 319, 376, 'shoe print'), (1, 390, 160, 'phone'), (2, 530, 318, 'key')]


def pg_ok(T, i, m, u, v, L_, S_, n_, nm=''):
    x, y, _ = shown2(m, u, v, L_); J = np.array([[r12(z_, 2) for z_ in r_] for r_ in jac(m, u, v, L_, S_)]); sx_, sy_ = [r12(np.sqrt((J[:, k_] ** 2).sum()), 2) for k_ in (0, 1)]
    want = ['Marker %d: %s cm along, %s cm off' % (i, fx(x, 1), fx(y, 1)), PM + ' %s cm along, ' % fx(1.96 * sx_, 1) + PM + ' %s cm off: 95%% margins of the measuring' % fx(1.96 * sy_, 1), '%d of %d' % (i, n_) + (': ' + nm if nm else ''), 'A to B: %s cm' % fs(L_)]
    want += ['Baseline', 'Along: %s cm' % fs(u), 'Off: %s cm' % fs(v)] if m == 1 else ['Triangulation', 'From A: %s cm' % fs(u), 'From B: %s cm' % fs(v)]
    return [w for w in want if w not in T], (x, y, sx_, sy_)


h = run(MP + [K(1)] * 4 + [K(6)]); pd = pages(h, 'hjMpDraw'); bad = []; hm = []
for i, (m, u, v, nm) in enumerate(EX): b_, z_ = pg_ok(tx(pd[i]), i + 1, m, u, v, 500, (1, 2), 4, nm); bad += b_; hm.append(z_)
check('M10 the example\'s four markers one after another with Next, each with its place, margins and readings worked out here; after the fourth comes the first', not bad and len(pd) == 5 and tx(pd[4]) == tx(pd[0]) and not h.err, (bad, len(pd), h.err))
pm_ = [fl(z_) for z_ in G(h, 'PG_MAP')]; check('M11 PG_MAP holds along, off and the two SDs of each marker: %s; it is empty until the page has been open' % pm_[:2], np.abs(np.array(pm_) - np.array(hm)).max() < 1e-9 and len(G(h0, 'PG_MAP')) == 0, (pm_, hm))
h = run(MP + [44, 39, 38, 37, 42, 43, K(6)]); ac = [next(t_ for t_ in tx(p) if ' of 4' in t_)[0] for p in pages(h, 'hjMpDraw')]; check('M12 the keys 1 to 4 pick a marker, 5 and 6 do nothing when there are four: %s' % ac, ac == ['1', '3', '3', '3', '4', '1', '2'] and not h.err, ac)
xy = lambda h, i: (G(h, 'hjZX') + r12(G(h, 'hjZA')[i - 1] / G(h, 'hjZR'), 0), G(h, 'hjZY') + r12(G(h, 'hjZO')[i - 1] / G(h, 'hjZR'), 0))
h = run(MP + [K(6)]); q0 = [xy(h, i) for i in (1, 2, 3, 4)]; s0 = state(h)
h = run(MP + [('drag', [q0[2], (q0[2][0] + 1, q0[2][1] + 2), (q0[2][0] - 2, q0[2][1])]), K(6)]); check('M13 touching a marker picks it, and a finger that trembles by 2 pixels leaves it in place', state(h) == s0 and G(h, 'hjZI') == 3 and not h.err, state(h))
h = run(MP + [('drag', [q0[3], (q0[3][0] - 10, q0[3][1] - 5), (120, 100)]), K(6)]); u, v = [round(np.hypot(x_, (100 - 36) * 3)) for x_ in ((120 - G(h, 'hjZX')) * 3, (120 - G(h, 'hjZX')) * 3 - 500)]
check('M14 a triangulated marker is dragged: its tapes read %d and %d cm there, the others stay' % (u, v), G(h, 'hjZI') == 4 and (G(h, 'hjZU')[3], G(h, 'hjZV')[3]) == (u, v) and fl(G(h, 'hjZU'))[:3] == s0[2][:3] and not h.err, state(h))
h = run(MP + [('tap', 150, 120), K(6)]); check('M15 a touch away from the markers brings the active one there', (G(h, 'hjZU')[0], G(h, 'hjZV')[0]) == ((150 - G(h, 'hjZX')) * 3, 252) and G(h, 'hjZI') == 1, state(h))
bad = []
for a_, ev, w in ((1, [('drag', [q0[0], (30, 60), (5, 90)])], 'The baseline ends at A and at B'), (1, [('drag', [q0[0], (150, 60), (207, 177)])], 'The baseline ends at A and at B'),
                  (2, [K(1), ('drag', [q0[1], (100, 60), (100, 36)])], 'Too close to the line from A to B'), (2, [K(1), ('drag', [q0[1], (100, 60), (100, 19)])], 'Too close to the line from A to B')):
    h = run(MP + ev + [K(6)]); T = [t_ for p in pages(h, 'hjMpDraw') for t_ in tx(p)]; ok_ = not h.execute('hjMpBad(%r,%r,%r,500)' % (G(h, 'hjZM')[a_ - 1], G(h, 'hjZU')[a_ - 1], G(h, 'hjZV')[a_ - 1]))
    if not any(w in t_ for t_ in T) or not ok_ or h.err: bad.append((ev, state(h), h.err))
h = fresh(); scene(h, 9900, [1, 2], [5000, 7000], [9000, 7000]); h.execute('hjMpPut(5000,12000,0)'); ok1 = G(h, 'hjZV')[0] == 10000; setg(h, 'hjZI', 2.0); h.execute('hjMpPut(9900,9900,0)'); ok2 = G(h, 'hjZU')[1] == 7000 and 'longest tape' in G(h, 'hjNote')
check('M16 past the ends of the baseline, too close to the line for two tapes, and farther than 10,000 cm, the marker stops and a note says why', not bad and ok1 and ok2, (bad[:2], ok1, ok2))
bad = []
for ev, act in (([], 1), ([K(1)], 2)):
    for k_, dx, dy in ((UP, 0, -1), (DOWN, 0, 1), (LEFT, -1, 0), (RIGHT, 1, 0)):
        h = run(MP + ev + [k_, k_, K(6)]); p_ = xy(h, act)
        if p_ != (q0[act - 1][0] + 2 * dx, q0[act - 1][1] + 2 * dy) or h.err: bad.append((act, k_, p_, q0[act - 1]))
h = fresh(); stuck = []
for L_, spots in ((150, ((75, 40), (75, 20), (30, 25), (75, 100), (-10, 60), (160, 30))), (300, ((150, 60), (20, 40), (150, 200), (320, 60))), (500, ((250, 60), (250, 300), (40, 50)))):
    for x, y in spots:
        for k_, dx, dy in ((UP, 0, -1), (DOWN, 0, 1), (LEFT, -1, 0), (RIGHT, 1, 0)):
            scene(h, L_, [2], [round(float(np.hypot(x, y)), 1)], [round(float(np.hypot(L_ - x, y)), 1)]); p0_ = xy(h, 1)
            for _ in range(5): h.execute('hjMpArr(%d)' % k_); h.execute('hjMpCalc()')
            p1_ = xy(h, 1)
            if abs(p1_[0] - p0_[0] - 5 * dx) > 1 or abs(p1_[1] - p0_[1] - 5 * dy) > 1: stuck.append((L_, x, y, k_, p0_, p1_))
check('M17 each arrow moves the active marker by one pixel, a baseline marker and a triangulated one; five steps are five pixels at scales of 1, 2 and 3 cm too', not bad and not stuck, (bad[:3], len(stuck), stuck[:4]))


def frm(title, pre, cases):
    """Cancel and every bad field are refused with a reason, and nothing changes"""
    out = []; h = run(MP + pre + [('form', CANCEL), K(6)]); base_ = s0; out += [] if state(h) == base_ and not h.msgboxes and not h.err else [(title, 'cancel', state(h))]
    for f_, w in cases:
        h = run(MP + pre + [('form', f_), K(6)])
        if len(h.msgboxes) != 1 or w not in boxes(h)[0] or 'Nothing was changed' not in boxes(h)[0] or state(h) != base_ or h.err: out.append((title, f_, boxes(h), h.err))
    return out


bad = frm('baseline', [K(2)], [([-1, 85], 'from 0 to 500 cm'), ([500.1, 85], 'from 0 to 500 cm'), ([120, -.1], 'from 0 to 10,000 cm'), ([120, 10000.1], 'from 0 to 10,000 cm')])
bad += frm('triangulation', [K(1), K(2)], [([200, 300], 'cannot meet'), ([200, 299], 'cannot meet'), ([800, 300], 'cannot meet'), ([300, 900], 'cannot meet'), ([.5, 500], 'from 1 to 10,000'), ([9999, 10000.1], 'from 1 to 10,000'), ([-300, 300], 'from 1 to 10,000')])
h = run(MP + [K(2), ('form', [77.77, 1234.56]), K(1), K(2), ('form', [400.04, 300]), K(6)])
check('M18 Type: both methods, rounded to 0.1 cm (%s, %s), the scale follows (1 pixel = %d cm); Cancel and 11 refusals change nothing' % (fl(G(h, 'hjZU'))[:2], fl(G(h, 'hjZV'))[:2], G(h, 'hjZR')),
      not bad and (fl(G(h, 'hjZU'))[:2], fl(G(h, 'hjZV'))[:2]) == ([77.8, 400], [1234.6, 300]) and G(h, 'hjZR') == 10 and not h.err and not h.msgboxes, (bad[:3], state(h)))
bad = frm('A to B', MORE(7), [([99.9, 1, 2], 'from 100 to 10,000 cm'), ([10000.1, 1, 2], 'from 100 to 10,000 cm'), ([500, 0, 2], 'from 0.1 to 10 cm'), ([500, 10.1, 2], 'from 0.1 to 10 cm'), ([500, 1, .04], 'from 0.1 to 10 degrees'), ([500, 1, 11], 'from 0.1 to 10 degrees'),
                              ([380, 1, 2], 'Marker 3 does not fit'), ([700, 1, 2], 'Marker 2 does not fit'), ([-500, 1, 2], 'from 100 to')])
h = run(MP + MORE(7) + [('form', [510.04, .6, 2.5]), K(6)]); T = last(h, 'hjMpDraw'); b_, _ = pg_ok(T, 1, 1, 120, 85, 510, (.6, 2.5), 4, 'cup')
check('M19 A to B, and the SDs: taken (510 cm, 0.6 cm, 2.5 degrees) and used; Cancel and 9 refusals change nothing, and a marker that does not fit is named', not bad and not b_ and state(h)[0] == 510 and state(h)[5] == [.6, 2.5], (bad[:3], b_))
bad = []
for f_, w in (([99.9], 1), ([10001], 1), (CANCEL, 0)):
    h = run(MP + MORE(8) + [('pick', 1), ('form', f_), K(6)]); bad += [] if state(h) == s0 and len(h.msgboxes) == w and not h.err else [(f_, state(h), boxes(h))]
h = run(MP + MORE(8) + [('pick', 0), K(6)]); bad += [] if state(h) == s0 else ['esc']; h = run(MP + MORE(8) + [('pick', 1), ('form', [1234]), K(6)]); T = last(h, 'hjMpDraw')
ok_ = state(h)[:5] == (1234, [1], [617], [370], ['']) and 'your own scene' in T and '1 of 1' in T and 'a made-up scene' not in T; h2 = run(MP + MORE(8) + [('pick', 1), ('form', [1234])] + MORE(8) + [('pick', 2), K(6)])
check('M20 Start over: the student\'s own scene with one marker, the example again, Esc, Cancel, and two refusals', not bad and ok_ and state(h2) == s0 and 'a made-up scene' in last(h2, 'hjMpDraw') and not h.err and not h2.err, (bad, state(h)))
h = run(MP + MORE(5) * 3 + [K(6)]); T = [t_ for p in pages(h, 'hjMpDraw') for t_ in tx(p)]; h2 = run(MP + [K(1)] + MORE(5) + [K(6)])
check('M21 Add a marker: the fifth and the sixth, then a note that six are the most; a new marker is measured as the active one is', len(G(h, 'hjZM')) == 6 and G(h, 'hjZI') == 6 and any('Six markers are the most' in t_ for t_ in T) and any('Marker 5 is new' in t_ for t_ in T)
      and G(h2, 'hjZM')[4] == 2 and state(h2)[1][:4] == s0[1] and not h.err and not h2.err, state(h))
h = run(MP + [K(1)] + MORE(6) + [K(6)]); ok_ = state(h)[1:5] == ([1, 1, 2], [120, 390, 530], [85, 160, 318], ['cup', 'phone', 'key']) and G(h, 'hjZI') == 2; h = run(MP + [K(1)] * 3 + MORE(6) * 5 + [K(6)]); T = last(h, 'hjMpDraw')
check('M22 Take this marker out: the others keep their readings and names and move up; the last one stays, with a note', ok_ and len(G(h, 'hjZM')) == 1 and any('The last marker stays' in t_ for t_ in T) and not h.err, state(h))
h = run(MP + MORE(1) + [K(6)]); w = (round(np.hypot(120, 85)), round(np.hypot(380, 85))); ok_ = (G(h, 'hjZM')[0], G(h, 'hjZU')[0], G(h, 'hjZV')[0]) == (2,) + w and abs(G(h, 'hjZA')[0] - 120) < 2 and abs(G(h, 'hjZO')[0] - 85) < 2
h1 = run(MP + [K(1)] + MORE(1) + [K(6)]); h2 = run(MP + [K(1), K(2), ('form', [700, 300])] + MORE(1) + [K(6)]); h3 = run(MP + [K(2), ('form', [120, 1])] + MORE(1) + [K(6)])
check('M23 Measure it the other way: the cup\'s tapes would read %d and %d cm; the shoe print lies 210 cm along and 240 cm off; past the end of the baseline, or too close to the line, a note says no' % w, ok_ and (G(h1, 'hjZM')[1], G(h1, 'hjZU')[1], G(h1, 'hjZV')[1]) == (1, 210, 240)
      and G(h2, 'hjZM')[1] == 2 and any('past the end of the baseline' in t_ for t_ in last(h2, 'hjMpDraw')) and G(h3, 'hjZM')[0] == 1 and any('Too close to the line' in t_ for t_ in last(h3, 'hjMpDraw')) and not any(z_.err for z_ in (h, h1, h2, h3)), (state(h), state(h1), last(h2, 'hjMpDraw')[-2:], last(h3, 'hjMpDraw')[-2:]))


# ---- the distance between two markers ----
def dsim(L_, a, b, S_, n=200000):
    e = rg.standard_normal((7, n)); LL = L_ + (S_[0] * e[6] if 2 in (a[0], b[0]) else 0); P_ = []
    for (m, u, v), k_ in ((a, 0), (b, 3)):
        A_, B_, t = u + S_[0] * e[k_], v + S_[0] * e[k_ + 1], np.arctan(S_[1] * RAD * e[k_ + 2])
        if m == 1: P_.append((A_ + B_ * np.sin(t), B_ * np.cos(t)))
        else: X = (A_ ** 2 - B_ ** 2 + LL ** 2) / (2 * LL); P_.append((X, np.sqrt(np.maximum(A_ ** 2 - X ** 2, 0))))
    return np.hypot(P_[0][0] - P_[1][0], P_[0][1] - P_[1][1])


num2 = lambda t: float(t.replace(',', '').replace(MINUS, '-'))
bad = []; h = fresh(); n = 0; cov = []
for tr in range(200):
    L_ = round(rng.uniform(200, 3000), 0); mk = []
    if tr >= 80:      # far from the line, and near one another or one behind the other
        L_ = round(10 ** rng.uniform(2, 3.3), 0); y0 = min(8000, L_ * 10 ** rng.uniform(-1, 1.5)); x0 = L_ * rng.uniform(-2, 3); f = 10 ** rng.uniform(-1.5, .5) * max(y0, L_)
        for x, y in ((x0, y0), (x0 + (tr % 2) * f * rng.uniform(-1, 1), min(8000, abs(y0 + f * rng.uniform(-1, 1)) + 1))):
            m = rng.choice([1, 2]); x = min(L_, max(0, x)) if m == 1 else min(5000, max(-5000, x)); mk.append((1, round(x, 1), round(y, 1)) if m == 1 else (2, round(float(np.hypot(x, y)), 1), round(float(np.hypot(L_ - x, y)), 1)))
        if any(h.execute('hjMpBad(%d,%r,%r,%r)' % (z_ + (L_,))) for z_ in mk): continue
    while len(mk) < 2:
        m = rng.choice([1, 2]); x, y = L_ * rng.uniform(0, 1), L_ * rng.uniform(.05, .8); mk.append((1, round(x, 1), round(y, 1)) if m == 1 else (2, round(float(np.hypot(x, y)), 1), round(float(np.hypot(L_ - x, y)), 1)))
    S_ = (rng.choice([.5, 1, 2]), rng.choice([1, 2, 3])); scene(h, L_, *zip(*mk), S_); h.press(ESC); h.execute('hjMpDsDr(1,2,0)'); T = last(h, 'hjMpDsDr'); A_, O_ = fl(G(h, 'hjZA')), fl(G(h, 'hjZO')); d_ = r12(np.hypot(A_[0] - A_[1], O_[0] - O_[1]), 1)
    lin = next((t_ for t_ in T if t_.startswith('Distance: ')), ''); mt_ = re.fullmatch('Distance: ([\\d,.]+) ' + PM + ' ([\\d,.]+) cm', lin)
    if not lin.startswith('Distance: %s ' % fx(d_, 1)) or (mt_ and '= (%s^2 + %s^2)^0.5' % (fx(abs(A_[0] - A_[1]), 1), fx(abs(O_[0] - O_[1]), 1)) not in ' '.join(T)): bad.append((mk, lin, d_)); continue
    if not mt_: continue
    n += 1; D = dsim(L_, mk[0], mk[1], S_); sd_ = num2(next(t_ for t_ in T if t_.startswith('SD: '))[4:]); m95 = num2(mt_.group(2)); cov.append(100 * (abs(D - d_) <= m95).mean())
    if abs(sd_ / D.std() - 1) > .06 or abs(m95 - r12(1.96 * sd_, 1)) > 1e-9: bad.append((mk, S_, sd_, D.std()))
check('M24 the distance between two markers is what the numbers on its page give; its SD agrees with 200,000 repeats, and its margin holds the right distance %.1f%% to %.1f%% of the time (%d pairs with a margin, some of them far off and one behind the other)' % (min(cov), max(cov), n), not bad and n > 60 and min(cov) > 92 and max(cov) < 97.5, (bad[:2], sorted(cov)[:3]))
DS = MORE(2); h = run(MP + DS + [('pick', 1), K(1), ('form', [180]), K(1), ('form', [290]), K(1), ('form', [0]), K(1), ('form', [20001]), K(1), ('form', CANCEL), K(5), ESC, K(6), K(6)]); pp = pages(h, 'hjMpDsDr'); T = [' '.join(tx(p)) for p in pp]; mg = fx(1.96 * np.hypot(2.07, 1), 1)
check('M25 Tape: 180 cm agrees with the map\'s 179.3, 290 does not (95%% of good ones are within %s cm), two refusals, Cancel, Help and Back' % mg, 'Tape 180: +0.7 cm.  95%% of good ones are within %s: it agrees.' % mg in T[1] and 'Tape 290: +110.7 cm.  Over %s: a wrong digit or marker?' % mg in T[2]
      and all('Tape 290' in t_ for t_ in T[3:]) and len(h.msgboxes) == 2 and all('from 1 to 20,000' in b_ for b_ in boxes(h)) and h.chooses[2].items == ['Marker 2: shoe print', 'Marker 3: phone', 'Marker 4: key']
      and any('help 10/14' in x_ for p in pages(h, 'hjPgEnd') for x_ in tx(p)) and not h.err, (T[1][-160:], T[2][-160:], boxes(h), [c_.items for c_ in h.chooses], h.err))
h = run(MP + [K(1)] + DS + [('pick', 2), K(6), K(6)]); ok_ = 'From marker 2 to marker 3' in last(h, 'hjMpDsDr'); h1 = run(MP + DS + [('pick', 0), K(6)]); h2 = run(MP + MORE(8) + [('pick', 1), ('form', [500])] + DS + [K(6)])
h3 = run(MP + [K(2), ('form', [215, 236])] + DS + [('pick', 1), K(1), ('form', [40]), K(6), K(6)]); h4 = run(MP + [K(2), ('form', [120, 4000])] + DS + [('pick', 1), K(6), K(6)])
check('M26 the list of the others skips the active marker; Esc in it; one marker alone; two that are too close; a marker without a margin', ok_ and not pages(h1, 'hjMpDsDr') and any('only one marker' in t_ for t_ in last(h2, 'hjMpDraw')) and any('too close together' in t_ for t_ in last(h3, 'hjMpDsDr'))
      and any('No margin, so no test' in t_ for t_ in last(h3, 'hjMpDsDr')) and any('one of the two markers has none' in t_ for t_ in last(h4, 'hjMpDsDr')) and not any(z_.err for z_ in (h, h1, h2, h3, h4)), (last(h3, 'hjMpDsDr')[-4:], last(h4, 'hjMpDsDr')[-4:]))

# ---- 500 repeats ----
bad = []; h = Harness(PROG, idle_key=None, home_minus=True, seed=1); h.execute('hjInit()')
for i in (1, 2, 3, 4):
    m, u, v, _ = EX[i - 1]; scene(h, 500, [z_[0] for z_ in EX], [z_[1] for z_ in EX], [z_[2] for z_ in EX], act=i); J = jac(m, u, v, 500, (1, 2)); V_ = J.T @ J; h.execute('hjMpRun()'); X, Y = np.array(fl(G(h, 'hjZP'))), np.array(fl(G(h, 'hjZW'))); w = place2(m, u, v, 500)
    zs = [(X.mean() - w[0]) / np.sqrt(V_[0, 0] / 500), (Y.mean() - w[1]) / np.sqrt(V_[1, 1] / 500), (X.std(ddof=1) / np.sqrt(V_[0, 0]) - 1) * np.sqrt(1000), (Y.std(ddof=1) / np.sqrt(V_[1, 1]) - 1) * np.sqrt(1000)]
    if len(X) != 500 or max(abs(z_) for z_ in zs) > 3.6 or abs(np.corrcoef(X, Y)[0, 1] - V_[0, 1] / np.sqrt(V_[0, 0] * V_[1, 1])) > .15: bad.append((i, zs))
check('M27 the 500 repeats of the four markers have the averages, the SDs and the correlation that the formula expects', not bad, bad)
h = run(MP + MORE(3) + [K(1), K(6), K(6)]); pp = pages(h, 'hjMpMany'); pc = [float(re.search(r'In the ellipse: ([\d.]+)%; expected: 95%, give or take 2(?!\d)', ' '.join(tx(p))).group(1)) for p in pp]
ha = run(MP + MORE(3) + [('any', ESC), K(6), K(6)]); Ta = last(ha, 'hjMpMany') if pages(ha, 'hjMpMany') else []
check('M28 Measure it 500 times: %s%% inside the ellipse; Again makes new ones; Esc stops the job at the next look, and the page says after how many' % pc, len(pp) == 2 and pc[0] != pc[1] and min(pc) > 90 and any(re.fullmatch(r'Stopped by Esc after [1-4]00 of 500\.', t_) for t_ in Ta) and any(re.search('give or take [234]$', t_) for t_ in Ta)
      and any(re.fullmatch('Marker 1, measured [1-4]00 times', t_) for t_ in Ta) and not h.err and not ha.err, (pc, Ta))
hn = run(MP + [K(2), ('form', [120, 4000])] + MORE(3) + [K(3), ENTER, K(6)]); hn2 = run(MP + [K(1), K(2), ('form', [251, 251])] + MORE(3) + [K(3), ENTER, K(6)])
check('M29 a marker 40 m off a baseline and one whose tapes cross too flat: no margin, no ellipse, no 500 repeats, the reason in words, and 0 for both SDs in PG_MAP',
      all(any('No margin here:' in t_ for t_ in last(z_, 'hjMpDraw')) and not pages(z_, 'hjMpMany') and any('nothing to test' in t_ for p in pages(z_, 'hjMpDraw') for t_ in tx(p)) and any('No margin: over one SD' in x_ for p in z_.pages for x_ in tx(p)) and not z_.err for z_ in (hn, hn2))
      and fl(G(hn, 'PG_MAP')[0])[2:] == [0, 0] and fl(G(hn2, 'PG_MAP')[1])[2:] == [0, 0] and any('triangulate it instead' in t_ for t_ in last(hn, 'hjMpDraw')) and any('measure it another way' in t_ for t_ in last(hn2, 'hjMpDraw')), (hn.err, hn2.err, last(hn2, 'hjMpDraw')))

# ---- the page Math ----
bad = []; h = fresh()
for m, u, v, L_, S_ in ((1, 120, 85, 500, (1, 2)), (2, 319, 376, 500, (1, 2)), (2, 530, 318, 500, (2, 2)), (2, 700, 300, 500, (1, 2)), (2, 300, 700, 500, (.5, 2)), (1, 333.3, 47.7, 612.5, (.7, 1.5)), (2, 1234.5, 2345.6, 3000, (3, 2))):
    scene(h, L_, [m], [u], [v], S_); h.press(ESC); h.execute('hjMpMath()'); T = tx([p for p in h.pages if any('The math of marker' in x_ for x_ in tx(p))][-1]); al = ' '.join(T); x, y, x2 = shown2(m, u, v, L_); R_ = G(h, 'hjZR'); J = np.array([[r12(z_, 2) for z_ in r_] for r_ in jac(m, u, v, L_, S_)])
    s1, s2 = [r12(np.sqrt((J[:, k_] ** 2).sum()), 2) for k_ in (0, 1)]; w = ['Pixels: %s/%d = %s along, %s/%d = %s off' % (fx(x, 1), R_, fx(x / R_, 1), fx(y, 1), R_, fx(y / R_, 1)), '%s %s' % (fx(s1, 2), fx(s2, 2)), '%s %s' % (fx(1.96 * s1, 1), fx(1.96 * s2, 1))]
    if m == 2: w += ['= (%s^2 %s %s^2 + %s^2)/%s = %s' % (fs(u), MINUS, fs(v), fs(L_), fs(2 * L_), fx(x2, 2)), '= (%s^2 %s %s^2)^0.5 = %s cm' % (fs(u), MINUS, fx(abs(x2), 2), fx(y, 1))]
    else: w += ['0.0175 %s off = %s cm along' % (TI, fx(RAD * v, 1))]
    for r_, nm in zip(J, ['Along the tape, cm', 'Off the tape, cm', 'Right angle, degrees'] if m == 1 else ['From A, cm', 'From B, cm', 'A to B, cm']):
        k_ = T.index(nm); w_ = [fx(z_ + 0.0, 2) for z_ in r_]; bad += [] if T[k_ + 3:k_ + 5] == w_ else [(nm, T[k_:k_ + 5], w_)]
    bad += [(m, u, v, w_) for w_ in w if w_ not in al]
check('M30 the page Math: every number on it worked out here from the readings, for 7 markers of both methods', not bad, bad[:4])

# ---- plot one yourself ----
bad = []; ms = []
for sd in range(1, 25):
    h = run(MP + MORE(4) + [K(6), K(6)], seed=sd); z0 = fl(G(h, 'hjZH')); m, u, v = z0[:3]; x, y, _ = shown2(int(m), u, v, 500); ms.append((m, u, v)); tx_, ty_ = G(h, 'hjZX') + r12(x / 3, 0), 36 + r12(y / 3, 0)
    if not (12 <= tx_ <= 201 and 40 <= ty_ <= 162) or u != int(u) or v != int(v): bad.append(('place', z0))
    h = run(MP + MORE(4) + [('tap', tx_, ty_), K(3), K(3), ('tap', 60, 60), K(6), K(6)], seed=sd); T = [' '.join(tx(p)) for p in pages(h, 'hjTyDraw')]; g = fl(G(h, 'hjZH'))
    if g[9] != 0 or 'Your cross is 0.0 pixels off: 0 cm' not in T[-1] or not any('Right: as near as this map can show it.' in t_ for t_ in T) or g[7] != 1 or 'This one is checked' not in T[-1] or h.err: bad.append((sd, g, T[-1][-200:], h.err))
check('M31 Plot one yourself: 24 random tasks (both methods, whole cm, inside the map); a cross on the place worked out here is "0.0 pixels off", and once it is checked it stays', not bad and len(set(ms)) == 24 and {m_[0] for m_ in ms} == {1, 2}, bad[:2])
h = run(MP + MORE(4) + [K(3), UP, UP, RIGHT, DOWN, LEFT, LEFT, K(2), K(2), ('drag', [(100, 60), (120, 100)]), K(3), K(1), ('tap', 60, 60), K(3), K(5), ESC, K(6), K(6)], seed=4); pp = [' '.join(tx(p)) for p in pages(h, 'hjTyDraw')]; g = fl(G(h, 'hjZH'))
av = list(dict.fromkeys(float(x_) for x_ in re.findall(r'Your cross is ([\d.]+) pixels off', ' | '.join(pp))))
check('M32   Check before a cross is placed, the arrows, Guide, a drag, New, the average of two misses (%s), Help and Back' % av, 'Put your cross on the map first.' in pp[1] and any('2 plotted; average miss %s pixels' % fx(g[8] / 2, 1) in p for p in pp) and abs(sum(av) - g[8]) < .11
      and any('help 9/14' in x_ for p in pages(h, 'hjPgEnd') for x_ in tx(p)) and not h.err and state(h) == s0, (pp[1][-90:], g, av, h.err))
bad = []; h = fresh()
for m, u, v in ((1, 200, 200), (2, 319, 376), (2, 420, 180), (2, 150, 420)):
    x, y, _ = shown2(m, u, v, 500); setg(h, 'hjZH', fl((m, u, v, 100, 60, 1, 1, 0, 0, 0))); h.press(ESC); h.execute('hjTyDraw()'); org = seglist(h, 'hjORNG'); c_ = np.array([G(h, 'hjZX') + x / 3, 36 + y / 3]); far = []
    for s_ in org: a_, b_ = np.array(s_[:2]), np.array(s_[2:]); t = np.clip(((c_ - a_) @ (b_ - a_)) / max(1e-9, (b_ - a_) @ (b_ - a_)), 0, 1); far.append(np.hypot(*(a_ + t * (b_ - a_) - c_)))
    if len(org) < 2 or sorted(far)[1] > 1.3 or min(min(s_[::2]) for s_ in org) < 4 or max(max(s_[::2]) for s_ in org) > 203 or max(max(s_[1::2]) for s_ in org) > 163: bad.append((m, u, v, sorted(far)[:3]))
check('M33   the guide\'s two lines, or two arcs, cross within a pixel or so of the right place and stay inside the map', not bad, bad)
h = run(MP + [K(3), ENTER, K(5), ESC, K(4), ('pick', 0), 14, 50, ('tap', 260, 120), ENTER, ('pick', 0), K(6)]); check('M34 Math, Help (page 9), Enter and More open the menu, keys without a use and a tap on the panel change nothing', state(h) == s0
      and any('help 9/14' in x_ for p in pages(h, 'hjPgEnd') for x_ in tx(p)) and len(h.chooses) == 3 and len(h.chooses[1].items) == 8 and not h.err, (state(h), h.err))
h = run(plc + MP + [('tap', 150, 120), ESC]); check('M35 the scene map and the photo leave each other alone: the marks, the height and PG_VALS are as before, and the map keeps its markers for the next visit',
      [int(x_) for x_ in G(h, 'hjM')[:4]] == q and G(h, 'hjE') == E and fl(G(h, 'PG_VALS'))[0] == E and G(h, 'hjZV')[0] == 252 and not h.err, (G(h, 'hjM'), h.err))

# ---- the widest pages, for part D ----
hw = fresh(); W_ = [(10000, [1, 2, 1, 2, 1, 2], [10000, 9999.9, 0, 5000.1, 5000.5, 7071.1], [10000, 9999.9, 0, 9999.9, 9999.9, 7071.1], (10, 10)), (100, [2, 2, 1], [9999.9, 9900.1, 100], [10000, 9999.9, 10000], (.1, .1)), (100, [1, 2], [0, 70], [.1, 71], (.1, 10)),
                    (9999.9, [2, 2], [9999.9, 5000.1], [9999.9, 5000.1], (10, 10)), (1000, [1, 1, 1, 1, 1, 1], [0, 10, 990, 1000, 500, 505], [0, 5, 5, 1260, 1260, 0], (1, 2)), (123.4, [2, 1], [111.1, 123.4], [111.1, 77.7], (2.5, 3.5))]
for L_, M, U, V, S_ in W_:
    for i in range(1, len(M) + 1):
        for own in (True, False): scene(hw, L_, M, U, V, S_, act=i, own=own); hw.press(ESC); hw.execute('hjMpDraw()')
        hw.press(ESC); hw.execute('hjMpMath()'); hw.press(ESC); hw.press(ESC); hw.execute('hjMpMany()')
        for j_ in range(1, len(M) + 1):
            if j_ != i:
                for t_ in (0, 1, 20000, 12345.6): hw.press(ESC); hw.execute('hjMpDsDr(%d,%d,%r)' % (i, j_, t_))
    for z_ in ([1, 9999, 9999, 201, 162, 2, 1, 999, 99999, 215.4], [2, 9999, 9999, 6, 36, 0, 1, 0, 0, 0], [2, 9999, 9999, 6, 36, 2, 0, 1, 215.4, 215.4]): setg(hw, 'hjZH', fl(z_)); hw.press(ESC); hw.execute('hjTyDraw()')
note(hw); AB_ = [[t_ for t_ in tx(p) if t_ in ('A', 'B', 'A, B')] for p in hw.pages]; AB_ = [z_ for z_ in AB_ if z_]
check('M36 the pages of the map at their widest numbers were drawn (%d scenes); where A and B fall together on the map they have one label, "A, B", and elsewhere one each (%d and %d pages)' % (len(W_), AB_.count(['A, B']), AB_.count(['A', 'B'])),
      len(hw.pages) > 100 and AB_.count(['A, B']) > 0 and AB_.count(['A', 'B']) > 0 and AB_.count(['A, B']) + AB_.count(['A', 'B']) == len(AB_), [z_ for z_ in AB_ if z_ not in (['A, B'], ['A', 'B'])][:3])

# ================================================================ D. layout
print('=== D. layout over every screen above')
# the word "horizon" stands inside the photo; the magnifier's BLIT_P cuts its copy of the photo at the magnifier's edge, which the
# tool does not know, so its copy of that word is left out here (the frames of the magnifier were looked at).  On the scene map a
# marker's number may stand on another one's, or on the A or the B, when the student puts two things in one place: left out too
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm'] and 'horizon' not in (c_['a'], c_['b']) and not any(re.fullmatch('[1-6]', c_[k_]) for k_ in 'ab')] + [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']] + [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)' % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, sorted(set(firm))[:8])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items), key=str)
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]; off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in t_ if str(ord(c_)) not in GW))
check('D2 every text drawn above (%d different ones, on %d whole runs and the widest pages) is no wider than its width argument and ends inside the screen at the measured glyph widths; every glyph was measured' % (len(dist), RUNS[0]),
      not over and not off and not unk and len(dist) > 300, (over[:4], off[:4], unk))
_cut = sorted(set(t_ for t_, sh_, fn_, f_ in Harness.cut_titles if f_ == os.path.basename(PROG))); longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); tts = sorted(set(i.title for i in ALLI))
check('D3 the dialogs: no title over 31 characters, no menu item over 30, eight items at most; %d labels within 14 characters, %d help lines within 47' % (len(labs), len(helps)),
      not _cut and not longi and max(len(c_.items) for c_ in ALLC) == 8 and max(map(len, labs)) <= 14 and max(map(len, helps)) <= 47 and max(map(len, tts)) <= 31, (_cut, longi, [l for l in labs if len(l) > 14], [x for x in helps if len(x) > 47]))
shown = sorted(set(ALLM))
check('D4 every message box shown above (%d different ones) takes five lines or fewer' % len(shown), all(len(mb_lines(b_)) <= 5 for b_ in shown), [b_ for b_ in shown if len(mb_lines(b_)) > 5])
lits = [max(re.findall(r'"([^"]*)"', l), key=len) for l in re.findall(r'hjMsg\(([^\n]*)', SRC) if '"' in l]
miss = [l for l in lits if not any(l in b_ for b_ in shown)]
check('D4b every one of the %d message boxes written in the program came up in a run above' % len(lits), not miss and len(lits) >= 18, miss)
check('D5 no run above ended in an error (%d whole runs)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['PhotoGramLab: %s checked%s; see PG_VALS' % ('1 photo' if n_ == 1 else '%d photos' % n_, ', average error %s cm' % e_ if n_ else '') for n_ in (0, 1, 2, 100) for e_ in ('+0.1', '+12,345.6', MINUS + '199.9')]
badr = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5]
check('D6 what the program returns fits the Program Catalog\'s box (%d returns of the runs, %d built at their widest)' % (len(RETS), len(sweep)), not badr, badr[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_)); check('D7 every soft key\'s label fits its slot: %s' % labels_, all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), [(l_, px(l_, 3)) for l_ in labels_])
sx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', PROG], capture_output=True, text=True, encoding='utf-8', errors='replace')
check('D8 tools/screen_text_v1.py finds nothing against the rules', sx.returncode == 0 and 'against the rules: 0' in sx.stdout, sx.stdout[-600:] + sx.stderr[-200:])
years = {'2000', '2023', '0003', '2008', '2009', '2011', '2013', '2015', '2018', '2021', '2022', '2025', '2026'}
nocomma = sorted(set(t_ for t_ in [d_[0] for d_ in dist] + shown + helps for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)); check('D9 every number of 1,000 or more has its commas (the years are left alone)', not nocomma, nocomma[:5])
words = [t_ for t_ in [d_[0] for d_ in dist] + shown + helps if re.search(r'\bchances?\b|\bshare of\b', t_, re.I)]
check('D10 no text says "chance" or "share" for a proportion, and the opening page says that a height does not say who a person is', not words and any(d_[0] == 'A height does not say who a person is.' for d_ in dist), words[:4])
if not NOZIP:
    zp = next((p for p in (os.path.join('candidates', NAME + '_checked.zip'), os.path.join('verify', 'round132', 'checked', NAME + '_checked.zip')) if os.path.exists(p)), None); ok_z = bool(zp)
    if ok_z:
        sys.path.insert(0, os.environ['HPKIT']); from hpkit import program as kitprog
        with zipfile.ZipFile(zp) as z: data = z.read(NAME + '.hpprgm')
        text, _, start, end = kitprog.read(data); ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 the zip beside the program holds the file that the Virtual Calculator wrote back after Check, before anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
