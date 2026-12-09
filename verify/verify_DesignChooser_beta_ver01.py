#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_DesignChooser_beta_ver01.py -- checks DesignChooser beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: six
questions that lead from a research question to one of nine research designs, each with a diagram, a strong point and a weak point.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help pages 2 and 3 against verify/round53/source_facts_DesignChooser.json.
  A  the questions: every answer leads to a question or a design; every path from the first question ends at a design within four answers;
     every question and every design is reached; the header's table of paths is the program's; the path's three routines against a model;
     the line "So far"; and every page as drawn (the question, its answers in their boxes; a design's name, its diagram letter by letter,
     its key to the letters, and its line of programs to try, each of which is a file of this repository).
  B  behaviour: every path walked by taps in a whole run; taps beside the boxes; every soft key; the list; Cause; Esc; the menu; the three
     help pages; DC_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_DesignChooser_beta_ver01.py            (under a minute)
    python3 verify/verify_DesignChooser_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'DesignChooser_beta_ver01.txt')
NAME = 'DesignChooser_beta_ver01'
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
    """an exact number's text as vqF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('vqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of DesignChooser(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('DesignChooser()'); err = None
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
check('S1 the first line is the pragma; the header names DesignChooser beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// DESIGNCHOOSER - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go ahead and work on the rest of the programs"' in SRC
      and 'verify_DesignChooser_beta_ver01.py walks every path' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, vqGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT DesignChooser\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of DesignChooser() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'DesignChooser' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only DesignChooser() and DC_VALS are EXPORTed; the other %d routines begin with vq, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and DesignChooser finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['DC_VALS', 'DesignChooser'] and all(n.startswith('vq') for n in heads if n != 'DesignChooser') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'DesignChooser')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('dc_vals', 'designchooser'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of DesignChooser\'s %d routines, %d variables of the file, DC_VALS and DesignChooser is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'vqMsg\((.*)\);', SRC)
check('S8 the program shows no message box: MSGBOX is called only in vqMsg, the helper, which nothing calls',
      len(msgs) == 0 and SRC.count('MSGBOX(') == 1 and SRC.count('vqMsg(') == 1, msgs)
called = set(re.findall(r'\b(vq[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('vq'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'vq' + nm) is None or body(SRC, 'vq' + nm).replace('vq', 'fj') != body(flsrc, 'fj' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts_DesignChooser.json'), encoding='utf-8'))
cs, bs = FACTS['campbell_stanley_1963'], FACTS['bachman_schutt_2024']
cite = ['Campbell, D. T., & Stanley, J. C. (1963). Experimental and', 'quasi-experimental designs for research. Rand McNally.',
        'Bachman, R. D., & Schutt, R. K. (2024). The practice of', 'research in criminology and criminal justice (8th ed.). SAGE.']
said = ['is an observation: one measurement of a group.', 'is the treatment: the thing whose effect the study', 'means that chance put each person into a group.',
        'Time runs from left to right, and each row is one group of', 'people.  A dashed line between two rows means that chance', 'did not form the two groups.']
check('S11 help page 3 gives the two books as source_facts_DesignChooser.json has them, and help page 2 says of O, X, R, the order of time and '
      'the dashed line what the record of Campbell and Stanley\'s own definitions says; the header says which book was read and which was not',
      all(s_ in SRC for s_ in cite + said) and cs['citation'].startswith('Campbell, D. T., & Stanley, J. C. (1963). Experimental and quasi-experimental designs')
      and 'observation or measurement' in cs['O'] and 'random assignment' in cs['R'] and 'experimental variable or event' in cs['X']
      and 'dashed line' in cs['dashed_line'] and 'left to right' in cs['order'] and '(8th ed.). SAGE.' in bs['citation']
      and 'the three letters and of the dashed line were read for this\n//   program' in SRC and 'book was not opened again for this program' in SRC,
      [s_ for s_ in cite + said if s_ not in SRC])

# ================================================================ A. the questions
print('=== A. the questions and the pages')
import random as _random
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_, BLK_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0, 0.0
NAMES = ['A true experiment', 'A quasi-experiment', 'An interrupted time series', 'A panel study', 'A cross-sectional study', 'A survey',
         'A study of existing records', 'Field research', 'An evaluation']
# the tree as the header writes it: question -> [(the answer's few words, the page it leads to)]
TREE = {1: [('a cause', 2), ('how common', 4), ('an experience', 18), ('a program', 19)], 2: [('you decide', 3), ('not yours to give', 5)],
        3: [('by chance', 11), ('the groups exist', 12)], 4: [('in records', 17), ('ask people', 16), ('watch', 18)],
        5: [('a long record', 13), ('no long record', 6)], 6: [('the same people', 14), ('measured once', 15)]}


def ev(h, expr): return h.execute(expr)
def nums(h, name): return [int(x) for x in G(h, name)]
def by(a, y): return (160, 72 + 36 * (a - 1) + 16)
def row(d): return (160, 22 + 21 * (d - 1) + 9)


h = fresh()
got = {n: [(a_[3], int(a_[2])) for a_ in ev(h, 'vqAns(%d)' % n)] for n in range(1, 7)}
ans = {n: ev(h, 'vqAns(%d)' % n) for n in range(1, 7)}; ques = {n: ev(h, 'vqQues(%d)' % n) for n in range(1, 7)}
paths = []


def walk(n, path):
    for i, (lab, nx) in enumerate(TREE[n], 1):
        p2 = path + [(n, i)]
        if nx >= 11: paths.append((p2, nx))
        else: walk(nx, p2)


walk(1, [])
hdr = ['1: a cause -> 2;  how common -> 4;  an experience -> design 8;', 'a program -> design 9 (whose soft key Cause goes to 2)',
       '2: you decide -> 3;  not yours to give -> 5', '3: by chance -> design 1;  the groups exist -> design 2',
       '4: in records -> design 7;  ask people -> design 6;', 'watch -> design 8', '5: a long record -> design 3;  no long record -> 6',
       '6: the same people -> design 4;  measured once -> design 5']
check('A1 the six questions: the program\'s answers are the header\'s table of paths (each answer\'s few words and the page it leads to); every '
      'answer leads to a question from 2 to 6 or to a design from 11 to 19; there are %d paths from the first question, each ends at a design '
      'within %d answers (the help says "up to four questions"), every question is on a path and all nine designs are reached'
      % (len(paths), max(len(p) for p, d in paths)), got == TREE and all(s_ in SRC for s_ in hdr) and len(paths) == 10
      and max(len(p) for p, d in paths) == 4 and {d for p, d in paths} == set(range(11, 20)) and {n for p, d in paths for n, i in p} == set(range(1, 7))
      and 'DesignChooser asks up to four questions about your study' in SRC and [ev(h, 'vqName(%d)' % d) for d in range(1, 10)] == NAMES, got)

rng = _random.Random(7); st, lc, badm, longest = [1], [0], [], 0
h.execute('vqFirst()')
for step in range(3000):
    op = rng.random()
    if op < 0.6:
        n = rng.choice(list(range(1, 7)) + list(range(11, 21))); c = rng.choice([0, 11, 12, 21, 43, 62]); h.execute('vqGo(%d, %d)' % (n, c))
        if n in st: k = st.index(n); st, lc = st[:k + 1], lc[:k + 1]
        else: st.append(n); lc.append(c)
    elif op < 0.9:
        h.execute('vqBack()')
        if len(st) > 1: st.pop(); lc.pop()
    else:
        h.execute('vqFirst()'); st, lc = [1], [0]
    longest = max(longest, len(st))
    if nums(h, 'vqSt') != st or nums(h, 'vqLc') != lc or len(set(st)) != len(st): badm.append((step, st)); break
check('A2 the path: vqGo, vqBack and vqFirst against a model, over 3,000 random calls: a page that is already on the path is not added again, '
      'the path is cut back to it, so no page is on the path twice and the path is never longer than the 16 pages there are (the longest here '
      '%d); Back on the first page leaves it there' % longest, not badm and longest <= 16, badm)

badt = []
for p, d in paths:
    setg(h, 'vqSt', [1.0] + [float(TREE[n][i - 1][1]) for n, i in p]); setg(h, 'vqLc', [0.0] + [float(10 * n + i) for n, i in p])
    if ev(h, 'vqTrail()') != ', '.join(TREE[n][i - 1][0] for n, i in p): badt.append((p, ev(h, 'vqTrail()')))
h.execute('vqFirst()')
check('A3 the line "So far" for each of the 10 paths: the few words of each answer given, in order, with commas; none on the first page',
      not badt and ev(h, 'vqTrail()') == '', badt[:2])

badq = []
for n in range(1, 7):
    h.execute('vqFirst()'); h.execute('vqDrawQ(%d)' % n); p = h.pages[-1]; t = alltext(p)
    boxes = sorted([int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == ORNG_)
    want = [w_ for w_ in ques[n] if w_] + [w_ for a_ in ans[n] for w_ in a_[:2] if w_] + ['DesignChooser', 'Tap the answer that fits your study.']
    if sorted(t) != sorted(want) or boxes != [[8, 72 + 36 * i, 311, 105 + 36 * i] for i in range(len(ans[n]))]: badq.append((n, t, boxes))
check('A4 each question\'s page: the two lines of the question, one box for each answer, 34 pixels high and 2 pixels apart, with the answer\'s '
      'one or two lines; no other text', not badq and all(len(ans[n]) <= 4 for n in ans), badq[:1])

PROGS = {os.path.basename(f_).split('_beta_')[0] for f_ in glob.glob(os.path.join('programs', '*_beta_ver*.txt')) + glob.glob(os.path.join('candidates', '*_beta_ver*.txt'))}
KEYS = {1: 'R = by chance,  O = a measurement,  X = the treatment', 2: 'O = a measurement,  X = the treatment', 3: 'O = a measurement,  X = the treatment',
        4: 'O = a measurement', 5: 'O = a measurement'}
LET = {GRN_: 'R', BLUE: 'O', RED_: 'X'}
WANT = {1: [['R', 'O', 'X', 'O'], ['R', 'O', 'O']], 2: [['O', 'X', 'O'], ['O', 'O']], 3: [['O'] * 4 + ['X'] + ['O'] * 4], 4: [['O', 'O', 'O']], 5: [['O']],
        6: [['O']], 7: [['O']], 8: [], 9: []}
badd, tried = [], set()
for d in range(1, 10):
    h.execute('vqDrawD(%d)' % d); p = h.pages[-1]; t = alltext(p)
    sym = sorted((int(s.args[1]), int(s.args[0]), LET[s.args[4]]) for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 19 and s.args[3] - s.args[1] == 15)
    rows = [[l_ for y_, x_, l_ in sym if y_ == yy] for yy in sorted({y_ for y_, x_, l_ in sym})]
    lett = sorted(t_ for t_ in t if t_ in ('R', 'O', 'X')); dash = [s for s in p.shapes if s.cmd == 'LINE_P' and int(s.args[1]) == 45 and int(s.args[3]) == 45]
    tryl = [t_ for t_ in t if t_.startswith('Try: ')]; named = {w_ for w_ in re.findall(r'[A-Za-z_]+', ' '.join(t)) if sum(c_.isupper() for c_ in w_) >= 2 and not w_.isupper() and '_' not in w_}; tried |= named
    ok = (t[0] == NAMES[d - 1] and rows == WANT[d] and lett == sorted(l_ for r_ in WANT[d] for l_ in r_) and (len(dash) > 10) == (d == 2)
          and ([t_ for t_ in t if ' = ' in t_] == ([KEYS[d]] if d in KEYS else [])) and len(tryl) == 1 and named and named <= PROGS
          and sum(1 for t_ in t if t_.startswith('Strong point:') or t_.startswith('To show that')) == 1
          and sum(1 for t_ in t if t_.startswith('Weak point:') or t_.startswith('Caution:')) == 1
          and all(22 <= int(s.args[1]) and int(s.args[3]) <= 86 for s in p.shapes if s.cmd == 'RECT_P'))
    if not ok: badd.append((d, rows, lett, len(dash), tryl, named - PROGS))
check('A5 each design\'s page: its name; its diagram, letter by letter and row by row (designs 1, 2 and 3 as source_facts_DesignChooser.json '
      'writes them: R O X O over R O O; O X O over O O with a dashed line between; four O, X, four O), all inside the frame; the key to the '
      'letters that the diagram uses and no others; one strong point and one weak point; and one line "Try:" whose programs (%s) are all files '
      'of programs/ or candidates/' % ', '.join(sorted(tried)), not badd and {int(k): v for k, v in cs['designs'].items()} == {k: WANT[k] for k in (1, 2, 3)}, badd[:2])
h.execute('vqDrawL()'); p = h.pages[-1]; t = alltext(p)
rows_ = sorted([int(a) for a in s.args[:4]] for s in p.shapes if s.cmd == 'RECT_P' and s.args[4] == ORNG_)
check('A6 the list\'s page: the nine designs by name, in order, each in a row 19 pixels high and 2 pixels from the next',
      t == ['DesignChooser: the nine designs'] + NAMES and rows_ == [[8, 22 + 21 * i, 311, 40 + 21 * i] for i in range(9)], (t, rows_[:2]))

# ================================================================ B. behaviour
print('=== B. behaviour')
badp = []
for p, d in paths:
    h, res_, err = run(lambda h, p=p: [h.tap(*by(i, 0)) for n, i in p] + [h.tap(*K6), h.choose(4)], seed=1)
    want_st = [1] + [TREE[n][i - 1][1] for n, i in p]
    qp = pages(h, 'vqDrawQ'); trails = [[t_ for t_ in alltext(pg) if t_.startswith('So far: ')] for pg in qp]
    want_tr = [[]] + [['So far: ' + ', '.join(TREE[n][i - 1][0] for n, i in p[:k])] for k in range(1, len(p))]
    ok = (nums(h, 'DC_VALS') == want_st and res_ == 'DesignChooser: design %d of 9, %s; see DC_VALS' % (d - 10, NAMES[d - 11]) and not err
          and trails[:len(want_tr)] == want_tr and alltext(pages(h, 'vqDrawD')[-1])[0] == NAMES[d - 11])
    if not ok: badp.append((p, d, nums(h, 'DC_VALS'), res_, err, trails))
check('B1 every one of the 10 paths, walked by taps on the answers\' boxes in a whole run: each question\'s page shows the answers so far, the '
      'path ends on its design\'s page, DC_VALS holds the pages of the path, and Quit returns "DesignChooser: design d of 9, its name; see '
      'DC_VALS"', not badp and bool(pages(h, 'vqWelcome')), badp[:1])
h, res_, err = run(lambda h: (h.tap(160, 106), h.tap(160, 107), h.tap(4, 90), h.tap(315, 90), h.tap(160, 60), h.tap(160, 216), h.tap(*by(1, 0)), h.tap(160, 150),
                              h.tap(160, 200), h.tap(*K3), h.tap(*K6), h.choose(4)), seed=1)
check('B2 taps that are on no box do nothing: the 2 pixels between two boxes, left and right of the boxes, on the question, under the last '
      'box of the first page, and under the two boxes of the second page; the empty soft key does nothing (%s)' % nums(h, 'DC_VALS'),
      nums(h, 'DC_VALS') == [1, 2] and len(pages(h, 'vqDrawQ')) >= 10 and res_ == 'DesignChooser: no design was on the page; see DC_VALS' and not err, (nums(h, 'DC_VALS'), err))
seq = []
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*by(1, 0)), h.tap(*by(2, 0)), h.tap(*K1), h.tap(*K6), h.choose(4)), seed=1); seq.append(nums(h, 'DC_VALS'))
h, res_, err = run(lambda h: (h.tap(*by(1, 0)), h.tap(*by(1, 0)), h.tap(*by(1, 0)), h.tap(*K3), h.tap(*K2), h.tap(*K6), h.choose(4)), seed=1); seq.append(nums(h, 'DC_VALS'))
h, res_, err = run(lambda h: (h.tap(*by(2, 0)), h.tap(*K4), h.tap(*K4), h.tap(*K3), h.tap(160, 41), h.tap(160, 42), h.tap(160, 215), h.tap(*K6), h.choose(4)), seed=1); seq.append(nums(h, 'DC_VALS'))
check('B3 the soft keys: Back on the first page does nothing, and after two answers it goes one page back; Start goes to the first question '
      'from a design, where the third soft key is empty and does nothing; List opens the list, where List again, the third soft key, the 2 '
      'pixels between two rows and a tap under the last row do nothing (%s)' % seq, seq == [[1, 2], [1], [1, 4, 20]] and not err, seq)
badl = []
for d in range(1, 10):
    h, res_, err = run(lambda h, d=d: (h.tap(*K4), h.tap(*row(d)), h.tap(*K6), h.choose(4)), seed=1)
    h2, res2, err2 = run(lambda h, d=d: (h.tap(*K4), h.tap(*row(d)), h.tap(*K1), h.tap(*K6), h.choose(4)), seed=1)
    if (nums(h, 'DC_VALS') != [1, 20, 10 + d] or res_ != 'DesignChooser: design %d of 9, %s; see DC_VALS' % (d, NAMES[d - 1]) or nums(h2, 'DC_VALS') != [1, 20]
            or err or err2): badl.append((d, nums(h, 'DC_VALS'), res_))
check('B4 the list: a tap on each of the nine rows opens that design, Quit returns its line, and Back goes to the list again', not badl, badl[:2])
h, res_, err = run(lambda h: (h.tap(*by(4, 0)), h.tap(*K3), h.tap(*by(1, 0)), h.tap(*by(1, 0)), h.tap(*K6), h.choose(4)), seed=1)
ev9 = pages(h, 'vqDrawD')[0]; m9 = [s_.menu for s_ in h.screens if s_.menu and 'Cause' in s_.menu]
h2, res2, err2 = run(lambda h: (h.tap(*by(4, 0)), h.tap(*K3), h.tap(*by(1, 0)), h.tap(*by(1, 0)), h.tap(*K4), h.tap(*row(9)), h.tap(*K3), h.tap(*K6), h.choose(4)), seed=1)
check('B5 An evaluation: its third soft key is Cause, which goes to the question "Can you decide who gets the treatment?"; two answers later '
      'DC_VALS is %s and the line names a true experiment; from the list, An evaluation is already on the path, so the path is cut back to '
      'it, and Cause goes on from there (%s)' % (nums(h, 'DC_VALS'), nums(h2, 'DC_VALS')),
      nums(h, 'DC_VALS') == [1, 19, 2, 3, 11] and res_ == 'DesignChooser: design 1 of 9, A true experiment; see DC_VALS' and bool(m9)
      and nums(h2, 'DC_VALS') == [1, 19, 2] and 'needs one of the designs for a cause.  Tap Cause.' in alltext(ev9) and not err and not err2, (nums(h, 'DC_VALS'), nums(h2, 'DC_VALS')))
h, res_, err = run(lambda h: (h.tap(*by(1, 0)), h.tap(*by(2, 0)), h.press('Esc'), h.tap(*K6), h.choose(4)), seed=1); e1_ = nums(h, 'DC_VALS')
h2, res2, err2 = run(lambda h: (h.tap(*by(3, 0)), h.press('Esc'), h.press('Esc')), seed=1)
check('B6 the Esc key goes one page back, and on the first page it ends the program (%s, then %s with "%s")' % (e1_, nums(h2, 'DC_VALS'), res2),
      e1_ == [1, 2] and nums(h2, 'DC_VALS') == [1] and res2 == 'DesignChooser: no design was on the page; see DC_VALS' and not err and not err2
      and len(pages(h, 'vqDrawQ')) >= 4, (e1_, res2))
h, res_, err = run(lambda h: (h.tap(*by(1, 0)), h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(2), h.tap(*row(6)), h.press('Enter'), h.choose(3), h.press('Esc'),
                              h.press('Enter'), h.choose(1), h.tap(*by(3, 0)), h.tap(*K6), h.choose(4)), seed=1)
check('B7 the menu, opened by Enter and by its soft key: Esc closes it; The nine designs (2) opens the list; Help (3) and Esc; Start again (1) '
      'goes to the first question; Quit (4) ends the program (%s, "%s")' % (nums(h, 'DC_VALS'), res_),
      nums(h, 'DC_VALS') == [1, 18] and res_ == 'DesignChooser: design 8 of 9, Field research; see DC_VALS' and bool(pages(h, 'vqDrawL'))
      and any(alltext(pg)[0] == 'A survey' for pg in pages(h, 'vqDrawD')) and not err, (nums(h, 'DC_VALS'), res_, err))
okh, hp_titles = True, []
for stop in range(1, 4):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 3 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'vqPgEnd' for t in alltext(p) if t.startswith('DesignChooser help')]
    okh = okh and len(t_) == stop and len(pages(h, 'vqDrawQ')) >= 2 and nums(h, 'DC_VALS') == [1]
    hp_titles = t_
check('B8 the three help pages, in order, each left by Esc back to the page that was in sight: %s' % hp_titles, okh and len(hp_titles) == 3)

# ---- every page at its widest, for part D ----
hw = fresh(seed=1)
for p, d in paths:
    setg(hw, 'vqSt', [1.0] + [float(TREE[n][i - 1][1]) for n, i in p]); setg(hw, 'vqLc', [0.0] + [float(10 * n + i) for n, i in p])
    for n in range(1, 7): hw.execute('vqDrawQ(%d)' % n)
for d in range(1, 10): hw.execute('vqDrawD(%d)' % d)
hw.execute('vqDrawL()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
longest_tr = max((t for t in wide_txt if t.startswith('So far: ')), key=len)
check('B9 every page was drawn with every path\'s line "So far" (the longest: "%s"): %d texts' % (longest_tr, len(wide_txt)),
      longest_tr == 'So far: a cause, not yours to give, no long record, the same people' and all(n_ in wide_txt for n_ in NAMES), longest_tr)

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['DesignChooser'], (_cut, titles_))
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
check('D5 the one menu: no item longer than 30 characters (%s), and four items, all in sight' % sorted({i_ for c_ in ALLC for i_ in c_.items}),
      not longi and max(len(c_.items) for c_ in ALLC) == 4 and not ALLI, longi)
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"').replace('" + vqMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 no message box was shown in any run above, and the source has none', not srcboxes and not shown, (srcboxes, shown))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['DesignChooser: %s; points: you %s, the rule %s; see DC_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['DesignChooser: no plot guessed; see DC_VALS'] + ['DesignChooser: %s; %s points; average miss %s; see DC_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['DesignChooser: design %d of 9, %s; see DC_VALS' % (d_, NAMES[d_ - 1]) for d_ in range(1, 10)] + ['DesignChooser: no design was on the page; see DC_VALS']
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what DesignChooser returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d '
      'returns of the runs and all %d lines it can return (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep and set(RETS) <= set(sweep), bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Back', 'Start', 'Cause', 'List', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1963', '2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'DesignChooser_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('DesignChooser_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/DesignChooser_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



