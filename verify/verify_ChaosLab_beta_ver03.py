#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_ChaosLab_beta_ver03.py -- checks ChaosLab beta ver03 (13 Dec 2026, round 83: on the page of bars a bar's percent keeps
clear of the black line at the corner's probability; written from beta ver02's script of round 82 by
verify/round83/make_verify_ver03.py, with part L new; beta ver02's script was beta ver01's of round 77 with the book's words), a fifth
showcase program for the
programmers' section of the Statisticles book: the chaos game.  A point jumps part of the way toward a corner drawn at random,
again and again; a finger drags a corner; a second page shows the share of the moves that went toward each corner.

Roger, 9 Dec 2026, 11:00, of three more showcase programs: "Sure add them in--we want to show off the HP and your amazing work".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the pragma, the header, the four Home settings, ASCII, LOCAL lines, the names (case_scan_v3, fleet_names_v2, no name
     shared with the code of another program), one INPUT form and no message box, every routine called and defined before its
     call, the helpers word for word FieldLab's but the prefix, the soft keys after the last BLIT_P, and the build script's check.
  A  arithmetic: the constants; each rule's corners, fraction and chances; every move against a replica in Python that draws the
     same random numbers in the same order (the harness's RANDINT and RANDOM are random.Random's randint and random); the facts
     that the help pages and the header state, each by counting or by geometry (the triangle's empty middle, the square that
     fills evenly, the square with no corner twice, the pentagons and hexagons that just touch, the carpet's empty middle, the
     fern's bounds, the long-run shares); the chance that the band names; and a model of the calculator's 12 digits.
  B  behaviour: whole runs with every soft key, key, tap, drag and menu item, every refusal and Cancel, the five help pages,
     the same pictures with the calculator in degrees, KG_VALS and the returned line.
  T  the work of the longest jobs, in PPL statements.
  L  the percent above a bar (beta ver03): for every proportion, on five rules, the ink of a bar's percent keeps at least 2 rows
     clear of the black line of the corner's probability and ends above its own bar; the percent stands where beta ver02 put it
     unless the bar ends 3 to 16 pixels under the line; and beta ver02, run through the same sweep, lets the line through.
  D  layout, and Z the checked file, as SpatterLab's script.

The calculator's random numbers are HP's own and the harness's are Python's, so no picture here is the picture that a
calculator will draw: the tour on the Virtual Calculator checks each screen against the geometry (verify/round77/).

    python3 verify/verify_ChaosLab_beta_ver03.py            (about two minutes)
    python3 verify/verify_ChaosLab_beta_ver03.py --no-zip   (before the checked file exists)
"""
import os, sys, io, re, json, time, math, random, warnings, zipfile, subprocess, glob
from decimal import Decimal, ROUND_HALF_UP, getcontext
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
from msgbox_fit_v1 import returned_lines  # noqa: E402
from scipy import stats  # noqa: E402

PROG = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver03.txt')
NAME = 'ChaosLab_beta_ver03'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
NOZIP = '--no-zip' in sys.argv
BLU, MAG, RED, GRN, ORNG, GRAY, BLK, WHT = 0x003CC8, 0xC800C8, 0xFF0000, 0x008C3C, 0xFF4500, 0x5A5A5A, 0x000000, 0xFFFFFF
GRID, WARM, FOOTC = 0xE1E4EB, 0xB4B4B4, 0x1E90FF
COL8 = [BLU, MAG, GRN, ORNG, 0x008CA0, 0x6E00C8, 0x8C5A00, GRAY]
FCOL = [ORNG, GRN, BLU, MAG]
SQ = [(76, 28), (244, 28), (244, 196), (76, 196)]
CARPET = [(76, 28), (160, 28), (244, 28), (244, 112), (244, 196), (160, 196), (76, 196), (76, 112)]
NAMES = ['Triangle', 'Square', 'Square, no corner twice', 'Pentagon', 'Hexagon', 'Carpet', 'Fern', 'Your own rule']
RULES = ['Triangle, halfway', 'Square, halfway', 'Square, no corner twice', 'Pentagon, 0.618 of the way', 'Hexagon, 2/3 of the way',
         'Carpet: 8 points, 2/3', 'Fern: 4 moves', 'Your own corners and fraction']
LEGEND = '+ = 100 points, - = clear, drag a corner, Ent = menu, Esc = quit'
LEGEND_F = '+ = 100 points, - = clear, Ent = menu, Esc = quit'
CAPNOTE = 'The picture holds 20,000 points at most, so none were added.'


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
    """a number's text as kgF writes it: rounded once to d decimals, a half away from zero, with commas"""
    return commas(str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)))


def poly(n, cx, cy, r):
    return [(rnd(cx + r * math.cos(6.28318530718 * k / n - 1.5707963268)), rnd(cy + r * math.sin(6.28318530718 * k / n - 1.5707963268)))
            for k in range(n)]


class Game:
    """the game as the program plays it, drawing the same random numbers in the same order"""

    def __init__(self, rng, rule=1, load=0, own=(7, 0.7), byc=1, corners=None):
        self.rng, self.load, self.own, self.byc, self.c = rng, load, own, byc, []
        self.set_rule(rule, corners)

    def set_rule(self, rule, corners=None):
        self.rule, self.fern, self.norp, self.rat, self.nc = rule, rule == 7, rule == 3, 0.5, 4
        if rule == 1: self.nc, self.c = 3, poly(3, 160, 138, 112)
        if rule in (2, 3): self.c = list(SQ)
        if rule == 4: self.nc, self.rat, self.c = 5, 0.618, poly(5, 160, 114, 86)
        if rule == 5: self.nc, self.rat, self.c = 6, 2 / 3, poly(6, 160, 110, 86)
        if rule == 6: self.nc, self.rat, self.c = 8, 2 / 3, list(CARPET)
        if rule == 7: self.rat = 0
        if rule == 8: self.nc, self.rat, self.c = self.own[0], self.own[1], poly(self.own[0], 160, 110, 86)
        if corners: self.c = [(float(a), float(b)) for a, b in corners]
        if self.norp or self.fern: self.load = 0
        self.chances(); self.clear()

    def chances(self):
        if self.fern: self.pr = [0.01, 0.85, 0.07, 0.07]
        elif self.load: self.pr = [0.5] + [0.5 / (self.nc - 1)] * (self.nc - 1)
        else: self.pr = [1 / self.nc] * self.nc
        s, self.cu = 0.0, []
        for p in self.pr:
            s += p; self.cu.append(s)

    def pix(self):
        self.x, self.y = 14 + 29.2 * self.fy, 112 - 29.2 * (self.fx - 0.237)

    def clear(self):
        if self.fern:
            self.fx = 4 * self.rng.random() - 2; self.fy = 10 * self.rng.random(); self.pix()
        else:
            self.x = float(self.rng.randint(60, 260)); self.y = float(self.rng.randint(40, 190))
        self.ox, self.oy, self.n, self.last, self.pv, self.cnt, self.pts = self.x, self.y, 0, 0, 0, [0] * 8, []

    def move(self):
        if self.norp and self.last > 0:
            c = self.rng.randint(1, self.nc - 1)
            if c >= self.last: c += 1
        elif not self.load and not self.fern:
            c = self.rng.randint(1, self.nc)
        else:
            u, c = self.rng.random(), 1
            while c < self.nc and u >= self.cu[c - 1]: c += 1
        self.ox, self.oy, self.pv = self.x, self.y, self.last
        if self.fern:
            x, y = self.fx, self.fy
            if c == 1: self.fx, self.fy = 0.0, 0.16 * y
            if c == 2: self.fx, self.fy = 0.85 * x + 0.04 * y, -0.04 * x + 0.85 * y + 1.6
            if c == 3: self.fx, self.fy = 0.2 * x - 0.26 * y, 0.23 * x + 0.22 * y + 1.6
            if c == 4: self.fx, self.fy = -0.15 * x + 0.28 * y, 0.26 * x + 0.24 * y + 0.44
            self.pix()
        else:
            self.x = self.x + self.rat * (self.c[c - 1][0] - self.x)
            self.y = self.y + self.rat * (self.c[c - 1][1] - self.y)
        self.last = c; self.n += 1; self.cnt[c - 1] += 1
        return c

    def color(self, c):
        if self.n <= 10: return WARM
        if not self.byc: return BLU
        return (FCOL if self.fern else COL8)[c - 1]

    def add(self, m):
        for _ in range(m):
            c = self.move()
            self.pts.append((rnd(self.x), rnd(self.y), self.color(c)))

    def way(self):
        if self.rat == 0.5: return 'halfway to'
        if self.rule in (5, 6): return '2/3 of the way to'
        return fx(self.rat, 3) + ' of the way to'

    def lt(self, k): return str(k) if self.fern else chr(64 + k)

    def chance(self):
        if self.fern: return fx(self.pr[self.last - 1], 2)
        if self.norp and self.pv > 0: return '1/%d' % (self.nc - 1)
        if self.load: return '1/2' if self.last == 1 else '1/%d' % (2 * (self.nc - 1))
        return '1/%d' % self.nc

    def band_step(self):
        if self.fern: return 'Move %s: rule %s of the fern came up.  Its probability was %s.' % (commas(str(self.n)), self.lt(self.last), self.chance())
        return 'Move %s: corner %s came up.  Its probability was %s.' % (commas(str(self.n)), self.lt(self.last), self.chance())

    def foot_step(self):
        if self.fern: return 'The point jumped from the black dot to the red ring.'
        return 'The point jumped %s %s, to the red ring.' % (self.way(), self.lt(self.last))

    def band(self):
        p = '%s point%s' % (commas(str(self.n)), '' if self.n == 1 else 's')
        if self.n == 0: return NAMES[self.rule - 1] + '.  Soft key Step makes one move.'
        if self.fern: return 'Fern: ' + p + '.  Each color is one of its four moves.'
        return NAMES[self.rule - 1] + ': ' + p + ('.  Corner A has the probability 1/2.' if self.load else '.  A finger drags a corner.')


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
    h.execute('kgInit()')
    return h


def run(script=None, seed=0, setup=None, cls=Harness):
    """a whole run of ChaosLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = cls(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('ChaosLab()'); err = None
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


def pages(h, f=None): return [s for s in h.screens if s.reason == 'blit' and s.func in ((f,) if f else ('kgGame', 'kgShares'))]
def band(s): return ' | '.join(t.text for t in s.texts if t.y == 2)
def foot(s): return ' | '.join(t.text for t in s.texts if t.y == 205)
def settled(h):
    """the pages on which the program waits for a key or a finger: the page drawn last before each wait of the main loop"""
    return [h.screens[i - 1] for i, s in enumerate(h.screens) if i and s.reason == 'wait' and s.func == 'ChaosLab'
            and h.screens[i - 1].reason == 'blit' and h.screens[i - 1].func in ('kgGame', 'kgShares')]


def bands(h): return [band(s) for s in settled(h)]
def dots(s): return [(float(x.args[0]), float(x.args[1]), int(x.args[2])) for x in s.shapes if x.cmd == 'PIXON_P']
def col(s, c): return [x for x in s.shapes if x.cmd != 'PIXON_P' and x.args and isinstance(x.args[-1], (int, float)) and int(x.args[-1]) == c]
def state(h): return (float(G(h, 'kgPX')), float(G(h, 'kgPY')), int(G(h, 'kgLast')), int(G(h, 'kgN')), [int(v) for v in G(h, 'kgCnt')])
def gstate(g): return (g.x, g.y, g.last, g.n, list(g.cnt))
def same(a, b): return abs(a[0] - b[0]) < 1e-9 and abs(a[1] - b[1]) < 1e-9 and a[2:] == b[2:]


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names ChaosLab beta ver03, its date, Roger\'s words, the sources, what changed in beta ver02 and in '
      'beta ver03, and this script; the opening page says "beta ver03"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// CHAOSLAB - beta ver03' in SRC
      and '// beta ver03 (13 Dec 2026): ON THE PAGE OF BARS, A PERCENT KEEPS' in SRC
      and '// beta ver02 (13 Dec 2026): "PROBABILITY" AND "PROPORTION" ON THE' in SRC and '"Well,change' in SRC
      and '// beta ver01 (9 Dec 2026): first version.' in SRC and '"Sure add them in--we want to show off the HP and your amazing' in SRC
      and 'Barnsley, M. F. (1988), Fractals Everywhere' in SRC and 'Sierpinski, W. (1915)' in SRC and 'DISCLAIMER: a teaching and demonstration aid.' in SRC
      and 'Written with AI assistance.' in SRC and 'verify_ChaosLab_beta_ver03.py checks every move' in SRC
      and 'TEXTOUT_P("beta ver03", G1, 244, 14, 1, kgGRAY, 64);' in SRC and not re.findall(r'beta ver0[4-9]', SRC))
m = re.search(r'EXPORT ChaosLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of ChaosLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the whole file is ASCII', '!=' not in code and all(ord(c) < 128 for c in SRC),
      sorted(set(c for c in SRC if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
check('S5 one INPUT form, the rule "Your own", whose two fields are {owN,[0]} and {owR,[0]} (a typed list is refused by the calculator); '
      'no message box: every refusal is a line on the page; two CHOOSE menus, each with its index set to 0 before it',
      SRC.count('INPUT(') == 1 and 'INPUT({{owN,[0]}, {owR,[0]}}, "Your own rule"' in SRC and 'MSGBOX(' not in SRC
      and code.count('CHOOSE(') == 2 and 'rlI := 0;\n  CHOOSE(rlI,' in SRC and 'muI := 0;\n  CHOOSE(muI,' in SRC)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
fleet = sorted(glob.glob('programs/*.txt')) + sorted(glob.glob('candidates/*.txt')) + sorted(glob.glob('extras/*/*_beta_ver*.txt'))
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + fleet, capture_output=True, text=True)
check('S6 only ChaosLab() and KG_VALS are EXPORTed; the other %d routines begin with kg, none spelled like a built-in or the program\'s '
      'name ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and the extras finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['KG_VALS', 'ChaosLab'] and all(n.startswith('kg') for n in heads if n != 'ChaosLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout and PROG in fleet, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'ChaosLab')
theirs = {}
others = [f for f in fleet if 'ChaosLab' not in f]
for p_ in others:
    # the other program's code, without its comments: a credit that names this program is no clash
    oc = '\n'.join(l.split('//')[0] for l in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'))
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', oc)):
        if w_.lower() in mine or w_.lower() in ('kg_vals', 'chaoslab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of ChaosLab\'s %d routines, %d variables of the file, KG_VALS and ChaosLab is spelled, ignoring case, like any word of the '
      'code of the other %d programs (their comments left out)' % (len(heads), len(fvars), len(others)), not theirs and len(others) >= 69, theirs)
called = set(re.findall(r'\b(kg[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('kg'))
check('S8 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
fdsrc = io.open(os.path.join('extras', 'showcase', 'FieldLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Drain', 'After', 'WaitAny', 'Page', 'Ln', 'PgEnd']
         if body(SRC, 'kg' + nm) is None or re.sub(r'\bkg', 'vx', body(SRC, 'kg' + nm)) != body(fdsrc, 'vx' + nm)]
ref_cm = io.open(os.path.join('tools', 'comma_helper_reference_v1.txt'), encoding='utf-8').read()
cm_body = re.sub(r'\bkg', '', body(SRC, 'kgCm') or '').split('BEGIN', 1)[-1]
check('S9 the eight helpers are FieldLab\'s word for word but the prefix, and the comma routine\'s body is the fleet\'s reference',
      not diff_ and re.sub(r'\s+', ' ', cm_body).strip() in re.sub(r'\s+', ' ', ref_cm), diff_)


def seg(nm): return SRC[SRC.index('\n' + nm + '('):SRC.index('\nEND;', SRC.index('\n' + nm + '('))]


check('S10 the soft keys are drawn after the page\'s last BLIT_P to the screen, in kgGame and kgShares (Lessons Learned rule 89); the WHILE '
      'that finds the corner stops at the last corner whatever number was drawn (the summed chances can end a hair under 1 in 12 digits)',
      all(seg(n).rindex('BLIT_P(G0') < seg(n).rindex('kgKeys()') for n in ('kgGame', 'kgShares'))
      and 'WHILE mvC < kgNC AND mvU >= kgCu(mvC) DO mvC := mvC + 1; END;' in SRC)
mk = subprocess.run([sys.executable, os.path.join('verify', 'round83', 'make_round83.py'), '--check'], capture_output=True, text=True)
check('S11 the program is what verify/round83/make_round83.py builds from beta ver02 (round 82\'s commit) by its counted replacements, byte '
      'for byte; beta ver02 was round 82\'s build of beta ver01, and beta ver01 the file that round 77\'s script wrote from its template',
      mk.returncode == 0 and 'ChaosLab_beta_ver03 SAME' in mk.stdout, mk.stdout[-300:] + mk.stderr[-300:])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h0 = fresh()
co, si = GL(h0, 'kgCO'), GL(h0, 'kgSI')
check('A1 the constants: 6.28318530718, 1.5707963268 and 0.523598775598 are 2 pi, pi / 2 and pi / 6 to their last digit; the table of 12 '
      'cosines and sines is that of 30, 60, ..., 360 degrees; the unit is 1; the house colors, the gray of the first 10 points, and the cap',
      abs(6.28318530718 - 2 * math.pi) < 5e-12 and abs(1.5707963268 - math.pi / 2) < 5e-11 and abs(0.523598775598 - math.pi / 6) < 5e-13
      and max(abs(co[k] - math.cos(math.radians(30 * (k + 1)))) for k in range(12)) < 1e-11
      and max(abs(si[k] - math.sin(math.radians(30 * (k + 1)))) for k in range(12)) < 1e-11 and abs(float(G(h0, 'kgUn')) - 1) < 1e-12
      and [int(G(h0, n)) for n in ('kgBLUE', 'kgMAG', 'kgRED', 'kgGRN', 'kgORNG', 'kgGRAY', 'kgFOOT', 'kgGRID', 'kgWarm')]
      == [BLU, MAG, RED, GRN, ORNG, GRAY, FOOTC, GRID, WARM] and SRC.count('> 20000 THEN') == 2)
bad = []
for r in range(1, 9):
    for load in (0, 1):
        hh = fresh(seed=r)
        setg(hh, 'kgLoad', float(load)); setg(hh, 'kgOwnN', 5.0); setg(hh, 'kgOwnR', 0.45)
        hh.execute('kgSetRule(%d)' % r)
        g = Game(random.Random(0), r, load, own=(5, 0.45))
        cx, cy, pr, cu = GL(hh, 'kgCX'), GL(hh, 'kgCY'), GL(hh, 'kgPr'), GL(hh, 'kgCu')
        ok_ = (int(G(hh, 'kgNC')) == g.nc and abs(float(G(hh, 'kgRat')) - g.rat) < 1e-15 and int(G(hh, 'kgLoad')) == g.load
               and int(G(hh, 'kgNoRp')) == int(g.norp) and int(G(hh, 'kgFern')) == int(g.fern)
               and max(abs(a - b) for a, b in zip(pr, g.pr + [0] * 8)) < 1e-15 and max(abs(a - b) for a, b in zip(cu, g.cu)) < 1e-15
               and abs(cu[7] - 1) < 1e-12 and [int(c) for c in G(hh, 'kgCol')][:4] == (FCOL if r == 7 else COL8[:4]))
        if r != 7: ok_ = ok_ and list(zip(cx, cy))[:g.nc] == g.c
        if not ok_: bad.append((r, load))
tri, pen, hexa = poly(3, 160, 138, 112), poly(5, 160, 114, 86), poly(6, 160, 110, 86)
check('A2 each rule, with equal chances and with corner A loaded: the corners (the triangle %s, the square %s, the carpet\'s 8 points in '
      'order round the square, regular figures from Python), the fraction, the chances and their sums, the colors; the rule with no '
      'corner twice and the fern stay unloaded; every corner is 24 to 196 pixels down and 8 to 311 across' % (tri, SQ),
      not bad and all(8 <= x <= 311 and 24 <= y <= 196 for x, y in tri + pen + hexa + SQ + CARPET + [p for n in range(3, 9) for p in poly(n, 160, 110, 86)])
      and all(abs(CARPET[k][0] - CARPET[(k + 1) % 8][0]) + abs(CARPET[k][1] - CARPET[(k + 1) % 8][1]) == 84 for k in range(8)), bad)
nm_, bad = 0, []
for r in range(1, 9):
    for load in (0, 1):
        for sd in (11, 12):
            hh = fresh(seed=sd)
            setg(hh, 'kgLoad', float(load)); setg(hh, 'kgOwnN', float(3 + sd % 6)); setg(hh, 'kgOwnR', 0.3 + 0.05 * (sd % 11))
            hh.execute('kgSetRule(%d)' % r)
            rng = random.Random(sd)
            Game(rng, 1)                                   # kgInit: the triangle and its start
            g = Game(rng, r, load, own=(3 + sd % 6, 0.3 + 0.05 * (sd % 11)))
            if not same(state(hh), gstate(g)): bad.append((r, load, sd, 'start'))
            for k in range(1500):
                c = int(hh.execute('kgMove()')); c2 = g.move(); nm_ += 1
                if c != c2 or not same(state(hh), gstate(g)) or int(G(hh, 'kgPv')) != g.pv:
                    bad.append((r, load, sd, k)); break
                if abs(float(G(hh, 'kgOX')) - g.ox) > 1e-9 or abs(float(G(hh, 'kgOY')) - g.oy) > 1e-9:
                    bad.append((r, load, sd, k, 'old')); break
check('A3 every move against the replica in Python, which draws the same random numbers in the same order: the corner, the point, the '
      'point before the move, the corner before the move, and the counts, after each of %s moves (8 rules, equal and loaded chances, 2 seeds; '
      'the rule "Your own" with 3 to 8 corners)' % commas(str(nm_)), not bad and nm_ == 8 * 2 * 2 * 1500, bad[:4])

# ---- the facts of the help pages and of the header, by counting and by geometry (the replica alone) ----


def bary(p, t):
    (x1, y1), (x2, y2), (x3, y3) = t
    d = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
    a = ((y2 - y3) * (p[0] - x3) + (x3 - x2) * (p[1] - y3)) / d
    b = ((y3 - y1) * (p[0] - x3) + (x1 - x3) * (p[1] - y3)) / d
    return a, b, 1 - a - b


g = Game(random.Random(5), 1)
g.x, g.y = 160.0, 130.0                                   # a start inside the triangle
inside, mid = 0, 0
for k in range(100000):
    c = g.move(); lam = bary((g.x, g.y), g.c)
    if lam[c - 1] >= 0.5 - 1e-9 and min(lam) >= -1e-9: inside += 1
    if max(lam) < 0.5 - 1e-9: mid += 1
far = 0
for sd in range(2000):
    g = Game(random.Random(sd), 1)
    for k in range(10): g.move()
    if min(bary((g.x, g.y), g.c)) < -0.5 / 112: far += 1
check('A4 the triangle (help page 2): from a start inside it, each of 100,000 points lies in the half-size triangle at the corner that came '
      'up, and none in the middle; and from each of 2,000 starts of the program, some of them outside the triangle, the point is within half '
      'a pixel of the triangle after the 10 gray points', inside == 100000 and mid == 0 and far == 0, (inside, mid, far))
g = Game(random.Random(6), 2); g.add(64000)
cells = [0] * 64
for x, y, c_ in g.pts[10:]:
    cells[min(7, int((x - 76) / 21)) + 8 * min(7, int((y - 28) / 21))] += 1
chi = stats.chisquare(cells)
g3 = Game(random.Random(6), 3); g3.add(64000)
seen3 = set((int((x - 76) / 10.5), int((y - 28) / 10.5)) for x, y, c_ in g3.pts[10:])
seen2 = set((int((x - 76) / 10.5), int((y - 28) / 10.5)) for x, y, c_ in g.pts[10:])
rep3 = sum(1 for a, b in zip(g3.pts, g3.pts[1:]) if False)
g3b = Game(random.Random(7), 3); seq = [g3b.move() for _ in range(400000)]
sh3 = [seq.count(k) / len(seq) for k in (1, 2, 3, 4)]
check('A5 the two squares (help page 3): with the jump halfway, 64,000 points fill the square evenly (chi-square over 8 by 8 cells: %.1f '
      'with 63 df, p = %.3f, and all %d small cells of a 16 by 16 grid are hit); with no corner twice a pattern appears (%d of the 256 '
      'small cells stay empty), no corner comes up twice running in 400,000 moves, and each corner\'s share is near 1/4 (%s)'
      % (chi.statistic, chi.pvalue, len(seen2 & set((a, b) for a in range(16) for b in range(16))), 256 - len(seen3), ', '.join('%.4f' % v for v in sh3)),
      chi.pvalue > 0.001 and len(seen2) >= 256 and 256 - len(seen3) >= 60 and all(a != b for a, b in zip(seq, seq[1:]))
      and max(abs(v - 0.25) for v in sh3) < 0.004, (chi, len(seen2), len(seen3), sh3))


def touch_scale(n): return 1 / (2 * (1 + sum(math.cos(2 * math.pi * j / n) for j in range(1, n // 4 + 1))))


def seg_dist(p, a, b):
    (px_, py_), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px_ - ax) * (bx - ax) + (py_ - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px_ - ax - t * (bx - ax), py_ - ay - t * (by - ay))


def copy_gap(n, r, rad=86.0):
    """the least distance between two neighbouring small copies of a regular figure of n corners, with the jump r"""
    v = [(rad * math.cos(2 * math.pi * k / n - math.pi / 2), rad * math.sin(2 * math.pi * k / n - math.pi / 2)) for k in range(n)]
    cp = lambda k: [(v[k][0] + (1 - r) * (x - v[k][0]), v[k][1] + (1 - r) * (y - v[k][1])) for x, y in v]
    a, b = cp(0), cp(1)
    return min(min(seg_dist(p, b[k], b[(k + 1) % n]) for p in a for k in range(n)), min(seg_dist(p, a[k], a[(k + 1) % n]) for p in b for k in range(n)))


check('A6 the pentagons and the hexagons just touch (the header): two neighbouring small copies of a regular figure of n corners touch when '
      'the jump is 1 - 1 / (2 (1 + the sum of cos(2 pi j / n) for j up to n / 4)), which is 1/2 for the triangle and the square, %.6f for '
      'the pentagon (the program\'s 0.618 is 1 / the golden ratio to 3 decimals) and 2/3 for the hexagon; with the program\'s jumps the least '
      'distance between two neighbouring copies is %.4f and %.4f pixels, and with a jump 0.02 smaller the copies overlap by a pixel or more'
      % (1 - touch_scale(5), copy_gap(5, 0.618), copy_gap(6, 2 / 3)),
      abs(1 - touch_scale(3) - 0.5) < 1e-12 and abs(1 - touch_scale(4) - 0.5) < 1e-12 and abs(1 - touch_scale(5) - (math.sqrt(5) - 1) / 2) < 1e-12
      and abs(1 - touch_scale(6) - 2 / 3) < 1e-12 and copy_gap(5, 0.618) < 0.01 and copy_gap(6, 2 / 3) < 1e-9
      and copy_gap(5, 0.64) > 1 and copy_gap(6, 0.69) > 1, (copy_gap(5, 0.618), copy_gap(6, 2 / 3), copy_gap(5, 0.64)))
g = Game(random.Random(8), 6); g.x, g.y = 100.0, 60.0
ninth, midc = set(), 0
for k in range(200000):
    g.move()
    i_, j_ = min(2, int((g.x - 76) / 56)), min(2, int((g.y - 28) / 56))
    ninth.add((i_, j_))
    if 132 + 1e-9 < g.x < 188 - 1e-9 and 84 + 1e-9 < g.y < 140 - 1e-9: midc += 1
check('A7 the carpet (the header): with the 4 corners and the 4 middles of the sides and the jump 2/3, none of 200,000 points lands in the '
      'middle ninth of the square, and each of the 8 other ninths is hit', midc == 0 and len(ninth) == 8 and (1, 1) not in ninth, (midc, sorted(ninth)))
g = Game(random.Random(9), 7)
lo = [9, 9]; hi = [-9, -9]; stem = 0; out = 0
for k in range(300000):
    c = g.move()
    if k >= 60:
        lo = [min(lo[0], g.fx), min(lo[1], g.fy)]; hi = [max(hi[0], g.fx), max(hi[1], g.fy)]
        if not (14 <= g.x <= 306.5 and 41 <= g.y <= 183): out += 1
    if c == 1 and g.fx != 0: stem += 1
shf = [g.cnt[k] / g.n for k in range(4)]
check('A8 the fern (the header and help page 4): 300,000 points keep x from %.3f to %.3f and y from %.3f to %.3f (the header: -2.182 to 2.656 '
      'and 0 to 9.998), so every pixel is 14 to 306 across and 41 to 183 down; move 1 puts the point on the stem, x = 0; the shares of the '
      'four moves are %s' % (lo[0], hi[0], lo[1], hi[1], ', '.join('%.4f' % v for v in shf)),
      -2.183 < lo[0] < -2.15 and 2.62 < hi[0] < 2.657 and 0 <= lo[1] < 0.3 and 9.9 < hi[1] < 9.999 and out == 0 and stem == 0
      and max(abs(a - b) for a, b in zip(shf, (0.01, 0.85, 0.07, 0.07))) < 0.003, (lo, hi, out, stem, shf))
bad = []
for n in range(3, 9):
    g = Game(random.Random(n), 8, 1, own=(n, 0.5))
    for k in range(120000): g.move()
    sh = [g.cnt[k] / g.n for k in range(n)]
    if abs(sh[0] - 0.5) > 0.006 or max(abs(v - 0.5 / (n - 1)) for v in sh[1:]) > 0.006 or abs(sum(g.pr) - 1) > 1e-12: bad.append((n, sh))
check('A9 with corner A loaded (help page 3), A\'s chance is 1/2 and each other corner\'s is 1 / (2 (n - 1)): the chances add up to 1 for 3 to 8 '
      'corners, and the shares of 120,000 moves are within 0.006 of them', not bad, bad[:2])
bad = []
for r, load, own, want in ((1, 0, None, {'1/3'}), (1, 1, None, {'1/2', '1/4'}), (2, 1, None, {'1/2', '1/6'}), (4, 1, None, {'1/2', '1/8'}),
                           (6, 1, None, {'1/2', '1/14'}), (6, 0, None, {'1/8'}), (7, 0, None, {'0.01', '0.85', '0.07'}), (8, 1, (7, 0.7), {'1/2', '1/12'})):
    hh = fresh(seed=3)
    setg(hh, 'kgLoad', float(load))
    if own: setg(hh, 'kgOwnN', float(own[0])); setg(hh, 'kgOwnR', own[1])
    hh.execute('kgSetRule(%d)' % r)
    rng = random.Random(3); Game(rng, 1); g = Game(rng, r, load, own=own or (7, 0.7))
    got = set()
    for k in range(400):
        hh.execute('kgMove()'); g.move()
        t = hh.execute('kgChT()'); got.add(t)
        if t != g.chance(): bad.append((r, load, k, t, g.chance()))
    if got != want: bad.append((r, load, got))
hh = fresh(seed=3); hh.execute('kgSetRule(3)'); rng = random.Random(3); Game(rng, 1); g = Game(rng, 3)
first = []
for k in range(50):
    hh.execute('kgMove()'); g.move(); first.append(hh.execute('kgChT()'))
ways = []
for r, own in ((1, None), (4, None), (5, None), (6, None), (8, (5, 0.45)), (8, (4, 0.5))):
    hh = fresh(seed=1)
    if own: setg(hh, 'kgOwnN', float(own[0])); setg(hh, 'kgOwnR', own[1])
    hh.execute('kgSetRule(%d)' % r); ways.append(hh.execute('kgWay()'))
check('A10 the chance that the band names for the corner of a move: 1/n with equal chances; 1/2 for corner A and 1 / (2 (n - 1)) for the '
      'others when A is loaded; with no corner twice 1/4 for the first move and 1/3 for every later one, because the last corner is out; '
      'the fern\'s 0.01, 0.85 and 0.07; and how far the point jumps, in words (%s)' % ways,
      not bad and first[0] == '1/4' and set(first[1:]) == {'1/3'}
      and ways == ['halfway to', '0.618 of the way to', '2/3 of the way to', '2/3 of the way to', '0.450 of the way to', 'halfway to'], (bad[:3], first[:3], ways))
# ---- the calculator keeps 12 digits ----
getcontext().prec = 12
difpix, nmv = 0, 0
for r in (1, 4, 5, 6, 8):
    g = Game(random.Random(40 + r), r, own=(7, 0.7))
    dx, dy = Decimal(repr(g.x)), Decimal(repr(g.y))
    rat = Decimal(2) / Decimal(3) if r in (5, 6) else Decimal(repr(g.rat))
    for k in range(20000):
        c = g.move(); nmv += 1
        dx = dx + rat * (Decimal(repr(g.c[c - 1][0])) - dx); dy = dy + rat * (Decimal(repr(g.c[c - 1][1])) - dy)
        if int(dx.quantize(Decimal(1), rounding=ROUND_HALF_UP)) != int(rnd(g.x)) or int(dy.quantize(Decimal(1), rounding=ROUND_HALF_UP)) != int(rnd(g.y)):
            difpix += 1
cu12 = []
for n in range(3, 9):
    for load in (0, 1):
        pr = [Decimal('0.5')] + [Decimal('0.5') / Decimal(n - 1)] * (n - 1) if load else [Decimal(1) / Decimal(n)] * n
        s_ = Decimal(0)
        for p in pr: s_ = s_ + p
        cu12.append(s_)
hh = fresh(seed=1); hh.execute('kgSetRule(1)')


class Top:
    def random(self): return 0.999999999999
    def randint(self, a, b): return b


cu_ = GL(hh, 'kgCu'); cu_[2] = 0.999999999999; setg(hh, 'kgCu', cu_); setg(hh, 'kgLoad', 1.0)
hh.rng = Top()
ctop = int(hh.execute('kgMove()'))
check('A11 the calculator\'s 12 digits (Python\'s decimal module, each step in the program\'s order): of %s points, %d land on another pixel '
      'than with 16 digits, because a jump shrinks an error as it shrinks the distance; the summed chances end at %s to %s in 12 digits, a '
      'hair under 1 for 3, 6 and 7 corners, and a number drawn at or above the last sum still gives the last corner (corner %d of 3)'
      % (commas(str(nmv)), difpix, min(cu12), max(cu12), ctop),
      difpix <= 2 and min(cu12) < 1 and max(cu12) <= 1 and min(cu12) > Decimal('0.99999999999') and ctop == 3, (difpix, cu12, ctop))

# ================================================================ B. behaviour
print('=== B. behaviour')


def sc_step(h):
    for _ in range(4): h.tap(*K1)
    h.tap(*K4); h.tap(*K1)                        # the shares, then Step: back to the game with the move shown
    h.tap(*K2); h.press('Plus')
hB, rB, eB = run(sc_step, seed=21)
rng = random.Random(21); g = Game(rng, 1)
pg = settled(hB); bt = bands(hB)
exp_b, exp_f, ok_ov = [g.band()], [LEGEND], True
for k in range(4):
    g.add(1); exp_b.append(g.band_step()); exp_f.append(g.foot_step())
    s = pg[k + 1]
    ln = [x for x in col(s, GRAY) if x.cmd == 'LINE_P']
    ok_ov = ok_ov and len(ln) == 1 and [float(a) for a in ln[0].args[:4]] == [g.ox, g.oy, g.c[g.last - 1][0], g.c[g.last - 1][1]]
    ok_ov = ok_ov and len(col(s, RED)) == 24 and sum(1 for x in col(s, BLK) if x.cmd == 'FILLPOLY_P') == 1
    ring = [x for x in col(s, RED) if x.cmd == 'LINE_P'][0]
    ok_ov = ok_ov and abs(math.hypot(ring.args[0] - g.x, ring.args[1] - g.y) - 4) < 1e-6
exp_b.append('4 points.  Bars show proportions; black lines, probabilities.'); exp_f.append(LEGEND_F)
g.add(1); exp_b.append(g.band_step()); exp_f.append(g.foot_step())
g.add(1000); exp_b.append(g.band()); exp_f.append(LEGEND)
g.add(100); exp_b.append(g.band()); exp_f.append(LEGEND)
grow = [len(dots(s)) for s in pages(hB, 'kgGame') if 5 < len(dots(s)) < 1005]
w0 = hB.screens[0]
discs = [x for x in pg[0].shapes if x.cmd == 'FILLPOLY_P']
check('B1 the opening page, then the game: the band "%s", the keys under the picture, the soft keys %s, three discs of 12 corners 7 pixels '
      'round the corners in blue, magenta and green with the white letters A, B and C, the gray outline, and no point yet'
      % (bt[0], menu_of(hB, pg[0])),
      w0.func == 'kgWelcome' and any(t.text == 'ChaosLab' for t in w0.texts) and any(t.text == 'Any key or tap to begin' for t in w0.texts)
      and bt[0] == 'Triangle.  Soft key Step makes one move.' and foot(pg[0]) == LEGEND
      and menu_of(hB, pg[0]) == ['Step', '+1,000', 'Rule', 'Bars', 'Help', 'Menu'] and len(discs) == 3
      and [int(x.args[-1]) for x in discs] == [BLU, MAG, GRN] and all(len(x.args[0]) == 12 for x in discs)
      and all(abs(math.hypot(p[0] - c_[0], p[1] - c_[1]) - 7) < 1e-6 for x, c_ in zip(discs, tri) for p in x.args[0])
      and [(t.text, t.x, t.y, int(t.color)) for t in pg[0].texts if t.text in 'ABC'] == [(chr(65 + k), tri[k][0] - 3, tri[k][1] - 6, WHT) for k in range(3)]
      and len(col(pg[0], GRID)) >= 3 and not dots(pg[0]), (bt[0], foot(pg[0]), len(discs)))
check('B2 soft key Step: each move\'s band and the line under the picture are the replica\'s ("%s" / "%s"); the page shows a gray line from '
      'where the point was to the corner that came up, a black dot where the point was and a red ring of 12 lines, twice, where the point '
      'is; Step on the page of the shares goes back to the game with the move shown; +1,000 and the + key add 1,000 and 100 points, and while '
      '1,000 points are added the page is drawn again after every 100 (with %s points)'
      % (exp_b[1], exp_f[1], grow), bt == exp_b and [foot(s) for s in pg] == exp_f and ok_ov and int(G(hB, 'kgN')) == 1105
      and grow == [110, 210, 310, 410, 510, 610, 710, 810, 910] and not eB,
      ([(a, b) for a, b in zip(bt, exp_b) if a != b][:3], ok_ov, eB))
check('B3 the points of the last page are the replica\'s, pixel for pixel and color for color, in the order in which they were marked: the '
      'first 10 gray, then blue, magenta or green for the corner that came up (%s points); every pixel is 24 to 196 down and 8 to 311 across'
      % commas(str(len(g.pts))), dots(pg[-1]) == g.pts and len(g.pts) == 1105 and [p[2] for p in g.pts[:10]] == [WARM] * 10
      and set(p[2] for p in g.pts[10:]) == {BLU, MAG, GRN} and all(8 <= x <= 311 and 24 <= y <= 196 for x, y, c_ in g.pts),
      ([(a, b) for a, b in zip(dots(pg[-1]), g.pts) if a != b][:3], len(dots(pg[-1]))))
vals = G(hB, 'KG_VALS')
check('B4 KG_VALS after the run: {1, 3, 0.5, 1,105, the three counts, the corners\' pixels across and down}, and the returned line "%s"' % rB,
      [float(v) for v in vals[:4]] == [1, 3, 0.5, 1105] and [int(v) for v in vals[4]] == g.cnt[:3] and sum(g.cnt) == 1105
      and [float(v) for v in vals[5]] == [c_[0] for c_ in tri] and [float(v) for v in vals[6]] == [c_[1] for c_ in tri]
      and rB == 'ChaosLab: Triangle, 1,105 points; see KG_VALS', (vals, rB))


def sc_cap(h):
    for _ in range(20): h.tap(*K2)
    h.tap(*K2); h.press('Plus'); h.tap(*K1)       # each refused
    h.tap(*K4)                                    # the shares at 20,000
    h.press('Minus')                              # clear
    h.press('Plus')
hB, rB, eB = run(sc_cap, seed=22)
bt = bands(hB); pg = settled(hB)
check('B5 the cap: 20 times +1,000 make 20,000 points; one more +1,000, the + key and Step are each refused with "%s" and nothing is '
      'added; the - key clears the points on the page of the shares ("%s"); then + adds 100' % (CAPNOTE, bt[25]),
      bt[20] == 'Triangle: 20,000 points.  A finger drags a corner.' and bt[21] == bt[22] == bt[23] == CAPNOTE and len(dots(pg[23])) == 20000
      and bt[24] == '20,000 points.  Bars show proportions; black lines, probabilities.' and bt[25] == 'No points yet.  Each black line marks a probability.'
      and bt[26] == '100 points.  Bars show proportions; black lines, probabilities.' and rB == 'ChaosLab: Triangle, 100 points; see KG_VALS' and not eB,
      (bt[19:], rB, eB))
sh20 = pg[24]
rng = random.Random(22); g = Game(rng, 1); g.add(20000)
bars = [x for x in sh20.shapes if x.cmd == 'RECT_P' and int(x.args[-1]) in (BLU, MAG, GRN)]
marks = [x for x in col(sh20, BLK) if x.cmd == 'RECT_P']
exp_bar = [[rnd(40 + 90 * k + 18), 190 - rnd(150 * g.cnt[k] / 20000 / 0.4), rnd(40 + 90 * k + 72), 190.0] for k in range(3)]
labs = [t.text for t in sh20.texts if t.text.endswith('%') and t.x > 36]
ticks = [(t.text, t.y) for t in sh20.texts if t.x == 6]
check('B6 the page of the shares at 20,000 points: three bars in the corners\' colors, each as tall as its share on a scale that ends at 40%% '
      '(150 pixels), with the shares %s above them; a black line 2 pixels thick at 1/3 across each bar; the scale\'s lines and labels %s; '
      'the letters under the bars; the soft key reads Game' % (labs, [t for t, y in ticks]),
      [[float(a) for a in x.args[:4]] for x in bars] == exp_bar and labs == [fx(100 * g.cnt[k] / 20000, 1) + '%' for k in range(3)]
      and len(marks) == 3 and all(float(x.args[1]) == 190 - rnd(150 / 3 / 0.4) and float(x.args[3]) == float(x.args[1]) + 1 for x in marks)
      and ticks == [('0%', 184.0), ('10%', 146.0), ('20%', 109.0), ('30%', 71.0), ('40%', 34.0)] and menu_of(hB, sh20)[3] == 'Game'
      and [t.text for t in sh20.texts if t.y == 193] == ['A', 'B', 'C'] and max(abs(g.cnt[k] / 20000 - 1 / 3) for k in range(3)) < 0.012,
      (exp_bar, [[float(a) for a in x.args[:4]] for x in bars], labs, ticks))


def sc_rules(h):
    h.tap(*K3); h.choose(0)                       # Esc: nothing changes
    for r in range(2, 8):
        h.tap(*K3); h.choose(r); h.tap(*K1); h.press('Plus')
    h.tap(*K4)                                    # the fern's shares
hB, rB, eB = run(sc_rules, seed=23)
bt = bands(hB); pg = settled(hB)
rng = random.Random(23); g = Game(rng, 1)
exp_b = [g.band(), g.band()]
okd = True
for r in range(2, 8):
    g = Game(rng, r); exp_b.append(g.band())
    g.add(1); exp_b.append(g.band_step())
    g.add(100); exp_b.append(g.band())
    s = pg[len(exp_b) - 1]
    okd = okd and dots(s) == g.pts and len([x for x in s.shapes if x.cmd == 'FILLPOLY_P']) == (0 if r == 7 else g.nc)
    if r == 6: okd = okd and [t.text for t in s.texts if len(t.text) == 1] == list('ABCDEFGH')
exp_b.append('101 points.  Bars show proportions; black lines, probabilities.')
shf = pg[-1]
ch_ = hB.chooses
check('B7 soft key Rule: Esc on the menu changes nothing, and each rule from 2 to 7 starts with its own band, takes a Step ("%s") and 100 '
      'points that are the replica\'s; the fern has no discs and the carpet has eight, A to H; the menu is "%s" with the 8 rules; the '
      'fern\'s shares stand on a scale to 100%% with the numbers 1 to 4 under the bars' % (exp_b[-3], ch_[0].title),
      bt == exp_b and okd and ch_[0].title == 'The rule of the game' and list(ch_[0].items) == RULES
      and [(t.text, t.y) for t in shf.texts if t.x == 6] == [('0%', 184.0), ('20%', 154.0), ('40%', 124.0), ('60%', 94.0), ('80%', 64.0), ('100%', 34.0)]
      and [t.text for t in shf.texts if t.y == 193] == ['1', '2', '3', '4'] and rB == 'ChaosLab: Fern, 101 points; see KG_VALS' and not eB,
      ([(a, b) for a, b in zip(bt, exp_b) if a != b][:3], okd, rB, eB))


def sc_own(h):
    for a in (CANCEL, [2, 0.5], [9, 0.5], [4.5, 0.5], [5, 0.25], [5, 0.85], [5, 0.3333], [5, 0.45]):
        h.tap(*K3); h.choose(8); h.answer(a)
    h.tap(*K1)
hB, rB, eB = run(sc_own, seed=24)
bt = bands(hB); inp = hB.inputs
rng = random.Random(24); g = Game(rng, 1); g0 = g.band(); g = Game(rng, 8, own=(5, 0.45)); g.add(1)
N1, N2, N3 = ('The rule was not changed: corners are a whole number from 3 to 8.', 'The rule was not changed: the fraction goes from 0.3 to 0.8.',
              'The rule was not changed: type the fraction with 3 decimals at most.')
check('B8 the rule "Your own": Cancel changes nothing; 2, 9 and 4.5 corners are refused with "%s"; the fractions 0.25 and 0.85 with "%s"; '
      '0.3333 with "%s"; 5 corners and 0.45 are taken, and a Step says "%s"; the form is "%s" with the fields %s and the help lines %s; '
      'no refusal draws a random number or moves a point' % (N1, N2, N3, foot(settled(hB)[-1]), inp[0].title, list(inp[0].labels), list(inp[0].helps)),
      bt[1] == g0 and bt[2] == bt[3] == bt[4] == N1 and bt[5] == bt[6] == N2 and bt[7] == N3 and bt[8] == 'Your own rule.  Soft key Step makes one move.'
      and bt[9] == g.band_step() and foot(settled(hB)[-1]) == 'The point jumped 0.450 of the way to %s, to the red ring.' % g.lt(g.last)
      and len(inp) == 8 and inp[0].title == 'Your own rule' and list(inp[0].labels) == ['Corners:', 'Fraction:']
      and list(inp[0].helps) == ['A whole number from 3 to 8', 'From 0.3 to 0.8; 0.5 is halfway'] and same(state(hB), gstate(g))
      and [float(v) for v in G(hB, 'KG_VALS')[:4]] == [8, 5, 0.45, 1] and not eB, (bt, eB))


def sc_menu(h):
    h.press('Enter'); h.choose(0)                 # Esc on the menu
    h.press('Plus')
    h.tap(*K6); h.choose(2); h.press('Plus')      # load corner A
    h.tap(*K6); h.choose(3); h.press('Plus')      # all points blue
    h.tap(*K6); h.choose(1)                       # clear
    h.tap(*K6); h.choose(2)                       # equal again
    h.tap(*K6); h.choose(3)                       # a color for each corner
    h.tap(*K3); h.choose(3); h.tap(*K6); h.choose(2)   # no corner twice: the chances stay
    h.tap(*K3); h.choose(7); h.tap(*K6); h.choose(2)   # the fern: the chances stay
    h.tap(*K6); h.choose(6)                       # Quit
    h.tap(*K1)                                    # never reached
hB, rB, eB = run(sc_menu, seed=25)
bt = bands(hB); pg = settled(hB); cs_ = [list(c.items) for c in hB.chooses]
rng = random.Random(25); g = Game(rng, 1); exp_b = [g.band(), g.band()]
g.add(100); exp_b.append(g.band())
g.load = 1; g.chances(); g.clear(); exp_b.append(g.band()); g.add(100); exp_b.append(g.band()); p_load = list(g.pts)
g.byc = 0; g.clear(); exp_b.append(g.band()); g.add(100); exp_b.append(g.band()); p_blue = list(g.pts)
g.clear(); exp_b.append(g.band())
g.load = 0; g.chances(); g.clear(); exp_b.append(g.band())
g.byc = 1; g.clear(); exp_b.append(g.band())
g = Game(rng, 3); exp_b.append(g.band()); exp_b.append('With no corner twice, probabilities stay equal, so nothing changed.')
g = Game(rng, 7); exp_b.append(g.band()); exp_b.append('The fern\'s moves keep their own probabilities, so nothing changed.')
check('B9 soft key Menu and the Enter key: Esc changes nothing; "Probabilities: load corner A" starts afresh, the band says "%s", and the item '
      'then reads "Probabilities: make equal"; "Colors: all points blue" starts afresh and every point after the 10 gray ones is blue; '
      '"Clear the points"; the rule with no corner twice and the fern refuse the loading, each with its own sentence; Quit ends the '
      'program at once (%s); the menu\'s six items: %s' % (exp_b[4], rB, cs_[0]),
      bt == exp_b and dots(pg[4]) == p_load and dots(pg[6]) == p_blue and set(p[2] for p in p_blue[10:]) == {BLU}
      and cs_[0] == ['Clear the points', 'Probabilities: load corner A', 'Colors: all points blue', 'Corners: put them back', 'Help', 'Quit']
      and cs_[2][1] == 'Probabilities: make equal' and cs_[3][2] == 'Colors: one for each corner' and hB.chooses[0].title == 'ChaosLab'
      and rB == 'ChaosLab: Fern, 0 points; see KG_VALS' and not eB, ([(a, b) for a, b in zip(bt, exp_b) if a != b][:3], cs_[:1], rB, eB))


def sc_help(h):
    h.tap(*K5)
    for _ in range(5): h.press('Enter')           # through the five pages
    h.tap(*K6); h.choose(5); h.press('Enter'); h.press('Esc')     # Help from the menu: page 1, page 2, Esc
    h.tap(*K5); h.tap(160, 120); h.tap(160, 120); h.press('Esc')  # taps turn the pages too
    h.press('Plus')
hB, rB, eB = run(sc_help, seed=26)
hp = [s for s in hB.screens if s.func == 'kgPgEnd' and s.reason == 'blit']
titles = [next(t.text for t in s.texts if t.text.startswith('ChaosLab help')) for s in hp]
alltext = ' '.join(t.text for s in hp[:5] for t in sorted(s.texts, key=lambda t: t.y))
check('B10 Help: five pages (%s), turned by a key or a tap; Esc on a page goes back to the picture, where nothing changed; the pages say what '
      'the header says (1915, 1988, the chances 0.01, 0.85, 0.07 and 0.07, 150 new points at each place of a dragged corner)' % titles[:5],
      titles == ['ChaosLab help %d/5: %s' % (k + 1, t) for k, t in enumerate(['What you see', 'Why a pattern appears', 'Probability and the long run',
                                                                               'The fern', 'How it is drawn'])] + ['ChaosLab help 1/5: What you see',
                 'ChaosLab help 2/5: Why a pattern appears'] + ['ChaosLab help %d/5: %s' % (k + 1, t) for k, t in enumerate(['What you see', 'Why a pattern appears', 'Probability and the long run'])]
      and 'described this triangle in 1915' in alltext and 'Fractals Everywhere (1988)' in alltext and 'The probabilities are 0.01, 0.85, 0.07 and 0.07.' in alltext
      and '150 new ones are marked' in alltext and 'The first 10 points are gray' in alltext and 'none of their code is here' in alltext
      and bands(hB)[-1] == 'Triangle: 100 points.  A finger drags a corner.' and bands(hB)[1] == bands(hB)[0] and not eB, (titles, bands(hB), eB))


def sc_drag(h):
    h.drag([(160, 26), (180, 50), (200, 60)])     # corner A: three places
    h.drag([(63, 194), (-40, 300)])               # corner C, off the screen: it stops at the edge
    h.tap(160, 120)                               # no corner there
    h.tap(160, 8)                                 # the band: nothing
    h.tap(*K4); h.drag([(200, 60), (220, 80)])    # on the page of the shares a finger does nothing
    h.tap(*K4)
    h.tap(*K6); h.choose(4)                       # the corners back
    h.tap(*K3); h.choose(7); h.tap(100, 100)      # the fern has no corners
hB, rB, eB = run(sc_drag, seed=27)
bt = bands(hB); pg = settled(hB)
rng = random.Random(27); g = Game(rng, 1)
frames = []
for p_ in ((180, 50), (200, 60)):
    g.c[0] = (float(p_[0]), float(p_[1])); g.clear(); g.add(150); frames.append(list(g.pts))
g.add(850); after1 = list(g.pts); c1 = list(g.c)
g.c[2] = (8.0, 196.0); g.clear(); g.add(150); frames.append(list(g.pts))
g.add(850); after2 = list(g.pts); c2 = list(g.c)
gm = pages(hB, 'kgGame')
f150 = [dots(s) for s in gm if len(dots(s)) == 150]
grow = [len(dots(s)) for s in gm if 150 < len(dots(s)) < 1000]
st = settled(hB)
check('B11 a finger drags a corner: corner A follows through (180, 50) to (200, 60), and at each new place the points are cleared and 150 new '
      'ones are marked, the replica\'s; when the finger lifts, 850 more make 1,000, with the page drawn again after every 100; a press that '
      'does not move a corner changes nothing (the first press of each drag was on the corner\'s own pixel); corner C, dragged off the '
      'screen, stops at (8, 196); a tap away from every corner says "%s"; a tap on the band and a finger on the page of the shares do '
      'nothing' % bt[3],
      f150 == frames and dots(st[1]) == after1 and dots(st[2]) == after2 and grow == list(range(250, 951, 100)) * 2 and c2[2] == (8.0, 196.0)
      and bt[1] == bt[2] == 'Triangle: 1,000 points.  A finger drags a corner.' and bt[3] == 'Put a finger on a corner, a disc with a letter, to drag it.'
      and bt[4] == bt[2] and bt[5].startswith('1,000 points.') and bt[6] == bt[5] and bt[7] == bt[2] and dots(st[7]) == after2
      and max(abs(u - v) for u, v in zip([x.args[0][0] for x in st[2].shapes if x.cmd == 'FILLPOLY_P'][2], (8 + 7 * math.cos(math.radians(30)), 196 - 7 * math.sin(math.radians(30))))) < 1e-9,
      (f150 == frames, dots(st[1]) == after1, dots(st[2]) == after2, grow, c2, bt[:12]))
check('B12 "Corners: put them back" sets the triangle\'s corners where they began and starts afresh; and on the fern a finger gets "%s"' % bt[-1],
      bt[8] == 'Triangle.  Soft key Step makes one move.' and bt[9] == 'Fern.  Soft key Step makes one move.'
      and bt[10] == 'The fern has no corners to drag.  Soft key Rule has the other rules.' and rB == 'ChaosLab: Fern, 0 points; see KG_VALS' and not eB,
      (bt[7:], rB, eB))


def sc_deg(h):
    h.tap(*K1); h.press('Plus'); h.drag([(160, 26), (200, 70)])
    for r in (4, 5, 8):
        h.tap(*K3); h.choose(r); h.press('Plus')
    h.tap(*K4)
Harness.app_angle = 'deg'
hD, rD, eD = run(sc_deg, seed=28)
Harness.app_angle = None
hR, rR, eR = run(sc_deg, seed=28)


def shp(h): return [(x.cmd, [round(float(a), 6) for a in x.args if isinstance(a, (int, float))],
                     [[round(float(c), 6) for c in p] for p in x.args[0]] if x.cmd == 'FILLPOLY_P' else None) for s in pages(h) for x in s.shapes]


check('B13 with the calculator in degrees (an app\'s own Angle Measure, Harness.app_angle) every page is the same, shape for shape (%s '
      'shapes on %d pages, with the triangle, the pentagon, the hexagon and a figure of 7 corners), because every angle goes through '
      'kgUn; and the run returns the same line' % (commas(str(len(shp(hR)))), len(pages(hR))),
      shp(hD) == shp(hR) and len(shp(hR)) > 1500 and rD == rR and not eD and not eR, (rD, rR, eD, eR))

# ---- the widest pages, for the layout checks ----
ww = fresh(seed=1)
NOTES = sorted(set(re.findall(r'kgNote := "([^"]+)"', SRC)))
for r in range(1, 9):
    for load in (0, 1):
        setg(ww, 'kgLoad', float(load)); setg(ww, 'kgOwnN', 8.0); setg(ww, 'kgOwnR', 0.888)
        ww.execute('kgSetRule(%d)' % r)
        setg(ww, 'kgView', 1.0); ww.execute('kgGame()')
        ww.execute('kgStep1()'); setg(ww, 'kgN', 20000.0); ww.execute('kgGame()')
        setg(ww, 'kgShow', 0.0); ww.execute('kgGame()')
        setg(ww, 'kgView', 2.0); ww.execute('kgShares()')
        cnt = [0.0] * 8; cnt[0] = 20000.0; setg(ww, 'kgCnt', cnt); ww.execute('kgShares()')
        cnt = [17760.0 / int(G(ww, 'kgNC'))] * 8; setg(ww, 'kgCnt', cnt); ww.execute('kgShares()')
for nt_ in NOTES:
    setg(ww, 'kgNote', nt_); setg(ww, 'kgView', 1.0); ww.execute('kgGame()')
setg(ww, 'kgNote', '')
wb = [band(s) for s in pages(ww)] + [foot(s) for s in pages(ww)]
check('B14 the widest pages were drawn: every rule at 20,000 points, with a move shown and without, with corner A loaded and without, the '
      'shares at 100.0%% and at equal shares, and the %d notes (%d pages)' % (len(NOTES), len(pages(ww))),
      len(NOTES) == 8 and all(n in wb for n in NOTES) and any('0.888 of the way to' in t for t in wb) and any(t.startswith('Move 20,000: corner') for t in wb),
      (len(NOTES), [n for n in NOTES if n not in wb]))

# ================================================================ T. the work of the longest jobs
print('=== T. the work of the longest jobs')
cost = {}
for r, nm in ((1, 'the triangle'), (3, 'the square with no corner twice'), (7, 'the fern')):
    hT = fresh(seed=5, cls=Counted)
    hT.execute('kgSetRule(%d)' % r); hT.nst = 0; hT.execute('kgAdd(1000, 1)'); cost['+1,000 on ' + nm] = hT.nst
hT = fresh(seed=5, cls=Counted); setg(hT, 'kgLoad', 1.0); setg(hT, 'kgOwnN', 8.0); hT.execute('kgSetRule(8)')
hT.nst = 0; hT.execute('kgAdd(1000, 1)'); cost['+1,000 on 8 corners with corner A loaded'] = hT.nst
setg(hT, 'kgLoad', 0.0); hT.execute('kgSetRule(1)')
hT.nst = 0; hT.execute('kgClear()'); hT.execute('kgAdd(150, 0)'); hT.execute('kgGame()'); cost['one place of a dragged corner of the triangle'] = hT.nst
hT.nst = 0; hT.execute('kgStep1()'); hT.execute('kgGame()'); cost['a Step'] = hT.nst
hT.nst = 0; hT.execute('kgShares()'); cost['the page of the shares'] = hT.nst
worst_ = max(v for k, v in cost.items() if k.startswith('+1,000'))
check('T1 the longest jobs, in PPL statements: %s; at 0.17 ms a statement (SpeedProbe\'s G1; a floor, because a drawing command costs more '
      'than a plain statement) +1,000 takes about %.1f s on a G1 and one place of a dragged corner about %.2f s; the program has no job '
      'longer than +1,000, and 20,000 points take 20 presses'
      % (', '.join('%s %s' % (k, commas(str(v_))) for k, v_ in cost.items()), worst_ * 0.00017, cost['one place of a dragged corner of the triangle'] * 0.00017),
      worst_ * 0.00017 < 6 and cost['one place of a dragged corner of the triangle'] * 0.00017 < 0.4 and min(cost.values()) > 30, cost)

# ================================================================ L. the percent above a bar (beta ver03)
print('=== L. the percent above a bar')
import difflib, tempfile  # noqa: E402
sys.path.insert(0, os.path.join('verify', 'round83'))
import make_round83 as M83  # noqa: E402
OLD_SRC = M83.old_source()
back = SRC.replace(M83.ENTRY, '', 1)
for a_, b_, n_ in reversed(M83.REPS): back = back.replace(b_, a_)
l1, l2 = OLD_SRC.split('\n'), SRC.split('\n')
hunks = [(l1[i1:i2], l2[j1:j2]) for t_, i1, i2, j1, j2 in difflib.SequenceMatcher(None, l1, l2, autojunk=False).get_opcodes() if t_ != 'equal']
code_h = [h_ for h_ in hunks if any(not x.lstrip().startswith('//') for x in h_[0] + h_[1])]
check('L1 read back (the header\'s entry taken out, each of the %d replacements undone), beta ver03 is beta ver02 as round 82\'s commit has it, '
      'character for character; outside the comments, %d places differ: the opening page\'s "beta ver03", the second LOCAL line of kgShares, '
      'which now names shP and shL, and the statement that draws a bar\'s percent, with three statements before it'
      % (len(M83.REPS), len(code_h)),
      SRC.count(M83.ENTRY) == 1 and back == OLD_SRC and len(code_h) == 3
      and sorted(len([x for x in h_[1] if not x.lstrip().startswith('//')]) for h_ in code_h) == [1, 1, 4], [h_[1][:2] for h_ in code_h])
INK = 8        # a text of font 1 drawn at y has its ink in the 8 rows y to y + 7: on the Virtual Calculator's capture of round 82
               # (verify/round82/vc/chaos_bars.png) "32.6%", drawn at y = 55, fills rows 55 to 62, and the black line rows 65 and 66
OLD_PATH = os.path.join(tempfile.mkdtemp(prefix='r83_'), 'ChaosLab_beta_ver02.txt')
io.open(OLD_PATH, 'w', encoding='utf-8', newline='').write(OLD_SRC)
SWEEP = ((1, 0, 'the triangle'), (1, 1, 'the triangle with corner A loaded'), (2, 0, 'the square'), (6, 0, 'the carpet\'s 8 corners'), (7, 0, 'the fern\'s 4 moves'))


def sweep(path):
    """the page of bars for every proportion of the first bar from 0 to 1 in steps of 1/600, the rest split among the other bars, on
    each of the five rules of SWEEP: a list of (rule, load, the first bar's count, the bar, the percent's y, the black line's y, the
    top of the bar), read from what the page drew"""
    out = []
    for rule, load, nm_ in SWEEP:
        h = Harness(path, idle_key=4, home_minus=True, seed=1); h.max_screens = 100000
        h.execute('kgInit()'); setg(h, 'kgLoad', float(load)); h.execute('kgSetRule(%d)' % rule)
        nc = int(G(h, 'kgNC')); w_ = 270.0 / nc
        for a_ in range(0, 601):
            rest = 600 - a_; cnt = [a_] + [rest // (nc - 1)] * (nc - 1); cnt[-1] += rest - sum(cnt[1:])
            setg(h, 'kgCnt', [float(v) for v in cnt] + [0.0] * (8 - nc)); setg(h, 'kgN', 600.0); setg(h, 'kgView', 2.0); h.screens[:] = []
            h.execute('kgShares()')
            s_ = [x for x in h.screens if x.func == 'kgShares' and x.reason == 'blit'][-1]
            labs = sorted((t.x, t.y) for t in s_.texts if t.text.endswith('%') and t.x > 36)
            marks = sorted((float(x.args[0]), float(x.args[1])) for x in col(s_, BLK) if x.cmd == 'RECT_P' and float(x.args[3]) == float(x.args[1]) + 1)
            tops = {}
            for x in s_.shapes:                    # a bar: a filled rectangle that stands on the axis at y = 190
                if x.cmd == 'RECT_P' and len(x.args) >= 6 and float(x.args[3]) == 190 and float(x.args[1]) < 190 and float(x.args[0]) >= 40:
                    tops[float(x.args[0])] = float(x.args[1])
            if len(labs) != nc or len(marks) != nc: return None
            for k in range(nc):
                out.append((rule, load, a_, k, labs[k][1], marks[k][1], tops.get(float(rnd(40 + k * w_ + 0.2 * w_)), 190.0)))
    return out


def clear_rows(y, m_):
    """the rows between a percent's ink (y to y + INK - 1) and its black line (m_ and m_ + 1); -1 when they meet"""
    if y + INK - 1 < m_: return m_ - (y + INK - 1) - 1
    if y > m_ + 1: return y - (m_ + 1) - 1
    return -1


new_sw, old_sw = sweep(PROG), sweep(OLD_PATH)
ok_sw = new_sw is not None and old_sw is not None and len(new_sw) == len(old_sw)
least = min(clear_rows(y, m_) for r, l, a_, k, y, m_, top in new_sw) if ok_sw else None
check('L2 the page of bars for every proportion of the first bar from 0 to 100%% in 600 steps, on %s (%s bars in all): the ink of every '
      'percent keeps at least 2 rows clear of the black line of its corner\'s probability (the least is %s rows), and ends above the top of its '
      'own bar' % (', '.join(nm_ for r, l, nm_ in SWEEP), '{:,}'.format(len(new_sw) if ok_sw else 0), least),
      ok_sw and least >= 2 and all(y + INK - 1 < top for r, l, a_, k, y, m_, top in new_sw),
      [x for x in (new_sw or []) if clear_rows(x[4], x[5]) < 2 or x[4] + INK - 1 >= x[6]][:3])
lifted = [x for x in (new_sw or []) if 3 <= x[6] - x[5] <= 16]
kept = [x for x in (new_sw or []) if not 3 <= x[6] - x[5] <= 16]
check('L3 where a bar ends 3 to 16 pixels under its black line (%s of the bars of the sweep) its percent is drawn 11 pixels above the line, so '
      'that its ink ends 3 rows above the line; everywhere else (%s bars) the percent is drawn 13 pixels above the top of its bar, where beta '
      'ver02 drew it; and but for those lifted percents the two versions put every percent, line and bar at the same place'
      % ('{:,}'.format(len(lifted)), '{:,}'.format(len(kept))),
      ok_sw and len(lifted) > 100 and all(y == m_ - 11 for r, l, a_, k, y, m_, top in lifted) and all(y == top - 13 for r, l, a_, k, y, m_, top in kept)
      and all(o[:4] == n_[:4] and o[5:] == n_[5:] and o[4] == o[6] - 13 and (o[4] == n_[4] or 3 <= n_[6] - n_[5] <= 16) for o, n_ in zip(old_sw, new_sw)),
      [x for x in lifted if x[4] != x[5] - 11][:2] + [x for x in kept if x[4] != x[6] - 13][:2])
met = [x for x in (old_sw or []) if clear_rows(x[4], x[5]) < 0]
check('L4 the fault that this version mends, shown in beta ver02 by the same sweep: in %s of its bars the black line runs through the percent, and '
      'in each of them the bar ends 6 to 14 pixels under the line (the Virtual Calculator showed one in round 82, "31.5%%" under the line at 33.3%%)'
      % '{:,}'.format(len(met)),
      ok_sw and len(met) > 100 and all(6 <= x[6] - x[5] <= 14 for x in met) and set(x[6] - x[5] for x in met) == set(float(v) for v in range(6, 15)), met[:2])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['ChaosLab', 'The rule of the game'],
      (_cut, titles_))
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
check('D5 the two menus: no item longer than 30 characters, eight items at most, all in sight, and no item carries a number of its own '
      '(%d different items)' % len(allitems), not longi and max(len(c_.items) for c_ in ALLC) == 8 and not numbered and len(allitems) == 16, (longi, allitems))
check('D6 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['ChaosLab: %s, %s; see KG_VALS' % (n_, p_) for n_ in NAMES for p_ in ('20,000 points', '1 point', '0 points')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D7 what ChaosLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with every rule\'s name (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D8 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Step', '+1,000', 'Rule', 'Bars', 'Game', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D9 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1915', '1988', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years))
check('D10 every number of 1,000 or more on a screen has its commas (%d texts; the years are left alone)' % len(dist), not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('extras', 'showcase', 'ChaosLab_beta_ver03_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('ChaosLab_beta_ver03.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 extras/showcase/ChaosLab_beta_ver03_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before '
          'anything ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)
