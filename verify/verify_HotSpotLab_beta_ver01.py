#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_HotSpotLab_beta_ver01.py -- checks HotSpotLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: crime hot
spots and chance. Seventy-two dots on the map of a made-up city are counted in the 36 squares of a grid; a slider moves dots into three hot
spots; and a second page draws 200 maps with no hot spots and shows how busy their busiest squares are.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help page 4 against verify/round53/source_facts.json.
  A  arithmetic: the dots against an exact replica; the counts of the 36 squares, the busiest square, the empty squares and variance / mean
     against NumPy, for every place of the slider; the slider; the map as drawn, square by square and dot by dot; the 200 maps against an
     exact replica; their page as drawn, bar by bar; and the header's and the help pages' numbers against 400,000 maps drawn with NumPy.
  B  behaviour: every soft key and tap on both pages, the slider by tap and by drag, the menu, the settings with Cancel and refusals, the
     seed, the four help pages, HS_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_HotSpotLab_beta_ver01.py            (about a minute)
    python3 verify/verify_HotSpotLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'HotSpotLab_beta_ver01.txt')
NAME = 'HotSpotLab_beta_ver01'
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
    """an exact number's text as jzF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('jzInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of HotSpotLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('HotSpotLab()'); err = None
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
check('S1 the first line is the pragma; the header names HotSpotLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// HOTSPOTLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go ahead and work on the rest of the programs"' in SRC
      and 'verify_HotSpotLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, jzGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT HotSpotLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of HotSpotLab() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'HotSpotLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only HotSpotLab() and HS_VALS are EXPORTed; the other %d routines begin with jz, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and HotSpotLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['HS_VALS', 'HotSpotLab'] and all(n.startswith('jz') for n in heads if n != 'HotSpotLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'HotSpotLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('hs_vals', 'hotspotlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of HotSpotLab\'s %d routines, %d variables of the file, HS_VALS and HotSpotLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'jzMsg\((.*)\);', SRC)
check('S8 the one message box is a refusal that says nothing was changed; MSGBOX is called only in jzMsg',
      len(msgs) == 1 and 'othing was changed' in msgs[0] and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(jz[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('jz'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'jz' + nm) is None or body(SRC, 'jz' + nm).replace('jz', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Pair', 'Track'] if body(SRC, 'jz' + nm) is None or body(SRC, 'jz' + nm).replace('jz', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the normal numbers and the slider\'s track are ConfoundLab\'s', not diff_, diff_)
bs = FACTS['bachman_schutt_2024']
cite = ['Bachman, R. D., & Schutt, R. K. (2024). The practice of', 'research in criminology and criminal justice (8th ed.). SAGE.']
check('S11 help page 4 gives the textbook as source_facts.json has it (Bachman and Schutt, 2024, 8th ed., SAGE); the header says that the book '
      'was not opened again for this program and that nothing is quoted from it',
      all(s_ in SRC for s_ in cite) and bs['citation'] == 'Bachman, R. D., & Schutt, R. K. (2024). The practice of research in criminology and criminal justice (8th ed.). SAGE.'
      and 'book was not opened again for this program, and nothing is quoted\n//   from it.' in SRC, cite)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0
SHADES = [float(0xFFFFFF), float(0xFFF7C8), float(0xFFD9A0), float(0xFFB070), float(0xFF8070)]


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def IL(h, name): return [int(x) for x in G(h, name)]
def close(a, b, tol=1e-12): return len(a) == len(b) and all(abs(x - y) <= tol * max(1.0, abs(y)) for x, y in zip(a, b))
def shade(n): return SHADES[0 if n == 0 else 1 if n <= 2 else 2 if n <= 4 else 3 if n <= 6 else 4]


def pair(rng):
    while True:
        u = 2 * rng.random() - 1; v = 2 * rng.random() - 1; s = u * u + v * v
        if s < 1 and s > 0: break
    f = (0 - 2 * math.log(s) / s) ** 0.5
    return u * f, v * f


def newdots(rng):
    cx, cy = [0.0] * 3, [0.0] * 3
    for i in range(3):
        cx[i] = 0.15 + 0.7 * rng.random(); cy[i] = 0.15 + 0.7 * rng.random()
    BX, BY, HX, HY = [], [], [], []
    for i in range(1, 73):
        BX.append(rng.random()); BY.append(rng.random()); p = pair(rng); hs = i % 3
        HX.append(max(0, min(0.999, cx[hs] + 0.07 * p[0]))); HY.append(max(0, min(0.999, cy[hs] + 0.07 * p[1])))
    return BX, BY, HX, HY, cx, cy


def counts(BX, BY, HX, HY, nh):
    c = [0] * 36
    for i in range(72):
        x, y = (HX[i], HY[i]) if i < nh else (BX[i], BY[i])
        c[6 * min(5, int(6 * y)) + min(5, int(6 * x))] += 1
    return c


def many(rng):
    mx, sq_ = [], []
    for _ in range(200):
        c = [0] * 36
        for _j in range(72): c[int(36 * rng.random())] += 1
        mx.append(max(c)); sq_.append(sum((v - 2) ** 2 for v in c))
    return mx, sq_


def dots(pg): return sorted((int(s.args[0]) + 1, int(s.args[1]) + 1) for s in pg.shapes if s.cmd == 'RECT_P' and s.args[4] == BLUE and s.args[5] == BLUE and s.args[2] - s.args[0] == 2)


h = fresh(seed=5); rep = _random.Random(); okd = True; inside = True; spread = []
for _ in range(20):
    rep.setstate(h.rng.getstate()); h.execute('jzNewDots()'); BX, BY, HX, HY, cx, cy = newdots(rep)
    okd = okd and close(FL(h, 'jzBX'), BX) and close(FL(h, 'jzBY'), BY) and close(FL(h, 'jzHX'), HX) and close(FL(h, 'jzHY'), HY)
    inside = inside and all(0 <= v < 1 for v in BX + BY) and all(0 <= v <= 0.999 for v in HX + HY) and all(0.15 <= v <= 0.85 for v in cx + cy)
    spread += [HX[i] - cx[(i + 1) % 3] for i in range(72) if 0 < HX[i] < 0.999]
sd_ = float(np.std(spread))
check('A1 jzNewDots leaves the places of an exact replica that uses the same random numbers (20 calls): 72 places by chance, uniform over the '
      'city, and 72 places in the three hot spots, dot i in hot spot 1 + (i mod 3), each kept inside the city; the hot spots\' middles are from '
      '0.15 to 0.85; the steps from a middle have a standard deviation of %.3f (the header: 0.07)' % sd_, okd and inside and 0.064 < sd_ < 0.076, (okd, inside, sd_))

bad = []; vm0 = []
for it in range(12):
    h.execute('jzNewDots()'); BX, BY, HX, HY = FL(h, 'jzBX'), FL(h, 'jzBY'), FL(h, 'jzHX'), FL(h, 'jzHY')
    for nh in range(0, 51):
        setg(h, 'jzNH', float(nh)); h.execute('jzCount()'); c = counts(BX, BY, HX, HY, nh)
        ok = (IL(h, 'jzCt') == c and sum(c) == 72 and int(G(h, 'jzMxC')) == max(c) and int(G(h, 'jzMxI')) == c.index(max(c)) + 1 and int(G(h, 'jzEmp')) == c.count(0)
              and int(G(h, 'jzSS')) == sum((v - 2) ** 2 for v in c) and abs(float(G(h, 'jzSS')) / 70 - float(np.var(c, ddof=1)) / float(np.mean(c))) < 1e-12)
        if not ok: bad.append((it, nh))
        if nh in (0, 50): vm0.append((nh, float(G(h, 'jzSS')) / 70))
check('A2 the counts, for 12 maps and every place of the slider from 0 to 50 dots in hot spots (612 cases): the 36 counts add up to 72; the busiest '
      'square is the first of the squares with the most dots; the empty squares; the sum of (count - 2)^2; and that sum divided by 70 is NumPy\'s '
      'variance (with 35 below the line) divided by NumPy\'s mean.  Over the 12 maps variance / mean was %.2f on average with no dots in hot spots '
      'and %.2f with 50' % (np.mean([v for n_, v in vm0 if n_ == 0]), np.mean([v for n_, v in vm0 if n_ == 50])),
      not bad and np.mean([v for n_, v in vm0 if n_ == 50]) > 2 * np.mean([v for n_, v in vm0 if n_ == 0]), bad[:3])

badv = []
for x_ in range(0, 320):
    h.execute('jzSetV(%d)' % x_)
    if int(G(h, 'jzNH')) != max(0, min(50, rnd0((x_ - 152) / 3))): badv.append(x_)
ends = []
for x_ in (152, 227, 302): h.execute('jzSetV(%d)' % x_); ends.append(int(G(h, 'jzNH')))
check('A3 the slider: a finger at any x from 0 to 319 sets from 0 to 50 dots in hot spots, 3 pixels a dot; its ends and its middle give %s' % ends,
      not badv and ends == [0, 25, 50], (badv[:3], ends))

badm = []
for sd_, nh in ((31, 0), (32, 12), (33, 36), (34, 50), (35, 0)):
    h = fresh(seed=sd_); setg(h, 'jzNH', float(nh)); h.execute('jzCount()'); BX, BY, HX, HY = FL(h, 'jzBX'), FL(h, 'jzBY'), FL(h, 'jzHX'), FL(h, 'jzHY')
    c = counts(BX, BY, HX, HY, nh); h.execute('jzDraw()'); p = h.pages[-1]; t = alltext(p); mi = c.index(max(c))
    cells = {(int(s.args[0]), int(s.args[1])): s.args[5] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == GRAY_ and s.args[2] - s.args[0] == 24 and s.args[3] - s.args[1] == 24}
    reds = sorted([int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == RED_)
    want_d = sorted((max(6, min(146, 4 + int(144 * (HX[i] if i < nh else BX[i])))), max(36, min(176, 34 + int(144 * (HY[i] if i < nh else BY[i]))))) for i in range(72))
    incell = [0] * 36
    for x, y in dots(p): incell[6 * ((y - 34) // 24) + (x - 4) // 24] += 1
    keyc = [s.args[5] for s in sorted((s for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 12 and s.args[3] - s.args[1] == 12), key=lambda s: s.args[0])]
    knob = [int(s.args[0]) + 3 for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and s.args[2] - s.args[0] == 6]
    want_t = ['Mean: 2.0 dots a square', 'Busiest square: %d dots' % max(c), 'Empty squares: %d of 36' % c.count(0), 'Variance / mean: ' + fx(Fr(sum((v - 2) ** 2 for v in c), 70), 2),
              'Dots in hot spots: %d of 72' % nh, 'Every dot fell by chance alone: there is no hot spot.' if nh == 0 else 'Three hot spots hold %d of the 72 dots.' % nh,
              'The red square is the busiest one.', '0', '1-2', '3-4', '5-6', '7+']
    ok = (len(cells) == 36 and all(cells[(4 + 24 * (i % 6), 34 + 24 * (i // 6))] == shade(c[i]) for i in range(36)) and dots(p) == want_d and incell == c
          and reds == [[4 + 24 * (mi % 6), 34 + 24 * (mi // 6), 28 + 24 * (mi % 6), 58 + 24 * (mi // 6)], [5 + 24 * (mi % 6), 35 + 24 * (mi // 6), 27 + 24 * (mi % 6), 57 + 24 * (mi // 6)]]
          and keyc == SHADES and knob == [152 + 3 * nh] and all(w_ in t for w_ in want_t))
    if not ok: badm.append((sd_, nh, [w_ for w_ in want_t if w_ not in t], len(cells), reds, keyc == SHADES, incell == c))
check('A4 the map as drawn, for five cases: 36 squares of 24 pixels, each in the colour of its count (white for none, then yellow for 1 or 2, '
      'and darker for 3 or 4, 5 or 6, and 7 or more); a red edge, two pixels wide, on the busiest square; 72 dots, each at the pixel of its place, '
      'and the dots that are drawn inside each square are as many as that square\'s count; the key\'s five colours; the knob; and the lines of numbers',
      not badm, badm[:1])

h = fresh(seed=41); rep = _random.Random(); okm = True; pool = []
for _ in range(20):
    rep.setstate(h.rng.getstate()); h.execute('jzMany()'); mx, sq_ = many(rep); okm = okm and IL(h, 'jzMx') == mx and IL(h, 'jzSq') == sq_ and int(G(h, 'jzNS')) == 200; pool += mx
rg = np.random.default_rng(1); big = rg.multinomial(72, [1 / 36] * 36, size=400000); bmx = big.max(axis=1); bvm = ((big - 2) ** 2).sum(axis=1) / 70
ge = {k: float((bmx >= k).mean()) for k in range(3, 12)}
obs = [sum(1 for v in pool if v <= 4)] + [pool.count(k) for k in (5, 6, 7)] + [sum(1 for v in pool if v >= 8)]
ex = [float((bmx <= 4).mean())] + [float((bmx == k).mean()) for k in (5, 6, 7)] + [float((bmx >= 8).mean())]
pv = float(SS.chisquare(obs, [e_ * len(pool) for e_ in ex]).pvalue)
check('A5 the 200 maps: jzMany leaves the busiest counts and the sums of squares of an exact replica that uses the same random numbers (20 calls); '
      'the 4,000 busiest counts fit the chances that 400,000 maps drawn with NumPy give (chi-square p = %.3f)' % pv, okm and pv > 0.001, (okm, pv, obs))
check('A6 the numbers of the header and of help page 1, from those 400,000 maps: the busiest square has 6 dots or more in %.1f%% of maps ("nearly '
      'half"; the header: 44.6%%), 7 or more in %.1f%% (13.4%%), 8 or more in %.1f%% (3.1%%), 9 or more in %.1f%% (0.6%%); and variance / mean is '
      '%.4f on average (the header: exactly 1 in expectation, because the sum of (count - 2)^2 has the expected value 72 x 35 / 36 = 70)'
      % (100 * ge[6], 100 * ge[7], 100 * ge[8], 100 * ge[9], float(bvm.mean())),
      abs(ge[6] - 0.446) < 0.004 and abs(ge[7] - 0.134) < 0.003 and abs(ge[8] - 0.031) < 0.002 and abs(ge[9] - 0.006) < 0.001 and abs(float(bvm.mean()) - 1) < 0.003
      and Fr(72 * 35, 36) == 70 and 'three times the mean, in nearly half of all maps.' in SRC
      and 'square had 6 dots or more in 44.6% of the maps, 7 or more in 13.4%,' in SRC and '8 or more in 3.1%, and 9 or more in 0.6%.' in SRC, ge)

badh = []
for sd_, nh in ((51, 0), (52, 40), (53, 20)):
    h = fresh(seed=sd_); setg(h, 'jzNH', float(nh)); h.execute('jzCount()'); h.execute('jzMany()'); mx, sq_ = IL(h, 'jzMx'), IL(h, 'jzSq'); mc, ss = int(G(h, 'jzMxC')), int(G(h, 'jzSS'))
    h.execute('jzManyDraw()'); p = h.pages[-1]; t = alltext(p)
    bins = [sum(1 for v in mx if max(1, min(10, v - 2)) == b) for b in range(1, 11)]; top = max(bins); mine = max(1, min(10, mc - 2))
    bars = sorted([int(a) for a in s.args[:4]] + [s.args[4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] in (BLUE, RED_))
    want_b = sorted([22 + 28 * b, 148 - max(1, rnd0(96 * bins[b] / top)), 44 + 28 * b, 148, RED_ if b + 1 == mine else BLUE] for b in range(10) if bins[b] > 0)
    if bins[mine - 1] == 0: want_b = sorted(want_b + [[22 + 28 * (mine - 1), 146, 44 + 28 * (mine - 1), 148, RED_]])
    n1 = sum(1 for v in mx if v >= mc); n2 = sum(1 for v in sq_ if v >= ss)
    want_t = ['Your map\'s busiest square has %d dots (the red bar).' % mc, 'Chance alone reached %d or more in %d of 200 maps.' % (mc, n1),
              'Variance / mean: yours %s.  As high by chance: %d of 200.' % (fx(Fr(ss, 70), 2), n2), 'Fewer than 10 of 200 (5%) is a sign of real hot spots.',
              '12+'] + [str(k) for k in range(3, 12)] + [str(b_) for b_ in bins if b_ > 0]
    ok = bars == want_b and all(w_ in t for w_ in want_t) and sum(bins) == 200 and int(h.execute('jzAsHigh(1, %d)' % mc)) == n1 and int(h.execute('jzAsHigh(2, %d)' % ss)) == n2
    if not ok: badh.append((sd_, nh, bars[:3], want_b[:3], [w_ for w_ in want_t if w_ not in t]))
check('A7 the page of the 200 maps as drawn, for three cases: one bar for each number of dots in the busiest square from 3 to 11 and one for 12 or '
      'more, its height its count against the tallest bar (96 pixels), its count above it; the bar where this map stands in red, also when no map '
      'of the 200 is there; how many of the 200 maps were as high as this map on the busiest square and on variance / mean; and the four lines',
      not badh, badh[:1])

# ================================================================ B. behaviour
print('=== B. behaviour')
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K4), h.tap(70, 100), h.tap(200, 60), h.tap(100, 190), h.tap(200, 128)), seed=4)
dr = pages(h, 'jzDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the map with no dots in hot spots; New draws seventy-two new dots with a note; the two empty soft keys, a tap '
      'on the map, on the numbers, on the lines under the map and on the slider\'s label do nothing',
      'Dots in hot spots: 0 of 72' in allt[0] and 'Every dot fell by chance alone: there is no hot spot.' in allt[0] and any('Seventy-two new dots.' in t for t in allt)
      and int(G(h, 'jzNH')) == 0 and int(G(h, 'jzNS')) == 0 and bool(pages(h, 'jzWelcome')) and not err, (err, allt[-1][-3:]))
h0, r0_, e0 = run(None, seed=4); b0 = FL(h0, 'jzBX') + FL(h0, 'jzHY'); gs = []
h, res_, err = run(lambda h: (h.tap(302, 144), h.tap(*K6), h.choose(6)), seed=4); gs.append(int(G(h, 'jzNH')))
h, res_, err = run(lambda h: (h.drag([(152, 144), (200, 144), (260, 144)]), h.tap(*K6), h.choose(6)), seed=4); gs.append(int(G(h, 'jzNH'))); nfr = len(pages(h, 'jzDraw'))
same = FL(h, 'jzBX') + FL(h, 'jzHY') == b0; lines_ = [t for p in pages(h, 'jzDraw') for t in alltext(p) if t.startswith('Three hot spots hold')]
check('B2 the slider: a tap at its right end puts 50 dots in hot spots; a drag leaves 36, with a new frame for each place of the finger (%d frames) '
      'and the same random numbers, so the same dots move into the hot spots (%s); the line under the map says "Three hot spots hold 36 of the 72 dots."'
      % (nfr, gs), gs == [50, 36] and nfr >= 4 and same and lines_[-1] == 'Three hot spots hold 36 of the 72 dots.' and res_.startswith('HotSpotLab: busiest square ') and not err, (gs, nfr, err))
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K2), h.tap(*K4), h.tap(160, 100), h.tap(250, 144), h.tap(*K3), h.tap(*K3), h.tap(*K6), h.choose(6)), seed=4)
m1 = IL(h, 'jzMx'); md1 = len(pages(h, 'jzManyDraw'))
h2, res2, err2 = run(lambda h: (h.tap(*K3), h.tap(*K1), h.press('Esc'), h.tap(*K6), h.choose(6)), seed=4); m2 = IL(h2, 'jzMx')
mt = [alltext(p) for p in pages(h2, 'jzManyDraw')]
check('B3 Many draws the 200 maps and opens their page, where the two empty soft keys, a tap on the bars and a tap where the map\'s slider would '
      'be do nothing; Map goes back, and Many again shows the same 200 maps (they are drawn once); Again draws 200 new maps with a note; the Esc '
      'key goes from the 200 maps to the map', len(m1) == 200 and md1 >= 6 and int(G(h, 'jzNH')) == 0 and m2 != m1 and len(m2) == 200
      and any('Two hundred new maps with no hot spots.' in t for t in mt) and int(G(h2, 'jzPg')) == 1 and not err and not err2, (md1, err, err2))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(3), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(1),
                              h.press('Enter'), h.choose(5), h.press('Esc'), h.press('Enter'), h.choose(6)), seed=4)
check('B4 the menu: Esc closes it; Many maps (2); The map (3); Many maps again; New dots (1) goes back to the map with its note; Help (5) and '
      'Esc; Quit (6) ends the program with its line (%s)' % res_, len(pages(h, 'jzManyDraw')) >= 2 and any('Seventy-two new dots.' in alltext(p) for p in pages(h, 'jzDraw'))
      and int(G(h, 'jzPg')) == 1 and res_ == 'HotSpotLab: busiest square %d dots, variance / mean %s; see HS_VALS' % (int(G(h, 'jzMxC')), fx(Fr(int(G(h, 'jzSS')), 70), 2))
      and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.answer(CANCEL), h.press('Enter'), h.choose(4), h.answer([-1]), h.press('Enter'), h.choose(4), h.answer([0.5]),
                              h.press('Enter'), h.choose(4), h.answer([10000])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
check('B5 Settings: Cancel changes nothing; a seed of -1, 0.5 and 10,000 is refused, and the dots stay', mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] * 3
      and int(G(h, 'jzSeed')) == 0 and FL(h, 'jzBX') + FL(h, 'jzHY') == b0 and not err, (mb, err))


def seeded(h):
    h.tap(*K3); h.press('Enter'); h.choose(4); h.answer([42]); h.tap(*K3); h.tap(*K6); h.choose(6)


h1, r1_, e1 = run(seeded, seed=1); h2, r2_, e2 = run(seeded, seed=2); h3, r3_, e3 = run(lambda h: (h.tap(*K3), h.tap(*K6), h.choose(6)), seed=1)
check('B6 the same seed (42) gives the same dots and the same 200 maps on two runs whose own seeds differ, with a note on the map, and the 200 maps '
      'that were drawn before the seed are forgotten; with no seed they differ', FL(h1, 'jzBX') == FL(h2, 'jzBX') and IL(h1, 'jzMx') == IL(h2, 'jzMx')
      and IL(h1, 'jzMx') != IL(h3, 'jzMx') and r1_ == r2_ and any('New dots with the new seed.' in alltext(p) for p in pages(h1, 'jzDraw')) and not e1 and not e2, (r1_, r2_))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'jzPgEnd' for t in alltext(p) if t.startswith('HotSpotLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'jzDraw')) >= 2
    hp_titles = t_
check('B7 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(272, 144), h.tap(*K6), h.choose(6)), seed=6); tv = [float(x) for x in G(h, 'HS_VALS')]
h2, res2, err2 = run(lambda h: (h.tap(272, 144), h.tap(*K3), h.tap(*K6), h.choose(6)), seed=6); tv2 = [float(x) for x in G(h2, 'HS_VALS')]
mc, ss = int(G(h2, 'jzMxC')), int(G(h2, 'jzSS')); mx, sq_ = IL(h2, 'jzMx'), IL(h2, 'jzSq')
check('B8 HS_VALS holds the dots in hot spots, the dots in the busiest square, the empty squares, variance / mean, and -1 twice before the 200 maps '
      'were drawn (%s); after them, how many of the 200 were as high on each number (%s); the program returns "%s"' % (tv, tv2, res2),
      tv == [40.0, float(mc), float(G(h, 'jzEmp')), round(ss / 70, 2), -1.0, -1.0]
      and tv2 == [40.0, float(mc), float(G(h2, 'jzEmp')), round(ss / 70, 2), float(sum(1 for v in mx if v >= mc)), float(sum(1 for v in sq_ if v >= ss))]
      and res2 == 'HotSpotLab: busiest square %d dots, variance / mean %s; see HS_VALS' % (mc, fx(Fr(ss, 70), 2)), (tv, tv2, res2))

# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1); hw.execute('jzMany()')
setg(hw, 'jzNH', 50.0); hw.execute('jzCount()'); hw.execute('jzDraw()')
setg(hw, 'jzMxC', 72.0); setg(hw, 'jzEmp', 35.0); setg(hw, 'jzSS', 5040.0)
for nt_ in ('', 'The seed could not be set, so the dots are new ones.', 'Seventy-two new dots.'):
    setg(hw, 'jzNote', nt_); hw.execute('jzDraw()')
setg(hw, 'jzMx', [72.0] * 200); setg(hw, 'jzSq', [5040.0] * 200)
for nt_ in ('', 'Two hundred new maps with no hot spots.'):
    setg(hw, 'jzNote', nt_); hw.execute('jzManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B9 the pages at their widest numbers were drawn (72 dots in one square, variance / mean 72.00, 200 of 200 maps): %d texts' % len(wide_txt),
      'Busiest square: 72 dots' in wide_txt and 'Variance / mean: 72.00' in wide_txt and 'Chance alone reached 72 or more in 200 of 200 maps.' in wide_txt
      and 'Variance / mean: yours 72.00.  As high by chance: 200 of 200.' in wide_txt and '200' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['HotSpotLab'], (_cut, titles_))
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
    t_ = mm.strip('"').replace('" + jzMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source, the most lines %d; and the %d '
      'different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('jz' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['HotSpotLab: %s; points: you %s, the rule %s; see HS_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['HotSpotLab: no plot guessed; see HS_VALS'] + ['HotSpotLab: %s; %s points; average miss %s; see HS_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['HotSpotLab: busiest square %d dots, variance / mean %s; see HS_VALS' % (a_, b_) for a_ in (2, 9, 72) for b_ in ('0.00', '9.99', '72.00')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what HotSpotLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest numbers (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['New', 'Many', 'Help', 'Menu', 'Again', 'Map']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'HotSpotLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('HotSpotLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/HotSpotLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



