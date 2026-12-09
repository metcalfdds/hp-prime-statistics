#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_GraphLab_beta_ver01.py -- checks GraphLab beta ver01 (5 Dec 2026, round 54), a candidate for the research methods part: honest graphs
and misleading graphs. Two bars for two numbers while a finger moves the place where the axis starts; and two pictures for two numbers, scaled
by their height or by their area; with the lie factor of each.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help page 3 against verify/round54/source_facts_GraphLab.json.
  A  arithmetic: the three sliders for every pixel, with the rule that keeps the axis below both numbers; the lie factor of the bars and of
     the pictures, exactly, for every setting; the numbers of the help pages and of the opening page; and both pages as drawn (each bar's
     height, each house's size, each sentence).
  B  behaviour: every soft key and tap on both pages, the sliders by tap and by drag, the menu, the three help pages, GR_VALS and the
     returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_GraphLab_beta_ver01.py            (under a minute)
    python3 verify/verify_GraphLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'GraphLab_beta_ver01.txt')
NAME = 'GraphLab_beta_ver01'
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
    """an exact number's text as vzF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('vzInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of GraphLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('GraphLab()'); err = None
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
check('S1 the first line is the pragma; the header names GraphLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// GRAPHLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go\n//   ahead and work on the rest of the programs"' in SRC
      and 'verify_GraphLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, vzGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT GraphLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of GraphLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 the program has no INPUT form: nothing is typed', len(forms) == 0 and 'INPUT(' not in SRC, forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'GraphLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only GraphLab() and GR_VALS are EXPORTed; the other %d routines begin with vz, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and GraphLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['GR_VALS', 'GraphLab'] and all(n.startswith('vz') for n in heads if n != 'GraphLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'GraphLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('gr_vals', 'graphlab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of GraphLab\'s %d routines, %d variables of the file, GR_VALS and GraphLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'vzMsg\((.*)\);', SRC)
check('S8 the program shows no message box: MSGBOX is called only in vzMsg, the helper, which nothing calls',
      len(msgs) == 0 and SRC.count('MSGBOX(') == 1 and SRC.count('vzMsg(') == 1, msgs)
called = set(re.findall(r'\b(vz[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('vz'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')
cosrc = io.open(os.path.join('programs', 'ConfoundLab_beta_ver01.txt'), encoding='utf-8').read()


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'vz' + nm) is None or body(SRC, 'vz' + nm).replace('vz', 'fj') != body(flsrc, 'fj' + nm)]
diff_ += [nm for nm in ['Track'] if body(SRC, 'vz' + nm) is None or body(SRC, 'vz' + nm).replace('vz', 'zf') != body(cosrc, 'zf' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix, and the slider\'s track is ConfoundLab\'s', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round54', 'source_facts_GraphLab.json'), encoding='utf-8'))
tu, hu = FACTS['tufte_1983'], FACTS['huff_1954']
cite = ['Tufte, E. R. (1983). The visual display of quantitative', 'information. Graphics Press.', 'Huff, D. (1954). How to lie with statistics. Norton.',
        'Edward Tufte (1983) gave the exaggeration of a graph a', 'number, the lie factor: the size of the change that the', 'graph shows, divided by the size of the change in the',
        'numbers.  An honest graph has a lie factor of 1.']
check('S11 help page 3 gives Tufte (1983) and Huff (1954) as source_facts_GraphLab.json has them, and defines the lie factor as the record of what '
      'was read does: the size of the effect shown in the graphic divided by the size of the effect in the data; the header says where each was '
      'read and that neither book was read', all(s_ in SRC for s_ in cite) and 'shown in a graphic divided by the size of that effect in the data' in tu['lie_factor']
      and tu['citation'].startswith('Tufte, E. R. (1983).') and hu['citation'] == 'Huff, D. (1954). How to lie with statistics. Norton.'
      and SRC.count('the book was not read') + SRC.count('the book was\n//   not read') >= 2, [s_ for s_ in cite if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_, WHT_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0, float(0xFFFFFF)


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def chg(v, a, b): return '%s%% %s' % (fx(v, 1), a) if v > 0 else '%s%% %s' % (fx(-v, 1), b) if v < 0 else 'the same'
def lie(v2, ax): return Fr(0) if v2 == 1000 else Fr(v2 - 1000, 1000 - ax) / Fr(v2 - 1000, 1000)
def side(r, mode): return rnd0(24 * r / 10) if mode == 1 else rnd0(24 * (r / 10) ** 0.5)
def lie2(r, mode): return Fr(0) if r == 10 else (Fr(r, 10) + 1 if mode == 1 else Fr(1))
def I(h, n): return int(G(h, n))


h = fresh(); badv = []
for x_ in range(0, 320):
    for v2x in (152, 190, 302):
        h.execute('vzSetV(1, %d)' % v2x); h.execute('vzSetV(2, %d)' % x_); h.execute('vzSetV(3, %d)' % x_)
        v2 = 800 + 10 * max(0, min(60, rnd0((v2x - 152) / 2.5))); ax = min(20 * max(0, min(49, rnd0((x_ - 152) * 49 / 150))), min(1000, v2) - 20)
        if (I(h, 'vzV2'), I(h, 'vzAx'), I(h, 'vzR')) != (v2, ax, 10 + max(0, min(20, rnd0((x_ - 152) / 7.5)))): badv.append((x_, v2x))
h.execute('vzSetV(1, 302)'); h.execute('vzSetV(2, 302)'); a1 = I(h, 'vzAx'); h.execute('vzSetV(1, 152)'); a2 = I(h, 'vzAx'); h.execute('vzSetV(1, 302)'); a3 = I(h, 'vzAx')
check('A1 the three sliders: a finger at any x from 0 to 319 sets this year\'s number from 800 to 1,400 in steps of 10, the axis\'s start from 0 to '
      '980 in steps of 20, and the pictures\' multiple from 1.0 to 3.0 in steps of 0.1; the axis never starts higher than 20 below the smaller of '
      'the two numbers: with the axis at %d, a drag of this year\'s number down to 800 pulls the axis down to %d, and it stays at %d when the '
      'number rises again' % (a1, a2, a3), not badv and (a1, a2, a3) == (980, 780, 780), (badv[:3], a1, a2, a3))

badl = []
for v2 in range(800, 1401, 10):
    for ax in range(0, min(1000, v2) - 19, 20):
        setg(h, 'vzV2', float(v2)); setg(h, 'vzAx', float(ax)); want = lie(v2, ax)
        if abs(float(h.execute('vzLie()')) - float(want)) > 1e-9 or (v2 != 1000 and want != Fr(1000, 1000 - ax)): badl.append((v2, ax))
for r in range(10, 31):
    for mode in (1, 2):
        setg(h, 'vzR', float(r)); setg(h, 'vzMode', float(mode))
        if abs(float(h.execute('vzLie2()')) - float(lie2(r, mode))) > 1e-9 or I(h, 'vzR') != r or int(h.execute('vzSide()')) != side(r, mode): badl.append((r, mode))
        if r > 10 and mode == 1 and lie2(r, 1) != (Fr(r, 10) ** 2 - 1) / (Fr(r, 10) - 1): badl.append(('id', r))
check('A2 the lie factor, exactly, for every setting: the bars\' change divided by the numbers\' change is 1,000 / (1,000 - the axis\'s start), '
      'whatever this year\'s number is, and 1 when the axis starts at 0; for pictures scaled by height it is the multiple plus 1, and for pictures '
      'scaled by area it is 1; 0 stands for "no change to exaggerate"', not badl and lie(1050, 0) == 1 and lie(1050, 980) == 50 and lie(900, 500) == 2 and lie2(20, 1) == 3, badl[:3])
check('A3 the numbers of the opening page and of the help pages: with 1,050 this year and the axis at 980 the bars are 20 and 70 units, so this '
      'year\'s bar is %s%% taller where the number is 5%% more ("a rise of 5%% looks like a rise of 250%%"); with the axis at 900 the bars are 100 '
      'and 150, 50%% taller; a picture twice as tall covers 4 times the area; and scaled by area it is %.2f times as tall'
      % (fx(Fr(100 * 50, 20), 0), 2 ** 0.5), Fr(100 * (70 - 20), 20) == 250 and Fr(100 * (150 - 100), 100) == 50 and round(2 ** 0.5, 2) == 1.41
      and all(s_ in SRC for s_ in ['of 5% looks like a rise of 250%.', 'bars are 100 and 150 units tall, and this year\'s bar is 50%', '4 times the area, and the eye sees 4 times as much.',
                                   '1.41 times as tall, and it looks about twice as big, which']))

badd = []
for v2, ax, note in ((1050, 0, ''), (1050, 980, ''), (1000, 500, ''), (800, 780, ''), (1400, 0, ''), (900, 400, 'The axis starts as high as this page allows.')):
    setg(h, 'vzV2', float(v2)); setg(h, 'vzAx', float(ax)); setg(h, 'vzNote', note); h.execute('vzDraw()'); p = h.pages[-1]; t = alltext(p)
    top = max(1000, v2) - ax; h1, h2 = rnd0(80 * (1000 - ax) / top), rnd0(80 * (v2 - ax) / top)
    bars = sorted([int(a) for a in s.args[:4]] + [s.args[4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 40)
    knobs = sorted((int(s.args[1]) + 5, int(s.args[0]) + 3) for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == GRN_ and s.args[2] - s.args[0] == 6 and s.args[3] - s.args[1] == 12)
    want_t = ['This year: ' + fx(Fr(v2), 0), 'The axis starts at: ' + fx(Fr(ax), 0), fx(Fr(max(1000, v2)), 0), fx(Fr(ax), 0), '1,000',
              'The numbers: this year is %s.' % chg(Fr(v2 - 1000, 10), 'more', 'less'), 'The bars: this year\'s bar is %s.' % chg(Fr(100 * (v2 - 1000), 1000 - ax), 'taller', 'shorter'),
              'The two numbers are equal, and so are the two bars.' if v2 == 1000 else 'Lie factor: %s (the bars\' change / the numbers\' change).' % fx(lie(v2, ax), 1),
              note or ('The axis starts at 0, so the bars tell the truth.' if ax == 0 else 'The axis does not start at 0, so the bars exaggerate.')]
    ok = (bars == sorted([[64, 120 - h1, 104, 120, GRAY_], [136, 120 - h2, 176, 120, BLUE]]) and max(h1, h2) == 80 and min(h1, h2) >= 1
          and knobs == [(132, rnd0(152 + 2.5 * (v2 - 800) / 10)), (150, rnd0(152 + 150 * ax / 980))] and all(w_ in t for w_ in want_t))
    if not ok: badd.append((v2, ax, [w_ for w_ in want_t if w_ not in t], bars, knobs))
check('A4 the page of the bars as drawn, for six settings: the two bars, whose heights are the numbers less the axis\'s start, the taller one 80 '
      'pixels and the shorter one at least 1; the numbers at the two ends of the axis; the two knobs; the change of the numbers and the change '
      'of the bars in words ("5.0% more", "250.0% taller", "20.0% less", "the same"); the lie factor, or, with two equal numbers, the sentence '
      'that says so; and the last line, which says whether the bars tell the truth', not badd, badd[:1])

badp = []
for r, mode in ((20, 1), (20, 2), (10, 1), (30, 1), (30, 2), (15, 2)):
    setg(h, 'vzR', float(r)); setg(h, 'vzMode', float(mode)); setg(h, 'vzNote', ''); h.execute('vzPicDraw()'); p = h.pages[-1]; t = alltext(p); s_ = side(r, mode)
    bodies = sorted([int(a) for a in sh.args[:4]] + [sh.args[4]] for sh in p.shapes if sh.cmd == 'RECT_P' and sh.args[4] in (GRAY_, BLUE) and sh.args[4] == sh.args[5] and sh.args[3] == 150 and sh.args[2] - sh.args[0] > 8)
    roofs = [sh for sh in p.shapes if sh.cmd == 'FILLPOLY_P']
    knob = [int(sh.args[0]) + 3 for sh in p.shapes if sh.cmd == 'RECT_P' and sh.args[4] == GRN_ and sh.args[2] - sh.args[0] == 6 and sh.args[3] - sh.args[1] == 12]
    area = Fr(s_, 24) ** 2
    want_t = ['The pictures are scaled by their height.' if mode == 1 else 'The pictures are scaled by their area.', 'This year: %s times' % fx(Fr(r, 10), 1),
              'Its picture is %s times' % fx(Fr(s_, 24), 2), fx(area, 2) + ' times the area.', 'The number: this year is %s.' % chg(Fr(10 * (r - 10)), 'more', 'less'),
              'The picture: its area is %s.' % chg(100 * (Fr(r, 10) ** 2 - 1) if mode == 1 else Fr(10 * (r - 10)), 'more', 'less'),
              'The two numbers are equal, and so are the two pictures.' if r == 10 else 'Lie factor: %s (the area\'s change / the number\'s change).' % fx(lie2(r, mode), 1),
              'The eye judges a picture by its area, not by its height.']
    ok = (bodies == sorted([[14, 126, 38, 150, GRAY_], [60, 150 - s_, 60 + s_, 150, BLUE]]) and len(roofs) == 2 and knob == [rnd0(152 + 7.5 * (r - 10))]
          and all(w_ in t for w_ in want_t) and 60 + s_ + 2 <= 149 and 150 - s_ - s_ // 2 >= 35 and (mode == 1 or abs(float(area) - r / 10) < 0.09 * r / 10))
    if not ok: badp.append((r, mode, s_, [w_ for w_ in want_t if w_ not in t], bodies, knob))
check('A5 the page of the pictures as drawn, for six settings: last year\'s house, 24 pixels each way, and this year\'s, whose side is the multiple '
      'times 24 when scaled by height and the square root of the multiple times 24 when scaled by area, each with its roof, both inside the '
      'frame; the house\'s height and area as the page gives them, worked out from its pixels (scaled by area, the area is within 9%% of the '
      'multiple, the rest being whole pixels); the knob; and the four lines', not badp, badp[:1])

# ================================================================ B. behaviour
print('=== B. behaviour')
QUIT = lambda h: (h.tap(*K6), h.choose(5))
h, res_, err = run(lambda h: (h.tap(*K4), h.tap(100, 80), h.tap(250, 60), h.tap(100, 170), h.tap(60, 132), h.tap(60, 150)) + QUIT(h), seed=1)
dr = pages(h, 'vzDraw'); allt = [alltext(p) for p in dr]
check('B1 the opening page, then the bars with 1,050 this year and the axis from 0: "5.0%% more", "5.0%% taller", a lie factor of 1.0, and "the bars '
      'tell the truth"; the empty soft key and taps on the bars, on the numbers, on the lines and on the two sliders\' labels do nothing (%s)' % res_,
      all(w_ in allt[0] for w_ in ['The numbers: this year is 5.0% more.', 'The bars: this year\'s bar is 5.0% taller.', 'Lie factor: 1.0 (the bars\' change / the numbers\' change).',
                                   'The axis starts at 0, so the bars tell the truth.']) and (I(h, 'vzV2'), I(h, 'vzAx')) == (1050, 0) and bool(pages(h, 'vzWelcome'))
      and res_ == 'GraphLab: axis from 0, lie factor 1.0; pictures, lie factor 3.0; see GR_VALS' and not err, (res_, err))
gs = []
h, res_, err = run(lambda h: (h.tap(302, 150),) + QUIT(h), seed=1); gs.append((I(h, 'vzV2'), I(h, 'vzAx'))); t1 = alltext(pages(h, 'vzDraw')[1])
h, res_, err = run(lambda h: (h.drag([(215, 132), (180, 132), (152, 132)]), h.drag([(152, 150), (250, 150), (302, 150)])) + QUIT(h), seed=1); gs.append((I(h, 'vzV2'), I(h, 'vzAx')))
nfr = len(pages(h, 'vzDraw'))
h, res_, err = run(lambda h: (h.tap(*K2), h.tap(*K1)) + QUIT(h), seed=1); t2 = [alltext(p) for p in pages(h, 'vzDraw')]
check('B2 the bars\' sliders and soft keys: a tap at the right end of the second slider starts the axis at 980, and the page says "250.0%% taller" '
      'and a lie factor of 50.0; a drag of the first slider to its left end and of the second to its right end leaves 800 and 780, with a new '
      'frame for each place of the finger (%d frames); Worst starts the axis as high as the page allows, with a note, and Honest puts it back '
      'at 0, with a note (%s)' % (nfr, gs), gs == [(1050, 980), (800, 780)] and 'The bars: this year\'s bar is 250.0% taller.' in t1
      and 'Lie factor: 50.0 (the bars\' change / the numbers\' change).' in t1 and nfr >= 6 and 'The axis starts as high as this page allows.' in t2[1]
      and 'The axis starts at: 980' in t2[1] and 'The axis starts at 0 again.' in t2[2] and I(h, 'vzAx') == 0 and not err, (gs, nfr, err))
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K4), h.tap(80, 100), h.tap(250, 132), h.tap(*K2), h.tap(302, 150), h.tap(*K1), h.drag([(302, 150), (260, 150), (190, 150)]), h.tap(*K3),
                              h.tap(*K3), h.press('Esc')) + QUIT(h), seed=1)
pt = [alltext(p) for p in pages(h, 'vzPicDraw')]
check('B3 Picture opens the page of the pictures, scaled by height, with twice as many: "4.00 times the area" and a lie factor of 3.0; the empty '
      'soft key and taps on the picture and on the slider\'s label do nothing; Area: "1.42 times as tall" for a house of 34 pixels, and a lie '
      'factor of 1.0; a tap at the slider\'s right end: 3.0 times; Height: a lie factor of 4.0; a drag leaves 1.5 times, with a new frame for '
      'each place of the finger; Bars goes back, Picture comes again, and the Esc key goes back to the bars (%d pages)' % len(pt),
      '4.00 times the area.' in pt[0] and 'Lie factor: 3.0 (the area\'s change / the number\'s change).' in pt[0] and any('Its picture is 1.42 times' in t and 'Lie factor: 1.0 (the area\'s change / the number\'s change).' in t for t in pt)
      and any('This year: 3.0 times' in t and 'Lie factor: 4.0 (the area\'s change / the number\'s change).' in t for t in pt) and (I(h, 'vzR'), I(h, 'vzMode'), I(h, 'vzPg')) == (15, 1, 1)
      and len(pt) >= 9 and not err, (err, len(pt), pt[-1][-4:]))
h, res_, err = run(lambda h: (h.tap(302, 150), h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.tap(*K2), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(4), h.press('Esc'),
                              h.press('Enter'), h.choose(3), h.press('Enter'), h.choose(5)), seed=1)
check('B4 the menu: Esc closes it; The pictures (2); The bars (1); Help (4) and Esc; Back to the start (3) puts every setting back with a note; '
      'Quit (5) ends the program with its line (%s)' % res_, bool(pages(h, 'vzPicDraw')) and any('The numbers and the axis are as at the start.' in alltext(p) for p in pages(h, 'vzDraw'))
      and (I(h, 'vzV2'), I(h, 'vzAx'), I(h, 'vzR'), I(h, 'vzMode')) == (1050, 0, 20, 1) and res_ == 'GraphLab: axis from 0, lie factor 1.0; pictures, lie factor 3.0; see GR_VALS' and not err, (res_, err))
okh, hp_titles = True, []
for stop in range(1, 4):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 3 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'vzPgEnd' for t in alltext(p) if t.startswith('GraphLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'vzDraw')) >= 2
    hp_titles = t_
check('B5 the three help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 3)
h, res_, err = run(lambda h: (h.tap(152, 132), h.tap(227, 150), h.tap(*K3), h.tap(*K2), h.tap(302, 150)) + QUIT(h), seed=1); tv = [float(x) for x in G(h, 'GR_VALS')]
h2, res2, err2 = run(lambda h: (h.tap(202, 132), h.tap(*K3), h.tap(152, 150)) + QUIT(h), seed=1); tv2 = [float(x) for x in G(h2, 'GR_VALS')]
check('B6 GR_VALS holds this year\'s number, the axis\'s start, the bars\' lie factor, the pictures\' multiple, their scaling and their lie factor (%s; '
      'and %s with two equal numbers and a multiple of 1.0, where the two lie factors are 0); the program returns "%s"' % (tv, tv2, res_),
      tv == [800.0, 500.0, 2.0, 3.0, 2.0, 1.0] and tv2 == [1000.0, 0.0, 0.0, 1.0, 1.0, 0.0]
      and res_ == 'GraphLab: axis from 500, lie factor 2.0; pictures, lie factor 1.0; see GR_VALS' and not err and not err2, (tv, tv2, res_))

# ---- the pages at their widest numbers, for part D ----
hw = fresh()
for v2, ax in ((1400, 980), (800, 780), (1000, 980), (1390, 0)):
    setg(hw, 'vzV2', float(v2)); setg(hw, 'vzAx', float(ax)); hw.execute('vzDraw()')
for nt_ in ('The axis starts as high as this page allows.', 'The axis starts at 0 again.', 'The numbers and the axis are as at the start.'):
    setg(hw, 'vzNote', nt_); hw.execute('vzDraw()')
setg(hw, 'vzNote', '')
for r, mode in ((30, 1), (30, 2), (10, 1), (29, 2)):
    setg(hw, 'vzR', float(r)); setg(hw, 'vzMode', float(mode)); hw.execute('vzPicDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B7 the pages at their widest numbers were drawn (1,400 this year with the axis at 980: "2,000.0%% taller" and a lie factor of 50.0; a '
      'picture 3.0 times, "800.0%% more"): %d texts' % len(wide_txt), 'The bars: this year\'s bar is 2,000.0% taller.' in wide_txt
      and 'The picture: its area is 800.0% more.' in wide_txt and 'The numbers: this year is 20.0% less.' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['GraphLab'], (_cut, titles_))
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
check('D5 the one menu: no item longer than 30 characters (%s), and five items, all in sight' % sorted({i_ for c_ in ALLC for i_ in c_.items}),
      not longi and max(len(c_.items) for c_ in ALLC) == 5 and not ALLI, longi)
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + vzMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 no message box was shown in any run above, and the source has none', not srcboxes and not shown, (srcboxes, shown))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['GraphLab: %s; points: you %s, the rule %s; see GR_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['GraphLab: no plot guessed; see GR_VALS'] + ['GraphLab: %s; %s points; average miss %s; see GR_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['GraphLab: axis from %s, lie factor %s; pictures, lie factor %s; see GR_VALS' % (a_, b_, c_) for a_ in ('0', '980') for b_ in ('0.0', '50.0') for c_ in ('0.0', '4.0')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what GraphLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest numbers (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Honest', 'Worst', 'Picture', 'Help', 'Menu', 'Height', 'Area', 'Bars']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1954', '1983', '2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'GraphLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('GraphLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/GraphLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



