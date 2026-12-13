#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_LorenzLab_beta_ver02.py -- checks LorenzLab beta ver02 (13 Dec 2026, round 82: the book's words on its screens, "probability" and
"proportion" where they said "chance" and "share"; written from beta ver01's script of round 78 by
verify/round82/make_verify_ver02.py, which changed the names and the words that the script expects on the screen), a sixth
showcase program for the
programmers' section of the Statisticles book: the Lorenz attractor.  Three rules move a point; a twin that starts 0.001 away
soon flies to the other wing; a cloud of 20 points spreads over both wings; a second page plots the gap against time.

Roger, 9 Dec 2026, 11:00, of three more showcase programs: "Sure add them in--we want to show off the HP and your amazing work".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the pragma, the header, the four Home settings, ASCII, LOCAL lines, the names (case_scan_v3, fleet_names_v2, no name
     shared with the code of another program), no INPUT form and no message box, every routine called and defined before its
     call, the helpers word for word FieldLab's but the prefix, the soft keys after the last BLIT_P, and the build script's check.
  A  arithmetic: the constants; every step against a replica in Python that takes the same steps in the same order and draws the
     same random numbers; the step against SciPy's solve_ivp; the two points that the paths circle; and the numbers that the help
     pages and the header state, each by counting (the gap's rate of growth, the time at which twins part, rho = 14, the cloud,
     the place of the paths on the screen, the time at which the calculator's 12 digits leave the path of 16 digits).
  B  behaviour: whole runs with every soft key, key, tap and menu item, every refusal, the five help pages, the same pictures
     with the calculator in degrees, ZX_VALS and the returned line.
  T  the work of the longest jobs, in PPL statements.
  D  layout, and Z the checked file, as ChaosLab's script.

The harness counts in 16 digits and the calculator in 12, and the paths are chaotic, so no picture here is the picture that a
calculator will draw after about 20 units of time: the tour on the Virtual Calculator reads the calculator's own numbers
(verify/round78/).

    python3 verify/verify_LorenzLab_beta_ver02.py            (about three minutes)
    python3 verify/verify_LorenzLab_beta_ver02.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, math, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP, getcontext
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness  # noqa: E402
import text_overlap_v1 as OV  # noqa: E402
import label_fit_v1 as LF  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from msgbox_fit_v1 import returned_lines  # noqa: E402
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402

PROG = os.path.join('extras', 'showcase', 'LorenzLab_beta_ver02.txt')
NAME = 'LorenzLab_beta_ver02'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
BLU, MAG, RED, GRN, ORNG, GRAY, BLK, WHT = 0x003CC8, 0xC800C8, 0xFF0000, 0x008C3C, 0xFF4500, 0x5A5A5A, 0x000000, 0xFFFFFF
GRID, SOFT, FOOTC = 0xE1E4EB, 0x969696, 0x1E90FF
F_WAIT = 'Tap the picture = start there, Ent = menu, Esc = quit'
F_RUN = 'The paths are running: any key or tap stops them'
F_GAP = 'Magenta line: 10 times wider every 2.5 of time.  Esc = quit'
N_END = 'The run has ended at t = 60.  Soft key New starts another.'
N_JUMP = 'A run ends at t = 60, so +10 was not done.  New starts another.'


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
def px(text, font=1): return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)
def unknown_glyphs(text): return [c for c in text if str(ord(c)) not in GW]
def rnd(x): return float(math.floor(x + 0.5))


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
    """a number's text as zxF writes it: rounded once to d decimals, a half away from zero, with commas"""
    return commas(str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)))


def gs(v):
    """a gap as zxGs writes it"""
    if v < 0.00005: return 'below 0.0001'
    if v < 0.01: return fx(v, 4)
    if v < 1: return fx(v, 3)
    return fx(v, 1)


# ---------------------------------------------------------------- the replica: the program's own steps, in its own order
def step1(x, y, z, R):
    a = 10 * (y - x); b = x * (R - z) - y; c = x * y - 8 / 3 * z
    u = x + 0.005 * a; v = y + 0.005 * b; w = z + 0.005 * c
    d = 10 * (v - u); e = u * (R - w) - v; f = u * v - 8 / 3 * w
    u = x + 0.005 * d; v = y + 0.005 * e; w = z + 0.005 * f
    g = 10 * (v - u); h = u * (R - w) - v; i = u * v - 8 / 3 * w
    u = x + 0.01 * g; v = y + 0.01 * h; w = z + 0.01 * i
    l = 10 * (v - u); m = u * (R - w) - v; n = u * v - 8 / 3 * w
    return x + (a + 2 * (d + g) + l) / 600, y + (b + 2 * (e + h) + m) / 600, z + (c + 2 * (f + i) + n) / 600


class Lor(object):
    """the paths as LorenzLab keeps them; rng is the harness's own kind of random numbers"""
    def __init__(self, rng):
        self.rng = rng; self.R = 28; self.np = 2; self.s = (5.0, 5.0, 20.0); self.start()

    def start(self):
        sx, sy, sz = self.s
        self.X = [sx] * self.np; self.Y = [sy] * self.np; self.Z = [sz] * self.np
        if self.np == 2: self.X[1] = sx + 0.001
        if self.np == 20:
            for k in range(1, 20):
                self.X[k] = sx + 0.002 * self.rng.random() - 0.001
                self.Y[k] = sy + 0.002 * self.rng.random() - 0.001
                self.Z[k] = sz + 0.002 * self.rng.random() - 0.001
        self.ns = 0; self.t = 0.0
        self.g0 = self.gap(); self.gp = [self.g0]

    def gap(self):
        if self.np == 1: return 0.0
        return max(((x - self.X[0]) * (x - self.X[0]) + (y - self.Y[0]) * (y - self.Y[0]) + (z - self.Z[0]) * (z - self.Z[0])) ** 0.5
                   for x, y, z in zip(self.X, self.Y, self.Z))

    def step10(self, n=1):
        for _ in range(n):
            for _k in range(10):
                P = [step1(x, y, z, self.R) for x, y, z in zip(self.X, self.Y, self.Z)]
                self.X = [p[0] for p in P]; self.Y = [p[1] for p in P]; self.Z = [p[2] for p in P]
            self.ns += 10; self.t = self.ns / 100; self.gp.append(self.gap())

    def new(self):
        self.s = (self.rng.randint(-150, 150) / 10, self.rng.randint(-150, 150) / 10, self.rng.randint(100, 400) / 10)
        self.start()

    def tap(self, px_, py_):
        sx = float(Decimal(repr(min(20.0, max(-20.0, (px_ - 160) / 7)))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        sz = float(Decimal(repr(min(50.0, max(1.0, (200 - py_) / 3.6)))).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        self.s = (sx, sx, sz); self.start()

    def pix(self): return [160 + 7 * x for x in self.X], [200 - 3.6 * z for z in self.Z]

    def band(self):
        t = 't = ' + fx(self.t, 1) + '.  '
        if self.np == 1: return t + 'One path.  Menu has twins and a cloud of 20 paths.'
        if self.np == 2: return t + 'The twins began 0.0010 apart; now ' + gs(self.gap()) + ' apart.'
        return t + '20 paths began together; widest gap now ' + gs(self.gap()) + '.'

    def ret(self):
        return ('LorenzLab: ' + ('one path' if self.np == 1 else 'twins' if self.np == 2 else 'a cloud of 20') + ' at time ' + fx(self.t, 1)
                + ('' if self.np == 1 else ', gap ' + gs(self.gap())) + '; see ZX_VALS')

    def vals(self): return [self.np, self.R, self.t, self.s[0], self.s[1], self.s[2], self.g0, self.gap()]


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
    h.execute('zxInit()')
    return h


def run(script=None, seed=0, setup=None, cls=Harness):
    """a whole run of LorenzLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = cls(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('LorenzLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, f=None): return [s for s in h.screens if s.reason == 'blit' and s.func in ((f,) if f else ('zxWings', 'zxGapPage'))]
def band(s): return ' | '.join(t.text for t in s.texts if t.y == 2)
def foot(s): return ' | '.join(t.text for t in s.texts if t.y == 205)


def settled(h):
    """the pages on which the program waits for a key or a finger with the paths standing: the page drawn last before each
    wait of the main loop whose first soft key reads Go"""
    return [h.screens[i - 1] for i, s in enumerate(h.screens) if i and s.reason == 'wait' and s.func == 'LorenzLab' and s.menu
            and s.menu[0] == 'Go' and h.screens[i - 1].reason == 'blit' and h.screens[i - 1].func in ('zxWings', 'zxGapPage')]


def menus(h): return [s.menu for i, s in enumerate(h.screens) if i and s.reason == 'wait' and s.func == 'LorenzLab' and s.menu and s.menu[0] == 'Go']
def bands(h): return [band(s) for s in settled(h)]
def lines(s, grob, c=None): return [[float(a) for a in x.args[:4]] for x in s.shapes if x.cmd == 'LINE_P' and x.grob == grob
                                    and (c is None or int(x.args[4]) == c)]
def near(a, b, tol=1e-9): return len(a) == len(b) and all(abs(float(p) - float(q)) <= tol for p, q in zip(a, b))
def state(h): return GL(h, 'zxX') + GL(h, 'zxY') + GL(h, 'zxZ') + [float(G(h, 'zxT'))]
def lstate(g): return list(g.X) + list(g.Y) + list(g.Z) + [g.t]


OV.install()

# ================================================================ S. static
print('=== S. static')
lines_ = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines_)
check('S1 the first line is the pragma; the header names LorenzLab beta ver02, its date, Roger\'s words, the sources, what changed and this script; '
      'the opening page says "beta ver02"; no line names a later version',
      lines_[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// LORENZLAB - beta ver02' in SRC
      and '// beta ver02 (13 Dec 2026): "PROBABILITY" AND "PROPORTION" ON THE' in SRC and '"Well,change' in SRC
      and '// beta ver01 (9 Dec 2026): first version.' in SRC and '"Sure add them in--we want to show off the HP and your amazing' in SRC
      and 'Lorenz, E. N. (1963), Deterministic nonperiodic flow' in SRC and 'Lorenz, E. N. (1993), The Essence of Chaos' in SRC
      and 'DISCLAIMER: a teaching and demonstration aid.' in SRC and 'Written with AI assistance.' in SRC and 'verify_LorenzLab_beta_ver02.py measures' in SRC
      and 'TEXTOUT_P("beta ver02", G1, 244, 14, 1, zxGRAY, 64);' in SRC and not re.findall(r'beta ver0[3-9]', SRC))
m = re.search(r'EXPORT LorenzLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of LorenzLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the whole file is ASCII', '!=' not in code and all(ord(c) < 128 for c in SRC),
      sorted(set(c for c in SRC if ord(c) >= 128)))
loc = [l for l in lines_ if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
check('S5 no INPUT form and no message box: every refusal is a line on the page; one CHOOSE menu, with its index set to 0 before it',
      'INPUT(' not in code and 'MSGBOX(' not in code and code.count('CHOOSE(') == 1 and 'muI := 0;\n  CHOOSE(muI,' in SRC)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines_ if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
fleet = sorted(glob.glob('programs/*.txt')) + sorted(glob.glob('candidates/*.txt')) + sorted(glob.glob('extras/*/*_beta_ver*.txt'))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + fleet, capture_output=True, text=True)
check('S6 only LorenzLab() and ZX_VALS are EXPORTed; the other %d routines begin with zx, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and the extras finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['ZX_VALS', 'LorenzLab'] and all(n.startswith('zx') for n in heads if n != 'LorenzLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout and PROG in fleet, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'LorenzLab')
theirs = {}
others = [f for f in fleet if 'LorenzLab' not in f]
for p_ in others:
    # the other program's code, without its comments: a credit that names this program is no clash
    oc = '\n'.join(l.split('//')[0] for l in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', oc)):
        if w_.lower() in mine or w_.lower() in ('zx_vals', 'lorenzlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of LorenzLab\'s %d routines, %d variables of the file, ZX_VALS and LorenzLab is spelled, ignoring case, like any word of the '
      'code of the other %d programs (their comments left out)' % (len(heads), len(fvars), len(others)), not theirs and len(others) >= 70, theirs)
called = set(re.findall(r'\b(zx[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('zx'))
check('S8 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
fdsrc = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Drain', 'After', 'WaitAny', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'zx' + nm) is None or re.sub(r'\bzx', 'vx', body(SRC, 'zx' + nm)) != body(fdsrc, 'vx' + nm)]
ref_cm = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read()
cm_body = re.sub(r'\bzx', '', body(SRC, 'zxCm') or '').split('BEGIN', 1)[-1]
check('S9 the eight helpers are FieldLab\'s word for word but the prefix, and the comma routine\'s body is the fleet\'s reference',
      not diff_ and re.sub(r'\s+', ' ', cm_body).strip() in re.sub(r'\s+', ' ', ref_cm), diff_)


def seg(nm): return SRC[SRC.index('\n' + nm + '('):SRC.index('\nEND;', SRC.index('\n' + nm + '('))]


check('S10 the soft keys are drawn after the page\'s last BLIT_P to the screen, in zxWings and zxGapPage (Lessons Learned rule 89); and no '
      'list has a minus sign in front of it, which the harness does not model (fact 16): every list is taken from a number or from a list',
      all(seg(n).rindex('BLIT_P(G0') < seg(n).rindex('zxKeys()') for n in ('zxWings', 'zxGapPage'))
      and not re.search(r'[=(,]\s*-\s*(zx[XYZ]|zxP[XY]|zxQ[XY]|st[A-NU-W]|gp[ABC])\b', code))
mk = subprocess.run([sys.executable, os.path.join('verify', 'round82', 'make_round82.py'), '--check'], capture_output=True, text=True)
check('S11 the program is what verify/round82/make_round82.py builds from beta ver01 on main by its counted replacements, byte for byte, '
      'with every new line measured in the room of its place; and beta ver01 on main is the file that round 78\'s script wrote from its '
      'template (its own script checked that there)',
      mk.returncode == 0 and 'LorenzLab_beta_ver02 SAME' in mk.stdout, mk.stdout[-300:] + mk.stderr[-300:])
st10 = seg('zxStep10')
n_list = len([s for s in re.split(r';', st10[st10.index('FOR stK'):st10.index('// the lines')]) if ':=' in s])
check('S12 a step is %d statements that work on the lists, as help page 5 says ("24 statements for 1 path or for 20")' % n_list, n_list == 24)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh(seed=7)
co = GL(h, 'zxCO'); si = GL(h, 'zxSI')
check('A1 the constants: the house colors; a circle of 12 corners; the start (5, 5, 20), rho = 28 and twins; the gap at the start 0.001',
      [int(G(h, n)) for n in ('zxBLUE', 'zxMAG', 'zxRED', 'zxGRN', 'zxORNG', 'zxGRAY', 'zxFOOT', 'zxGRID', 'zxWHT', 'zxBLK', 'zxSoft')]
      == [BLU, MAG, RED, GRN, ORNG, GRAY, FOOTC, GRID, WHT, BLK, SOFT]
      and near(co, [math.cos(math.pi * k / 6) for k in range(1, 13)], 1e-10) and near(si, [math.sin(math.pi * k / 6) for k in range(1, 13)], 1e-10)
      and (float(G(h, 'zxSX')), float(G(h, 'zxSY')), float(G(h, 'zxSZ')), float(G(h, 'zxR')), float(G(h, 'zxNP'))) == (5, 5, 20, 28, 2)
      and abs(float(G(h, 'zxG0')) - 0.001) < 1e-12 and abs(float(G(h, 'zxUn')) - 1) < 1e-12)

ok2, worst2, n2 = True, 0.0, 0
for np_, R_, seed in ((1, 28, 11), (2, 28, 12), (20, 28, 13), (2, 14, 14), (20, 14, 15)):
    h = fresh(seed=seed); g = Lor(random.Random(seed))
    setg(h, 'zxNP', float(np_)); setg(h, 'zxR', float(R_)); g.np = np_; g.R = R_
    h.execute('zxNew()'); g.new()
    ok2 = ok2 and state(h) == lstate(g)
    for k in range(600):
        h.execute('zxStep10()'); g.step10()
        if k in (0, 9, 99, 599):
            a, b = state(h), lstate(g); n2 += 1
            worst2 = max(worst2, max(abs(p - q) for p, q in zip(a, b)))
            ok2 = ok2 and a == b and near(GL(h, 'zxGp')[:len(g.gp)], g.gp, 0) and int(G(h, 'zxNG')) == len(g.gp)
            pxs, pys = g.pix(); ok2 = ok2 and GL(h, 'zxPX') == pxs and GL(h, 'zxPY') == pys
    ok2 = ok2 and int(G(h, 'zxNG')) == 601 and float(G(h, 'zxT')) == 60.0 and len(G(h, 'zxGp')) == 601
check('A2 every step is the replica\'s, number for number with no difference at all (the widest %.0e), for 1 path, for twins and for a cloud '
      'of 20, with rho = 28 and with 14, from a start that New drew, through 6,000 steps to t = 60: x, y and z of every path, the pixels, '
      'and the gap kept every 0.1 of time, 601 numbers at t = 60' % worst2, ok2 and n2 == 20, (worst2, n2))

# the step against SciPy
g = Lor(random.Random(0)); g.np = 1; g.start()
ref = solve_ivp(lambda t, v: [10 * (v[1] - v[0]), v[0] * (28 - v[2]) - v[1], v[0] * v[1] - 8 / 3 * v[2]], (0, 5), [5, 5, 20],
                method='DOP853', rtol=1e-13, atol=1e-13, dense_output=True)
err = {}
for T in (1, 2, 5):
    while g.t < T - 1e-9: g.step10()
    r = ref.sol(T); err[T] = max(abs(g.X[0] - r[0]), abs(g.Y[0] - r[1]), abs(g.Z[0] - r[2]))
check('A3 the step of 0.01 by the Runge-Kutta rule against SciPy\'s solve_ivp (DOP853 at 1E-13) from the start (5, 5, 20): the path differs '
      'by %.1e at t = 1, %.1e at t = 2 and %.1e at t = 5, which is less than a hundredth of a pixel (7 pixels for 1 of x)' % (err[1], err[2], err[5]),
      err[1] < 1e-3 and err[2] < 1e-3 and 7 * err[5] < 0.01, err)

okc = True; cr = {}
for R_ in (28, 14):
    h = fresh(seed=1); setg(h, 'zxR', float(R_)); h.screens[:] = []; h.execute('zxStart()'); h.execute('zxWings()')
    c = (8 / 3 * (R_ - 1)) ** 0.5
    want = []
    for sx in (rnd(160 + 7 * c), rnd(160 - 7 * c)):
        sy = rnd(200 - 3.6 * (R_ - 1)); want += [[sx - 3, sy, sx + 3, sy], [sx, sy - 3, sx, sy + 3]]
    got = lines(pages(h)[-1], 'G2', SOFT)
    f = step1(c, c, R_ - 1.0, R_)
    cr[R_] = (rnd(160 + 7 * c), rnd(160 - 7 * c), rnd(200 - 3.6 * (R_ - 1)))
    okc = okc and got == want and max(abs(f[0] - c), abs(f[1] - c), abs(f[2] - (R_ - 1))) < 1e-12
check('A4 the two gray crosses stand at the two points where the three rates are 0, x = y = +/- (8/3 (rho - 1))^.5 and z = (rho - 1): '
      'pixels %s for rho = 28 and %s for rho = 14; a point put there stays there' % (cr[28], cr[14]), okc, cr)

# the gap's growth, the time at which twins part, the cloud, rho = 14: by counting, with numpy
def many(n, R, kind, seed, twins=True, steps=6000, every=10):
    rng = random.Random(seed)
    if kind == 'new':
        X = np.array([rng.randint(-150, 150) / 10 for _ in range(n)]); Y = np.array([rng.randint(-150, 150) / 10 for _ in range(n)])
        Z = np.array([rng.randint(100, 400) / 10 for _ in range(n)])
    else:
        X = np.array([round(rng.uniform(-20, 20), 1) for _ in range(n)]); Y = X.copy(); Z = np.array([round(rng.uniform(1, 50), 1) for _ in range(n)])
    X2, Y2, Z2 = X + 0.001, Y.copy(), Z.copy()
    gaps = [np.full(n, 0.001)]; mx = np.abs(X).max(); zlo, zhi = Z.min(), Z.max()
    for k in range(1, steps + 1):
        X, Y, Z = step1(X, Y, Z, R)
        mx = max(mx, np.abs(X).max()); zlo = min(zlo, Z.min()); zhi = max(zhi, Z.max())
        if twins:
            X2, Y2, Z2 = step1(X2, Y2, Z2, R)
            if k % every == 0: gaps.append(np.sqrt((X - X2) ** 2 + (Y - Y2) ** 2 + (Z - Z2) ** 2))
    return np.array(gaps), mx, zlo, zhi, (X, Y, Z, X2, Y2, Z2)


gp, mx28, zlo28, zhi28, _ = many(1000, 28, 'new', 5)
t10 = np.array([np.argmax(gp[:, j] >= 10) / 10 if (gp[:, j] >= 10).any() else np.nan for j in range(gp.shape[1])])
t1 = np.array([np.argmax(gp[:, j] >= 1) / 10 if (gp[:, j] >= 1).any() else np.nan for j in range(gp.shape[1])])
rate = 3 / t1                                    # powers of 10 for 1 of time, while the gap grows from 0.001 to 1
never = int(np.isnan(t10).sum())
per10 = 1 / np.nanmedian(rate)
check('A5 "the gap grows about 10 times in every 2.5 units of time" (help page 2, the header, the magenta line): over 1,000 pairs of twins '
      'from starts that New draws, the gap goes from 0.001 to 1 at a median rate of 10 times in every %.2f units (a mean of %.2f units); and '
      '"after about 10 units the twins fly to different wings": the gap is first 10 or more at a median time of %.1f (9 pairs in 10 between '
      '%.1f and %.1f); %d of the 1,000 pairs never came 10 apart by t = 60'
      % (per10, float(np.nanmean(t1)) / 3, np.nanmedian(t10), np.nanpercentile(t10, 5), np.nanpercentile(t10, 95), never),
      2.2 <= per10 <= 2.8 and 2.2 <= float(np.nanmean(t1)) / 3 <= 2.8 and 8 <= np.nanmedian(t10) <= 12 and never == 0,
      (per10, np.nanmedian(t10), never))

gp14, mx14, zlo14, zhi14, fin = many(1000, 14, 'new', 6)
c14 = (8 / 3 * 13) ** 0.5
d14 = np.sqrt((np.abs(fin[0]) - c14) ** 2 + (np.abs(fin[1]) - c14) ** 2 + (fin[2] - 13) ** 2)
apart14 = int((gp14[300] > 0.001).sum()); far14 = int((d14 > 0.5).sum()); split14 = int((np.sign(fin[0]) != np.sign(fin[3])).sum())
check('A6 with rho = 14 (help page 4): of 1,000 pairs of twins, %d were more than 0.001 apart at t = 30 (the widest gap then %.1e, which '
      'the band writes as "below 0.0001"), %d pairs ended at different crosses, and at t = 60 every path was within %.3f of a cross'
      % (apart14, gp14[300].max(), split14, d14.max()), apart14 <= 5 and split14 <= 5 and far14 <= 5, (apart14, split14, far14))

both = 0; rngc = random.Random(8)
for _ in range(200):
    g = Lor(rngc); g.np = 20; g.new()
    X, Y, Z = np.array(g.X), np.array(g.Y), np.array(g.Z)
    for k in range(3000): X, Y, Z = step1(X, Y, Z, 28)
    both += int((X > 0).any() and (X < 0).any())
check('A7 "at last the cloud lies over both wings" (help page 3): of 200 clouds of 20 from starts that New draws, %d had points on both '
      'sides of the middle at t = 30' % both, both >= 190, both)

_, mxt28, zlot28, zhit28, _ = many(2000, 28, 'tap', 9, twins=False, steps=3000)
_, mxt14, zlot14, zhit14, _ = many(2000, 14, 'tap', 10, twins=False, steps=3000)
check('A8 where the paths go on the screen (x across at 160 + 7 x, z up at 200 - 3.6 z): from the starts that New draws, 1,000 with each '
      'rho, no path leaves the picture (across from %.0f to %.0f, down from %.0f to %.0f, between the band and the footer). From a tap, '
      'which may be as far out as x = 20 or z = 50, a path can pass the edge for a moment (2,000 starts with each rho: across from %.0f to '
      '%.0f, down from %.0f); LINE_P draws only what is on the screen, and the band is drawn over the top 16 rows'
      % (160 - 7 * max(mx28, mx14), 160 + 7 * max(mx28, mx14), 200 - 3.6 * max(zhi28, zhi14), 200 - 3.6 * min(zlo28, zlo14),
         160 - 7 * max(mxt28, mxt14), 160 + 7 * max(mxt28, mxt14), 200 - 3.6 * max(zhit28, zhit14)),
      160 - 7 * max(mx28, mx14) > 0 and 160 + 7 * max(mx28, mx14) < 319 and 200 - 3.6 * max(zhi28, zhi14) > 16 and 200 - 3.6 * min(zlo28, zlo14) < 204
      and 200 - 3.6 * min(zlot28, zlot14) <= 200.5)

# the calculator's 12 digits
getcontext().prec = 12
D = Decimal


def step12(x, y, z, R):
    c83 = D(8) / D(3)
    a = 10 * (y - x); b = x * (R - z) - y; c = x * y - c83 * z
    u = x + D('0.005') * a; v = y + D('0.005') * b; w = z + D('0.005') * c
    d = 10 * (v - u); e = u * (R - w) - v; f = u * v - c83 * w
    u = x + D('0.005') * d; v = y + D('0.005') * e; w = z + D('0.005') * f
    g_ = 10 * (v - u); h_ = u * (R - w) - v; i = u * v - c83 * w
    u = x + D('0.01') * g_; v = y + D('0.01') * h_; w = z + D('0.01') * i
    l = 10 * (v - u); m_ = u * (R - w) - v; n = u * v - c83 * w
    return x + (a + 2 * (d + g_) + l) / 600, y + (b + 2 * (e + h_) + m_) / 600, z + (c + 2 * (f + i) + n) / 600


rng12 = random.Random(12); first = []; bound12 = 0.0
starts12 = [(5.0, 5.0, 20.0)] + [(rng12.randint(-150, 150) / 10, rng12.randint(-150, 150) / 10, rng12.randint(100, 400) / 10) for _ in range(29)]
at10 = None
for s in starts12:
    x, y, z = s; X, Y, Z = D(repr(s[0])), D(repr(s[1])), D(repr(s[2])); t_first = None
    for k in range(1, 6001):
        x, y, z = step1(x, y, z, 28); X, Y, Z = step12(X, Y, Z, 28)
        bound12 = max(bound12, abs(float(X)))
        if t_first is None and (abs(7 * (float(X) - x)) >= 1 or abs(3.6 * (float(Z) - z)) >= 1): t_first = k / 100
        if s == starts12[0] and k == 1000: at10 = (float(X), float(Y), float(Z), x, y, z)
    first.append(t_first if t_first is not None else 60.0)
first.sort()
T12 = (160 + 7 * at10[0], 200 - 3.6 * at10[2])
check('A9 a model of the calculator\'s 12 digits (Python\'s decimal at 12 digits, each step in the program\'s order) beside the 16 digits of '
      'the harness, from the start (5, 5, 20) and 29 starts that New draws: the two paths are first a pixel apart at a median time of %.1f '
      '(the earliest %.1f, the latest %.1f), which help page 4 and the header give as "about 20 units of time"; the path of 12 digits stays '
      'on the wings (x never beyond %.1f); and at t = 10 from (5, 5, 20) the two agree to %.0e, at pixel (%.1f, %.1f)'
      % (first[len(first) // 2], first[0], first[-1], bound12, max(abs(at10[k] - at10[k + 3]) for k in range(3)), T12[0], T12[1]),
      17 <= first[len(first) // 2] <= 25 and first[0] > 12 and bound12 < 22 and max(abs(at10[k] - at10[k + 3]) for k in range(3)) < 1e-4, first)
getcontext().prec = 28
print('     for the tour: at t = 10 from (5, 5, 20) in 12 digits x = %.6f, y = %.6f, z = %.6f' % at10[:3])

h = fresh(seed=1); okg = True; ng = 0
for v in [0, 1e-9, 0.000049, 0.00005, 0.00012345, 0.001, 0.0099949, 0.00999951, 0.01, 0.123449, 0.9994, 0.9996, 1, 9.95, 19.94, 59.96, 99.95]:
    got = h.execute('zxGs(%r)' % v); ng += 1
    okg = okg and got == gs(v)
check('A10 a gap as text (%d values): "below 0.0001" for a gap that would be written 0.0000, 4 decimals below 0.01, 3 below 1 and 1 from '
      'there, each rounded once (0.00999951 is "%s", 0.9996 is "%s")' % (ng, gs(0.00999951), gs(0.9996)),
      okg and gs(0.00999951) == '0.0100' and gs(0.9996) == '1.000' and gs(0.000049) == 'below 0.0001')

# ================================================================ B. behaviour
print('=== B. behaviour')
hB, rB, eB = run(None, seed=20)
g = Lor(random.Random(20))
w0 = [s for s in hB.screens if s.func == 'zxWelcome'][0]
rings = lines(settled(hB)[0], 'G1', RED)
check('B1 the opening page (title, "beta ver01", the disclaimer) takes one key; the first page is the wings with twins at (5, 5, 20): the '
      'band "%s", the footer "%s", the soft keys %s, the two gray crosses, and a red ring of 12 lines round each of the two points; Esc '
      'returns "%s"' % (g.band(), F_WAIT, menus(hB)[0], rB),
      any(t.text == 'LorenzLab' for t in w0.texts) and any('not validated for forensic or legal use' in t.text for t in w0.texts)
      and bands(hB) == [g.band()] and foot(settled(hB)[0]) == F_WAIT and menus(hB)[0] == ['Go', '+10', 'New', 'Gap', 'Help', 'Menu']
      and len(lines(settled(hB)[0], 'G2', SOFT)) == 4 and len(rings) == 24 and rB == g.ret() == 'LorenzLab: twins at time 0.0, gap 0.0010; see ZX_VALS'
      and not eB, (bands(hB), rB, eB))


def sc_go(h):
    h.tap(*K1)                  # Go: runs to t = 60, because no key comes while the paths run
    h.tap(*K1)                  # Go again: refused
    h.tap(*K2)                  # +10: refused
    h.tap(*K4)                  # the page of the gap
hB, rB, eB = run(sc_go, seed=21)
g = Lor(random.Random(21)); g.step10(600)
running = [s for s in pages(hB, 'zxWings') if foot(s) == F_RUN]
gpg = pages(hB, 'zxGapPage')[-1]
blue = lines(gpg, 'G1', BLU); magl = lines(gpg, 'G1', MAG)
wantb = []
p_ = 184 - 24 * (math.log10(max(g.gp[0], 0.0001)) + 4)
for k in range(2, 602):
    y_ = 184 - 24 * (math.log10(max(g.gp[k - 1], 0.0001)) + 4)
    wantb.append([40 + 0.45 * (k - 2), p_, 40 + 0.45 * (k - 1), y_]); p_ = y_
q_ = (math.log10(20) + 3) / 0.4
bt = bands(hB)
check('B2 soft key Go: the paths run, a frame at t = 0 and after every 0.1 of time (%d frames with the footer "%s"), and the run '
      'stops by itself at t = 60 with the note "%s"; the paths are then the replica\'s; Go and +10 are then refused, each with its sentence; '
      'the page of the gap draws the 601 gaps as 600 blue lines on a scale of powers of 10, and the magenta line from 0.001 at t = 0 to 20 '
      'at t = %.2f' % (len(running), F_RUN, N_END, q_),
      len(running) == 601 and bt[:4] == [Lor(random.Random(21)).band(), N_END, N_END, N_JUMP] and state(hB) == lstate(g)
      and len(blue) == 600 and all(near(a, b, 1e-9) for a, b in zip(blue, wantb))
      and len(magl) == 1 and near(magl[0], [40, 184 - 24, 40 + 4.5 * q_, 184 - 24 * (math.log10(20) + 4)], 1e-9)
      and band(gpg) == g.band() and foot(gpg) == F_GAP and rB == g.ret() and not eB, (bt[:5], len(running), len(blue), magl, rB, eB))
ZV = [float(v) for v in G(hB, 'ZX_VALS')]
check('B3 ZX_VALS after that run: the number of paths, rho, the time, the start\'s x, y and z, the gap at the start and the gap now (%s)'
      % [round(v, 4) for v in ZV], near(ZV, g.vals(), 0) and ZV[:7] == [2, 28, 60, 5, 5, 20, g.g0], ZV)


def sc_stop(h):
    h.tap(*K1); h.press('Enter', anytime=True)       # Go, and a key while the paths run
    h.tap(*K1); h.tap(100, 100, anytime=True)        # Go, and a tap while the paths run
    h.tap(*K2); h.press('Enter', anytime=True)       # +10, and a key during it
    h.tap(*K2)                                        # +10, whole
hB, rB, eB = run(sc_stop, seed=22)
ts = [float(re.match(r't = ([\d.]+?)\.  ', b).group(1)) for b in bands(hB)]
g = Lor(random.Random(22)); g.step10(int(round(ts[-1] * 10)))
check('B4 a key or a tap while the paths run stops them and does nothing else (the menu does not open, and the tap does not move the '
      'start; the first soft key reads Stop while they run): the paths stood at t = %s after the key and at t = %s after the tap; a key during +10 stops the paths at a whole unit of time '
      '(t = %s); +10 with no key adds 10 (t = %s), with a frame after each unit; the start is still (5, 5, 20) and the paths are the replica\'s'
      % (ts[1], ts[2], ts[3], ts[4]),
      len(ts) == 5 and ts[0] == 0 and 0 < ts[1] <= 0.3 and ts[1] < ts[2] <= ts[1] + 0.3 and abs((ts[3] - ts[2]) - round(ts[3] - ts[2])) < 1e-9
      and 1 <= ts[3] - ts[2] <= 2 and abs(ts[4] - ts[3] - 10) < 1e-9 and state(hB) == lstate(g) and not hB.chooses and any(s.menu and s.menu[0] == 'Stop' for s in hB.screens)
      and (float(G(hB, 'zxSX')), float(G(hB, 'zxSZ'))) == (5, 20) and rB == g.ret() and not eB, (ts, rB, eB))


def sc_new(h):
    h.tap(*K3); h.tap(*K2)                 # New, +10
    h.tap(*K3)                             # New
    h.tap(230, 92)                         # a tap on the picture: x = 10, z = 30
    h.tap(5, 17)                           # far left and top: x = -20, z = 50
    h.tap(319, 217)                        # far right, under the picture: x = 20, z = 1
    h.tap(160, 8)                          # the band: nothing
    h.tap(*K4); h.tap(100, 100)            # on the page of the gap a tap does nothing
    h.tap(*K4); h.tap(*K2)
hB, rB, eB = run(sc_new, seed=23)
g = Lor(random.Random(23)); exp = [g.band()]
g.new(); exp.append(g.band()); s1 = g.s; g.step10(100); exp.append(g.band())
g.new(); exp.append(g.band()); s2 = g.s
g.tap(230, 92); exp.append(g.band()); s3 = g.s
g.tap(5, 17); exp.append(g.band()); s4 = g.s
g.tap(319, 217); exp.append(g.band()); s5 = g.s
exp += [g.band()] * 4; g.step10(100); exp.append(g.band())
pgs = settled(hB)
check('B5 soft key New draws a start with x and y from -15 to 15 and z from 10 to 40 (%s, then %s), and the paths begin again at t = 0; a '
      'tap on the picture starts the paths at the place touched, with y = x (pixel (230, 92) is %s); a tap far out is brought to the edge '
      '(%s and %s); a tap on the band does nothing, and a tap on the page of the gap does nothing; soft key Gap goes to the page of the gap '
      'and soft key Wings back' % (s1, s2, s3, s4, s5),
      bands(hB) == exp and s3 == (10.0, 10.0, 30.0) and s4 == (-20.0, -20.0, 50.0) and s5 == (20.0, 20.0, 1.0)
      and all(-15 <= s[0] <= 15 and -15 <= s[1] <= 15 and 10 <= s[2] <= 40 for s in (s1, s2))
      and [m_[3] for m_ in menus(hB)][8:11] == ['Wings', 'Wings', 'Gap'] and [p.func for p in pgs][8:11] == ['zxGapPage', 'zxGapPage', 'zxWings']
      and state(hB) == lstate(g) and rB == g.ret() and not eB, ([(a, b) for a, b in zip(bands(hB), exp) if a != b][:3], len(bands(hB)), len(exp), rB, eB))


def sc_menu(h):
    h.press('Enter'); h.choose(0)                     # Esc on the menu
    h.tap(*K6); h.choose(1); h.tap(*K2)               # one path, +10
    h.tap(*K4); h.tap(*K4)                            # its page of the gap, and back
    h.tap(*K6); h.choose(3); h.tap(*K2)               # a cloud of 20, +10
    h.tap(*K4); h.tap(*K4)
    h.tap(*K6); h.choose(4); h.tap(*K2); h.tap(*K2); h.tap(*K2)   # rho = 14, t = 30
    h.tap(*K4); h.tap(*K4)
    h.tap(*K6); h.choose(4)                           # rho = 28 again
    h.tap(*K6); h.choose(2)                           # twins
    h.tap(*K6); h.choose(6)                           # Quit
    h.tap(*K1)                                        # never reached
hB, rB, eB = run(sc_menu, seed=24)
rng = random.Random(24); g = Lor(rng); exp = [g.band(), g.band()]
g.np = 1; g.start(); exp.append(g.band()); g.step10(100); exp += [g.band()] * 3
g.np = 20; g.start(); exp.append(g.band()); g.step10(100); exp += [g.band()] * 3; cloud = g.pix()
g.R = 14; g.start(); exp.append(g.band()); g.step10(100); exp.append(g.band()); g.step10(100); exp.append(g.band()); g.step10(100); exp += [g.band()] * 3
g14 = g.gap()
g.R = 28; g.start(); exp.append(g.band())
g.np = 2; g.start(); exp.append(g.band())
pgs = settled(hB); cs_ = [list(c.items) for c in hB.chooses]
one_gap = pgs[4]; cl = pgs[7]; cl_gap = pgs[8]; g14p = pgs[14]
sq = [[float(a) for a in x.args[:4]] for x in cl.shapes if x.cmd == 'RECT_P' and x.grob == 'G1' and int(x.args[4]) == BLU]
check('B6 soft key Menu and the Enter key: Esc changes nothing; "One path" (one red ring, no gap in the band, and the page of the gap says '
      '"One path has no gap.  Menu has twins and a cloud."); "A cloud of 20 paths" (20 blue squares of 3 pixels at the replica\'s 20 points, '
      'one soft gray line, the band "%s"); "rho = 14: the paths settle" starts the paths again, the item then reads "rho = 28: chaos", the '
      'gap at t = 30 is "%s" and the page of the gap has no magenta line; Quit ends the program at once (%s); the menu\'s six items: %s'
      % (exp[10], gs(g14), rB, cs_[0]),
      bands(hB) == exp and len(lines(pgs[3], 'G1', RED)) == 12 and any(t.text == 'One path has no gap.  Menu has twins and a cloud.' for t in one_gap.texts)
      and not lines(one_gap, 'G1', BLU) and len(sq) == 20
      and all(near(s, [cloud[0][k] - 1, cloud[1][k] - 1, cloud[0][k] + 1, cloud[1][k] + 1], 1e-9) for k, s in enumerate(sq))
      and len(lines(cl, 'G2', SOFT)) == 4 + 1000 and not lines(cl, 'G2', BLU) and len(lines(cl_gap, 'G1', MAG)) == 1
      and not lines(g14p, 'G1', MAG) and len(lines(g14p, 'G1', BLU)) == 300 and gs(g14) == 'below 0.0001'
      and cs_[0] == ['One path', 'Twins, 0.001 apart', 'A cloud of 20 paths', 'rho = 14: the paths settle', 'Help', 'Quit']
      and cs_[4][3] == 'rho = 28: chaos' and cs_[5][3] == 'rho = 14: the paths settle' and hB.chooses[0].title == 'LorenzLab'
      and rB == g.ret() == 'LorenzLab: twins at time 0.0, gap 0.0010; see ZX_VALS' and not eB,
      ([(a, b) for a, b in zip(bands(hB), exp) if a != b][:3], len(bands(hB)), len(exp), len(sq), cs_[:1], rB, eB))


def sc_help(h):
    h.tap(*K5)
    for _ in range(5): h.press('Enter')           # through the five pages
    h.tap(*K6); h.choose(5); h.press('Enter'); h.press('Esc')     # Help from the menu: page 1, page 2, Esc
    h.tap(*K5); h.tap(160, 120); h.tap(160, 120); h.press('Esc')  # taps turn the pages too
    h.tap(*K2)
hB, rB, eB = run(sc_help, seed=26)
hp = [s for s in hB.screens if s.func == 'zxPgEnd' and s.reason == 'blit']
titles = [next(t.text for t in s.texts if t.text.startswith('LorenzLab help')) for s in hp]
alltext = ' '.join(t.text for s in hp[:5] for t in sorted(s.texts, key=lambda t: t.y))
HT = ['What you see', 'The butterfly effect', 'A forecast is a probability', 'When the gap shrinks', 'How it is drawn']
g = Lor(random.Random(26)); b0 = g.band(); g.step10(100)
check('B7 Help: five pages (%s), turned by a key or a tap; Esc on a page goes back to the picture, where nothing changed; the pages say what '
      'the header says (1963, 1961 and 0.506127, 10 times in every 2.5 units, about 20 units of time, 24 statements, Chaos Explorer)' % titles[:5],
      titles == ['LorenzLab help %d/5: %s' % (k + 1, t) for k, t in enumerate(HT)] + ['LorenzLab help %d/5: %s' % (k + 1, t) for k, t in enumerate(HT[:2])]
      + ['LorenzLab help %d/5: %s' % (k + 1, t) for k, t in enumerate(HT[:3])]
      and 'took the three rules in 1963' in alltext and '0.506 in place of 0.506127' in alltext and 'about 10 times in every 2.5 units of time' in alltext
      and 'After about 20 units of time' in alltext and '24 statements for 1 path or for 20' in alltext and 'none of its code is here' in alltext
      and 'holds the number of paths, rho, the time, the start, and the gap' in alltext
      and bands(hB) == [b0] * 4 + [g.band()] and not eB, (titles, bands(hB), eB))


def sc_deg(h):
    h.tap(*K2); h.tap(*K4); h.tap(*K4)
    h.tap(*K6); h.choose(3); h.tap(*K2); h.tap(*K3); h.tap(200, 100)
Harness.app_angle = 'deg'
hD, rD, eD = run(sc_deg, seed=28)
Harness.app_angle = None
hR, rR, eR = run(sc_deg, seed=28)


def shp(h): return [(x.cmd, x.grob, [round(float(a), 6) for a in x.args if isinstance(a, (int, float))]) for s in settled(h) for x in s.shapes]


check('B8 with the calculator in degrees (an app\'s own Angle Measure, Harness.app_angle) every page is the same, shape for shape (%s '
      'shapes on %d pages), because the ring\'s angles go through zxUn; and the run returns the same line'
      % (commas(str(len(shp(hR)))), len(settled(hR))), shp(hD) == shp(hR) and len(shp(hR)) > 5000 and rD == rR and not eD and not eR, (rD, rR, eD, eR))

# ---- the widest pages, for the layout checks ----
ww = fresh(seed=1)
NOTES = sorted(set(re.findall(r'zxNote := "([^"]+)"', SRC)))
for np_ in (1, 2, 20):
    for R_ in (28, 14):
        setg(ww, 'zxNP', float(np_)); setg(ww, 'zxR', float(R_)); ww.execute('zxStart()')
        for run_ in (0, 1):
            setg(ww, 'zxRun', float(run_))
            for v in (1, 2):
                setg(ww, 'zxView', float(v)); ww.execute('zxDraw()')
        setg(ww, 'zxRun', 0.0)
        for _ in range(6): ww.execute('zxJump()')
        for v in (1, 2):
            setg(ww, 'zxView', float(v)); ww.execute('zxDraw()')
for nt_ in NOTES:
    setg(ww, 'zxNote', nt_); setg(ww, 'zxView', 1.0); ww.execute('zxDraw()'); setg(ww, 'zxView', 2.0); ww.execute('zxDraw()')
setg(ww, 'zxNote', '')
wb = [band(s) for s in pages(ww)] + [foot(s) for s in pages(ww)]
check('B9 the widest pages were drawn: each of one path, twins and the cloud, with rho = 28 and 14, at t = 0 and at t = 60.0, standing and '
      'running, on both pages, and the %d notes (%d pages); the band at t = 60 with rho = 14 reads "%s"'
      % (len(NOTES), len(pages(ww)), next(b for b in wb if b.startswith('t = 60.0.  The twins') and 'below' in b)),
      len(NOTES) == 2 and all(n in wb for n in NOTES) and any(b.startswith('t = 60.0.  20 paths began together; widest gap now below 0.0001.') for b in wb),
      (NOTES, [n for n in NOTES if n not in wb]))

# ================================================================ T. the work of the longest jobs
print('=== T. the work of the longest jobs')
cost = {}
for np_, nm in ((1, 'one path'), (2, 'twins'), (20, 'the cloud of 20')):
    hT = fresh(seed=5, cls=Counted); setg(hT, 'zxNP', float(np_)); hT.execute('zxStart()')
    hT.nst = 0; hT.execute('zxStep10()'); cost['0.1 of time (10 steps) for ' + nm] = hT.nst
    hT.nst = 0; hT.execute('zxWings()'); cost['a frame of the wings for ' + nm] = hT.nst
    hT.nst = 0; hT.execute('zxJump()'); cost['+10 for ' + nm] = hT.nst
for _ in range(5): hT.execute('zxJump()')
setg(hT, 'zxView', 2.0); hT.nst = 0; hT.execute('zxGapPage()'); cost['the page of the gap at t = 60'] = hT.nst
j1, j20 = cost['+10 for twins'], cost['+10 for the cloud of 20']
check('T1 the longest jobs, in PPL statements: %s. At 0.17 ms a statement (SpeedProbe\'s G1) +10 for twins is about %.0f s on a G1 and a '
      'frame while the paths run about %.2f s; that is a floor, because a statement that works on a list of 20 numbers costs more than a '
      'plain statement, and the time on a G1 has not been measured. +10 is the longest job: it draws a frame after each unit of time, a key '
      'or a tap then stops it, and Go can be stopped after every 0.1 of time'
      % (', '.join('%s %s' % (k, commas(str(v_))) for k, v_ in cost.items()), j1 * 0.00017,
         (cost['0.1 of time (10 steps) for twins'] + cost['a frame of the wings for twins']) * 0.00017),
      j1 * 0.00017 < 10 and j20 * 0.00017 < 10 and cost['0.1 of time (10 steps) for the cloud of 20'] < 1.3 * cost['0.1 of time (10 steps) for twins']
      and min(cost.values()) > 30, cost)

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['LorenzLab'], (_cut, titles_))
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
numbered = [i for i in allitems if re.match(r'\s*\d+[.):]', i)]
check('D5 the menu: no item longer than 30 characters, six items, all in sight, and no item carries a number of its own (%d different items)'
      % len(allitems), not longi and max(len(c_.items) for c_ in ALLC) == 6 and not numbered and len(allitems) == 7, (longi, allitems))
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['LorenzLab: %s at time %s%s; see ZX_VALS' % (n_, t_, '' if n_ == 'one path' else ', gap ' + g_) for n_ in ('one path', 'twins', 'a cloud of 20')
         for t_ in ('0.0', '60.0') for g_ in ('below 0.0001', '0.0010', '0.999', '59.9')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what LorenzLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with every kind of paths, time and gap (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D8 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Go', 'Stop', '+10', 'New', 'Gap', 'Wings', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1961', '1963', '1993', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen has its commas (%d texts; the years are left alone)' % len(dist), not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('extras', 'showcase', 'LorenzLab_beta_ver02_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('LorenzLab_beta_ver02.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 extras/showcase/LorenzLab_beta_ver02_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
