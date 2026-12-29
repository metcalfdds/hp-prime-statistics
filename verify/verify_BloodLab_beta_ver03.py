#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_BloodLab_beta_ver03.py -- checks BloodLab beta ver03 (25 Dec 2026), a candidate for the third volume: the angle of
impact of one bloodstain or one bullet hole from its width over its length, with its margin of error.

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the build, the first line, the Home settings, ASCII, LOCAL lines, number fields, names, the helpers that are
     PhotoGramLab's, and the numbers taken from the sources (verify/bloodlab_ver03/source_facts.json).
  A  arithmetic: the angle and its margin against R (verify/bloodlab_ver03/check.R, 416 cases); the stain as it is drawn
     against its own angle, pixel by pixel; the marks, the mistakes and the bullet hole against numpy; the same in degrees.
  B  behaviour: every soft key and key of every page, every Cancel and every refusal, the seed, Esc in the long job, dragging,
     BL_VALS and what the program returns.
  D  layout: overlaps, clipped texts at the glyph widths measured on the Virtual Calculator, the dialogs, the message boxes,
     the returned line, the soft keys, commas, words, and the count of statements of the longest jobs.

    python3 verify/verify_BloodLab_beta_ver03.py            (about two minutes)

  Z  the checked file from the Virtual Calculator (28 December 2026) holds this source."""
import os, sys, io, re, json, csv, math, time, random, warnings, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); BL = os.path.join(HERE, 'bloodlab_ver03')
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, BL)
sys.setrecursionlimit(20000); sys.stdout.reconfigure(encoding='utf-8')
import numpy as np  # noqa: E402
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import box_lines as mb_lines, returned_lines  # noqa: E402

NAME = 'BloodLab_beta_ver03'
PROG = next(p for p in (os.path.join(d, NAME + '.txt') for d in ('candidates', 'programs')) if os.path.exists(p))
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(BL, 'source_facts.json'), encoding='utf-8'))
FAIL, NPASS = [], [0]
MINUS, PM, TI, DG = chr(8722), chr(177), chr(215), chr(176)
T0 = time.time()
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


def r12(x, d): return float(Decimal('%.12g' % float(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
def fx(x, d):
    "a number's text as wbF writes it"
    q = Decimal('%.12g' % float(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP); a, _, b = str(abs(q)).partition('.')
    return (MINUS if q < 0 else '') + re.sub(r'(?<=\d)(?=(\d{3})+$)', ',', a) + ('.' + b if b else '')
def fs(x): return next(fx(x, d) for d in (0, 1, 2, 3) if d == 3 or r12(x, d) == r12(x, 3))
def sg(x): return ('+' if r12(x, 1) > 0 else '') + fx(x, 1)
def ang(r): return math.degrees(math.asin(min(1, max(0, r))))


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()
def note(h):
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes)
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
def fresh(seed=1, unit=None):
    h = Harness(PROG, idle_key=ESC, home_minus=True, seed=seed); h.max_screens = 100000
    if unit is not None: h.app_angle = unit
    h.execute('wbInit()'); return h
def K(i): return ('tap', 26 + 53 * (i - 1), 228)


def run(ev=(), seed=3, unit=None):
    """a whole run of BloodLab(): the opening page takes Enter, then the events: a number is a key, ('tap', x, y), ('drag', [...]),
    ('pick', n) a CHOOSE answer, ('form', [...]) or ('form', CANCEL) an INPUT answer, ('any', k) a key during a job; when they
    are used up the harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=ESC, home_minus=True, seed=seed); h.max_screens = 6000
    if unit is not None: h.app_angle = unit
    h.press(ENTER)
    for e in ev:
        if isinstance(e, int): h.press(e)
        elif e[0] == 'tap': h.tap(e[1], e[2])
        elif e[0] == 'drag': h.drag(e[1], lift=True)
        elif e[0] == 'pick': h.choose(e[1])
        elif e[0] == 'form': h.answer(e[1])
        elif e[0] == 'any': h.press(e[1], anytime=True)
    try: res = h.execute('BloodLab()'); err = None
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
def nums(s): return [float(x.replace(',', '').replace(MINUS, '-')) for x in re.findall(r'[%s]?\d[\d,]*\.?\d*' % MINUS, s)]


OV.install()

# ================================================================ S. static
print('=== S. static')
import make_bloodlab as MB  # noqa: E402
lines = SRC.split('\n'); code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines); flat = re.sub(r'\s*\n//\s*', ' ', SRC)
check('S0 the file is what verify/bloodlab_ver03/make_bloodlab.py writes', MB.build() == SRC)
check('S1 the first line is the pragma; the header names BloodLab beta ver03 and its date; the opening page says "beta ver03"',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// BLOODLAB - beta ver03' in SRC and '// beta ver03 (25 Dec 2026): Help pages 5, 7, 12 and 13' in SRC and 'TEXTOUT_P("beta ver03", G1, 244, 14, 1, wbGRAY, 64);' in SRC)
m = re.search(r'EXPORT BloodLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement after BloodLab()\'s LOCAL line sets the book\'s four Home settings', bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=", and the whole file is ASCII', '!=' not in code and all(ord(c) < 128 for c in SRC))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc), all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, ', SRC); fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the %d INPUTs is a number field (%d fields)' % (len(forms), len(fnames)), len(forms) == code.count('INPUT(') and len(fnames) == sum(f.count('[0]') for f in forms) == sum(f.count('{') for f in forms))
exports = re.findall(r'\w+', ' '.join(re.findall(r'^EXPORT ([\w, ]+)', SRC, re.M))); heads = re.findall(r'^(?:EXPORT )?([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
cs3 = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', PROG], capture_output=True, text=True)
others = [p for p in sorted(glob.glob('programs/*.txt') + glob.glob('candidates/*.txt') + glob.glob('extras/showcase/*.txt') + glob.glob('extras/games/*.txt') + glob.glob('extras/sudoku/*.txt') + glob.glob('math-theory-claude/*.txt')) if 'BloodLab' not in p]
fn2 = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + others + [PROG], capture_output=True, text=True)
check('S6 only BloodLab() and BL_VALS are EXPORTed; the other %d routines begin with wb; case_scan_v3 --strict finds nothing; no clash with %d other programs names BloodLab' % (len(heads) - 1, len(others)),
      exports == ['BL_VALS', 'BloodLab'] and all(n.startswith('wb') for n in heads if n != 'BloodLab') and len(set(n.lower() for n in heads)) == len(heads) and cs3.returncode == 0 and 'BloodLab' not in fn2.stdout, (cs3.stdout[-300:], fn2.stdout[-300:]))
theirs = {}
for p in others:
    w = set(x for x in re.findall(r'\bwb\w*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p, encoding='utf-8', errors='ignore').read())), re.I) if re.search(r'^(EXPORT )?%s\(|\b%s\(' % (x, x), io.open(p, encoding='utf-8', errors='ignore').read(), re.M))
    if w: theirs[os.path.basename(p)] = sorted(w)[:3]
vals_ = [os.path.basename(p) for p in others if re.search(r'\bBL_VALS\b', io.open(p, encoding='utf-8', errors='ignore').read())]
check('S7 no other program has a routine that begins with wb, and none uses BL_VALS', not theirs and not vals_, (theirs, vals_))
called = set(re.findall(r'\b(wb[A-Za-z0-9]*)\(', code)); defined = set(n for n in heads if n != 'BloodLab')
early = [n for n in defined if re.search(r'\b' + n + r'\(', code).start() != re.search(r'(?m)^' + n + r'\(', code).start()]
check('S8 every one of the %d routines is called somewhere, and stands above its first call' % len(defined), defined <= called and not early, (defined - called, early))
check('S9 MSGBOX is called only in wbMsg, INPUT\'s result is always kept, and wbAfter follows every dialog', code.count('MSGBOX(') == 1 and len(re.findall(r'\w+ := INPUT\(', code)) == code.count('INPUT(')
      and all('wbAfter();' in SRC[i.start():i.start() + 900] for i in re.finditer(r'(?:INPUT|CHOOSE)\(', SRC)))
pg_ = io.open(sorted(glob.glob('programs/PhotoGramLab_beta_ver*.txt'))[-1], encoding='utf-8').read()
def body(src, pre, nm):
    mm = re.search(r'\n' + pre + nm + r'\(.*?\nEND;', src, re.S); return mm.group(0).replace('hj', 'wb') if mm else ''
hs = 'Cm F Sg TW Pl Drain After WaitAny Get Msg Busy Page Ln Say Rt PgEnd Norm Avg Sdv Dif'.split()
check('S10 %d helpers are PhotoGramLab\'s, letter for letter but for the prefix' % len(hs), all(body(SRC, 'wb', n) and body(SRC, 'wb', n) == body(pg_, 'hj', n) for n in hs), [n for n in hs if body(SRC, 'wb', n) != body(pg_, 'hj', n)])
kw, dz = FACTS['kowalske2025'], FACTS['drazdik2024']
lst = lambda n: [float(x) for x in re.search(r'%s := \{([^}]*)\}' % n, SRC).group(1).split(',')]
check('S11 the ten examiners\' angles, means and SDs are source_facts.json\'s, and so are the seven surfaces\' means and SDs, in the order of the names',
      lst('wbKA') == kw['true'] and lst('wbKM') == kw['mean'] and lst('wbKS') == kw['sd'] and lst('wbFM') == [dz['at30'][n][0] for n in dz['order']] and lst('wbFV') == [dz['at30'][n][1] for n in dz['order']]
      and re.findall(r'"([^"]*)"', re.search(r'wbFN := \{([^}]*)\}', SRC).group(1)) == [dz['names'][n] for n in dz['order']] and dz['order'][3:] and set(dz['order'][3:]) == set(dz['significant_at_30']))
hp = ' '.join(t for _, ps in MB.HELP for _, t in ps)
check('S12 the numbers that Help quotes are the sources\': 454 people, 18 pictures, about 8°; 75 analysts, 192 patterns, 11.2%; below 64°; cotton 29.6° and polyester with spandex 19.8°; within 5° and an SD of 13°',
      all(w in hp for w in ("454 participants' measurements of 18 images", 'At 90°, the mean absolute error was about 8°', 'photos of horse bloodstains on white craft paper', '75 analysts using a pool of 192 patterns', '11.2% of responses', 'below 64°', '29.6° on cotton', '19.8° on a polyester and spandex blend', 'within 5° of the known angle', '71.7° with an SD of 13°')) and max(abs(a - b) for a, b in zip(kw['true'], kw['mean'])) <= 5
      and [FACTS['liscio_moore'][k_] for k_ in ('people', 'pictures', 'error_at_90')] == [454, 18, 8] and FACTS['hicklin']['percent_wrong'] == 11.2 and FACTS['walters2020']['better_below'] == 64)
fit = [math.radians(s) * math.cos(math.radians(a)) for a, s in zip(kw['true'], kw['sd']) if a < 90]
check('S13 the fit 0.055 is the average of the four SDs below 90° turned into W/L (%s), and 3.151 in the program is 0.055 in degrees' % ', '.join('%.4f' % f for f in fit), r12(np.mean(fit), 3) == .055 and r12(math.degrees(.055), 3) == 3.151 and '3.151' in SRC)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
REF = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(BL, 'ref_BloodLab.csv')))]
for unit, nm in ((None, 'radians'), ('deg', 'degrees')):
    h = fresh(unit=unit); bad = []
    for r in REF:
        ok1 = h.execute('wbGo(%r,%r,%r,%r)' % (r['W'], r['L'], r['s'], r['t'])); got = [float(G(h, n)) for n in ('wbR', 'wbSR', 'wbMg', 'wbA', 'wbLo', 'wbHi')]; want = [r[k] for k in ('r', 'sr', 'm', 'A', 'lo', 'hi')]
        if any(abs(a - b) > 1e-9 for a, b in zip(got, want)) or (ok1 == 0) != (r['r'] - r['m'] > 1 + 1e-12): bad.append((r, got))
    check('A1 W/L, its SD, the margin, the angle and its two ends are R\'s in all %d cases, unusual ones among them, with the calculator in %s (its ASIN(1) is %s)' % (len(REF), nm, h.execute('ASIN(1)')), not bad, bad[:3])
# the stain as drawn: the oval's columns against the ellipse of its angle, the tail, the ruler, everything inside the picture
bad, seenA, tails, nst = [], set(), {1: 0, -1: 0, 0: 0}, 0
for sd in range(1, 7):
    for sf in (1, 2):
        h = fresh(seed=sd); setg(h, 'wbSf', float(sf)); h.execute('wbSet0()')
        for _ in range(16):
            A, W, L, x0, y0, d, t, ro = (float(G(h, n)) for n in ('wbTr', 'wbPxW', 'wbPxL', 'wbX0', 'wbY0', 'wbDir', 'wbTl', 'wbRo')); nst += 1; seenA.add(A); tails[int(d)] += 1
            cols = {}
            for s_ in h.grobs['G2'].items:
                if getattr(s_, 'cmd', '') in ('LINE_P', 'RECT_P') and int(s_.args[-1]) == 0x8C1414:
                    a_ = [float(z) for z in s_.args if isinstance(z, float)][:4]
                    for x in range(int(min(a_[0], a_[2])), int(max(a_[0], a_[2])) + 1):
                        lo_, hi_ = cols.get(x, (999, -999)); cols[x] = (min(lo_, a_[1], a_[3]), max(hi_, a_[1], a_[3]))
            if abs(W / L - math.sin(math.radians(A))) > 1e-9 or W != int(W) or x0 != int(x0) or y0 != int(y0): bad.append(('shape', A, W, L))
            if min(cols) < 1 or max(cols) > 198 or min(v[0] for v in cols.values()) < 1 or max(v[1] for v in cols.values()) > 146: bad.append(('outside', A, min(cols), max(cols), sd, sf))
            if (d == 0) != (A >= 60): bad.append(('tail', A, d))
            xr = x0 + r12(L, 0) - 1 if d <= 0 else x0; end = [x for x in cols if (x > x0 + r12(x0 + L, 0) - x0 - 1 if d > 0 else x < x0)] if d else []
            if d and len(end) < t: bad.append(('tail short', A, len(end), t))
            for x in range(int(x0), int(r12(x0 + L, 0))):
                u = 2 * (x + .5 - x0 - L / 2) / L; q = W / 2 * math.sqrt(max(0, 1 - u * u)); mid = y0 + W / 2
                if ro == 0 and q > .5 * W * .62 and (abs(cols[x][0] - (mid - q)) > .51 or abs(cols[x][1] - (mid + q - 1)) > .51): bad.append(('edge', A, x, cols[x], mid - q)); break
                if ro == 1 and q > .5 * W * .62 and (abs(cols[x][0] - (mid - q)) > 3.6 or abs(cols[x][1] - (mid + q - 1)) > 3.6): bad.append(('rough', A, x)); break
            if ro == 0 and (cols[int(x0)] is None or min(v[0] for v in cols.values()) != y0 or max(v[1] for v in cols.values()) != y0 + W - 1): bad.append(('top', A, y0, W, min(v[0] for v in cols.values()), max(v[1] for v in cols.values())))
            h.execute('wbNew()')
check('A2 %d stains, %d different angles from %d to %d, %d with the tail to the right, %d to the left, %d without: W/L is the sine of the angle; each column of the oval ends where the ellipse does (within half a pixel, or the 3 pixels of a rough edge); all of it inside the picture and above the ruler' % (nst, len(seenA), min(seenA), max(seenA), tails[1], tails[-1], tails[0]),
      not bad and min(tails.values()) > 20, bad[:4])
# the ends of the range, forced: 12 and 88 degrees, both tails, the narrowest and the widest stain
def best(h):
    x0, y0, W, L = (float(G(h, n)) for n in ('wbX0', 'wbY0', 'wbPxW', 'wbPxL')); return [x0, r12(x0 + L, 0) - 1, y0, y0 + W - 1]
bad, worst, h = [], 0, fresh(seed=9)
for i in range(400):
    h.execute('wbNew()'); M = best(h); setg(h, 'wbM', M); setg(h, 'wbMv', [1.0] * 4); h.execute('wbCalc()'); A = float(G(h, 'wbTr')); a, lo, hi = (float(G(h, n)) for n in ('wbA', 'wbLo', 'wbHi'))
    # L is rounded to a pixel, half a pixel at most: that far off W/L may be
    W, L = float(G(h, 'wbPxW')), float(G(h, 'wbPxL')); far = max(abs(ang(W / (L - .5)) - A), abs(ang(W / (L + .5)) - A)) + .11
    if not (lo <= A <= hi) or abs(a - A) > far or float(G(h, 'wbW')) != r12(W / 10, 1): bad.append((A, a, lo, hi, far))
    if A <= 60: worst = max(worst, abs(a - A))
check('A3 400 stains with the four marks on the oval\'s own last pixels: the true angle is inside the margin every time; at 60° or less the angle is within %.1f°, and nowhere farther off than half a pixel of L allows' % worst, not bad and worst < .6, bad[:4])
# what goes wrong, against numpy, all 32 switches at four angles
bad, h = [], fresh()
for A in (10, 30, 45, 85):
    for b in range(32):
        on = [float(b >> i & 1) for i in range(5)]; am = [2.0, 1.0, 20.0, .5, 10.0]; setg(h, 'wbOn', on); setg(h, 'wbGA', float(A)); w, l = fl(h.execute('wbBad()'))
        W_, L_ = 5 + on[1] * 1 + on[3] * .5, r12(5 / math.sin(math.radians(A)), 3) + on[1] * 1 + on[0] * 2
        if on[2]: L_ *= math.cos(math.radians(20))
        if on[4]: W_ *= 1.1; L_ *= 1.1
        if abs(w - W_) > .00051 or abs(l - L_) > .00051: bad.append((A, on, w, l, W_, L_))
        h.pages.clear(); h.execute('wbBadDr()'); t = tx(h.pages[-1]); R_ = r12(w / l, 4); line = next(z for z in t if z.startswith('W/L = '))
        if R_ > 1: good = line == 'W/L = %s. No angle has a sine above 1.' % fx(R_, 4)
        else:
            a_ = r12(ang(R_), 1); e_ = r12(a_ - A, 1); good = line == 'W/L = %s. Estimate %s%s, error %s%s' % (fx(R_, 4), fx(a_, 1), DG, sg(e_), DG)
            s_ = next(z for z in t if z.startswith(('The estimate', 'Scaling both'))); good = good and (('too steep' in s_) == (e_ > 0)) and (('too shallow' in s_) == (e_ < 0)) and (('Scaling both lengths by the same factor preserves W/L.' == s_) == (on == [0, 0, 0, 0, 1.0]))
        if not good: bad.append((A, on, line))
check('A4 the five mistakes in all 32 combinations at 10, 30, 45 and 85 degrees: W and L as numpy has them, the angle, the error with its sign, and the sentence that goes with it', not bad, bad[:3])
one = []
for k in range(5):
    setg(h, 'wbGA', 30.0); setg(h, 'wbOn', [float(i == k) for i in range(5)]); v = fl(h.execute('wbBad()')); one.append(ang(v[0] / v[1]))
check('A5 at 30 degrees a counted tail makes the angle flatter; spread blood, a leaning camera and bumps make it steeper; a wrong ruler leaves it right (%s)' % ', '.join('%.1f' % z for z in one), one[0] < 29.9 and min(one[1:4]) > 30.1 and abs(one[4] - 30) < .01)
# the bullet hole
bad = []
for D in (4.0, 5.6, 9.0, 20.0):
    for A in (10, 28, 40, 64, 85, 90):
        for e in (0, 1, 2):
            for dist in (1.0, 5.0, 50.0):
                setg(h, 'wbHD', D); setg(h, 'wbHA', float(A)); setg(h, 'wbHE', float(e)); setg(h, 'wbHM', dist); setg(h, 'wbHS', [.3, .3]); h.pages.clear(); h.execute('wbHoleD()'); t = tx(h.pages[-1])
                W_, L_ = D + (e == 2), r12(D / math.sin(math.radians(A)), 1) + 1.5 * (e == 1); R_ = r12(W_ / L_, 4); s_ = r12(math.hypot(r12(.3 / L_, 4), r12(R_ * .3 / L_, 4)), 4); m_ = r12(1.96 * s_, 4)
                a_, lo, hi = (r12(ang(z), 1) for z in (R_, R_ - m_, R_ + m_)); p1, p2 = ((dist * math.sin(math.radians(z)), dist * math.cos(math.radians(z))) for z in (lo, hi))
                want = 'W exceeds L even with the allowed measurement error.' if R_ - m_ > 1 else 'Angle to wall %s%s. Approx. 95%% range %s%s to %s%s' % (fx(a_, 1), DG, fx(lo, 1), DG, fx(hi, 1), DG)
                if want not in t or (R_ - m_ <= 1 and 'At %s m, the orange endpoints are %s m apart.' % (fs(dist), fx(math.dist(p1, p2), 2)) not in t) or (R_ - m_ <= 1 and ('falls outside the range' in ' '.join(t)) != (A < lo or A > hi)): bad.append((D, A, e, dist, want, t[-4:]))
check('A6 the bullet hole: W, L, the angle, the margin, how far apart its ends are and the last sentence, for 216 holes', not bad, bad[:2])
# the curve and its strip
h2 = run([ENTER, ('pick', 1)] + [RIGHT] * 50 + [LEFT] * 3 + [K(1), K(1), K(1), ('drag', [(180, 90), (120, 90), (40, 90), (30, 90)]), LEFT, K(6)]); bad = []
for p in pages(h2, 'wbCurve'):
    t = tx(p); r = nums(next(z for z in t if z.startswith('W/L = ')))[0]; m_ = nums(next(z for z in t if z.startswith(PM)))[0]; a_ = nums(next(z for z in t if z.startswith('Angle ')))[0]; lo, hi = (nums(next(z for z in t if z.startswith(w)))[0] for w in ('from ', 'to ')); wd = nums(next(z for z in t if z.endswith('wide')))[0]
    if [a_, lo, hi] != [r12(ang(z), 1) for z in (r, r - m_, r + m_)] or abs(wd - (hi - lo)) > .051 or (hi == 90) != ('stops at 90°,' in t): bad.append((r, m_, a_, lo, hi, wd))
rs = [nums(next(z for z in tx(p) if z.startswith('W/L = ')))[0] for p in pages(h2, 'wbCurve')]
check('A7 the page Steep stains: on %d pictures, W/L from %.2f to %.2f, the angle, its two ends and the width follow from the numbers shown; the keys stop at 0.05 and 1' % (len(rs), min(rs), max(rs)), not bad and max(rs) == 1 and min(rs) == .05 and not h2.err, bad[:2] or h2.err)
# the 500 repeats, against a million repeats of numpy; and what the page says to expect
h = Harness(PROG, idle_key=1, home_minus=True, seed=4); h.max_screens = 100000; h.execute('wbInit()'); bad, rg = [], np.random.default_rng(1)
def npin(w, l, s, t_, lo, hi):
    z = np.degrees(np.arcsin(np.clip((w + s * rg.standard_normal(10 ** 6)) / (l + t_ * rg.standard_normal(10 ** 6)), 0, 1))); z = np.floor(z * 10 + .5) / 10; return 100 * np.mean((z >= lo - 1e-9) & (z <= hi + 1e-9))
for w, l, s, t_ in ((4.0, 8.0, .1, .2), (9.0, 9.1, .1, .2), (2.0, 2.0, .3, .4), (.5, 20.0, .1, .5)):
    h.execute('wbGo(%r,%r,%r,%r)' % (w, l, s, t_)); lo, hi = float(G(h, 'wbLo')), float(G(h, 'wbHi')); c = []
    for _ in range(4): h.execute('wbManyR(%r,%r,%r,%r)' % (w, l, s, t_)); c += fl(G(h, 'wbSm'))
    z = [r12(v, 1) for v in c]; got = 100 * np.mean([lo <= v <= hi for v in z]); exp = npin(w, l, s, t_, lo, hi)
    if abs(got - exp) > 1.6 or max(c) > 90 or len(c) != 2000: bad.append((w, l, got, exp, max(c), len(c)))
check('A8 four marks measured 2,000 times each: the percent inside the margin is numpy\'s (a million repeats), within 1.6', not bad, bad)
cov = {'mid': [], 'cap': []}
for w, l, s, t_ in [(w, w / q, s, t_) for w in (2.0, 5.0, 9.0) for q in (.25, .5, .8, .95, 1.0) for s, t_ in ((.1, .2), (.3, .4))]:
    h.execute('wbGo(%r,%r,%r,%r)' % (w, l, s, t_)); lo, hi = float(G(h, 'wbLo')), float(G(h, 'wbHi')); cov['cap' if hi == 90 or lo == 0 else 'mid'].append(npin(w, l, s, t_, lo, hi))
check('A8 the page says "about 95%%", or "97.5%% or more" where the margin ends at 90 or 0 degrees: numpy finds %.1f to %.1f%%, and %.1f to %.1f%%, on %d marks' % (min(cov['mid']), max(cov['mid']), min(cov['cap']), max(cov['cap']), len(cov['mid'] + cov['cap'])), min(cov['mid']) > 94 and max(cov['mid']) < 97.2 and min(cov['cap']) > 97.2, cov)

# ================================================================ B. behaviour
print('=== B. behaviour')
SEED = lambda n: [K(6), ('pick', 8), ('pick', 4), ('form', [n])]
def marks(sd, sf=1, d=(0, 0, 0, 0)):
    pre = ([K(6), ('pick', 8), ('pick', sf)] if sf != 1 else []) + SEED(sd); h0 = run(pre); q = [a + b for a, b in zip(best(h0), d)]
    return h0, pre + [('tap', 4 + q[0], 100), K(2), ('tap', 4 + q[1], 100), K(2), ('tap', 100, 18 + q[2]), K(2), ('tap', 100, 18 + q[3])], q
bad = []
for sd in (1, 7, 42, 9999):
    for sf in (1, 2, 3):
        h0, pl, q = marks(sd, sf); h1 = run(pl + [K(4), ESC, K(3)]); A = float(G(h0, 'wbTr')); t = last(h1, 'wbDraw'); mt = [tx(p) for p in h1.pages if tx(p) and tx(p)[0] == 'From Pixels to the Impact Angle'][-1]
        W_, L_ = (q[3] - q[2] + 1) / 10, (q[1] - q[0] + 1) / 10; R_ = r12(W_ / L_, 4); a_ = r12(ang(R_), 1); e_ = r12(a_ - A, 1)
        ok = 'Yours %s%s, true %s%s, error %s%s' % (fx(a_, 1), DG, fx(A, 0), DG, sg(e_), DG) in t and 'L = %d %s %d + 1 = %d pixels = %s mm' % (q[1], MINUS, q[0], q[1] - q[0] + 1, fx(L_, 1)) in mt and 'Divide width by length. W/L = %s/%s = %s' % (fx(W_, 1), fx(L_, 1), fx(R_, 4)) in mt
        ok = ok and ('Angle = arcsin(%s) = %s%s' % (fx(R_, 4), fx(a_, 1), DG) in mt or R_ > 1) and G(h1, 'BL_VALS')[:3] == [W_, L_, a_] and G(h1, 'BL_VALS')[5] == 1 and abs(G(h1, 'BL_VALS')[6] - e_) < 1e-9 and h1.res == 'BloodLab. 1 stain checked, mean error %s degrees. See BL_VALS' % sg(e_)
        way = {1: 'In this example, the drop moved right, toward the tail.', -1: 'In this example, the drop moved left, toward the tail.', 0: 'No tail here. The oval alone gives no direction of travel.'}[int(G(h0, 'wbDir'))]; ok = ok and any(z.startswith(way) for z in t) and not h1.err
        if not ok: bad.append((sd, sf, h1.err, G(h1, 'BL_VALS'), (W_, L_, R_, a_, e_), mt, t[-4:]))
check('B1 twelve stains by seed and surface, marked by taps: the main page, Math, Check, the sentence on the tail, BL_VALS and the returned line agree with the marks', not bad, bad[:2])
same = [(lambda h: [G(h, n) for n in ('wbTr', 'wbPxW', 'wbX0', 'wbY0', 'wbDir')])(run(SEED(42) + ([K(1)] if j else []) + [K(6), ('pick', 5 + j), ESC], seed=s)) for s, j in ((1, 0), (8, 0), (1, 1), (8, 1))]
check('B2 a seed gives the same first and second stain in another session, whatever is opened between', same[0] == same[1] and same[2] == same[3] and same[0] != same[2], same)
bad = []; h0, pl, q = marks(7)
for ax, ks, i, d in ((0, [LEFT], 0, -1), (0, [RIGHT, RIGHT], 0, 2), (1, [LEFT], 1, -1), (2, [UP], 2, -1), (2, [DOWN, DOWN, DOWN], 2, 3), (3, [DOWN], 3, 1)):
    h1 = run(pl + [('tap', 260, 88 + 13 * ax)] + ks); M = fl(G(h1, 'wbM'))
    if M != [z + (d if j == i else 0) for j, z in enumerate(q)]: bad.append((ax, ks, M, q))
for ax, k_, to in ((0, UP, 3), (0, DOWN, 1), (3, LEFT, 2), (3, RIGHT, 0)):
    h1 = run(pl + [('tap', 260, 88 + 13 * ax), k_])
    if int(G(h1, 'wbAct')) != to + 1: bad.append((ax, k_, G(h1, 'wbAct')))
check('B3 a tap on a line of the panel picks its mark, the two arrows of its way move it by 1 pixel, the other two pick the mark before and after', not bad, bad[:3])
h1 = run(SEED(7) + [('drag', [(60, 80), (50, 85), (30, 90), (30, 90)])]); check('B4 a finger that drags moves the active mark to where it lifts', fl(G(h1, 'wbM'))[0] == 26 and not h1.err, G(h1, 'wbM'))
h1 = run(SEED(7) + [('tap', 200, 80), K(3), K(4), K(6), ('pick', 2)]); t = [z for p in pages(h1, 'wbDraw') for z in tx(p)]
check('B5 a mark that is pushed past its partner stops 5 pixels short and a note says so; Check, Math and Margin of error with marks to place say how many', fl(G(h1, 'wbM'))[0] == 191 and 'Stay in the frame. Keep marks at least 5 pixels apart.' in t and t.count('Place all four marks first. You have 3 left.') == 3, G(h1, 'wbM'))
# W longer than L: just longer is taken as 90 degrees; much longer gives no angle
h1 = run(SEED(7) + [('tap', 4 + 60, 100), K(2), ('tap', 4 + 109, 100), K(2), ('tap', 100, 18 + 40), K(2), ('tap', 100, 18 + 90), K(4), ESC, K(3)]); t = last(h1, 'wbDraw'); mt = ' '.join(z for p in h1.pages for z in tx(p))
ok1 = 'W/L exceeds 1. The lab uses 1, giving 90.0°.' in mt and any('Yours 90.0°' in z for z in t) and G(h1, 'BL_VALS')[2] == 90
h1 = run(SEED(7) + [('tap', 4 + 60, 100), K(2), ('tap', 4 + 109, 100), K(2), ('tap', 100, 18 + 20), K(2), ('tap', 100, 18 + 120), K(4), K(3), K(6), ('pick', 2)]); t = [z for p in pages(h1, 'wbDraw') for z in tx(p)]
check('B6 W 5.1 on L 5.0 mm counts as 90° and Math says why; W 10.1 on L 5.0 mm gives no angle, and Math, Check and Margin of error say to move a mark', ok1 and 'Check the width and length' in t and t.count('Recheck the marks. The width is too large for this length.') == 3 and G(h1, 'BL_VALS')[:6] == [0] * 6 and not h1.err, (ok1, h1.err, G(h1, 'BL_VALS')))
h1 = run(pl + [K(3), LEFT, K(3), ('tap', 60, 60), K(4), ESC, K(1)]); t = [z for p in pages(h1, 'wbDraw') for z in tx(p)]
check('B7 after Check the marks are locked, a second Check adds nothing, Math still works, and New brings stain 2 with its marks to place', t.count('Already checked. Tap New for another stain.') >= 3 and 'Stain 2    Saved 1' in t and len(G(h1, 'wbLE')) == 1 and not h1.err)
# refusals and cancels: form by form
def refuse(name, ev, base, bads, var):
    s0 = [G(run(ev + [('form', CANCEL)]), v) for v in var]; out = []
    for i, vs in bads.items():
        for v, w in vs:
            q_ = list(base); q_[i] = v; h_ = run(ev + [('form', q_)]); b_ = boxes(h_)
            if len(b_) != 1 or w not in b_[0] or 'othing was changed' not in b_[0] or [G(h_, x) for x in var] != s0 or h_.err: out.append((i, v, b_, h_.err))
    check('B8 %s: Cancel and %d values outside the range change nothing, and each refusal says the range' % (name, sum(map(len, bads.values()))), not out, out[:3])
W9 = '0 to 9,999'
refuse('the seed', [K(6), ('pick', 8), ('pick', 4)], [5], {0: [(-1, W9), (10000, W9), (2.5, 'whole'), (1e300, W9)]}, ['wbSeed', 'wbNo'])
refuse('the SDs of the stain', pl + [K(6), ('pick', 2), K(2)], [.1, .2], {0: [(-.1, 'from 0 to 0.5'), (.51, 'from 0 to 0.5'), (1e300, 'from 0 to 0.5')], 1: [(-.1, 'from 0 to 0.5'), (.51, 'from 0 to 0.5')]}, ['wbSD'])
refuse('the sizes of the mistakes', [K(6), ('pick', 3), K(2)], [2, 1, 20, .5, 10], {i: [(-1, 'from 0 to %d' % u), (u + 1, 'from 0 to %d' % u)] for i, u in enumerate((10, 5, 60, 3, 50))}, ['wbAm'])
refuse('the true angle of the mistakes', [K(6), ('pick', 3), K(1)], [30], {0: [(9, 'from 10 to 85'), (86, 'from 10 to 85'), (30.5, 'whole'), (-30, 'from 10 to 85')]}, ['wbGA'])
refuse('the bullet hole', [K(6), ('pick', 5), K(2)], [9, 40, .3, .3, 5], {0: [(3.9, 'from 4 to 20'), (21, 'from 4 to 20'), (0, 'from 4 to 20')], 1: [(9, 'from 10 to 90'), (91, 'from 10 to 90'), (40.5, 'whole')], 2: [(0, 'from 0.1 to 1'), (1.1, 'from 0.1 to 1')], 3: [(0, 'from 0.1 to 1'), (2, 'from 0.1 to 1')], 4: [(0, 'from 1 to 50'), (51, 'from 1 to 50')]}, ['wbHD', 'wbHA', 'wbHS', 'wbHM'])
refuse('your own W and L', [K(6), ('pick', 7), K(1)], [4, 8], {0: [(0, 'from 0.1 to 500'), (-4, 'from 0.1 to 500'), (501, 'from 0.1 to 500')], 1: [(3.9, 'at least as large as width W'), (0, 'at least as large as width W'), (5001, 'no greater than 5,000'), (1e300, 'no greater than 5,000')]}, ['wbOw', 'wbOx'])
refuse('your own SDs', [K(6), ('pick', 7), K(2)], [.1, .2], {0: [(-.1, 'from 0 to 1 '), (1.001, 'from 0 to 1 ')], 1: [(-.1, 'from 0 to 0.8 '), (.801, 'from 0 to 0.8 ')]}, ['wbOw'])
o = [run(pl + [K(6), ('pick', 2), K(2), ('form', [0, 0])]), run([K(6), ('pick', 7), K(2), ('form', [0, 0])])]
check('B9 both SDs 0 are refused, and the box says the smallest one', all(len(boxes(x)) == 1 and 'at least one SD must be 0.001 mm or more' in boxes(x)[0] for x in o) and G(o[1], 'wbOw') == [4, 8, .1, .2])
h1 = run([K(6), ('pick', 7), K(2), ('form', [1, .8]), K(1), ('form', [.5, 3])]); b1 = boxes(h1); h2 = run([K(6), ('pick', 7), K(1), ('form', [1 / 3, 2 / 3])]); h3 = run([K(6), ('pick', 5), K(2), ('form', [5.56, 40, .3, .3, 5])])
check('B10 a smaller mark lowers SDs that are too large for it, and a number with more digits than are kept is rounded: each with a sentence', len(b1) == 1 and 'reduced one or both SDs' in b1[0] and G(h1, 'wbOw') == [.5, 3, .125, .3] and boxes(h2) == ['The lab rounded W and L to the nearest 0.001 mm.', ] + boxes(h2)[1:] and G(h2, 'wbOw')[:2] == [.333, .667] and G(h3, 'wbHD') == 5.6 and '5.6 mm' in boxes(h3)[0], (b1, boxes(h2), boxes(h3)))
# every page: its keys, its soft keys, Help, the way back
h1 = run([K(6), ('pick', 3), 42, 43, 44, 37, 38, ('tap', 100, 24), ('tap', 100, 80), RIGHT, LEFT, LEFT, K(3), K(1), ('form', [60]), K(2), ('form', [3, 2, 30, 1, 20]), K(5), ESC, K(6)]); t = [z for p in pages(h1, 'wbBadDr') for z in tx(p)]
o3 = [run(pl + [K(6), ('pick', 2), K(2), ('form', [.1004, .2])]), run([K(6), ('pick', 7), K(2), ('form', [.0004, .1506])]), run([K(6), ('pick', 3), K(2), ('form', [2, 1, 20, .3333, 10])]), run([K(6), ('pick', 5), K(2), ('form', [9, 40, .3, .33333, 5])])]
check('B10b an SD, a size or a distance with more digits than the pages show is kept to 0.001, with a sentence; an SD of 0.0004 alone is refused', all(boxes(z) == ['The lab rounded your entries to three decimal places.'] and not z.err for z in o3) and G(o3[0], 'wbSD')[:2] in ([.1, .2], [.3, .4]) and G(o3[1], 'wbOw')[2:] == [0, .151] and G(o3[2], 'wbAm')[3] == .333 and G(o3[3], 'wbHS') == [.3, .333]
      and '0.001 mm or more' in boxes(run([K(6), ('pick', 7), K(2), ('form', [.0004, 0])]))[0], [(boxes(z), z.err) for z in o3])
check('B11 What goes wrong: the keys 1 to 5 and taps switch the mistakes, the arrows change the angle by 5, All off says so, both forms are taken', 'All effects are off. The ovals match.' in t and G(h1, 'wbGA') == 60 and G(h1, 'wbAm') == [3, 2, 30, 1, 20] and 'What Goes Wrong at 25°?' in t and 'What Goes Wrong at 35°?' in t and not h1.err, h1.err)
h1 = run(pl + [K(3), K(6), ('pick', 4), K(1), RIGHT, LEFT, K(5), ESC, ESC]); t = [tx(p)[0] for p in h1.pages if p.func in ('wbStuA', 'wbStuB')]; u = [z for p in pages(h1, 'wbStuA') for z in tx(p)]
check('B12 What studies found: the soft key and the arrows go between the two charts, and the checked stain is counted', t[:4] == ['Ten Examiners and Your Results', 'All Drops Hit at 30°', 'Ten Examiners and Your Results', 'All Drops Hit at 30°'] and any(z.startswith('Blue dots for 1 stain. Mean error ') for z in u) and not h1.err, t)
h1 = run([K(6), ('pick', 5), K(1), K(1), K(1), LEFT, UP, RIGHT, DOWN, DOWN, ('tap', 130, 136), ('tap', 20, 40), ('tap', 75, 81), K(5), ESC, ESC]); a_ = [nums(z)[0] for p in pages(h1, 'wbHoleD') for z in tx(p) if z.startswith('Green path at')]
check('B13 A bullet hole: Edge goes round its three edges; the arrows move the angle by 1; a finger sets it: level is 90°, along the wall 10°, halfway 45°', a_[:12] == [40, 40, 40, 40, 39, 38, 39, 40, 41, 90, 10, 45] and G(h1, 'wbHE') == 0 and not h1.err, a_)
# the twelve statements: all right, all wrong, by key and by soft key
h1 = Harness(PROG, idle_key=ESC, home_minus=True, seed=5); h1.execute('wbInit()'); OG = fl(G(h1, 'wbQG'))
bad = []
for pick in ('right', 'wrong'):
    h1 = fresh(seed=5); O = fl(G(h1, 'wbQO')); g = [int(OG[int(i) - 1]) for i in O]; h1.pages.clear()
    for x in g:
        y = x if pick == 'right' else x % 3 + 1; h1.press(41 + y) if x % 2 else h1.tap(*K(y)[1:]); h1.press(ENTER) if y % 2 else h1.tap(*K(4)[1:])
    h1.execute('wbQuiz()'); note(h1); t = [z for p in pages(h1, 'wbQDraw') for z in tx(p)]
    if 'You got %d of 12 right. Tap Next to start over.' % (12 if pick == 'right' else 0) not in t or sorted(O) != list(range(1, 13)) or sum(z.startswith('Correct. ') for z in t) != (12 if pick == 'right' else 0) or sum(z.startswith('Not quite. ') for z in t) != (0 if pick == 'right' else 12) or G(h1, 'wbQI') != 1 or G(h1, 'wbQR') != 0: bad.append((pick, t[-6:]))
check('B14 What can one mark show?: each of the 12 statements comes once; all right gives 12, all wrong 0; an answer cannot be changed; Next starts a new round', not bad and len(set(tuple(fl(G(fresh(seed=s), 'wbQO'))) for s in range(6))) == 6, bad)
h1 = run([K(6), ('pick', 7), K(1), ('form', [5, 12]), K(2), ('form', [.2, .3]), K(4), K(3), K(1), ('any', ESC), K(1), K(6), K(5), ESC, K(6)]); t = [z for p in h1.pages for z in tx(p)]
check('B15 Your own numbers: Type, SDs, Kind and Many work, Esc stops the 500 repeats at a hundred and the page says so', 'Your Measurements of a Bullet Hole' in t and any(z.startswith('Stopped by Esc after ') for z in t) and G(h1, 'wbOw') == [5, 12, .2, .3] and not h1.err, h1.err)
h1 = run([K(6), ('pick', 7), K(2), ('form', [.001, 0]), K(3)]); check('B16 Many with SDs too small to draw says so', len(boxes(h1)) == 1 and 'Many needs an SD of at least 0.001 for W/L' in boxes(h1)[0], boxes(h1))
h1 = run([K(5)] + [ENTER] * 13 + [K(5), ENTER, ENTER, LEFT, LEFT, LEFT, ESC]); n_ = [int(z.split(' ')[2].split('/')[0]) for p in h1.pages for z in tx(p) if z.startswith('BloodLab help ')]
hp_ = [int(re.search(r'help (\d+)/', tx(p)[0]).group(1)) for ev in ([1], [2], [3], [4], [5], [6], [7]) for p in run((pl if ev[0] == 2 else []) + [K(6), ('pick', ev[0]), K(5), ESC, ESC]).pages if tx(p) and tx(p)[0].startswith('BloodLab help')]
check('B17 Help: 13 pages in order, the left arrow a page back and never before page 1, Esc leaves; from each page of the menu it opens at the page about it', n_ == list(range(1, 14)) + [1, 2, 3, 2, 1, 1] and hp_ == [5, 4, 6, 7, 8, 9, 10], (n_, hp_))
h1 = run([ENTER, ('pick', 0), ENTER, ('pick', 8), ('pick', 0), ENTER, ('pick', 8), ('pick', 5)]); check('B18 Enter opens Menu; Esc in Menu and in Settings goes back; Quit ends the program', h1.res == 'BloodLab. 0 stains checked. See BL_VALS' and not h1.err, (h1.res, h1.err))
h = fresh(); setg(h, 'wbLE', [40.0] * 100); setg(h, 'wbLT', [41.0] * 100); M = best(h); setg(h, 'wbM', M); setg(h, 'wbMv', [1.0] * 4); h.execute('wbCalc()'); h.execute('wbCheck()')
check('B19 the list of checked stains stops at 100, with a note', len(G(h, 'wbLE')) == 100 and 'first 100 checked stains are saved' in G(h, 'wbNote') and G(h, 'wbSt') == 2)
u = [run(marks(7)[1] + [K(3)], unit=un).res for un in (None, 'deg')]; check('B20 the same run with the current app in degrees gives the same result', u[0] == u[1], u)

# ================================================================ D. layout
print('=== D. layout')
h = fresh()
for A in (-20.0, 20.0):                                       # widest pages, for the layout checks
    setg(h, 'wbLE', [90.0] * 100); setg(h, 'wbLT', [12.0] * 100); h.execute('wbStuA()')
for Wd, Ln, s, t_ in ((500.0, 5000.0, 125.0, 500.0), (499.999, 4999.999, 124.999, 499.999), (.1, .1, .025, .01), (499.999, 499.999, 124.999, 49.999)):
    setg(h, 'wbOw', [Wd, Ln, s, t_]); setg(h, 'wbOx', 0.0); h.press(ESC); h.execute('wbOwn()')
for a in ((10.0, 5.0, 60.0, 3.0, 50.0), (9.999, 4.999, 59.999, 2.999, 49.999)):
    for g_ in (10.0, 85.0): setg(h, 'wbAm', list(a)); setg(h, 'wbOn', [1.0] * 5); setg(h, 'wbGA', g_); h.execute('wbBadDr()')
for i in range(1, 13):
    for a in (1.0, 2.0, 3.0): setg(h, 'wbQO', [float(i)] * 12); setg(h, 'wbQI', 12.0); setg(h, 'wbQR', 12.0); setg(h, 'wbQA', a); h.execute('wbQDraw()')
for D_, A_, e_ in ((20.0, 10.0, 1.0), (19.9, 88.0, 2.0), (4.0, 90.0, 2.0)): setg(h, 'wbHD', D_); setg(h, 'wbHA', A_); setg(h, 'wbHE', e_); setg(h, 'wbHM', 49.999); setg(h, 'wbHS', [1.0, 1.0]); h.execute('wbHoleD()')
for M in ([0.0, 199.0, 0.0, 159.0], [100.0, 199.0, 100.0, 159.0]):
    for st in (1.0, 2.0): setg(h, 'wbM', M); setg(h, 'wbMv', [1.0] * 4); setg(h, 'wbSt', st); setg(h, 'wbNo', 9999.0); h.execute('wbCalc()'); h.execute('wbDraw()'); setg(h, 'wbSt', 1.0)
note(h)
# the tool works with one estimated width per font: a pair on one row that is 3 pixels or more apart at the measured glyph widths is no overlap
apart = lambda c: c['ax'] + px(c['a'], c['af']) + 3 <= c['bx'] or c['bx'] + px(c['b'], c['bf']) + 3 <= c['ax']
firm = []
for t_, f in OV.report().items():
    # two that the tool sees and the screen does not have: it lays the ruler's "5 mm" where the magnifier is, as if the magnifier were the whole
    # picture at its own size; and the note "Simulating 500 measurements..." stands on a box of its own over the page before it
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm'] and not apart(c_) and not (c_['a'] == '5 mm' and c_['ax'] == 212 + 59)] + [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']] + [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm') and x.get('text') != 'Simulating 500 measurements...']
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
lits = [max(re.findall(r'"([^"]*)"', l), key=len) for l in re.findall(r'wbMsg\(([^\n]*)', SRC) if '"' in l]
miss = [l for l in lits if not any(l in b_ for b_ in shown)]
check('D4b every one of the %d message boxes written in the program came up in a run above' % len(lits), not miss and len(lits) >= 18, miss)
check('D5 no run above ended in an error (%d whole runs)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['BloodLab. %s checked%s. See BL_VALS' % ('1 stain' if n_ == 1 else '%d stains' % n_, ', mean error %s degrees' % e_ if n_ else '') for n_ in (0, 1, 2, 100) for e_ in ('+0.1', '+78.0', MINUS + '88.0')]
badr = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5]
check('D6 what the program returns fits the Program Catalog\'s box (%d returns of the runs, %d built at their widest)' % (len(RETS), len(sweep)), not badr, badr[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_)); check('D7 every soft key\'s label fits its slot: %s' % labels_, all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), [(l_, px(l_, 3)) for l_ in labels_])
sx = subprocess.run([sys.executable, 'tools/screen_text_v1.py', PROG], capture_output=True, text=True, encoding='utf-8', errors='replace')
check('D8 tools/screen_text_v1.py finds nothing against the rules', sx.returncode == 0 and 'against the rules: 0' in sx.stdout, sx.stdout[-600:] + sx.stderr[-200:])
years = {'2017', '2020', '2021', '2016', '2024', '2025', '2026'}
refs = {'110856', '1120', '1127', '112096', '110504', '100418', '304645'}   # article, report and page numbers, as their journals print them
nocomma = sorted(set(t_ for t_ in [d_[0] for d_ in dist] + shown + helps for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years | refs)); check('D9 every number of 1,000 or more has its commas (years and the journals\' article and page numbers are left alone)', not nocomma, nocomma[:5])
words = [t_ for t_ in [d_[0] for d_ in dist] + shown + helps if re.search(r'\bchances?\b|\bshare of\b', t_, re.I)]
check('D10 no text says "chance" or "share" for a proportion, and the opening page says that the stain is simulated, that one angle cannot tell who or what, and that the lab is not for casework', not words and all(any(d_[0] == z for d_ in dist) for z in ('The stain is simulated. Measure the angle from the', 'One angle cannot tell you who was there or what happened.', 'Teaching aid only. Not validated for clinical,', 'forensic or legal use. Do not use for casework.')), words[:4])
# ---- how long the longest jobs take on the slowest calculator ----
class Count(Harness):
    nst = 0
    def _stmt(self, s, frame): self.nst += 1; return Harness._stmt(self, s, frame)
hT = Count(PROG, idle_key=1, home_minus=True, seed=2); hT.max_screens = 100000; hT.execute('wbInit()'); cost = {}
def job(nm, *calls):
    n_ = []
    for sf in (1, 2):
        setg(hT, 'wbSf', float(sf)); hT.execute('wbSet0()')
        for _ in range(6): hT.nst = 0; [hT.execute(c_) for c_ in calls]; n_.append(hT.nst)
    cost[nm] = max(n_)
job('a new stain', 'wbNew()', 'wbDraw()'); job('the main page', 'wbDraw()'); job('500 repeats', 'wbManyR(4,8,0.1,0.2)'); job('the bullet hole', 'wbHoleD()'); job('What goes wrong', 'wbBadDr()'); job('the examiners', 'wbStuA()')
check('T1 the longest jobs, in PPL statements: %s; at 0.17 ms a statement (a G1, measured by SpeedProbe; drawing costs more, so this is a floor) the longest is %.1f s' % ('; '.join('%s %s' % (k, format(v, ',')) for k, v in cost.items()), max(cost.values()) * .00017), max(cost.values()) * .00017 < 5, cost)
# ================================================================ Z. the file that the Virtual Calculator wrote back after Check
print('=== Z. the checked file')
import zipfile  # noqa: E402
sys.path.insert(0, os.environ['HPKIT'])
from hpkit import program as kitprog  # noqa: E402
zdata = zipfile.ZipFile(next(p for p in (PROG.replace('.txt', '_checked.zip'), os.path.join('verify', 'round143', 'checked', NAME + '_checked.zip')) if os.path.exists(p))).read(NAME + '.hpprgm'); ztext, _, zstart, zend = kitprog.read(zdata)
check('Z1 the checked file in its zip (%s bytes) holds this source character for character, and a compiled block' % format(len(zdata), ','), kitprog.normalize_source(ztext).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(zdata, zstart))
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
