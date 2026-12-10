#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_SpatterLab_beta_ver02.py -- checks SpatterLab beta ver02 (9 Dec 2026, round 75: six painted stains on the page of one
stain, as pictures inside the program, and help page 5; written from beta ver01's script by verify/round75/make_verify_ver02.py,
with part P new), a fourth showcase program for the
programmers' section of the Statisticles book: bloodstains on a floor, the lines back along them, and the strings that rise from
them, with a source that a finger moves.

Roger, 9 Dec 2026, 10:57: "are there any new plots you would add to the Gallery/Showcase?", and at 11:00: "Sure add them in--we
want to show off the HP and your amazing work"; and at 12:29, of pictures in a program: "well, let's do version 2 so we can demo
how to do that".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the pragma, the header, the four Home settings, ASCII, LOCAL lines, the names (case_scan_v3, fleet_names_v2, no word
     shared with another program), one INPUT form and no message box, every routine called and defined before its call, the
     helpers word for word FieldLab's but the prefix, the soft keys after the last BLIT_P, and the build script's own check.
  A  arithmetic: the constants; sxNew's patterns; sxCalc with straight paths against numpy, and with gravity against a
     projectile worked out another way (the quadratic's roots from numpy, the landing from the time of flight); the measuring
     error; sxEst against numpy's least squares; the two exact facts of the help pages (with straight paths every string
     passes through the source; with gravity each string is too high by 1/2 g t^2); every refusal of sxEst; a model of the
     calculator's 12 digits; the page of one stain at every angle; and what the two pages draw against what they list.
  B  behaviour: whole runs with every soft key, key, tap, drag and menu item, every refusal and Cancel, the hidden source, the
     four help pages, the same pictures with the calculator in degrees, SX_VALS and the returned line.
  T  the work of one frame while a finger drags, in PPL statements.
  P  the six pictures: each ICON line holds the PNG file that verify/round75/make_pictures.py paints, 120 by 54 pixels, with
     every alpha 0 (the Prime draws a pixel only there); each painted stain is as long as its angle says; the page of one stain
     draws the picture of the nearest angle in its frame, at each of its 81 angles; and help page 5's numbers.
  D  layout, and Z the checked file, as FieldLab's script.

    python3 verify/verify_SpatterLab_beta_ver02.py            (about a minute)
    python3 verify/verify_SpatterLab_beta_ver02.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, math, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP, getcontext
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

PROG = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver02.txt')
NAME = 'SpatterLab_beta_ver02'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS, DEG = chr(8722), chr(176)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
GCM = 980.665                  # standard gravity in cm/s^2
BLD, MAG, RED, GRN, BLU, GRAY, ORNG = 0xA00000, 0xC800C8, 0xFF0000, 0x008C3C, 0x003CC8, 0x5A5A5A, 0xFF4500
LISTS = ('sxStX', 'sxStY', 'sxSp', 'sxEd', 'sxEr')
HIDDEN = 'The source is hidden, so it does not move.  Menu shows it.'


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
def GL(h, name): return [float(v) for v in G(h, name)]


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
    """a number's text as sxF writes it: rounded once to d decimals, a half away from zero, with commas"""
    q = Decimal(repr(float(x)))
    t = str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
    if t.startswith('-'):
        t = t[1:] if Decimal(t) == 0 else MINUS + t[1:]
    return commas(t)


def pos(x, y): return '(%s, %s)' % (fx(x / 2, 1), fx((216 - y) / 2, 1))


# ---- the geometry, worked out another way than the program does ----
def ref_calc(st, sx, sy, hh, grav, err):
    """for each stain (x, y, speed in m/s, direction error in degrees, W / L error): the direction of its long axis, its W / L,
    whether it is long, its distance in cm, the tangent of the launch angle, the time of flight (None with straight paths)"""
    out = []
    for (x, y, sp, ed, er) in st:
        dx, dy = x - sx, y - sy
        p = math.hypot(dx, dy)
        t = None
        if p < 1:
            ux, uy, d, T, R = 1.0, 0.0, 0.0, 0.0, 1.0
        else:
            ux, uy, d = dx / p, dy / p, p / 2
            if grav:
                v = 100 * sp
                a = GCM * d * d / (2 * v * v)
                T = min(np.roots([a, -d, a - hh]).real)            # the flatter of the two launch angles
                c = 1 / math.sqrt(1 + T * T)
                vx, vy0 = v * c, v * T * c
                t = (vy0 + math.sqrt(vy0 * vy0 + 2 * GCM * hh)) / GCM     # the time at which the drop is at the floor
                A = math.atan2(GCM * t - vy0, vx)                   # the angle of its velocity with the floor there
            else:
                T = -hh / d
                A = math.atan2(hh, d)
            R = math.sin(A)
        if err:
            R = min(1.0, R * (1 + er))
            e = math.radians(ed)
            ux, uy = ux * math.cos(e) - uy * math.sin(e), ux * math.sin(e) + uy * math.cos(e)
        out.append(dict(ux=ux, uy=uy, R=R, use=1 if R <= 0.95 else 0, d=d, T=T, t=t))
    return out


def ref_est(st, cal):
    """the crossing by numpy's least squares over the long stains, and the strings; None when there is no crossing"""
    rows, rhs, idx = [], [], []
    for k, (s, c) in enumerate(zip(st, cal)):
        if c['use']:
            rows.append([-c['uy'], c['ux']]); rhs.append(-c['uy'] * s[0] + c['ux'] * s[1]); idx.append(k)
    if len(rows) < 2: return dict(cn=0, why='few', nu=len(rows))
    A = np.array(rows)
    det = float(np.linalg.det(A.T @ A))
    if det < 1e-4: return dict(cn=0, why='parallel', nu=len(rows), det=det)
    C = np.linalg.lstsq(A, np.array(rhs), rcond=None)[0]
    if not (0 <= C[0] <= 319 and 16 <= C[1] <= 217): return dict(cn=0, why='off', nu=len(rows), det=det, cx=C[0], cy=C[1])
    de = {k: math.hypot(st[k][0] - C[0], st[k][1] - C[1]) / 2 for k in idx}
    hs = {k: de[k] * math.tan(math.asin(cal[k]['R'])) for k in idx}
    miss = [(C[0] - st[k][0]) * cal[k]['uy'] - (C[1] - st[k][1]) * cal[k]['ux'] for k in idx]
    return dict(cn=1, nu=len(rows), det=det, cx=float(C[0]), cy=float(C[1]), cr=math.sqrt(sum(m * m for m in miss) / len(idx)),
                de=de, hs=hs, hm=sum(hs.values()) / len(hs), lo=min(hs.values()), hi=max(hs.values()))


def rand_stains(rng, n=10):
    return [(float(rng.randint(16, 303)), float(rng.randint(34, 201)), 5 + rng.randint(0, 40) / 10, rng.randint(-40, 40) / 10,
             rng.randint(-40, 40) / 1000) for _ in range(n)]


class Counted(Harness):
    """a harness that counts the PPL statements it runs"""
    nst = 0

    def _stmt(self, s, frame):
        self.nst += 1
        return Harness._stmt(self, s, frame)


ALLC, ERRS, RUNS, RETS, MENUS = [], [], [0], [], set()


def fresh(seed=1, cls=Harness):
    h = cls(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('sxInit()')
    return h


def setst(h, st):
    for k, nm in enumerate(LISTS): setg(h, nm, [float(s[k]) for s in st])


def stains(h): return list(zip(*[GL(h, nm) for nm in LISTS]))


def state(h, sx, sy, hh, grav=0, err=0, st=None):
    if st is not None: setst(h, st)
    for nm, v in (('sxSX', sx), ('sxSY', sy), ('sxH', hh), ('sxGrav', grav), ('sxErr', err)): setg(h, nm, float(v))


def calc(h):
    h.execute('sxCalc()')
    return [dict(ux=a, uy=b, R=c, use=int(d), d=e, T=f, a=g) for a, b, c, d, e, f, g in
            zip(*[GL(h, nm) for nm in ('sxUx', 'sxUy', 'sxWL', 'sxUse', 'sxDs', 'sxTt', 'sxAa')])]


def est(h):
    r = h.execute('sxEst()')
    return dict(ret=int(r), cn=int(G(h, 'sxCN')), nu=int(G(h, 'sxNU')), cx=float(G(h, 'sxCX')), cy=float(G(h, 'sxCY')),
                cr=float(G(h, 'sxCR')), de=GL(h, 'sxDe'), hs=GL(h, 'sxHs'), hm=float(G(h, 'sxHM')), lo=float(G(h, 'sxHLo')),
                hi=float(G(h, 'sxHHi')))


def run(script=None, seed=0, setup=None, cls=Harness):
    """a whole run of SpatterLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = cls(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('SpatterLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def menu_of(h, s):
    """the soft keys that stand under a page: the harness captures the page at its BLIT_P, before DRAWMENU"""
    return next(x.menu for x in h.screens[h.screens.index(s):] if x.menu)


def pages(h, f=None): return [s for s in h.screens if s.reason == 'blit' and s.func in ((f,) if f else ('sxFloor', 'sxSide', 'sxOneDraw'))]
def band(s): return ' | '.join(t.text for t in s.texts if t.y == 2)
def bands(h): return [band(s) for s in pages(h)]
def col(s, c): return [x for x in s.shapes if x.args and isinstance(x.args[-1], (int, float)) and int(x.args[-1]) == c]
def panel(s): return [t.text for t in sorted(s.texts, key=lambda t: t.y) if t.x == 254]
def fl(a): return [float(v) for v in a]


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names SpatterLab beta ver02, its date, Roger\'s words, what changed and this script; the '
      'opening page says "beta ver02"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// SPATTERLAB - beta ver02' in SRC
      and '// beta ver02 (9 Dec 2026): six painted stains on the page of one' in SRC and '// beta ver01 (9 Dec 2026): first version.' in SRC
      and '"well, let\'s do version 2 so we can demo how to do that"' in SRC and '"Blood Spots" (MORAVIA Education,' in SRC
      and 'verify_SpatterLab_beta_ver02.py checks every number' in SRC and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, sxGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[3-9]', SRC))
m = re.search(r'EXPORT SpatterLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of SpatterLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the whole file is ASCII', '!=' not in code and all(ord(c) < 128 for c in SRC),
      sorted(set(c for c in SRC if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
check('S5 one INPUT form, the source\'s height, whose field is {shV,[0]} (a typed list is refused by the calculator); no message box: '
      'every refusal is a line on the page', SRC.count('INPUT(') == 1 and 'INPUT({{shV,[0]}}, "Height of the source"' in SRC and 'MSGBOX(' not in SRC)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
fleet = sorted(glob.glob('programs/*.txt')) + sorted(glob.glob('candidates/*.txt')) + sorted(glob.glob('extras/*/*_beta_ver*.txt'))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + fleet, capture_output=True, text=True)
check('S6 only SpatterLab() and SX_VALS are EXPORTed; the other %d routines begin with sx, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and the extras finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['SX_VALS', 'SpatterLab'] and all(n.startswith('sx') for n in heads if n != 'SpatterLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout and PROG in fleet, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'SpatterLab')
theirs = {}
others = [f for f in fleet if 'SpatterLab' not in f]
for p_ in others:
    # the other program's code, without its comments: a credit that names this program is no clash (round 77)
    oc_ = '\n'.join(l_.split('//')[0] for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', oc_)):
        if w_.lower() in mine or w_.lower() in ('sx_vals', 'spatterlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of SpatterLab\'s %d routines, %d variables of the file, SX_VALS and SpatterLab is spelled, ignoring case, like any word of the code of the '
      'other %d programs (their comments left out)' % (len(heads), len(fvars), len(others)), not theirs and len(others) >= 68, theirs)
called = set(re.findall(r'\b(sx[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('sx'))
check('S8 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
fdsrc = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Drain', 'After', 'WaitAny', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'sx' + nm) is None or re.sub(r'\bsx', 'vx', body(SRC, 'sx' + nm)) != body(fdsrc, 'vx' + nm)]
ref_cm = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read()
cm_body = re.sub(r'\bsx', '', body(SRC, 'sxCm') or '').split('BEGIN', 1)[-1]
check('S9 the eight helpers are FieldLab\'s word for word but the prefix, and the comma routine\'s body is the fleet\'s reference',
      not diff_ and re.sub(r'\s+', ' ', cm_body).strip() in re.sub(r'\s+', ' ', ref_cm), diff_)


def seg(nm): return SRC[SRC.index('\n' + nm + '('):SRC.index('\nEND;', SRC.index('\n' + nm + '('))]


check('S10 the soft keys are drawn after the page\'s last BLIT_P to the screen, in sxFloor, sxSide and sxOneDraw (Lessons Learned rule 89)',
      all(seg(n).rindex('BLIT_P(G0') < seg(n).rindex(k) for n, k in (('sxFloor', 'sxKeys()'), ('sxSide', 'sxKeys()'), ('sxOneDraw', 'DRAWMENU('))))
mk = subprocess.run([sys.executable, os.path.join('verify', 'round75', 'make_spatterlab_ver02.py'), '--check'], capture_output=True, text=True)
check('S11 the program is what verify/round75/make_spatterlab_ver02.py writes from round 74\'s template, byte for byte: its help pages and '
      'opening page are set by the measured glyph widths (%s)' % ' / '.join(l for l in mk.stdout.split('\n') if 'widest' in l),
      mk.returncode == 0 and 'byte for byte' in mk.stdout, mk.stdout[-300:] + mk.stderr[-300:])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h0 = fresh()
co, si = GL(h0, 'sxCO'), GL(h0, 'sxSI')
check('A1 the constants: g = 980.665 cm/s^2 (standard gravity, 9.80665 m/s^2); 0.0174532925199, 0.523598775598 and 0.261799387799 are '
      'pi / 180, pi / 6 and pi / 12 to 12 digits; the table of 12 cosines and sines is that of 30, 60, ..., 360 degrees; the unit is 1',
      '980.665 * clD * clD' in SRC and abs(0.0174532925199 - math.pi / 180) < 5e-14 and abs(0.523598775598 - math.pi / 6) < 5e-13
      and abs(0.261799387799 - math.pi / 12) < 5e-13 and max(abs(co[k] - math.cos(math.radians(30 * (k + 1)))) for k in range(12)) < 1e-11
      and max(abs(si[k] - math.sin(math.radians(30 * (k + 1)))) for k in range(12)) < 1e-11 and abs(float(G(h0, 'sxUn')) - 1) < 1e-12)
bad, tight = [], 0
for sd in range(300):
    hh_ = fresh(seed=sd)
    st = stains(hh_)
    ok_ = (len(st) == 10 and all(16 <= s[0] <= 303 and 34 <= s[1] <= 201 and s[0] == int(s[0]) and s[1] == int(s[1]) for s in st)
           and all(5 <= s[2] <= 9 and abs(s[2] * 10 - round(s[2] * 10)) < 1e-9 for s in st)
           and all(abs(s[3]) <= 4 and abs(s[4]) <= 0.04 for s in st))
    close = [(a, b) for i, a in enumerate(st) for b in st[i + 1:] if abs(a[0] - b[0]) < 24 and abs(a[1] - b[1]) < 24]
    if close: tight += 1
    if not ok_: bad.append(sd)
check('A2 sxNew, 300 patterns: 10 stains each on whole pixels from 16 to 303 across and 34 to 201 down, launch speeds from 5 to 9 m/s in '
      'tenths, direction errors within 4 degrees and W / L errors within 4 percent; no two stains nearer than 24 pixels both across and '
      'down (%d patterns needed the limit of 400 tries)' % tight, not bad and tight == 0, (bad[:5], tight))
rng = random.Random(74)
hA = fresh()
worst = 0.0
for _ in range(400):
    st = rand_stains(rng)
    sx_, sy_, hh_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120)
    state(hA, sx_, sy_, hh_, 0, 0, st)
    got, ref = calc(hA), ref_calc(st, sx_, sy_, hh_, 0, 0)
    for g_, r_ in zip(got, ref):
        worst = max(worst, abs(g_['ux'] - r_['ux']), abs(g_['uy'] - r_['uy']), abs(g_['R'] - r_['R']), abs(g_['d'] - r_['d']),
                    abs(g_['T'] - r_['T']) / max(1, abs(r_['T'])), abs(g_['use'] - r_['use']), abs(g_['a']))
check('A3 sxCalc with straight paths against numpy, 400 random patterns, sources and heights (4,000 stains): the direction, W / L = '
      'sin(atan(h / d)), the distance, the path\'s slope and which stains are long (the largest difference %.1e)' % worst, worst < 1e-11, worst)
worst, land, flat, n_up = 0.0, 0.0, 0, 0
for _ in range(400):
    st = rand_stains(rng)
    sx_, sy_, hh_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120)
    state(hA, sx_, sy_, hh_, 1, 0, st)
    got, ref = calc(hA), ref_calc(st, sx_, sy_, hh_, 1, 0)
    for g_, r_, s_ in zip(got, ref, st):
        if r_['d'] == 0: continue
        v = 100 * s_[2]
        worst = max(worst, abs(g_['R'] - r_['R']), abs(g_['T'] - r_['T']) / max(1, abs(r_['T'])), abs(g_['use'] - r_['use']))
        # the drop of the program's T is at the floor after d cm sideways
        land = max(land, abs(hh_ + g_['T'] * g_['d'] - GCM * g_['d'] ** 2 * (1 + g_['T'] ** 2) / (2 * v * v)))
        other = max(np.roots([g_['a'], -g_['d'], g_['a'] - hh_]).real)
        flat += 1 if g_['T'] <= other + 1e-9 else 0
        n_up += 1 if g_['T'] > 0 else 0
check('A4 sxCalc with gravity, 400 random cases: the tangent of the launch angle is the smaller root that numpy finds for a T^2 - d T + '
      '(a - h) = 0, the drop is at the floor after d cm sideways (within %.1e cm), and W / L is the sine of the angle of the drop\'s '
      'velocity there, from its time of flight (the largest difference %.1e); %d of the drops were launched upward'
      % (land, worst, n_up), worst < 1e-9 and land < 1e-8 and flat >= 3990 and n_up > 20, (worst, land, flat, n_up))
state(hA, 100, 100, 60, 1, 1, [(100.0, 100.0, 5.0, 4.0, 0.04)] + rand_stains(rng, 9))
g_ = calc(hA)[0]
check('A5 a stain on the pixel under the source: the drop falls straight down, so the stain is round (W / L = 1), it is not a long stain, '
      'and it has no path to draw (distance 0)', g_['R'] == 1 and g_['use'] == 0 and g_['d'] == 0, g_)
worst, turned = 0.0, 0.0
for _ in range(200):
    st = rand_stains(rng)
    sx_, sy_, hh_, gr_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120), rng.randint(0, 1)
    state(hA, sx_, sy_, hh_, gr_, 0, st); plain = calc(hA)
    state(hA, sx_, sy_, hh_, gr_, 1, st); got, ref = calc(hA), ref_calc(st, sx_, sy_, hh_, gr_, 1)
    for g_, r_, p_, s_ in zip(got, ref, plain, st):
        worst = max(worst, abs(g_['ux'] - r_['ux']), abs(g_['uy'] - r_['uy']), abs(g_['R'] - r_['R']), abs(g_['R'] - min(1, p_['R'] * (1 + s_[4]))))
        ang = math.degrees(math.atan2(p_['ux'] * g_['uy'] - p_['uy'] * g_['ux'], p_['ux'] * g_['ux'] + p_['uy'] * g_['uy']))
        turned = max(turned, abs(ang - s_[3]))
        worst = max(worst, abs(g_['d'] - p_['d']), abs(g_['T'] - p_['T']))
check('A6 the measuring error, 200 random cases: the measured W / L is the true one times (1 + its error), 1 at most; the measured direction '
      'is the true one turned by its error (within %.1e degrees); the drop\'s true path is untouched' % turned, worst < 1e-11 and turned < 1e-9,
      (worst, turned))
n_cross, n_none, near, worst, why = 0, 0, 0, 0.0, {}
for _ in range(600):
    st = rand_stains(rng)
    sx_, sy_, hh_, gr_, er_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120), rng.randint(0, 1), rng.randint(0, 1)
    state(hA, sx_, sy_, hh_, gr_, er_, st)
    cal = calc(hA); got = est(hA); ref = ref_est(st, cal)
    edge = (ref.get('det', 1) < 2e-4 or ('cx' in ref and min(abs(ref['cx']), abs(ref['cx'] - 319), abs(ref['cy'] - 16), abs(ref['cy'] - 217)) < 1e-6))
    if edge: near += 1; continue
    if got['cn'] != ref['cn'] or got['nu'] != ref['nu'] or got['ret'] != ref['cn']: worst = 9; continue
    if ref['cn'] == 0:
        n_none += 1; why[ref['why']] = why.get(ref['why'], 0) + 1
        if not (got['cx'] == -1 and got['cy'] == -1 and got['hm'] == -1 and got['lo'] == -1 and got['hi'] == -1): worst = 8
        continue
    n_cross += 1
    worst = max(worst, abs(got['cx'] - ref['cx']), abs(got['cy'] - ref['cy']), abs(got['cr'] - ref['cr']), abs(got['hm'] - ref['hm']),
                abs(got['lo'] - ref['lo']), abs(got['hi'] - ref['hi']))
    for k in range(10):
        if cal[k]['use']: worst = max(worst, abs(got['de'][k] - ref['de'][k]), abs(got['hs'][k] - ref['hs'][k]))
        elif got['de'][k] != -1 or got['hs'][k] != -1: worst = 7
check('A7 sxEst against numpy\'s least squares, 600 random cases with and without gravity and measuring error: the crossing, the lines\' '
      'root mean square distance from it, each long stain\'s distance and string, and the strings\' mean, lowest and highest agree in %d '
      'cases (the largest difference %.1e); %d cases have no crossing on both sides (%s); %d cases at a limit were left out'
      % (n_cross, worst, n_none, why, near), worst < 1e-6 and n_cross > 400 and near < 5, (worst, n_cross, n_none, near))
w1, w2, n1, n2 = 0.0, 0.0, 0, 0
for _ in range(300):
    st = rand_stains(rng)
    sx_, sy_, hh_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120)
    state(hA, sx_, sy_, hh_, 0, 0, st); cal = calc(hA); got = est(hA)
    if got['cn']:
        n1 += 1
        w1 = max([w1, abs(got['cx'] - sx_), abs(got['cy'] - sy_), got['cr']] + [abs(got['hs'][k] - hh_) for k in range(10) if cal[k]['use']])
    state(hA, sx_, sy_, hh_, 1, 0, st); cal = calc(hA); got = est(hA); ref = ref_calc(st, sx_, sy_, hh_, 1, 0)
    if got['cn']:
        n2 += 1
        w2 = max([w2, abs(got['cx'] - sx_), abs(got['cy'] - sy_)] + [abs(got['hs'][k] - hh_ - GCM * ref[k]['t'] ** 2 / 2) for k in range(10) if cal[k]['use']])
check('A8 the two exact facts of help page 3, with no measuring error: with straight paths the lines cross under the source and every '
      'string passes through the source (%d cases, within %.1e); with gravity the lines still cross under the source, and each string '
      'passes above it by 1/2 g t^2 for its drop\'s time of flight t (%d cases, within %.1e cm)' % (n1, w1, n2, w2),
      w1 < 1e-7 and w2 < 1e-6 and n1 > 250 and n2 > 250, (w1, w2, n1, n2))
# ---- the refusals of sxEst ----
st9 = [(100.0 + 20 * k, 100.0, 6.0, 0.0, 0.0) for k in range(10)]
state(hA, 20, 100, 60, 0, 0, st9); calc(hA); e1 = est(hA)                      # ten stains on one line through the point under the source
state(hA, 160, 116, 120, 0, 0, [(150.0 + 2 * k, 110.0 + k, 6.0, 0.0, 0.0) for k in range(10)]); c2 = calc(hA); e2 = est(hA)   # all nearly round
state(hA, 160, 116, 60, 0, 0, rand_stains(rng)); calc(hA)
ux, uy = GL(hA, 'sxUx'), GL(hA, 'sxUy')
setg(hA, 'sxUse', [1.0, 1.0] + [0.0] * 8); setg(hA, 'sxStX', [100.0, 100.0] + GL(hA, 'sxStX')[2:]); setg(hA, 'sxStY', [60.0, 160.0] + GL(hA, 'sxStY')[2:])
setg(hA, 'sxUx', fl([-0.995037190210, -0.995037190210] + ux[2:])); setg(hA, 'sxUy', fl([0.099503719021, -0.099503719021] + uy[2:]))
e3 = est(hA)                                                                   # two lines that cross at 600 pixels across: off the floor
hA.execute('sxVals()')
v3 = fl(G(hA, 'SX_VALS'))
check('A9 no crossing, each time with sxEst = 0, the crossing and the strings at -1, and SX_VALS\' three numbers at -1: ten stains on one '
      'line (the lines are parallel: %d long stains), a source 120 cm above ten stains that are all nearly round (%d long stains), and two '
      'lines that cross 600 pixels across, off the floor' % (e1['nu'], e2['nu']),
      e1['cn'] == 0 and e1['nu'] == 10 and e2['cn'] == 0 and e2['nu'] < 2 and e3['cn'] == 0 and e3['nu'] == 2
      and all(e_['ret'] == 0 and e_['cx'] == -1 and e_['hm'] == -1 for e_ in (e1, e2, e3)) and v3[4:7] == [-1, -1, -1], (e1, e2, e3, v3))


# ---- a model of the calculator's 12 digits: the program's own steps in Python's decimal module ----
def model12(st, sx, sy, hh, grav, err):
    getcontext().prec = 12
    D = Decimal
    H = D(hh)
    half = D('0.5')

    def rt(x): return (+x).sqrt()
    U, R, use = [], [], []
    for (x, y, sp, ed, er) in st:
        dx, dy = D(x) - D(sx), D(y) - D(sy)
        p = rt(dx * dx + dy * dy)
        if p < 1: ux, uy, r = D(1), D(0), D(1)
        else:
            ux, uy = dx / p, dy / p
            d = p / 2
            if grav:
                v = 100 * D(repr(sp))
                a = D('980.665') * d * d / (2 * v * v)
                s = rt(max(D(0), d * d - 4 * a * (a - H)))
                T = 2 * (a - H) / (d + s)
                ta = (H + a * (1 + T * T)) / d
            else: ta = H / d
            r = ta / rt(1 + ta * ta)
        if err:
            r = min(D(1), r * (1 + D(repr(er))))
            e = D(repr(ed)) * D('0.0174532925199')
            c, q = +D(math.cos(float(e))), +D(math.sin(float(e)))
            ux, uy = ux * c - uy * q, ux * q + uy * c
        U.append((ux, uy)); R.append(r); use.append(r <= D('0.95'))
    A = B = Dd = P = Q = D(0); n = 0
    for (x, y, *_), (ux, uy), u in zip(st, U, use):
        if not u: continue
        n += 1
        A += uy * uy; B -= ux * uy; Dd += ux * ux
        w = uy * D(x) - ux * D(y)
        P += uy * w; Q -= ux * w
    if n < 2: return None
    det = A * Dd - B * B
    if det < D('0.0001'): return None
    cx, cy = (Dd * P - B * Q) / det, (A * Q - B * P) / det
    if cx < 0 or cx > 319 or cy < 16 or cy > 217: return None
    hs = []
    for (x, y, *_), r, u in zip(st, R, use):
        if not u: continue
        de = rt((D(x) - cx) ** 2 + (D(y) - cy) ** 2) / 2
        hs.append(de * r / rt(1 - r * r))
    k = D(0)
    for v_ in hs: k += v_
    return dict(cx=cx, cy=cy, hm=k / n, lo=min(hs), hi=max(hs), use=use)


def texts12(cx, cy, hm, lo, hi, hh):
    def q(v, d):
        t = str(Decimal(str(v)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))
        return t[1:] if t.startswith('-') and Decimal(t) == 0 else t
    return (q(Decimal(str(cx)) / 2, 1), q((216 - Decimal(str(cy))) / 2, 1), q(hm, 1), q(lo, 1), q(hi, 1), q(Decimal(q(Decimal(str(hm)) - hh, 1)), 1))


n12, diff12, flips = 0, [], 0
for _ in range(400):
    st = rand_stains(rng)
    sx_, sy_, hh_, gr_, er_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120), rng.randint(0, 1), rng.randint(0, 1)
    state(hA, sx_, sy_, hh_, gr_, er_, st)
    cal = calc(hA); got = est(hA); mod = model12(st, sx_, sy_, hh_, gr_, er_)
    if (mod is None) != (got['cn'] == 0): flips += 1; continue
    if mod is None: continue
    if [bool(c['use']) for c in cal] != mod['use']: flips += 1; continue
    n12 += 1
    a_ = texts12(got['cx'], got['cy'], got['hm'], got['lo'], got['hi'], hh_)
    b_ = texts12(mod['cx'], mod['cy'], mod['hm'], mod['lo'], mod['hi'], hh_)
    if a_ != b_: diff12.append((a_, b_))
getcontext().prec = 28
check('A10 a model of the calculator\'s 12 digits (Python\'s decimal module, the program\'s own steps in its order), 400 random cases: in '
      '%d cases with a crossing, every number that a page shows (the crossing to 0.1 cm, the strings\' mean, lowest and highest to 0.1 cm, '
      'and how far the mean is from the source) reads the same in 12 digits as in the harness\'s 16, but for %d cases at a tie of the '
      'last decimal; %d cases fell on the other side of a limit' % (n12, len(diff12), flips), n12 > 280 and len(diff12) <= 2 and flips <= 2,
      (n12, diff12[:3], flips))
check('A11 a place as text: the pixel (160, 116) is "(80.0, 50.0)", the corner (319, 16) is "(159.5, 100.0)", and sxF(1234.5, 1) has its '
      'comma', hA.execute('sxPos(160, 116)') == '(80.0, 50.0)' and hA.execute('sxPos(319, 16)') == '(159.5, 100.0)'
      and hA.execute('sxPos(8, 209)') == pos(8, 209) and hA.execute('sxF(1234.5, 1)') == '1,234.5')
# ---- the page of one stain at every angle ----
bad = []
hO = fresh()
for ang in range(10, 91):
    setg(hO, 'sxAng', float(ang)); hO.screens[:] = []
    hO.execute('sxOneDraw()')
    s_ = [s for s in hO.screens if s.func == 'sxOneDraw'][-1]
    sn = math.sin(math.radians(ang))
    tx = [t.text for t in s_.texts]
    third = ('A drop that falls straight down leaves a round stain.' if ang == 90 else 'A steep path leaves a stain that is nearly round.' if ang >= 60
             else 'The lower the angle, the longer the stain.' if ang > 30 else 'A low angle leaves a long, narrow stain.')
    want = ['Angle of impact = %d%s' % (ang, DEG), 'Width W = 4.0 mm, length L = %s mm' % fx(4 / sn, 1),
            'W / L = %s, the sine of %d degrees' % (fx(sn, 3), ang), third]
    gray = [x.args for x in col(s_, GRAY) if x.cmd == 'LINE_P']
    ends = sorted(float(a[2]) for a in gray)
    polys = [x.args[0] for x in col(s_, BLD) if x.cmd == 'FILLPOLY_P']
    top = [(float(p[0]), float(p[1])) for p in polys[1]]
    drop = [(float(p[0]), float(p[1])) for p in polys[0]]
    cxd, cyd = sum(p[0] for p in drop) / 12, sum(p[1] for p in drop) / 12
    ok_ = (all(w in tx for w in want) and len(gray) == 2 and all(float(a[3]) == 104 for a in gray)
           and abs(ends[0] - (190 - 8 / sn)) < 1e-9 and abs(ends[1] - (190 + 8 / sn)) < 1e-9
           and abs(max(p[0] for p in top) - (100 + 12 / sn)) < 1e-9 and abs(min(p[0] for p in top) - (100 - 12 / sn)) < 1e-9
           and abs(max(p[1] for p in top) - 161) < 1e-9 and abs(min(p[1] for p in top) - 137) < 1e-9 and len(top) == 24
           and abs(cxd - (190 - 62 * math.cos(math.radians(ang)))) < 1e-9 and abs(cyd - (104 - 62 * sn)) < 1e-9
           and max(p[1] for p in drop) <= 104 and s_.menu == ['', '', '', '', '', 'Back'])
    if not ok_: bad.append((ang, tx, ends))
check('A12 the page of one stain at each of the 81 angles from 10 to 90 degrees: its three lines of numbers are Python\'s (the length 4 / '
      'sin A to 0.1 mm, W / L = sin A to three decimals), its remark is the one for the angle, the two edges of the drop\'s path meet the '
      'surface 16 / sin A pixels apart, the stain from above is 24 pixels wide and 24 / sin A long, and the drop stays above the surface',
      not bad, bad[:2])
# ---- what the floor draws against what it lists ----
bad, nfl = [], 0
hF = fresh()
for trial in range(60):
    st = rand_stains(rng)
    sx_, sy_, hh_, gr_, er_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120), rng.randint(0, 1), rng.randint(0, 1)
    state(hF, sx_, sy_, hh_, gr_, er_, st); setg(hF, 'sxShL', 1.0); setg(hF, 'sxHide', 0.0); setg(hF, 'sxView', 1.0)
    cal = calc(hF); got = est(hF); hF.screens[:] = []
    hF.execute('sxFloor()')
    s_ = pages(hF, 'sxFloor')[-1]
    polys = [x.args[0] for x in col(s_, BLD) if x.cmd == 'FILLPOLY_P']
    ok_ = len(polys) == 10
    for k, (pl, c, s) in enumerate(zip(polys, cal, st)):
        pts = [(float(p[0]) - s[0], float(p[1]) - s[1]) for p in pl]
        along = [p[0] * c['ux'] + p[1] * c['uy'] for p in pts]
        across = [-p[0] * c['uy'] + p[1] * c['ux'] for p in pts]
        ea = min(24, 4 / max(0.1, c['R']))
        ok_ = ok_ and len(pts) == 12 and abs(max(along) - ea) < 1e-9 and abs(min(along) + ea) < 1e-9 and abs(max(across) - 4) < 1e-9 and abs(min(across) + 4) < 1e-9
    mag = [x.args for x in col(s_, MAG) if x.cmd == 'LINE_P']
    longs = [k for k in range(10) if cal[k]['use']]
    ok_ = ok_ and len(mag) == len(longs) and all(
        abs(float(a[0]) - st[k][0]) < 1e-9 and abs(float(a[1]) - st[k][1]) < 1e-9 and abs(float(a[2]) - (st[k][0] - 400 * cal[k]['ux'])) < 1e-7
        and abs(float(a[3]) - (st[k][1] - 400 * cal[k]['uy'])) < 1e-7 for a, k in zip(mag, longs))
    tails = [x for x in col(s_, BLD) if x.cmd == 'LINE_P']
    ok_ = ok_ and len(tails) == len(longs)
    grn = [x.args for x in col(s_, GRN) if x.cmd == 'LINE_P']
    red = [x.args for x in col(s_, RED) if x.cmd == 'LINE_P']
    if got['cn']:
        r0 = max(4, got['cr'])
        cen = (sum(float(a[0]) for a in grn[:12]) / 12, sum(float(a[1]) for a in grn[:12]) / 12)
        rad = max(math.hypot(float(a[0]) - got['cx'], float(a[1]) - got['cy']) for a in grn[:12])
        ok_ = ok_ and len(grn) == 24 and abs(cen[0] - got['cx']) < 1e-7 and abs(cen[1] - got['cy']) < 1e-7 and abs(rad - r0) < 1e-7
        ok_ = ok_ and band(s_) == 'Lines cross at %s; the source is at %s.' % (pos(got['cx'], got['cy']), pos(sx_, sy_))
        nfl += 1
    else:
        ok_ = ok_ and not grn and band(s_) in ('Fewer than two long stains, so no lines can cross.', 'The lines of the long stains do not cross on this floor.')
    ok_ = ok_ and len(red) == 26 and abs(sum(float(a[0]) for a in red[:12]) / 12 - sx_) < 1e-9 and abs(sum(float(a[1]) for a in red[:12]) / 12 - sy_) < 1e-9
    if not ok_: bad.append((trial, band(s_), len(polys), len(mag), len(longs), len(grn), len(red)))
check('A13 what the floor draws against what the program worked out, 60 random states: each of the 10 stains is an oval of 12 corners, 4 '
      'pixels half wide and min(24, 4 / (W / L)) half long along its direction; each long stain has its tail and its magenta line, 400 '
      'pixels back along its direction; the green ring is round the crossing with the lines\' root mean square distance as its radius (4 '
      'at least); the red ring is round the source; and the band gives the crossing and the source to 0.1 cm (%d states with a crossing)'
      % nfl, not bad and nfl > 40, bad[:3])
# ---- what the side view draws against what it lists ----
bad, nsd, ncut = [], 0, 0
for trial in range(60):
    st = rand_stains(rng)
    sx_, sy_, hh_, gr_, er_ = rng.randint(8, 311), rng.randint(24, 209), rng.randint(10, 120), rng.randint(0, 1), rng.randint(0, 1)
    if trial < 3:
        # slow drops that land far from a high source, each W / L measured 4 percent too big: their strings pass above the
        # top of the plot (with no measuring error the highest string of this floor passes 183.9 cm up, just under the top)
        st = [(16.0 + 3 * k, 34.0 + 2 * k, 5.0, 0.0, 0.04) for k in range(10)]
        sx_, sy_, hh_, gr_, er_ = 311, 209 - 10 * trial, 120, 1, 1
    state(hF, sx_, sy_, hh_, gr_, er_, st); setg(hF, 'sxShL', 1.0); setg(hF, 'sxHide', 0.0); setg(hF, 'sxView', 2.0)
    cal = calc(hF); got = est(hF); ref = ref_calc(st, sx_, sy_, hh_, gr_, 0); hF.screens[:] = []
    hF.execute('sxSide()')
    s_ = pages(hF, 'sxSide')[-1]
    blue = [fl(x.args[:4]) for x in col(s_, BLU) if x.cmd == 'LINE_P']
    flying = [k for k in range(10) if cal[k]['d'] > 0]
    ok_ = len(blue) == 10 * len(flying)
    for j, k in enumerate(flying):
        sg = blue[10 * j:10 * j + 10]
        ok_ = ok_ and abs(sg[0][0] - 44) < 1e-9 and abs(sg[0][1] - (204 - hh_)) < 1e-9 and abs(sg[-1][2] - (44 + cal[k]['d'])) < 1e-9 and abs(sg[-1][3] - 204) < 1e-6
        ok_ = ok_ and all(abs(sg[i][2] - sg[i + 1][0]) < 1e-9 and abs(sg[i][3] - sg[i + 1][1]) < 1e-9 for i in range(9))
        if gr_:
            # each corner of the path is on the parabola of a drop that leaves at v with the tangent T (numpy's root)
            v = 100 * st[k][2]; T = ref[k]['T']
            ok_ = ok_ and all(abs((204 - sg[i][3]) - (hh_ + T * (sg[i][2] - 44) - GCM * (sg[i][2] - 44) ** 2 * (1 + T * T) / (2 * v * v))) < 1e-6 for i in range(10))
    mag = [fl(x.args[:4]) for x in col(s_, MAG) if x.cmd == 'LINE_P']
    longs = [k for k in range(10) if cal[k]['use']]
    pn = panel(s_)
    if got['cn']:
        nsd += 1
        ok_ = ok_ and len(mag) == len(longs)
        for a, k in zip(mag, longs):
            de, hs = got['de'][k], got['hs'][k]
            ok_ = ok_ and abs(a[0] - (44 + de)) < 1e-9 and a[1] == 204
            if hs > 184:
                ncut += 1
                ok_ = ok_ and a[3] == 20 and abs((a[0] - a[2]) / de - 184 / hs) < 1e-9          # cut off at the top, on the same line
            else: ok_ = ok_ and abs(a[2] - 44) < 1e-9 and abs(a[3] - (204 - hs)) < 1e-9
        dv = float(Decimal(repr(got['hm'] - hh_)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        tail = ['The same', 'height'] if dv == 0 else ['Too high' if dv > 0 else 'Too low', 'by %s cm' % fx(abs(dv), 1)]
        ok_ = ok_ and pn == ['Strings, cm', 'mean ' + fx(got['hm'], 1), 'low ' + fx(got['lo'], 1), 'high ' + fx(got['hi'], 1), 'Source', '%d cm up' % hh_] + tail
        grn = [x.args for x in col(s_, GRN) if x.cmd == 'LINE_P']
        ok_ = ok_ and (len(grn) == 24 and abs(sum(float(a[1]) for a in grn[:12]) / 12 - (204 - got['hm'])) < 1e-7 if got['hm'] <= 184 else not grn)
    else:
        ok_ = ok_ and not mag and pn == ['Strings', 'none', 'Source', '%d cm up' % hh_]
    red = [x.args for x in col(s_, RED) if x.cmd == 'LINE_P']
    ok_ = ok_ and len(red) == 24 and abs(sum(float(a[1]) for a in red[:12]) / 12 - (204 - hh_)) < 1e-9
    if not ok_: bad.append((trial, pn, len(blue), len(flying), len(mag), len(longs)))
check('A14 what the side view draws against what the program worked out, 60 random states: each drop\'s path, 10 pieces from the source to '
      'its stain on the floor line, and with gravity every corner on the parabola of its launch speed and angle; each long stain\'s '
      'string, from the stain to its height over the crossing, or cut off at the top on the same line (%d strings); the green ring at the '
      'strings\' mean; the red ring at the source; and the panel\'s numbers to 0.1 cm with "Too high by", "Too low by" or "The same '
      'height" (%d states with a crossing)' % (ncut, nsd), not bad and nsd > 40 and ncut > 5, bad[:3])

# ================================================================ B. behaviour
print('=== B. behaviour')
hB, rB, eB = run(seed=5)
st5 = stains(hB)
w0 = hB.screens[0]
v = fl(G(hB, 'SX_VALS'))
check('B1 a plain run: the opening page says what the program is and "A teaching aid: not validated for forensic or legal use."; the '
      'floor shows the source in the middle, 60 cm up, with the lines crossing under it; Esc ends the run with "%s"; SX_VALS = %s'
      % (rB, [round(x, 3) for x in v]),
      any('not validated for forensic or legal use' in t.text for t in w0.texts) and any(t.text == 'SpatterLab' and t.font == 3 for t in w0.texts)
      and bands(hB) == ['Lines cross at (80.0, 50.0); the source is at (80.0, 50.0).']
      and rB == 'SpatterLab: 10 stains, source 60 cm up, strings 60.0 cm; see SX_VALS'
      and [round(x, 6) for x in v] == [10, 80, 50, 60, 80, 50, 60, 0, 0] and not eB, (rB, v, bands(hB), eB))


def sc_keys(h):
    h.tap(*K1); h.tap(*K1)                       # lines off, lines on
    h.tap(*K2); h.tap(*K1); h.tap(*K1); h.tap(*K2)   # the side view, lines off and on there, back to the floor
    h.tap(*K4)                                   # a new pattern
    h.tap(160, 8)                                # a tap on the band does nothing
hB, rB, eB = run(sc_keys, seed=5)
bt = bands(hB)
pg = pages(hB)
check('B2 the soft keys Lines, Side and Floor, and New: with the lines off the floor\'s band tells where the source is and what to do, '
      'and no magenta line or green ring is drawn; the side view\'s second key reads "Floor"; New gives other stains and leaves the '
      'source where it was; a tap on the band changes nothing',
      bt[1] == 'Source at (80.0, 50.0), 60 cm up.  Touch the floor to move it.' and not col(pg[1], MAG) and not col(pg[1], GRN)
      and bt[3] == 'Slide a finger up or down to raise or lower the source.' and menu_of(hB, pg[3])[1] == 'Floor' and menu_of(hB, pg[0])[1] == 'Side'
      and bt[4] == 'From the side.  Soft key Lines draws the strings.' and panel(pg[4])[:2] == ['Strings', 'not drawn']
      and not [x for x in col(pg[4], MAG) if x.cmd == 'LINE_P'] and bt[6] == bt[0] and stains(hB) != st5 and bt[7] == bt[0] and bt[8] == bt[0]
      and len(bt) == 9 and not eB, (bt, eB))


def sc_pm(h):
    for _ in range(13): h.press('Plus')          # 60 -> 120, then refused once
    for _ in range(23): h.press('Minus')         # 120 -> 10, then refused once
    h.press('Plus')
hB, rB, eB = run(sc_pm, seed=5)
bt = bands(hB)
hs_ = [float(s.texts and 0) for s in []]
check('B3 the + and - keys move the source 5 cm: up to 120 cm, where the next + is refused with "The source cannot go above 120 cm, so it '
      'was not moved."; down to 10 cm, where the next - is refused with "The source cannot go below 10 cm, so it was not moved."; a note '
      'lasts one frame; the run ends with the source 15 cm up',
      bt[13] == 'The source cannot go above 120 cm, so it was not moved.' and bt[12] == bt[0] and bt[14] == bt[0]
      and bt[36] == 'The source cannot go below 10 cm, so it was not moved.' and bt[37] == bt[0] and float(G(hB, 'sxH')) == 15
      and 'source 15 cm up' in rB and not eB, (bt[11:15], bt[34:38], G(hB, 'sxH'), eB))


def sc_height(h):
    for a in (CANCEL, [5], [121], [60.5], [500.5], [85]):
        h.press('Enter'); h.choose(5); h.answer(a)
hB, rB, eB = run(sc_height, seed=5)
bt = bands(hB)
inp = hB.inputs
check('B4 the typed height: Cancel changes nothing; 5 and 121 are refused with "The height was not changed: it goes from 10 to 120 cm."; '
      '60.5 with "The height was not changed: type a whole number of cm."; 500.5, which breaks both rules, with the first; 85 is taken; '
      'the form is "%s" with the field "%s" and the help "%s"' % (inp[0].title, inp[0].labels[0], inp[0].helps[0]),
      bt[1] == bt[0] and bt[2] == bt[3] == 'The height was not changed: it goes from 10 to 120 cm.'
      and bt[4] == 'The height was not changed: type a whole number of cm.' and bt[5] == bt[2] and float(G(hB, 'sxH')) == 85
      and len(inp) == 6 and inp[0].title == 'Height of the source' and inp[0].helps[0] == 'In cm: a whole number from 10 to 120'
      and 'source 85 cm up' in rB and not eB, (bt, G(hB, 'sxH'), eB))


def sc_drag(h):
    h.drag([(100, 100), (120, 110), (200, 150)])
    h.drag([(200, 150), (300, 60), (400, -50)])       # off the floor: the source stops at its edge
    h.tap(40, 40)
hB, rB, eB = run(sc_drag, seed=5)
bt = bands(hB)
want = ['(80.0, 50.0)', pos(100, 100), pos(120, 110), pos(200, 150), pos(200, 150), pos(300, 60), pos(311, 24), pos(311, 24), pos(40, 40), pos(40, 40)]
check('B5 a finger on the floor: the source goes to the finger and follows it, a frame for each place, and with straight paths and no '
      'measuring error the lines cross under the source in every frame; a drag off the floor leaves the source at the edge, (155.5, '
      '96.0); a tap moves the source there',
      bt == ['Lines cross at %s; the source is at %s.' % (w, w) for w in want] and (float(G(hB, 'sxSX')), float(G(hB, 'sxSY'))) == (40, 40)
      and not eB, (bt, eB))


def sc_side(h):
    h.tap(*K2)
    h.drag([(100, 144), (100, 100), (100, 61), (100, 63)])     # 60 (no change), 105, 145 -> 120, 140 -> 120 (no change)
    h.drag([(300, 190), (300, 300)])                           # 15, then 10
    h.tap(150, 124)                                            # 80
hB, rB, eB = run(sc_side, seed=5)
pn = [panel(s)[5] for s in pages(hB, 'sxSide')]
check('B6 a finger in the side view: the source\'s height follows it in steps of 5 cm, from 10 to 120 cm (%s)' % pn,
      pn == ['60 cm up', '105 cm up', '120 cm up', '120 cm up', '15 cm up', '10 cm up', '10 cm up', '80 cm up', '80 cm up'] and float(G(hB, 'sxH')) == 80
      and (float(G(hB, 'sxSX')), float(G(hB, 'sxSY'))) == (160, 116) and not eB, (pn, eB))


def sc_hide(h):
    h.press('Enter'); h.choose(4)                 # hide
    h.tap(100, 100); h.press('Plus'); h.press('Enter'); h.choose(5)
    h.tap(*K2); h.tap(100, 100); h.tap(*K2)
    h.tap(*K1)
    h.tap(*K4)                                    # new stains and a new hidden source
    h.tap(*K1); h.tap(*K2)
    h.press('Enter'); h.choose(4)                 # show
hB, rB, eB = run(sc_hide, seed=5)
bt = bands(hB)
pg = pages(hB)
newsrc = (float(G(hB, 'sxSX')), float(G(hB, 'sxSY')), float(G(hB, 'sxH')))
check('B7 the hidden source: the floor has no red ring and its band asks "Where is the source?"; a finger, the + key and Menu, Height of '
      'the source all leave it where it is, each with "%s" and no form; the side view draws no path and its panel says "hidden"; with '
      'the lines off the band says so; New gives new stains and moves the hidden source (to %s, %d cm up) with a note; Show the source '
      'brings the red ring back' % (HIDDEN, pos(newsrc[0], newsrc[1]), newsrc[2]),
      bt[1] == 'The lines cross at (80.0, 50.0) cm.  Where is the source?' and not col(pg[1], RED) and bt[2] == bt[3] == bt[4] == HIDDEN
      and not hB.inputs and bt[5] == 'Each string rises from its stain at the angle of impact.' and not col(pg[5], BLU) and not col(pg[5], RED)
      and panel(pg[5])[4:] == ['Source', 'hidden'] and bt[6] == HIDDEN and bt[8] == 'The source is hidden.  Soft key Lines draws the lines.'
      and bt[9] == 'New stains, and the hidden source is in a new place.' and newsrc[:2] != (160, 116) and 40 <= newsrc[0] <= 280
      and 50 <= newsrc[1] <= 190 and newsrc[2] in range(20, 121, 5) and len(col(pg[-1], RED)) == 24 and panel(pg[-1])[5] == '%d cm up' % newsrc[2]
      and not eB, (bt, newsrc, eB))


def sc_menu(h):
    h.press('Enter'); h.choose(0)                 # Esc on the menu
    h.press('Enter'); h.choose(2)                 # gravity
    h.tap(*K2)
    h.press('Enter'); h.choose(3)                 # measuring error
    h.tap(*K2)
    h.press('Enter'); h.choose(3); h.press('Enter'); h.choose(2)     # both off again
    h.press('Enter'); h.choose(1)                 # a new pattern from the menu
    h.press('Enter'); h.choose(2); h.press('Enter'); h.choose(7)     # gravity, then Quit at once
hB, rB, eB = run(sc_menu, seed=5)
bt = bands(hB)
pg = pages(hB)
cs_ = [c.items for c in hB.chooses]
p2 = panel(pg[3])
ref = ref_calc(st5, 160, 116, 60, 1, 0)
hm_g = sum(60 + GCM * r['t'] ** 2 / 2 for r in ref if r['R'] <= 0.95) / sum(1 for r in ref if r['R'] <= 0.95)
vend = fl(G(hB, 'SX_VALS'))
check('B8 the menu: Esc changes nothing; Paths: add gravity leaves the crossing under the source, and the side view\'s panel says "Too '
      'high" %s (the mean of 1/2 g t^2 over the long stains, from Python: %.4f cm); Add measuring error moves the crossing off the '
      'source; each item\'s words follow its setting; New pattern of stains; and Quit, right after gravity is turned on, returns the '
      'numbers with gravity (%s; SX_VALS ends %s)' % (p2[7], hm_g - 60, rB, vend[6:]),
      bt[1] == bt[0] and bt[2] == bt[0] and p2[6] == 'Too high' and p2[7] == 'by %s cm' % fx(hm_g - 60, 1) and p2[1] == 'mean ' + fx(hm_g, 1)
      and bt[5] != bt[0] and bt[5].startswith('Lines cross at (') and bt[5].endswith('; the source is at (80.0, 50.0).')
      and cs_[0][1:4] == ['Paths: add gravity', 'Add measuring error', 'Hide the source']
      and cs_[2][1] == 'Paths: make them straight' and cs_[3][2] == 'Take the measuring error away' and len(cs_[0]) == 7
      and cs_[0][0] == 'New pattern of stains' and cs_[0][4:] == ['Height of the source', 'Help', 'Quit'] and stains(hB) != st5
      and vend[7:] == [1, 0] and vend[6] > 60.5 and rB == 'SpatterLab: 10 stains, source 60 cm up, strings %s cm; see SX_VALS' % fx(vend[6], 1)
      and not eB, (bt, p2, cs_[:4], rB, vend, eB))


def sc_help(h):
    h.tap(*K5); h.press('Enter', 'Enter', 'Enter', 'Enter', 'Enter')
    h.tap(*K5); h.press('Esc')
    h.press('Enter'); h.choose(6); h.press('Enter', 'Esc')
    h.tap(*K5); h.tap(100, 100); h.tap(100, 100); h.press('Esc')
hB, rB, eB = run(sc_help, seed=5)
hp = [s for s in hB.screens if s.func == 'sxPgEnd']
hp_titles = [[t.text for t in s.texts if t.font == 2][0] for s in hp]
T4 = ['SpatterLab help 1/5: What you see', 'SpatterLab help 2/5: The angle of impact', 'SpatterLab help 3/5: Strings and gravity',
      'SpatterLab help 4/5: How it is drawn', 'SpatterLab help 5/5: A picture in a program']
alltext = ' '.join(t.text for s in hp[:5] for t in sorted(s.texts, key=lambda t: t.y))
check('B9 the five help pages, in order, from the soft key and from the menu; a tap turns a page as a key does, and Esc goes back from '
      'any page; the pages give the rule W / L, Balthazard\'s study of 1939, the study of 2015 with its 64 cm and 91 cm, and "not '
      'validated for forensic or legal use", and page 5 tells of the pictures: %s' % hp_titles[:5],
      hp_titles == T4 + T4[:1] + T4[:2] + T4[:3] and 'W / L is the sine of the angle of impact' in alltext and 'in 1939' in alltext
      and '64 cm up at 91 cm (Laan and others, 2015)' in alltext and 'not validated for forensic or legal use' in alltext
      and 'above 0.95' in alltext and 'only where its alpha is 0' in alltext and 'it is not a photograph' in alltext and not eB, (hp_titles, eB))


def sc_one(h):
    h.tap(*K3)
    h.drag([(20, 100), (160, 100), (300, 100), (500, 100)])    # 10, 50, 90, 90
    h.press('Minus'); h.press('Minus'); h.press('Plus'); h.press('Plus'); h.press('Plus')   # 85, 80, 85, 90, 90
    h.tap(0, 60)                                               # 10
    h.press('Minus')                                           # 10 still
    h.tap(*K1); h.tap(*K5)                                     # the empty soft keys do nothing
    h.tap(*K6)                                                 # Back
    h.tap(*K2); h.tap(*K3); h.press('Esc')                     # from the side view, and Esc
    h.tap(*K3); h.press('Enter')                               # and Enter
hB, rB, eB = run(sc_one, seed=5)
one = [s for s in hB.screens if s.reason == 'blit' and s.func == 'sxOneDraw']
angs = [int(re.search(r'= (\d+)', [t.text for t in s.texts if t.text.startswith('Angle of impact')][0]).group(1)) for s in one]
seq = [s.func for s in hB.screens if s.reason == 'blit' and s.func in ('sxFloor', 'sxSide', 'sxOneDraw')]
check('B10 the page of one stain: it opens at 30 degrees; a finger sets the angle from 10 degrees at the left to 90 at the right, and it '
      'follows the finger; + and - change it by 5 degrees, from 10 to 90; the five empty soft keys do nothing; Back, Esc and Enter go '
      'back to the page it was opened from, the floor or the side view (angles drawn: %s)' % angs,
      angs[:4] == [30, 10, 50, 90] and angs[4:10] == [90, 85, 80, 85, 90, 90] and angs[10:15] == [10, 10, 10, 10, 10]
      and seq[-6:] == ['sxFloor', 'sxSide', 'sxOneDraw', 'sxSide', 'sxOneDraw', 'sxSide'] and seq[:17] == ['sxFloor'] + ['sxOneDraw'] * 15 + ['sxFloor']
      and float(G(hB, 'sxAng')) == 10 and not eB, (angs, seq[-8:], eB))
# ---- the pages with no crossing, drawn as they stand ----
hN = fresh(seed=5)
state(hN, 160, 116, 120, 0, 0, [(150.0 + 2 * k, 110.0 + k, 6.0, 0.0, 0.0) for k in range(10)])
calc(hN); est(hN); setg(hN, 'sxView', 1.0); hN.execute('sxFloor()'); setg(hN, 'sxView', 2.0); hN.execute('sxSide()')
state(hN, 20, 100, 60, 0, 0, st9)
calc(hN); est(hN); setg(hN, 'sxView', 1.0); hN.execute('sxFloor()'); setg(hN, 'sxView', 2.0); hN.execute('sxSide()')
bn = [band(s) for s in pages(hN)]
check('B11 with no crossing, both pages say why, the side view\'s panel says "Strings none", and no ring or string is drawn: "%s" and "%s"'
      % (bn[0], bn[2]), bn == ['Fewer than two long stains, so no lines can cross.'] * 2 + ['The lines of the long stains do not cross on this floor.'] * 2
      and all(panel(s)[:2] == ['Strings', 'none'] for s in pages(hN, 'sxSide')) and not any(col(s, GRN) for s in pages(hN)), bn)


def sc_deg(h):
    h.drag([(100, 100), (130, 140)]); h.press('Enter'); h.choose(2); h.press('Enter'); h.choose(3)
    h.tap(*K2); h.tap(*K3); h.drag([(60, 100), (220, 100)]); h.tap(*K6)
Harness.app_angle = 'deg'
hD, rD, eD = run(sc_deg, seed=5)
Harness.app_angle = None
hR, rR, eR = run(sc_deg, seed=5)


def shp(h): return [(x.cmd, [round(float(a), 6) for a in x.args if isinstance(a, (int, float))],
                     [[round(float(c), 6) for c in p] for p in x.args[0]] if x.cmd == 'FILLPOLY_P' else None) for s in pages(h) for x in s.shapes]


check('B12 with the calculator in degrees (an app\'s own Angle Measure, Harness.app_angle) every page is the same, shape for shape (%d '
      'shapes on %d pages, with gravity, measuring error, the side view and one stain), because every angle goes through sxUn; and the '
      'run returns the same line' % (len(shp(hR)), len(pages(hR))), shp(hD) == shp(hR) and len(shp(hR)) > 800 and rD == rR and not eD and not eR,
      (len(shp(hD)), len(shp(hR)), rD, rR, eD))
hB, rB, eB = run(lambda h: (h.press('Esc'),), seed=5)
check('B13 Esc on the opening page begins like any key, and the next Esc ends the run', rB is not None and len(pages(hB)) == 1 and not eB, (rB, eB))
# ---- the widest texts, for part D ----
ww = fresh(seed=5)
calc(ww); est(ww)
for nm, v_ in (('sxCN', 1.0), ('sxCX', 319.0), ('sxCY', 16.0), ('sxSX', 311.0), ('sxSY', 24.0), ('sxH', 120.0), ('sxHM', 577.96), ('sxHLo', 577.96),
               ('sxHHi', 577.96)): setg(ww, nm, v_)
for hide in (0.0, 1.0):
    for shl in (1.0, 0.0):
        setg(ww, 'sxHide', hide); setg(ww, 'sxShL', shl)
        setg(ww, 'sxView', 1.0); ww.execute('sxFloor()'); setg(ww, 'sxView', 2.0); ww.execute('sxSide()')
setg(ww, 'sxHide', 0.0); setg(ww, 'sxShL', 1.0); setg(ww, 'sxHM', 9.96); ww.execute('sxSide()')
NOTES = sorted(set(re.findall(r'sxNote := "([^"]+)"', SRC)))
for nt_ in NOTES:
    setg(ww, 'sxNote', nt_); setg(ww, 'sxView', 1.0); ww.execute('sxFloor()')
setg(ww, 'sxNote', '')
for a_ in (10.0, 90.0):
    setg(ww, 'sxAng', a_); ww.execute('sxOneDraw()')
wb = [band(s) for s in pages(ww)]
check('B14 the widest pages were drawn: the crossing at (159.5, 100.0) with the source at (155.5, 96.0), 120 cm up; strings of 578.0 cm, '
      '"Too high by 458.0 cm" and "Too low by 110.0 cm"; the %d notes; and one stain at 10 and at 90 degrees' % len(NOTES),
      'Lines cross at (159.5, 100.0); the source is at (155.5, 96.0).' in wb and 'Source at (155.5, 96.0), 120 cm up.  Touch the floor to move it.' in wb
      and any(panel(s)[1:4] == ['mean 578.0', 'low 578.0', 'high 578.0'] and panel(s)[6:] == ['Too high', 'by 458.0 cm'] for s in pages(ww, 'sxSide'))
      and any(panel(s)[6:] == ['Too low', 'by 110.0 cm'] for s in pages(ww, 'sxSide')) and len(NOTES) == 6 and all(n in wb for n in NOTES), wb)

# ================================================================ T. the work of one frame
print('=== T. the work of one frame')
hT = fresh(seed=5, cls=Counted)
state(hT, 30, 200, 20, 1, 1, [(40.0 + 28 * k, 40.0 + 12 * k, 5.0, 4.0, -0.04) for k in range(10)])
cT = calc(hT); n_long = sum(c['use'] for c in cT)
cost = {}
for nm, call in (('a frame of the floor', 'sxFloor()'), ('a frame of the side view', 'sxSide()')):
    hT.nst = 0; hT.execute('sxCalc()'); hT.execute('sxEst()'); hT.execute(call); cost[nm] = hT.nst
hT.nst = 0; hT.execute('sxOneDraw()'); cost['a frame of one stain'] = hT.nst
worst_ = max(cost.values())
check('T1 while a finger drags, each frame works out every stain, the crossing and the strings again and draws the page: %s PPL '
      'statements with gravity, measuring error and %d long stains, which is about %.2f s on a G1 at 0.17 ms a statement (SpeedProbe\'s '
      'G1; a floor, because a drawing command costs more than a plain statement); the program has no job longer than one frame'
      % (', '.join('%s %s' % (k, commas(str(v_))) for k, v_ in cost.items()), n_long, worst_ * 0.00017),
      n_long == 10 and worst_ < 3000 and min(cost.values()) > 50 and cost['a frame of one stain'] < 200, cost)

# ================================================================ P. the pictures
print('=== P. the pictures')
import binascii, struct, zlib  # noqa: E402
from PIL import Image  # noqa: E402
sys.path.insert(0, os.path.join('verify', 'round75'))
import make_pictures as MP  # noqa: E402
ANG6 = (10, 20, 30, 45, 60, 90)
icon_lines = re.findall(r'(?m)^ICON (\w+) ([0-9A-F]+);$', SRC)
png6 = {nm: binascii.unhexlify(hx) for nm, hx in icon_lines}
painted = MP.pictures()


def chunks(b):
    k, out = 8, {}
    while k + 8 <= len(b):
        n_, t_ = struct.unpack('>I4s', b[k:k + 8]); out[t_.decode()] = b[k + 8:k + 8 + n_]; k += 12 + n_
    return out


okp = [nm for nm, hx in icon_lines] == ['sxP%d' % a for a in ANG6]
for a in ANG6:
    b = png6.get('sxP%d' % a, b'')
    filed = open(os.path.join('verify', 'round75', 'pictures', 'sxP%d.png' % a), 'rb').read()
    ch = chunks(b) if b[:8] == b'\x89PNG\r\n\x1a\n' else {}
    okp = okp and b == filed == painted[a] and struct.unpack('>IIBBBBB', ch['IHDR']) == (120, 54, 8, 3, 0, 0, 0)
    okp = okp and len(ch['PLTE']) <= 96 and ch['tRNS'] == bytes(32) and len(ch['PLTE']) // 3 <= len(ch['tRNS'])
hP = fresh()
first_routine = min(SRC.index('\n' + n + '(') for n in heads)
check('P1 six ICON lines, sxP10 to sxP90, before EXPORT and before the first routine; each holds, byte for byte, the PNG file that '
      'verify/round75/make_pictures.py paints and that is filed in verify/round75/pictures/: 120 by 54 pixels, a palette of 32 colours '
      'at most, and a tRNS chunk of 32 zeros, so that every pixel\'s alpha is 0, where the Prime draws (%s characters of hexadecimal '
      'digits in all)' % commas(str(sum(len(hx) for nm, hx in icon_lines))),
      okp and all(v['drawn'] == 1.0 and (v['w'], v['h']) == (120, 54) for v in hP.icons.values()) and len(hP.icons) == 6
      and SRC.rindex('\nICON ') < SRC.index('\nEXPORT SX_VALS;') < first_routine, {k: v for k, v in hP.icons.items()})
badp = []
for a in ANG6:
    rgb = np.array(Image.open(io.BytesIO(png6['sxP%d' % a])).convert('RGB')).astype(int)
    stain = (rgb[:, :, 0] - rgb[:, :, 1]) > 60
    colh = stain.sum(axis=0)
    body = int((colh >= 9).sum())                  # the columns where the stain is 9 pixels high or more: its body without its tail
    est = body / math.sqrt(1 - (9 / 16) ** 2)     # an oval 16 high is 9 high or more over this share of its length
    want = 16 / math.sin(math.radians(a))
    if not (abs(est - want) <= 2 + 0.06 * want and 14 <= colh.max() <= 18 and (stain.any(axis=0).sum() > est + 4) == (a < 75)):
        badp.append((a, body, round(est, 1), round(want, 1), int(colh.max())))
check('P2 each picture, read back from its PNG file, shows what its angle says: the stain is 16 pixels wide (14 to 18 measured), its body '
      'is 16 / sin A pixels long (within 2 pixels and 6 percent, for its soft edge: 92.1 at 10 degrees, 16 at 90), and it has a tail for every '
      'angle but 90 degrees',
      not badp, badp)
badp, hO2 = [], fresh()
for ang in range(10, 91):
    setg(hO2, 'sxAng', float(ang)); hO2.screens[:] = []
    hO2.execute('sxOneDraw()')
    s_ = [s for s in hO2.screens if s.func == 'sxOneDraw'][-1]
    near = 10 if ang <= 15 else 20 if ang <= 25 else 30 if ang <= 37 else 45 if ang <= 52 else 60 if ang <= 75 else 90
    ic = [x for x in s_.shapes if x.cmd == 'ICON']
    fr = [k for k, x in enumerate(s_.shapes) if x.cmd == 'RECT_P' and [float(v) for v in x.args[:4]] == [193, 123, 314, 178]]
    cap_ = [t for t in s_.texts if t.text.startswith('Painted by computer')]
    polys = [x.args[0] for x in col(s_, BLD) if x.cmd == 'FILLPOLY_P']
    right = max(float(p[0]) for p in polys[1])
    wl = [t for t in s_.texts if t.text == 'W'][0]
    ok_ = (len(ic) == 1 and ic[0].args[:5] == ['sxP%d' % near, 194.0, 124.0, 120.0, 54.0] and ic[0].args[5] == 1.0 and len(fr) == 1
           and fr[0] < s_.shapes.index(ic[0]) and len(cap_) == 1 and cap_[0].text == 'Painted by computer: %d%s' % (near, DEG)
           and (cap_[0].x, cap_[0].y) == (194, 109) and wl.x + px('W') <= 192 and right < 180)
    if not ok_: badp.append((ang, near, ic, [t.text for t in cap_]))
check('P3 the page of one stain at each of its 81 angles: one picture, that of the nearest of the six angles (10 up to 15 degrees, 20 up to '
      '25, 30 up to 37, 45 up to 52, 60 up to 75, and 90 above), drawn at (194, 124) inside its frame, which is drawn first; its caption '
      '"Painted by computer:" names the picture\'s own angle; and the drawn oval with its "W" ends left of the frame', not badp, badp[:2])
mean_ = sum(len(hx) for nm, hx in icon_lines) / 6
try: hP.execute('BLIT_P(G1, 0, 0, "sxP11")'); unknown = 'no error'
except Exception as e_: unknown = str(e_)
check('P4 help page 5\'s numbers: "120 by 54 pixels with 32 colors, about 6,500 characters of program" (the six lines hold %s characters '
      'each on average); the whole program is %s characters; and in the harness a BLIT_P from a name with no ICON line is an error'
      % (commas(str(round(mean_))), commas(str(len(SRC)))),
      abs(mean_ - 6500) < 250 and 'about 6,500 characters of program' in alltext and '120 by 54 pixels with 32 colors' in alltext
      and 'no ICON line of that name' in unknown and len(SRC) < 100000, (mean_, unknown, len(SRC)))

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['SpatterLab'], (_cut, titles_))
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
xs = [(t_, x) for t_, f, w, x in dist if x != int(x)]
check('D4 every text drawn above (%d different ones, on %d runs of the whole program and the widest pages) is no wider than its width argument '
      'and ends inside the screen, at the glyph widths measured on the Virtual Calculator; every glyph was measured; every width is whole and 0 or '
      'more, and every text starts on a whole pixel' % (len(dist), RUNS[0]),
      not over and not off and not unk and not wid and not xs and len(dist) > 150, (over[:4], off[:4], unk, wid[:3], xs[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
allitems = sorted({i_ for c_ in ALLC for i_ in c_.items})
check('D5 the menu: no item longer than 30 characters, and seven items, all in sight (%s)' % allitems,
      not longi and max(len(c_.items) for c_ in ALLC) == 7 and len(allitems) == 10, longi)
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['SpatterLab: 10 stains, source %d cm up, %s; see SX_VALS' % (h_, s_) for h_ in (10, 120) for s_ in ('strings 577.9 cm', 'strings 8.8 cm', 'no crossing')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what SpatterLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest words (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D8 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Lines', 'Side', 'Floor', 'Stain', 'New', 'Help', 'Menu', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1939', '2015', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen has its commas (%d texts; the years are left alone)' % len(dist), not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('extras', 'showcase', 'SpatterLab_beta_ver02_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('SpatterLab_beta_ver02.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 extras/showcase/SpatterLab_beta_ver02_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
