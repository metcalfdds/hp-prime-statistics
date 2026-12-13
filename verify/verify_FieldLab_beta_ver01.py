#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_FieldLab_beta_ver01.py -- checks FieldLab beta ver01 (6 Dec 2026, round 58), the first of three showcase programs
for the programmers' section of the Statisticles book: the electric field of up to six charges, drawn as field lines and
colored volt rings, with charges a finger drags and a probe that gives the field and the voltage at a point.

Roger, 6 Dec 2026, 11:19: "I'm thinking in the Programmer's section add one example from physics, one from engineering, and one
from mathematics that really show off the HP's graphics...."; for physics: "I kinda' like the electric field".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as NetworkLab's script: the pragma, the header, the four Home settings, ASCII, LOCAL lines, the names (case_scan_v3,
     fleet_names_v2, no word shared with another program), no message box, every routine called and defined before its call,
     and the helpers word for word NetworkLab's but the prefix.
  A  arithmetic: the two constants from k and the size of a pixel; the field and the volts of vxEval and vxVolt against numpy
     for 600 random charges and points; the field lines against the exact flux of charges on a line (a number that does not
     change along a field line) and against SciPy's solve_ivp for charges in a square; which charge each line of the start
     reaches, against solve_ivp; vxFill against a model; the volt rings segment for segment against a model of the same
     method, and each ring's place against the exact volts; vxSig, vxAng and the header's and help pages' numbers.
  B  behaviour: whole runs with every soft key, key, tap, drag and menu item, each refusal, the probe, a drawing stopped by a
     tap and by a key, the four help pages, the same picture with the calculator in degrees, FD_VALS and the returned line.
  D  layout, and Z the checked file, as NetworkLab's script.

    python3 verify/verify_FieldLab_beta_ver01.py            (about two minutes)
    python3 verify/verify_FieldLab_beta_ver01.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, math, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL, Tap, Key  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import returned_lines  # noqa: E402
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402

PROG = os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt')
NAME = 'FieldLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
KE = 8.9875517923e9            # N m^2 / C^2, CODATA 2018
PXM = 0.0005                   # one pixel in metres (1 cm = 20 pixels)
CE, CV = 35950207.1692, 17975.1035846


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
    """a number's text as vxF writes it: rounded once to d decimals, a half away from zero, with commas; the minus sign
    that STRING writes"""
    q = Decimal(repr(float(x)))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def sig(v):
    """vxSig's text: three significant digits, two decimals below 1, "0" below 0.005"""
    a = abs(v)
    if a < 0.005: return '0'
    if a < 1: return fx(v, 2)
    k = math.floor(math.log10(a))
    if 10 ** k > a: k -= 1
    if 10 ** (k + 1) <= a: k += 1
    if k <= 2: return fx(v, 2 - k)
    p = 10 ** (k - 2)
    r = float(Decimal(repr(v / p)).quantize(Decimal(1), rounding=ROUND_HALF_UP)) * p
    return fx(r, 0)


def qs(q): return ('+' + fx(q, 0) if q > 0 else fx(q, 0)) + ' nC'
def pos(x, y): return '%s cm across and %s cm up' % (fx(x / 20, 1), fx((216 - y) / 20, 1))


# ---- the physics, in numpy: pixels, nC ----
def field(x, y, ch):
    ex = ey = 0.0; dm = 1e6; ni = 0
    for i, (cx, cy, q) in enumerate(ch, 1):
        dx, dy = x - cx, y - cy
        r2 = max(dx * dx + dy * dy, 0.01); r = r2 ** 0.5
        ex += q * dx / (r2 * r); ey += q * dy / (r2 * r)
        if r < dm: dm, ni = r, i
    return ex, ey, dm, ni


def volts(x, y, ch):
    return CV * sum(q / max(((x - cx) ** 2 + (y - cy) ** 2) ** 0.5, 1.0) for cx, cy, q in ch)


def charges(h):
    return list(zip([float(v) for v in G(h, 'vxX')], [float(v) for v in G(h, 'vxY')], [int(v) for v in G(h, 'vxQ')]))


def setch(h, ch):
    setg(h, 'vxX', [float(c[0]) for c in ch]); setg(h, 'vxY', [float(c[1]) for c in ch]); setg(h, 'vxQ', [float(c[2]) for c in ch])
    setg(h, 'vxN', float(len(ch)))


ALLC, ERRS, RUNS, RETS, MENUS = [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('vxInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of FieldLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('FieldLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def draws(h): return [s for s in h.screens if s.func == 'vxDraw']
def band(s): return [t for t in s.texts if t.y == 2]
def band_text(s): return ' | '.join(t.text for t in band(s))
def band_col(s): return [t.color for t in band(s)]


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names FieldLab beta ver01, its date, Roger\'s words and this script; the welcome '
      'page says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// FIELDLAB - beta ver01' in SRC
      and '// beta ver01 (6 Dec 2026): first version.' in SRC and '"I kinda\'\n//   like the electric field"' in SRC
      and 'verify_FieldLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, vxGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT FieldLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of FieldLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
check('S5 the program has no INPUT form and no message box: nothing is typed, and every refusal is a line on the page',
      'INPUT(' not in SRC and 'MSGBOX(' not in SRC)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(glob.glob('candidates/*.txt'))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted(glob.glob('programs/*.txt')) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only FieldLab() and FD_VALS are EXPORTed; the other %d routines begin with vx, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and FieldLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['FD_VALS', 'FieldLab'] and all(n.startswith('vx') for n in heads if n != 'FieldLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'FieldLab')
theirs = {}
for p_ in sorted(glob.glob('programs/*.txt') + others + [f for f in glob.glob('extras/*/*.txt') if 'FieldLab' not in f]):
    # the other program's code, without its comments: a credit that names this program is no clash (round 77)
    oc_ = '\n'.join(l_.split('//')[0] for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', oc_)):
        if w_.lower() in mine or w_.lower() in ('fd_vals', 'fieldlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of FieldLab\'s %d routines, %d variables of the file, FD_VALS and FieldLab is spelled, ignoring case, like any word of the code of the '
      'other %d programs and the extras (their comments left out)' % (len(heads), len(fvars), len(glob.glob('programs/*.txt') + others)), not theirs, theirs)
called = set(re.findall(r'\b(vx[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('vx'))
check('S8 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
# NetworkLab under whatever label it has now (round 81 made it beta ver02, with new words and the same code)
nksrc = io.open(sorted(glob.glob(os.path.join('programs', 'NetworkLab_beta_ver*.txt')))[-1], encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Drain', 'After', 'WaitAny', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'vx' + nm) is None or re.sub(r'\bvx', 'zj', body(SRC, 'vx' + nm)) != body(nksrc, 'zj' + nm)]
check('S9 the helpers are NetworkLab\'s (and so FishLab\'s) word for word but the prefix', not diff_, diff_)
order = [SRC.rfind('BLIT_P(G0, 0, 0, G1);', 0, SRC.index('vxMenuKeys();', SRC.index('\nvxDraw()'))),
         SRC.index('vxMenuKeys();', SRC.index('\nvxDraw()'))]
sh_ = SRC[SRC.index('\nvxShow('):SRC.index('END;', SRC.index('\nvxShow('))]
pv_ = SRC[SRC.index('\nvxPreview('):SRC.index('\nEND;', SRC.index('\nvxPreview('))]
check('S10 the soft keys are drawn after the page\'s last BLIT_P to the screen, in vxDraw, vxShow and vxPreview (Lessons Learned rule 89)',
      order[0] < order[1] and sh_.index('BLIT_P(G0') < sh_.index('vxMenuKeys()') and pv_.rindex('BLIT_P(G0') < pv_.rindex('vxMenuKeys()'))

# ================================================================ A. arithmetic
print('=== A. arithmetic')
check('A1 the constants: E = %.4f q / r^2 and V = %.7f q / r, with q in nC and r in pixels, are k = 8.9875517923E9 N m^2 / C^2 times '
      '1E-9 C over (0.0005 m)^2 and over 0.0005 m, to the digits written; 1 nC at 1 cm (20 pixels) gives E = 89,875.5 N/C and V = 898.8 V, '
      'as the header says, and 89,900 N/C and 899 volts at three digits, as help page 2 says' % (CE, CV),
      abs(KE * 1e-9 / PXM ** 2 - CE) < 1e-4 and abs(KE * 1e-9 / PXM - CV) < 1e-7 and '35950207.1692 *' in SRC and '17975.1035846 *' in SRC
      and fx(CE / 400, 1) == '89,875.5' and fx(CV / 20, 1) == '898.8' and sig(CE / 400) == '89,900' and sig(CV / 20) == '899'
      and 'E = 89,875.5 N/C and V = 898.8 V' in SRC and 'E = 89,900 N/C and V = 899 volts 1 cm away' in SRC)
h = fresh()
rng = random.Random(58)
worst = [0.0, 0.0, 0]
for t_ in range(600):
    n_ = rng.randint(1, 6)
    ch = [(rng.uniform(12, 308), rng.uniform(28, 205), rng.choice([-3, -2, -1, 1, 2, 3])) for _ in range(n_)]
    setch(h, ch)
    x_, y_ = rng.uniform(-50, 370), rng.uniform(-30, 260)
    if t_ < 10: x_, y_ = ch[0][0], ch[0][1]          # on a charge: r is held at 0.1 for E and 1 for V
    h.execute('vxEval(%r, %r)' % (x_, y_))
    ex, ey, dm, ni = field(x_, y_, ch)
    gex, gey = float(G(h, 'vxEx')), float(G(h, 'vxEy'))
    e_ = max(abs(ex), abs(ey), 1e-30)
    worst[0] = max(worst[0], abs(gex - ex) / e_, abs(gey - ey) / e_)
    v_ = volts(x_, y_, ch); gv = float(h.execute('vxVolt(%r, %r)' % (x_, y_)))
    worst[1] = max(worst[1], abs(gv - v_) / max(abs(v_), 1e-9))
    worst[2] += (abs(float(G(h, 'vxDm')) - dm) > 1e-9 * dm) or int(G(h, 'vxNi')) != ni
check('A2 vxEval and vxVolt against numpy for 600 random sets of 1 to 6 charges and points on and off the screen (10 of them on a charge): '
      'the field\'s two parts agree to %.1e of its size, the volts to %.1e, and the nearest charge and its distance always'
      % (worst[0], worst[1]), worst[0] < 1e-12 and worst[1] < 1e-12 and worst[2] == 0, worst)


def trace(h, x0, y0, d, mx=400):
    end = int(float(h.execute('vxTr(%r, %r, %d, %d)' % (x0, y0, d, mx))))
    n = int(float(G(h, 'vxTrN')))
    return end, [float(v) for v in G(h, 'vxTrX')[:n]], [float(v) for v in G(h, 'vxTrY')[:n]]


def flux(x, y, ch):
    """for charges on one line across, a number that is the same at every point of a field line"""
    return sum(q * (x - cx) / max(((x - cx) ** 2 + (y - cy) ** 2) ** 0.5, 1e-9) for cx, cy, q in ch)


def starts(ch, i, per=12):
    cx, cy, q = ch[i]
    n = per * abs(q); r0 = 4 + 2 * abs(q) + 1
    return [(cx + r0 * math.cos(2 * math.pi * k / n), cy - r0 * math.sin(2 * math.pi * k / n)) for k in range(n)]


fl_worst, nlines = 0.0, 0
for ch in ([(100, 116, 1), (220, 116, -1)], [(100, 116, 2), (220, 116, -1)], [(100, 116, 1), (220, 116, 1)],
           [(60, 116, 3), (160, 116, -2), (260, 116, 1)]):
    setch(h, ch)
    for i, c_ in enumerate(ch):
        if c_[2] < 0: continue
        for x0, y0 in starts(ch, i):
            end, X, Y = trace(h, x0, y0, 1)
            f0 = flux(X[0], Y[0], ch)
            # the points before the line reaches a disc or stops at a point of no field
            seg = [flux(a, b, ch) - f0 for a, b in zip(X, Y) if min(((a - cx) ** 2 + (b - cy) ** 2) ** 0.5 for cx, cy, _ in ch) > 12]
            fl_worst = max([fl_worst] + [abs(s) for s in seg]); nlines += 1
check('A3 the field lines of four sets of charges on one line across (+1 and -1, +2 and -1, two +1, and +3, -2, +1): along every one '
      'of %d lines from the + charges the flux, a number that is the same at every point of a true field line, moves by at most %.4f '
      '(from %d nC in all)' % (nlines, fl_worst, 6), fl_worst < 0.01, fl_worst)


def ref_line(ch, x0, y0, d, L):
    def f(s, p):
        ex, ey, dm, ni = field(p[0], p[1], ch); e = (ex * ex + ey * ey) ** 0.5
        return [d * ex / e, d * ey / e]
    sol = solve_ivp(f, (0, L), [x0, y0], rtol=1e-10, atol=1e-8, max_step=0.5, dense_output=True)
    return sol


sq = [(100, 66, 1), (220, 66, -1), (100, 166, -1), (220, 166, 1)]
setch(h, sq)
dev, ends_h, ends_r, nl = 0.0, [], [], 0
for i in (0, 3):
    for x0, y0 in starts(sq, i):
        end, X, Y = trace(h, x0, y0, 1)
        arc = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(Y)))])
        keep = arc <= 150
        sol = ref_line(sq, x0, y0, 1, max(arc[keep][-1], 1))
        ref = sol.sol(np.linspace(0, max(arc[keep][-1], 1), 3000)).T
        for a, b in zip(np.array(X)[keep], np.array(Y)[keep]):
            dev = max(dev, float(np.min(np.hypot(ref[:, 0] - a, ref[:, 1] - b))))
        nl += 1
check('A4 the field lines of four charges in a square (+1, -1, -1, +1) against SciPy\'s solve_ivp (relative tolerance 1E-10): over the '
      'first 150 pixels of each of the %d lines from the + charges, no point of the program\'s line is more than %.3f pixels from the '
      'exact line, less than half a pixel' % (nl, dev), dev < 0.5, dev)

# which charge each line of the start reaches, against solve_ivp
ch = [(100, 116, 1), (220, 116, -1)]
setch(h, ch)
agree, total, arr = 0, 0, 0
for x0, y0 in starts(ch, 0):
    end, X, Y = trace(h, x0, y0, 1)
    def hit(s, p): return math.hypot(p[0] - 220, p[1] - 116) - 6
    hit.terminal = True
    def out(s, p): return 0 if (p[0] < -160 or p[0] > 480 or p[1] < -150 or p[1] > 380) else 1
    out.terminal = True
    def f(s, p):
        ex, ey, dm, ni = field(p[0], p[1], ch); e = (ex * ex + ey * ey) ** 0.5
        return [ex / e, ey / e]
    sol = solve_ivp(f, (0, 2400), [x0, y0], rtol=1e-9, atol=1e-7, max_step=2, events=[hit, out])
    ref_end = 2 if len(sol.t_events[0]) else 0
    agree += (ref_end == max(end, 0)); total += 1; arr += (end == 2)
check('A5 the 12 lines that leave +1 nC at the start: each ends where solve_ivp\'s line ends (on the - charge or far off the screen), '
      'for %d of %d; %d of them reach the - charge, so it takes %d lines more, as B1 counts' % (agree, total, arr, 12 - arr),
      agree == total == 12, (agree, total))
FILLM = []


def fill_model(a0, d):
    a = sorted(a0); out = []
    for _ in range(d):
        n = len(a); b, w = 0, -1.0
        for i in range(n):
            g = a[i + 1] - a[i] if i < n - 1 else a[0] + 6.28318530718 - a[n - 1]
            if g > w: w, b = g, i
        m = a[b] + w / 2
        if m >= 6.28318530718: m -= 6.28318530718
        out.append(m); a = sorted(a + [m])
    return out


bad = 0
for t_ in range(200):
    a0 = [rng.uniform(0, 6.283) for _ in range(rng.randint(1, 20))]
    d = rng.randint(1, 15)
    got = [float(v) for v in h.execute('vxFill({%s}, %d)' % (', '.join(repr(v) for v in a0), d))]
    want = fill_model(a0, d)
    bad += len(got) != len(want) or any(abs(p - q) > 1e-9 for p, q in zip(got, want))
check('A6 vxFill against a model of its rule (each new angle the middle of the widest gap) for 200 random sets of 1 to 20 angles and 1 '
      'to 15 new ones: %d differ' % bad, bad == 0)


def Tv(v): return math.log(1 + v / 150) if v >= 0 else -math.log(1 - v / 150)


def rings_model(ch):
    V = [[volts(8 * i, 16 + 8 * j, ch) for i in range(41)] for j in range(26)]
    segs = []
    for J in range(1, 26):
        for I in range(40):
            a, b, c, d = V[J - 1][I], V[J - 1][I + 1], V[J][I + 1], V[J][I]
            lo, hi = min(a, b, c, d), max(a, b, c, d)
            k1, k2 = max(-5, math.floor(lo / 150) + 1), min(5, math.floor(hi / 150))
            x0, y0 = 8 * I, 16 + 8 * (J - 1)
            for k in range(k1, k2 + 1):
                t, tt = 150 * k, Tv(150 * k)
                A, B, C, D = a >= t, b >= t, c >= t, d >= t
                P = []
                if A != B: P.append((x0 + 8 * (tt - Tv(a)) / (Tv(b) - Tv(a)), y0))
                if B != C: P.append((x0 + 8, y0 + 8 * (tt - Tv(b)) / (Tv(c) - Tv(b))))
                if D != C: P.append((x0 + 8 * (tt - Tv(d)) / (Tv(c) - Tv(d)), y0 + 8))
                if A != D: P.append((x0, y0 + 8 * (tt - Tv(a)) / (Tv(d) - Tv(a))))
                if len(P) == 2: segs.append((P[0], P[1], k))
                if len(P) == 4:
                    if ((a + b + c + d) / 4 >= t) == A:
                        segs += [(P[0], P[1], k), (P[2], P[3], k)]
                    else:
                        segs += [(P[3], P[0], k), (P[1], P[2], k)]
    return segs


h2 = fresh()
LC = [int(v) for v in G(h2, 'vxLC')]
ring_bad, ring_n, posw, cases = 0, 0, 0.0, 0
for ch in ([(100, 116, 1), (220, 116, -1)], [(100, 116, 2), (220, 116, -1)], [(160, 116, 1)], [(160, 116, -3)],
           [(100, 66, 1), (220, 66, -1), (100, 166, -1), (220, 166, 1)],
           [(100, 56, 1), (160, 56, 1), (220, 56, 1), (100, 176, -1), (160, 176, -1), (220, 176, -1)]):
    setch(h2, ch); setg(h2, 'vxShL', 0.0)
    h2.execute('vxRender()')
    got = [it.args for it in h2.grobs['G2'].items if getattr(it, 'cmd', '') == 'LINE_P' and int(it.args[4]) in LC]
    want = rings_model(ch)
    ring_n += len(want); cases += 1
    if len(got) != len(want):
        ring_bad += 1; continue
    for g_, (p, q, k) in zip(got, want):
        if max(abs(g_[0] - p[0]), abs(g_[1] - p[1]), abs(g_[2] - q[0]), abs(g_[3] - q[1])) > 1e-6 or int(g_[4]) != LC[k + 5]:
            ring_bad += 1; break
    for p, q, k in want:
        for x_, y_ in (p, q):
            ex, ey, dm, ni = field(x_, y_, ch)
            grad = CV * (ex * ex + ey * ey) ** 0.5
            if dm > 20: posw = max(posw, abs(volts(x_, y_, ch) - 150 * k) / grad)
check('A7 the volt rings of six sets of charges (the five of the menu and one charge of -3 nC) against a model of the same method: all '
      '%d pieces of ring, point for point and color for color, in %d of %d sets' % (ring_n, cases - ring_bad, cases), ring_bad == 0)
check('A8 each piece of ring stands where the exact volts are the ring\'s own: away from the discs (more than 20 pixels from a charge) '
      'no end of a piece is more than %.2f pixels from the place where the volts are exactly 150 k' % posw, posw < 0.5, posw)
vals = [0, 0.004, 0.0049, 0.005, 0.0051, 0.37, -0.37, 0.995, 0.999, 1, 1.234, 9.994, 9.996, 12.345, 99.94, 99.96, 123.4, 898.755, 999.4,
        999.6, 1234.5, 89875.5, 99950, 1234567, 2996000, -54321, -0.004, -898.755]
vals += [rng.choice([-1, 1]) * 10 ** rng.uniform(-3, 7) for _ in range(1500)]
bad = [(v, h.execute('vxSig(%r)' % v), sig(v)) for v in vals if h.execute('vxSig(%r)' % v) != sig(v)]
check('A9 vxSig against a model for %d values from 0.001 to 10,000,000, + and -: three significant digits with commas, two decimals '
      'below 1, and "0" below 0.005 (%d differ)' % (len(vals), len(bad)), not bad, bad[:5])
bad = []
for t_ in range(400):
    ax, ay = rng.uniform(-50, 50), rng.uniform(-50, 50)
    if t_ < 4: ax, ay = [(0, 3), (0, -3), (-2, 0), (2, 0)][t_]
    g_ = float(h.execute('vxAng(%r, %r)' % (ax, ay)))
    w_ = math.atan2(ay, ax) % (2 * math.pi)
    if abs(g_ - w_) > 1e-9: bad.append((ax, ay, g_, w_))
check('A10 vxAng against atan2 for 400 arrows, the four along the axes among them', not bad, bad[:3])
nums = {
    '1,066 points, 41 across and 26 down, 8 pixels apart': 41 * 26 == 1066 and 'FOR rgJ FROM 1 TO 26 DO' in SRC and 'FOR rgI FROM 1 TO 41 DO' in SRC
                                                         and 'vxVolt(8 * (rgI - 1), rgY)' in SRC and 'MAKELIST(0, inK, 1, 1066)' in SRC,
    '12 lines for each nC': 'lnN := 12 * vxQ(lnC);' in SRC and 'lnN := -12 * vxQ(lnC);' in SRC,
    'steps of 1.5 to 6 pixels (a quarter of the distance to the nearest charge)': 'trH := MIN(6, MAX(1.5, 0.25 * vxDm));' in SRC,
    'after 400 steps': SRC.count(', 400);') == 2,
    'at -750, -600, ..., 600, 750 volts, 150 volts apart': 'MAX(-5, FLOOR(ceLo / 150) + 1)' in SRC and 'MIN(5, FLOOR(ceHi / 150))' in SRC,
    'a grid of 8 by 5 points': 'FOR pvB FROM 0 TO 4 DO' in SRC and 'FOR pvA FROM 0 TO 7 DO' in SRC,
    'FILLPOLY_P polygons of 16 corners': 'chK, 1, 16);' in SRC and 'MAKELIST(COS(0.392699081699 * inK * vxU), inK, 1, 16)' in SRC
                                       and abs(0.392699081699 - math.pi / 8) < 1e-12,
    '6, 8 or 10 for 1, 2 or 3 nC': 'RETURN 4 + 2 * ABS(vxQ(rdI));' in SRC,
    'up to six charges': 'IF vxN >= 6 THEN' in SRC,
}
check('A11 the header\'s and the help pages\' numbers are the code\'s: %s' % '; '.join(k for k in nums), all(nums.values()),
      [k for k, v in nums.items() if not v])

# ================================================================ B. behaviour
print('=== B. behaviour')
hB, rB, eB = run()
nl_shown = len([t for t in hB.texts if t.text == 'Drawing the field lines ...'])
nr_shown = len([t for t in hB.texts if t.text == 'Drawing the volt rings ...'])
d0 = draws(hB)[-1]
w0 = [s for s in hB.screens if s.menu][-1]
wel = [s for s in hB.screens if s.func == 'vxWelcome']
check('B1 the opening page, then the picture: %d screens while the rings are drawn (one for every 5 rows of points), %d while the lines are '
      'drawn (12 from +1 nC and %d more into -1 nC, as A5 counts), and the page with two charges, the hint in gray, the six soft keys; '
      'Esc ends it with "%s"' % (nr_shown, nl_shown, 12 - arr, rB),
      bool(wel) and nr_shown == 5 and nl_shown == 12 + (12 - arr) and band_text(d0) == 'Drag a charge.  Tap one to pick it, or tap empty space.'
      and w0.menu == ['Add +', 'Add ' + MINUS, 'Size', 'Delete', 'Help', 'Menu'] and rB == 'FieldLab: 2 charges, net charge 0 nC; see FD_VALS'
      and [float(v) for v in G(hB, 'FD_VALS')] == [2, 0, -1, 0] and not eB, (nr_shown, nl_shown, band_text(d0), w0.menu, rB, eB))


def sc_tap_twice(h): h.tap(100, 116); h.tap(103, 118)
hB, rB, eB = run(sc_tap_twice)
ds = draws(hB)
check('B2 a tap on charge A picks it: three green rings round it, and the band says "%s" in green; a second tap lets it go, and the hint '
      'comes back' % band_text(ds[-2]),
      band_text(ds[-2]) == 'Charge A: +1 nC, at ' + pos(100, 116) and band_col(ds[-2]) == [0x008C3C] and len([it for it in ds[-2].shapes if it.cmd == 'LINE_P' and int(it.args[4]) == 0x008C3C]) == 48
      and band_text(ds[-1]).startswith('Drag a charge.') and int(float(G(hB, 'vxSel'))) == 0 and not eB, [band_text(d) for d in ds])


def sc_drag(h): h.drag([(100, 116), (110, 110), (130, 100), (140, 90)])
hB, rB, eB = run(sc_drag)
pv = [s for s in hB.screens if s.func == 'vxPreview']
arrows = max(len([it for it in s.shapes if it.cmd == 'FILLPOLY_P' and len(it.args[0]) == 3]) for s in pv) if pv else 0
ds = draws(hB)
check('B3 a drag of charge A: the page follows the finger with arrows (at most %d on the grid of 40, none within 16 pixels of a charge) '
      'and the band "%s"; when the finger lifts, A stands at (140, 90), it is picked, and the lines and rings are drawn again'
      % (arrows, band_text(pv[-1]) if pv else ''),
      len(pv) == 3 and 0 < arrows <= 40 and charges(hB)[0] == (140.0, 90.0, 1) and band_text(ds[-1]) == 'Charge A: +1 nC, at ' + pos(140, 90)
      and len([s for s in hB.screens if s.func == 'vxShow']) > 30 and not eB, (len(pv), arrows, charges(hB), band_text(ds[-1])))


def sc_drag_far(h): h.drag([(100, 116), (150, 116), (200, 116), (215, 116)]); h.drag([(200, 116), (230, 80), (400, -50)])
hB, rB, eB = run(sc_drag_far)
c_ = charges(hB)
check('B4 a drag of A off the screen stops it at the corner of the field (12 to 308 across, 28 to 205 down), %s' % (c_[0][:2],),
      c_[0][:2] == (308.0, 28.0) and not eB, c_)
# the first drag: the last allowed place before 215, with 6 + 6 + 6 pixels between the centres
hB1, _, _ = run(lambda h: h.drag([(100, 116), (150, 116), (200, 116), (215, 116)]))
check('B5 a drag of A onto B leaves A at %s: of the places the finger passed, the last where the two discs are still 6 pixels apart' % (charges(hB1)[0][:2],),
      charges(hB1)[0][:2] == (200.0, 116.0), charges(hB1))


def sc_probe(h): h.tap(160, 60)
hB, rB, eB = run(sc_probe)
d_ = draws(hB)[-1]
ch = charges(hB)
ex, ey, dm, ni = field(160, 60, ch)
E_, V_ = CE * math.hypot(ex, ey), volts(160, 60, ch)
mag = [it for it in d_.shapes if it.cmd == 'LINE_P' and int(it.args[4]) == 0xC800C8]
check('B6 a tap on empty space puts the probe there: the band says "%s" in magenta, as numpy gives (E = %.1f N/C, V = %.3f V), with '
      'its field line (%d magenta pieces, two pixels wide) and its arrow; FD_VALS is %s and the run returns "%s"'
      % (band_text(d_), E_, V_, len(mag), [round(float(v), 3) for v in G(hB, 'FD_VALS')], rB),
      band_text(d_) == 'Probe: E = %s N/C and V = %s volts' % (sig(E_), sig(V_)) and band_col(d_) == [0xC800C8] and len(mag) > 40
      and abs(float(G(hB, 'FD_VALS')[2]) - E_) < 1e-6 * E_ and not eB)


def sc_probe_cover(h): h.tap(160, 60); h.drag([(100, 116), (130, 90), (158, 62)])
hB, rB, eB = run(sc_probe_cover)
check('B7 a charge dragged onto the probe takes the probe away when the picture is drawn again: FD_VALS gives E = -1 (%s)'
      % [float(v) for v in G(hB, 'FD_VALS')], float(G(hB, 'FD_VALS')[2]) == -1 and int(float(G(hB, 'vxPX'))) == -1 and not eB)


def sc_band_tap(h): h.tap(160, 8)
hB, rB, eB = run(sc_band_tap)
check('B8 a tap on the band at the top changes nothing', int(float(G(hB, 'vxPX'))) == -1 and int(float(G(hB, 'vxSel'))) == 0
      and len(draws(hB)) == 2 and not eB)


def sc_add(h):
    h.tap(*K1)                       # Add +: in the middle
    h.tap(160, 60); h.tap(*K2)       # Add -: at the probe
    h.tap(*K1); h.tap(*K2)           # 5 and 6
    h.tap(*K1)                       # a seventh: refused
hB, rB, eB = run(sc_add)
ds = draws(hB); c_ = charges(hB)
check('B9 Add + puts +1 nC at the free place nearest the middle, (160, 116), and picks it; Add %s puts -1 nC at the probe, (160, 60), '
      'and takes the probe away; two more make six, and a seventh is refused with "%s" in orange' % (MINUS, band_text(ds[-1])),
      c_[2] == (160.0, 116.0, 1) and c_[3] == (160.0, 60.0, -1) and len(c_) == 6 and int(float(G(hB, 'vxPX'))) == -1
      and band_text(ds[-1]) == 'Six charges is the most this page holds.' and band_col(ds[-1]) == [0xFF4500] and not eB, (c_, band_text(ds[-1])))


def sc_del(h):
    h.tap(*K4)                       # nothing picked
    h.tap(220, 116); h.tap(*K4)      # B out
    h.tap(100, 116); h.tap(*K4)      # the last one: refused
hB, rB, eB = run(sc_del)
bt = [band_text(d) for d in draws(hB)]
check('B10 Delete with nothing picked: "%s"; with B picked: "%s", and one charge is left; with it picked: "%s"; the run returns "%s"'
      % (bt[1], bt[3], bt[-1], rB),
      bt[1] == 'Tap a charge to pick it, then Delete.' and bt[3] == 'Charge B was taken out.' and bt[-1] == 'One charge has to stay on the page.'
      and charges(hB) == [(100.0, 116.0, 1)] and rB == 'FieldLab: 1 charge, net charge +1 nC; see FD_VALS' and not eB, (bt, rB))


def sc_size(h):
    h.tap(*K3)                                        # nothing picked
    h.tap(100, 116); h.tap(*K3); h.tap(*K3); h.tap(*K3)   # 2, 3, 1
    h.press(50); h.press(50); h.press(50)             # +: 2, 3, refused
    h.press(45); h.press(45); h.press(45)             # -: 2, 1, -1 (over 0)
hB, rB, eB = run(sc_size)
qs_ = []
for s in draws(hB):
    t = band_text(s)
    if t.startswith('Charge A: '): qs_.append(t.split(': ')[1].split(',')[0])
bt = [band_text(d) for d in draws(hB)]
check('B11 Size with nothing picked: "%s"; with A picked, Size and the + and %s keys make A %s; at 3 nC the + key gives "%s"'
      % (bt[1], MINUS, ' -> '.join(qs_), [b for b in bt if b.startswith('A charge')][0] if [b for b in bt if b.startswith('A charge')] else ''),
      bt[1] == 'Tap a charge to pick it, then Size.' and qs_ == ['+1 nC', '+2 nC', '+3 nC', '+1 nC', '+2 nC', '+3 nC', '+2 nC', '+1 nC', MINUS + '1 nC']
      and ('A charge is from 3 nC to %s3 nC here.' % MINUS) in bt and charges(hB)[0][2] == -1 and not eB, (bt, qs_))


def sc_room(h):
    h.drag([(100, 116), (150, 116), (202, 116)])      # A 18 pixels from B: 6 + 6 + 6
    h.press(50)                                       # A is picked by the drag; + : no room
hB, rB, eB = run(sc_room)
bt = [band_text(d) for d in draws(hB)]
check('B12 a charge whose bigger disc would touch its neighbor stays as it was: "%s"' % bt[-1],
      bt[-1] == 'No room for a bigger disc: drag the charge away first.' and charges(hB)[0][2] == 1 and not eB, bt[-2:])


def sc_menu(h):
    h.press('Enter'); h.choose(0)                     # Esc on the menu
    h.press('Enter'); h.choose(1, 0)                  # Esc on the sets
    h.press('Enter'); h.choose(2)                     # flip with nothing picked
    h.tap(100, 116); h.press('Enter'); h.choose(2)    # flip A
    for k in (2, 3, 4, 5):
        h.press('Enter'); h.choose(1, k)
    h.press('Enter'); h.choose(3)                     # hide the lines
    h.press('Enter'); h.choose(4)                     # hide the rings
    h.tap(160, 116)                                   # a probe in the middle of the rows
    h.press('Enter'); h.choose(5)                     # take the probe away
    h.press('Enter'); h.choose(3)                     # show the lines
    h.press('Enter'); h.choose(4)                     # show the rings
    h.press('Enter'); h.choose(7)                     # quit
hB, rB, eB = run(sc_menu)
bt = [band_text(d) for d in draws(hB)]
cs_ = [c.items for c in hB.chooses]
titles = [c.title for c in hB.chooses]
nshow = []
cur = 0
for s in hB.screens:
    if s.func == 'vxShow':
        cur += 1
    if s.func == 'vxDraw':
        nshow.append(cur); cur = 0
check('B13 the menu: Esc on it and on its list of charges changes nothing; Flip with nothing picked says "Tap a charge to pick it, then flip '
      'it."; Flip makes A -1 nC; the four other sets of charges come as the header lists them; with the lines hidden the picture has %d '
      'screens of progress (the rings), with the rings hidden too none, and with both shown again %d; Take the probe away; and Quit (7) '
      'ends the run with "%s"' % (nshow[-6], nshow[-1], rB),
      'Tap a charge to pick it, then flip it.' in bt and ('Charge A: %s1 nC, at 5.0 cm across and 5.0 cm up' % MINUS) in bt
      and charges(hB) == [(100.0, 56.0, 1), (160.0, 56.0, 1), (220.0, 56.0, 1), (100.0, 176.0, -1), (160.0, 176.0, -1), (220.0, 176.0, -1)]
      and nshow[-6:-2] == [5, 0, 0, 0] and nshow[-1] > nshow[-2] > 30
      and rB == 'FieldLab: 6 charges, net charge 0 nC; see FD_VALS' and titles.count('FieldLab') == 14 and titles.count('Charges to start with') == 5
      and int(float(G(hB, 'vxPX'))) == -1 and not eB, (bt, titles, nshow, rB, eB))
seq = [c for c in (G(hB, 'vxShL'), G(hB, 'vxShV'))]
check('B14 ... and at the end the lines and the rings are shown again (vxShL = %s, vxShV = %s)' % tuple(seq), seq == [1.0, 1.0])


def sc_help(h):
    h.tap(*K5); h.press('Enter', 'Enter', 'Enter', 'Enter')
    h.tap(*K5); h.press('Esc')
    h.press('Enter'); h.choose(6); h.press('Enter', 'Esc')
hB, rB, eB = run(sc_help)
hp = [s for s in hB.screens if s.func == 'vxPgEnd']
hp_titles = [[t.text for t in s.texts if t.font == 2][0] for s in hp]
check('B15 the four help pages, in order, from the soft key and from the menu; Esc goes back from any of them: %s' % hp_titles,
      hp_titles == ['FieldLab help 1/4: What you see', 'FieldLab help 2/4: Coulomb\'s law', 'FieldLab help 3/4: Try it',
                    'FieldLab help 4/4: How it is drawn', 'FieldLab help 1/4: What you see', 'FieldLab help 1/4: What you see',
                    'FieldLab help 2/4: Coulomb\'s law'] and not eB, hp_titles)


def sc_stop_tap(h): h.event(Tap(*K1, anytime=True))
hB, rB, eB = run(sc_stop_tap)
nr_ = len([t for t in hB.texts if t.text == 'Drawing the volt rings ...'])
check('B16 a tap on Add + while the first picture is drawn stops the drawing at once (after %d of its 5 screens of rings, so %d in all '
      'with the second picture), adds the charge, and the picture with three charges is drawn whole' % (nr_ - 5, nr_),
      nr_ == 7 and len(charges(hB)) == 3 and band_text(draws(hB)[0]).startswith('Charge C: +1 nC') and not eB,
      (nr_, charges(hB), [band_text(d) for d in draws(hB)]))


def sc_stop_key(h): h.event(Key(4, anytime=True))
hB, rB, eB = run(sc_stop_key)
check('B17 the Esc key while the first picture is drawn ends the program at once, with "%s"' % rB,
      rB == 'FieldLab: 2 charges, net charge 0 nC; see FD_VALS' and not draws(hB) and not eB, (rB, len(draws(hB))))


def sc_stale(h): h.tap(160, 60); h.drag([(100, 116), (120, 100), (140, 90)]); h.event(Key(4, anytime=True))
hB, rB, eB = run(sc_stale)
chs = charges(hB)
ex, ey, dm, ni = field(160, 60, chs)
fv = [float(v) for v in G(hB, 'FD_VALS')]
check('B17a with the probe placed, a drag of A, and Esc while the picture is drawn again: the drawing stops, and FD_VALS still gives the '
      'probe\'s E and V for the charges as they now stand (%s; numpy %.3f N/C and %.3f V), not those before the drag (Codex\'s review of '
      'pull request #82)' % ([round(v, 3) for v in fv], CE * math.hypot(ex, ey), volts(160, 60, chs)),
      chs[0][:2] == (140.0, 90.0) and abs(fv[2] - CE * math.hypot(ex, ey)) < 1e-6 * fv[2] and abs(fv[3] - volts(160, 60, chs)) < 1e-6 * abs(fv[3])
      and len(draws(hB)) == 2 and not eB, (chs, fv, len(draws(hB))))


def sc_stale2(h): h.tap(160, 60); h.drag([(100, 116), (130, 90), (158, 62)]); h.event(Key(4, anytime=True))
hB, rB, eB = run(sc_stale2)
check('B17b ... and with A dragged onto the probe, Esc during the drawing leaves FD_VALS with no probe (E = -1): %s' % [float(v) for v in G(hB, 'FD_VALS')],
      float(G(hB, 'FD_VALS')[2]) == -1 and not eB)
# degrees
Harness.app_angle = 'deg'
hD, rD, eD = run()
Harness.app_angle = None
hR, rR, eR = run()
gD_ = [(it.cmd, [round(float(a), 6) for a in it.args if isinstance(a, float)]) for it in hD.grobs['G2'].items if hasattr(it, 'cmd')]
gR_ = [(it.cmd, [round(float(a), 6) for a in it.args if isinstance(a, float)]) for it in hR.grobs['G2'].items if hasattr(it, 'cmd')]
check('B18 with the calculator in degrees (an app\'s own Angle Measure, Harness.app_angle) the picture is the same, shape for shape (%d '
      'shapes), because every angle goes through vxU' % len(gR_), gD_ == gR_ and len(gR_) > 500 and not eD, (len(gD_), len(gR_)))

# ---- the widest texts, for part D ----
ww = fresh()
for v_ in (-2996000, -99950, 0.004):
    setg(ww, 'vxPE', 2996000.0); setg(ww, 'vxPV', float(v_)); setg(ww, 'vxPX', 160.0); setg(ww, 'vxPY', 60.0)
    setg(ww, 'vxFX', []); setg(ww, 'vxFY', []); setg(ww, 'vxBX', []); setg(ww, 'vxBY', [])
    ww.execute('DIMGROB_P(G2, 320, 240, #FFFFFFh)'); ww.execute('vxDraw()')
setch(ww, [(308, 28, -3)]); setg(ww, 'vxSel', 1.0); ww.execute('vxDraw()'); ww.execute('vxPreview(1)')
for nt_ in ['No room for a new charge: drag the others apart first.', 'No room for a bigger disc: drag the charge away first.',
            'A charge is from 3 nC to %s3 nC here.' % MINUS, 'The probe cannot stand on a charge.', 'Tap a charge to pick it, then flip it.']:
    setg(ww, 'vxNote', nt_); ww.execute('vxDraw()')
check('B19 the widest bands were drawn (E = 2,996,000 N/C with V = -2,996,000 V, the charge at the far corner, and the five notes)',
      len([s for s in ww.screens if s.func == 'vxDraw']) >= 9)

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['Charges to start with', 'FieldLab'],
      (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or more'
      % (len(dist), RUNS[0]), not over and not off and not unk and not wid and len(dist) > 80, (over[:4], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
check('D5 the two menus: no item longer than 30 characters (%s), and at most eight items, all in sight' % sorted({i_ for c_ in ALLC for i_ in c_.items}),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8, longi)
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['FieldLab: %s, net charge %s; see FD_VALS' % ('1 charge' if n_ == 1 else '%d charges' % n_, qs(q_)) for n_ in range(1, 7) for q_ in (-18, -3, 0, 3, 18)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what FieldLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest words (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D8 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Add +', 'Add ' + MINUS, 'Size', 'Delete', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1785', '1837', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen has its commas (%d texts; the years are left alone)' % len(dist), not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('extras', 'showcase', 'FieldLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('FieldLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 extras/showcase/FieldLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
