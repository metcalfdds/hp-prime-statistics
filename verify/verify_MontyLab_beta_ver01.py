#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_MontyLab_beta_ver01.py -- checks MontyLab beta ver01 (3 Dec 2026), a candidate: the Monty Hall game.  A car is behind one of n
doors (3 at first, up to 10) and a goat behind each of the others; the student picks a door, the host opens every other door but one, and the student
stays or switches.  The host who knows never shows the car (staying wins 1/n, switching (n - 1)/n); the host who guesses sometimes does, and that game
does not count (then staying and switching win 1/2 each).  A record with bars at the exact chances, and a page of many games whose two lines settle at
the exact chances.

Roger, 3 Dec 2026, 07:40, of six games that show principles of statistics: "Shoot--lets do them all".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static: the first line, the header, the Home settings, ASCII code, LOCAL lines, the forms' number fields, the names, every message box,
     every routine called, the helpers that are CoinLab's word for word, and the history as the two sources give it (verify/round49/source_facts.json).
  A  arithmetic: the exact chances over every car, pick and choice of the host for 3 to 10 doors and both hosts, and mhExact; the numbers of help
     pages 2 and 3; mhOther and mhHost; ninety games through the routines with every page worked out; the doors as drawn and the taps on them; and
     many games against the exact chances, with the chart's two lines.
  B  behaviour: every soft key and tap in each state, the put-away, Record with no game and with games, Many with Cancel, refusals and Esc in the
     middle, the settings with Cancel and three refusals, the seed, the host who guesses, the menu, the six help pages, MH_VALS and the returned line.
  D  layout: as CoinLab's verify script.
  Z  the checked file: verify/round72/checked/MontyLab_beta_ver01_checked.zip holds this source, Checked.

    python3 verify/verify_MontyLab_beta_ver01.py            (a few minutes)
    python3 verify/verify_MontyLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'MontyLab_beta_ver01.txt')
NAME = 'MontyLab_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FACTS = json.load(open(os.path.join(HERE, 'round49', 'source_facts.json'), encoding='utf-8'))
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
    """an exact number's text as xqF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('mhInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of MontyLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('MontyLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def pages(h, func): return [p for p in h.pages if p.func == func]
def alltext(pg): return [t.text for t in pg.texts]


def exact(n, know):
    """every car, pick and choice of the host, as exact fractions: {stay wins, switch wins, void}"""
    st = sw = vd = Fr(0)
    for car in range(1, n + 1):
        for pick in range(1, n + 1):
            p0 = Fr(1, n * n)
            others = [d for d in range(1, n + 1) if d != pick]
            if know and pick != car:
                lefts = [(car, Fr(1))]
            else:
                lefts = [(d, Fr(1, n - 1)) for d in others]
            for left, pl_ in lefts:
                p = p0 * pl_
                if car != pick and car != left: vd += p
                elif car == pick: st += p
                else: sw += p
    return st, sw, vd


def frac(f): return '%d/%d' % (f.numerator, f.denominator)


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
check('S1 the first line is the pragma; the header names MontyLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// MONTYLAB - beta ver01' in SRC
      and '// beta ver01 (3 Dec 2026): first version.' in SRC and '"Shoot--lets do\n//   them all"' in SRC
      and 'verify_MontyLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, mhGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT MontyLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of MontyLab() after its LOCAL lines sets the book\'s four Home settings',
      bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=" in the code, and the code outside strings and comments is ASCII', '!=' not in code and all(ord(c) < 128 for c in code),
      sorted(set(c for c in code if ord(c) >= 128)))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every LOCAL line names at most 6 variables (%d lines), at the top of a routine or of the file' % len(loc),
      all(len(l.split('//')[0].replace('LOCAL', '').split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc))
forms = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
fnames = re.findall(r'\{(\w+),\[0\]\}', ' '.join(forms))
check('S5 every field of the two INPUTs is a number field, {name,[0]} (%s), each a local of its routine' % fnames,
      len(forms) == 2 and fnames == ['msN', 'seN', 'seS'] and all(f_.count('{') == f_.count('[0]') for f_ in forms), forms)
exports = re.findall(r'^EXPORT ([A-Za-z_0-9]+)', SRC, re.M)
heads = re.findall(r'^([A-Za-z][A-Za-z0-9]*)\(', SRC, re.M)
fvars = [v.strip() for l in lines if re.match(r'LOCAL ', l) for v in l.split('//')[0][6:].rstrip(';').split(',')]
names_b = set(l.strip().lower() for l in io.open(os.path.join('tools', 'HP_Prime_Builtin_Names.txt'), encoding='utf-8', errors='ignore')
              if l.strip() and not l.startswith('#'))
cs3 = subprocess.run([sys.executable, os.path.join('tools', 'case_scan_v3.py'), '--strict', PROG], capture_output=True, text=True)
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'MontyLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only MontyLab() and MH_VALS are EXPORTed; the other %d routines begin with mh, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and MontyLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['MH_VALS', 'MontyLab'] and all(n.startswith('mh') for n in heads if n != 'MontyLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'MontyLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('mh_vals', 'montylab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of MontyLab\'s %d routines, %d variables of the file, MH_VALS and MontyLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'mhMsg\((.*)\);', SRC)
check('S8 every message box but one is a refusal that says nothing was changed (%d of %d); the other says that no game has been decided yet; '
      'MSGBOX is called only in mhMsg' % (sum('othing was changed' in mm for mm in msgs), len(msgs)),
      sum('othing was changed' in mm for mm in msgs) == len(msgs) - 1 and any('No game has been decided yet' in mm for mm in msgs)
      and SRC.count('MSGBOX(') == 1, msgs)
called = set(re.findall(r'\b(mh[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('mh'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
cl = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/CoinLab_beta_ver01.txt'], capture_output=True).stdout.decode('utf-8')


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'mh' + nm) is None or body(SRC, 'mh' + nm).replace('mh', 'xq') != body(cl, 'xq' + nm)]
check('S10 the helpers (mhCm the comma routine, mhF, mhPw, mhTW, mhPl, mhNice, mhShare, the waits, the boxes and the pages) are CoinLab\'s word '
      'for word but the prefix', not diff_, diff_)
ti, se = FACTS['tierney_1991'], FACTS['selvin_1975']
hist = ['The puzzle is named for Monty Hall, the host of the game show', 'Let\'s Make a Deal.  The statistician Steve Selvin of the',
        'University of California at Berkeley set it, with boxes and', 'the keys to a car, in two letters to The American',
        'Statistician in 1975, and gave the answer: switch, 2 in 3.', 'In September 1990 Marilyn vos Savant gave the same answer in',
        'her column in Parade.  She got about 10,000 letters, most', 'of them saying that she was wrong, and close to 1,000 of',
        'them signed by people with a Ph.D.  At his own table, Monty', 'Hall played it 10 times staying (4 cars) and 10 times',
        'switching (8 cars), and agreed that she was right.', '(Tierney, 1991, The New York Times.)',
        'Statistician 29(1) and 29(3).  Tierney, J. (1991, July 21).']
check('S11 help pages 5 and 6 tell the history as the two sources do (source_facts.json): Selvin\'s two letters of 1975 with boxes and car keys, '
      'vos Savant\'s column of September 1990, about 10,000 letters, close to 1,000 with a Ph.D., Monty Hall\'s 4 and 8 cars in 10 games each way',
      all(s_ in SRC for s_ in hist) and '10,000 letters' in ti['letters'] and 'close to 1,000' in ti['letters'] and 'four cars and six goats' in ti['monty_hall_table']
      and 'eight cars and two goats' in ti['monty_hall_table'] and 'September' in ti['column'] and 'keys to a car' in se['second_letter']
      and "Let's Make a Deal" in ti['show'] and 'Berkeley' in se['read_from'], [s_ for s_ in hist if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
h = fresh()
bad, table = [], {}
for n in range(3, 11):
    for know in (1, 0):
        st, sw, vd = exact(n, know)
        table[(n, know)] = (st, sw, vd)
        cnt = 1 - vd
        if know and (st != Fr(1, n) or sw != Fr(n - 1, n) or vd != 0): bad.append((n, know, st, sw, vd))
        if not know and (st / cnt != Fr(1, 2) or sw / cnt != Fr(1, 2) or vd != Fr(n - 2, n)): bad.append((n, know, st, sw, vd))
        setg(h, 'mhN', float(n)); setg(h, 'mhKnow', float(know))
        e = h.execute('mhExact()')
        want = [frac(st / cnt), frac(sw / cnt)]
        if [e[0], e[1]] != want or abs(e[2] - float(st / cnt)) > 1e-12 or abs(e[3] - float(sw / cnt)) > 1e-12: bad.append(('mhExact', n, know, e, want))
check('A1 the exact chances, counted over every car, pick and choice of the host for 3 to 10 doors: the host who knows, staying 1/n and switching '
      '(n - 1)/n, never the car; the host who guesses, the car shown (n - 2)/n of the time and then staying and switching 1/2 each; mhExact gives '
      'each of them (3 doors: %s)' % [frac(x) for x in table[(3, 1)] + table[(3, 0)]], not bad, bad[:3])
claims = ['Your first pick has the car 1 time in 3, because the car', 'pick was wrong, which happens 2 times in 3, the car must be',
          'So staying wins 1 time in 3, and switching wins 2 times in 3.', 'With 10 doors (Settings), the host opens 8 of them, all',
          'goats: staying wins 1 time in 10, and switching 9 times', 'shows the car 1 time in 3; such a game does not count.',
          'and switching each win 1 time in 2.  The screen looks just']
check('A2 the numbers of help pages 2 and 3 are the exact ones of A1: 1/3 and 2/3; with 10 doors the host opens 8 and staying wins 1/10 and '
      'switching 9/10; the host who guesses shows the car 1 time in 3 and then each wins 1 time in 2',
      all(c in SRC for c in claims) and table[(3, 1)][:2] == (Fr(1, 3), Fr(2, 3)) and table[(10, 1)][:2] == (Fr(1, 10), Fr(9, 10))
      and table[(3, 0)][2] == Fr(1, 3) and 10 - 2 == 8, [c for c in claims if c not in SRC])
hs = fresh(seed=31)
bad = []
for n in (3, 4, 10):
    setg(hs, 'mhN', float(n))
    for d in (1, n):
        cnt = collections.Counter(int(hs.execute('mhOther(%d)' % d)) for _ in range(300 * (n - 1)))
        p = SS.chisquare([cnt[k] for k in range(1, n + 1) if k != d]).pvalue
        if d in cnt or set(cnt) != set(range(1, n + 1)) - {d} or p < 0.001: bad.append((n, d, dict(cnt), p))
check('A3 mhOther(d) gives each of the other (n - 1) doors alike and never d (300 draws a door for 3, 4 and 10 doors, d at each end; chi-square '
      'p above 0.001)', not bad, bad[:2])
bad = []
for know in (1, 0):
    setg(hs, 'mhKnow', float(know)); setg(hs, 'mhN', 3.0)
    for pk in (1, 2, 3):
        for car in (1, 2, 3):
            got = collections.Counter(int(hs.execute('mhHost(%d,%d)' % (pk, car))) for _ in range(200))
            if know and pk != car and set(got) != {car}: bad.append(('knows', pk, car, dict(got)))
            if (not know or pk == car) and (set(got) != {1, 2, 3} - {pk} or min(got.values()) < 60): bad.append(('random', know, pk, car, dict(got)))
check('A4 mhHost: the host who knows leaves the car\'s door closed whenever your door does not have it, and otherwise one of the two others at random; '
      'the host who guesses leaves one of the two others at random (200 games for each pick, car and host)', not bad, bad[:3])
# ---- games through the routines, with every main page read and worked out ----
hr = fresh(seed=32)
bad = []
want_rec = [0, 0, 0, 0, 0, 0]
for gi in range(90):
    if gi == 30: setg(hr, 'mhKnow', 0.0)
    if gi == 60: setg(hr, 'mhN', 5.0); setg(hr, 'mhKnow', 1.0); hr.execute('mhNew()')
    n = int(G(hr, 'mhN')); car = int(G(hr, 'mhCar'))
    pk = 1 + gi % n
    hr.execute('mhPickDoor(%d)' % pk)
    left, st = int(G(hr, 'mhLeft')), int(G(hr, 'mhSt'))
    hr.execute('mhDraw()'); tx = alltext(hr.pages[-1])
    if 'You picked door %d.' % pk not in tx: bad.append((gi, 'pick', tx[-6:]))
    if st == 3:
        want_rec[5] += 1
        if car in (pk, left) or 'The host guessed, and he opened the car\'s door, door %d.' % car not in tx: bad.append((gi, 'void', tx[-5:]))
    else:
        if car not in (pk, left): bad.append((gi, 'car hidden', car, pk, left))
        if n == 3 and 'The host opened door %d, and it has a goat.' % (6 - pk - left) not in tx: bad.append((gi, 'opened', tx[-5:]))
        if n > 3 and 'The host opened every other door but door %d: goats.' % left not in tx: bad.append((gi, 'opened n', tx[-5:]))
        if 'Stay with door %d, or switch to door %d?' % (pk, left) not in tx: bad.append((gi, 'ask', tx[-5:]))
        v = 1 + (gi % 3 == 0)
        hr.execute('mhChoose(%d)' % v)
        hr.execute('mhDraw()'); tx = alltext(hr.pages[-1])
        end = pk if v == 1 else left
        want_rec[0] += 1
        if v == 1: want_rec[1] += 1; want_rec[2] += car == pk
        else: want_rec[3] += 1; want_rec[4] += car == left
        line = ('You stayed with ' if v == 1 else 'You switched to ') + 'door %d' % end + (', and you won the car.' if end == car else ', and you got a goat.')
        want = [line, 'The car was behind door %d, and the host left door %d closed.' % (car, left),
                'Won: staying %d of %d, switching %d of %d.' % (want_rec[2], want_rec[1], want_rec[4], want_rec[3])]
        bad += [(gi, w_) for w_ in want if w_ not in tx]
    hr.execute('mhNew()')
rec = [int(G(hr, n_)) for n_ in ('mhRg', 'mhRs', 'mhRsw', 'mhRc', 'mhRcw', 'mhRv')]
check('A5 ninety games through the routines (30 with the host who knows, 30 with the host who guesses, 30 with 5 doors): the host never hides the car '
      'behind an open door unless he guessed, and then the game does not count; every page names your door, the door opened and the door left as the '
      'game has them, and the outcome and the score; the record %s is the games\' own count' % rec, not bad and rec == want_rec and rec[5] > 0,
      (bad[:4], rec, want_rec))
# ---- the doors as drawn ----
RED, WHITE, BLUE, GRAY, GRN, ORNG, LORG = 0xFF0000, 0xFFFFFF, 0x003CC8, 0x5A5A5A, 0x008C3C, 0xFF4500, 0xFFF0DC
bad = []
for n in range(3, 11):
    hd = fresh(seed=40 + n)
    setg(hd, 'mhN', float(n)); hd.execute('mhNew()')
    car = int(G(hd, 'mhCar')); pk = n
    for stage in (1, 2, 4):
        if stage == 2: hd.execute('mhPickDoor(%d)' % pk)
        if stage == 4: hd.execute('mhChoose(2)')
        left = int(G(hd, 'mhLeft'))
        hd.execute('mhDraw()')
        rects = [tuple(float(v) for v in s_.args) for s_ in hd.pages[-1].shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6]
        slot = 300 // n; w = min(72, slot - 8)
        for i in range(1, n + 1):
            x = 10 + slot * (i - 1) + (slot - w) // 2
            opened = stage == 4 or (stage == 2 and i not in (pk, left))
            if not opened: want = (x, 36, x + w, 128, ORNG, LORG)
            else: want = (x, 36, x + w, 128, GRN if i == car else GRAY, WHITE)
            if want not in rects: bad.append((n, stage, i, want))
            if x < 10 or x + w > 310 or (i > 1 and x <= 10 + slot * (i - 2) + (slot - w) // 2 + w): bad.append((n, 'place', i))
        if stage >= 2:
            x = 10 + slot * (pk - 1) + (slot - w) // 2
            if (x - 3, 33, x + w + 3, 131, BLUE, BLUE) not in rects: bad.append((n, stage, 'frame'))
        for x in range(0, 320):
            got = int(hd.execute('mhDoorAt(%d)' % x))
            want_ = next((i for i in range(1, n + 1) if 10 + slot * (i - 1) + (slot - w) // 2 <= x <= 10 + slot * (i - 1) + (slot - w) // 2 + w), 0)
            if got != want_: bad.append((n, 'tap', x, got, want_)); break
check('A6 the doors as drawn, for 3 to 10 doors, before the pick, after the host opened his doors and at the end: each door where it belongs, inside '
      'the screen and apart from the next, closed doors orange, open doors white with a green edge for the car and gray for a goat, your door in '
      'a blue frame; and a tap at each x from 0 to 319 finds the door under it, or none between the doors', not bad, bad[:4])
# ---- the numbers on the closed doors: big with a knob on a wide door, smaller and with no knob on a narrow one ----
bad = []
for n in range(3, 11):
    hd = fresh(seed=60 + n); setg(hd, 'mhN', float(n)); hd.execute('mhNew()'); hd.execute('mhDraw()')
    pg = hd.pages[-1]
    slot = 300 // n; w = min(72, slot - 8)
    knobs = [tuple(float(v) for v in s_.args) for s_ in pg.shapes if s_.cmd == 'RECT_P' and len(s_.args) == 6 and float(s_.args[2]) - float(s_.args[0]) == 3]
    for i in range(1, n + 1):
        x = 10 + slot * (i - 1) + (slot - w) // 2
        t_ = [t for t in pg.texts if t.text == str(i) and x <= t.x <= x + w]
        if len(t_) != 1: bad.append((n, i, 'text')); continue
        t_ = t_[0]; f = int(t_.font); right = x + w - 7 if w >= 40 else x + w - 1
        if f != (3 if w >= 40 else 2) or t_.x < x + 1 or t_.x + px(str(i), f) > right or px(str(i), f) > t_.width: bad.append((n, i, f, t_.x, px(str(i), f), right))
    if len(knobs) != (n if w >= 40 else 0): bad.append((n, 'knobs', len(knobs)))
check('A9 the number on each closed door, for 3 to 10 doors, stands inside its door and clear of the knob: font 3 with a knob on a door 40 pixels '
      'wide or more (6 doors or fewer), font 2 and no knob on a narrower one, where the Virtual Calculator showed the knob on the "7" and the "10" '
      'of the first file', not bad, bad[:4])
# ---- many games ----
res = {}
for n, know, N in ((3, 1, 10000), (3, 0, 10000), (10, 1, 5000)):
    hm = fresh(seed=50 + n + know)
    setg(hm, 'mhN', float(n)); setg(hm, 'mhKnow', float(know)); setg(hm, 'mhMK', float(N))
    hm.execute('mhManyRun()'); hm.execute('mhManyDraw()')
    tx = alltext(hm.pages[-1])
    C, S, V, P = (int(G(hm, n_)) for n_ in ('mhMC', 'mhMS', 'mhMV', 'mhMP'))
    st, sw, vd = table[(n, know)]
    ps = float(st / (1 - vd)); z = (S - C * ps) / (C * ps * (1 - ps)) ** 0.5
    zv = (V - P * float(vd)) / max(1e-9, (P * float(vd) * (1 - float(vd))) ** 0.5) if vd else (0 if V == 0 else 99)
    want = ['Always switching won: ' + share(C - S, C), 'Always staying won: ' + share(S, C),
            'The exact chances: switching %s, staying %s.' % (frac(sw / (1 - vd)), frac(st / (1 - vd))), 'Many games, %d doors' % n]
    want.append('The host showed the car in %s games, which did not count.' % fx(Fr(V), 0) if not know else 'Every game counted, because the host never shows the car.')
    X, Y = [int(x) for x in G(hm, 'mhMX')], [float(y) for y in G(hm, 'mhMY')]
    lines_ = [tuple(float(v) for v in s_.args) for s_ in hm.pages[-1].shapes if s_.cmd == 'LINE_P' and len(s_.args) == 5]
    mag = [l_ for l_ in lines_ if l_[4] == 0xC800C8]; blu = [l_ for l_ in lines_ if l_[4] == BLUE]
    mirror = len(mag) == len(blu) == len(X) - 1 and all(abs((a[1] + b[1]) - 182) < 1e-9 and abs((a[3] + b[3]) - 182) < 1e-9 for a, b in zip(mag, blu))
    res[(n, know)] = (P, C, S, V, round(z, 2), round(zv, 2), len(X), mirror, [w_ for w_ in want if w_ not in tx])
check('A7 many games: 10,000 with 3 doors and each host and 5,000 with 10 doors: every game played, staying\'s wins within 4 standard errors of the exact '
      'chance (z %s) and the games not counted too (z %s); at most 101 points of the chart, its two lines mirror images about the middle; every line of '
      'the page worked from the counts' % ([v[4] for v in res.values()], [v[5] for v in res.values()]),
      all(v[0] in (10000, 5000) and v[1] + v[3] == v[0] and abs(v[4]) < 4 and abs(v[5]) < 4 and v[6] <= 101 and v[7] and not v[8] for v in res.values()),
      res)
check('A8 the knowing host shows no car in many games (0 of %d and 0 of %d), and switching wins exactly the games that staying loses (%s)'
      % (res[(3, 1)][0], res[(10, 1)][0], [(v[1] - v[2], v[1]) for v in res.values()]), res[(3, 1)][3] == 0 and res[(10, 1)][3] == 0)

# ================================================================ B. behaviour
print('=== B. behaviour')
D1, D2, D3 = (50, 80), (150, 80), (250, 80)
DX = {1: D1, 2: D2, 3: D3}
h, res_, err = run(lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*D1), h.tap(*K1)), seed=4)
dr = pages(h, 'mhDraw')
check('B1 the opening page, then game 1 with three closed doors; the empty soft keys 1 and 2 do nothing; a tap on door 1 picks it and the host opens a '
      'door with a goat; Stay decides the game', len(dr) >= 3 and 'is a goat.  Tap a door to pick it.' in alltext(dr[0])
      and int(G(h, 'mhRs')) == 1 and int(G(h, 'mhPick')) == 1 and int(G(h, 'mhSt')) == 4 and not err, (err, [alltext(p)[-3:] for p in dr]))


h, res_, err = run(lambda h: (h.tap(100, 80), h.tap(*D2)), seed=4)
pk, left = int(G(h, 'mhPick')), int(G(h, 'mhLeft'))
opened = 6 - pk - left
h, res_, err = run(lambda h: (h.tap(100, 80), h.tap(*D2), h.tap(*DX[opened]), h.tap(*DX[left]), h.tap(*D1), h.tap(*K1), h.tap(*D3)), seed=4)
check('B2 a tap between the doors does nothing; a tap on door 2 picks it; a tap on the door the host opened does nothing; a tap on the other closed '
      'door switches; on the decided page a tap on a door does nothing; Next opens game 2 and a tap on door 3 picks it',
      int(G(h, 'mhRc')) == 1 and int(G(h, 'mhRs')) == 0 and int(G(h, 'mhPick')) == 3 and int(G(h, 'mhSt')) in (2, 3) and not err,
      (err, [int(G(h, n_)) for n_ in ('mhRc', 'mhRs', 'mhPick', 'mhSt')]))
h, res_, err = run(lambda h: (h.tap(*D1), h.press('Enter'), h.choose(1)), seed=4)
check('B3 the menu\'s Next game on an open game puts it away, not decided and not scored, with a note',
      any('That game was put away, not decided and not scored.' in alltext(p) for p in pages(h, 'mhDraw')) and int(G(h, 'mhRg')) == 0)
h, res_, err = run(lambda h: (h.tap(*K3),), seed=4)
check('B4 Record before any game is decided: one box that says so', [m_.text for m_ in h.msgboxes] ==
      ['No game has been decided yet: pick a door, then tap Stay or Switch to decide the first game.'] and not err)


def six(h):
    for i in range(6):
        h.tap(*D1); h.tap(*(K1 if i % 2 else K2)); h.tap(*K1)
    h.tap(*K3); h.press('Enter')


h, res_, err = run(six, seed=8)
rp = [p for p in h.pages if p.func == 'mhPgEnd' and 'MontyLab: your record' in alltext(p)]
rg, rs, rsw, rc, rcw = (int(G(h, n_)) for n_ in ('mhRg', 'mhRs', 'mhRsw', 'mhRc', 'mhRcw'))
want = ['Games that counted: 6', share(rsw, rs), share(rcw, rc), 'The red marks stand at the exact chances: staying 1/3,']
bars = [tuple(float(v) for v in s_.args) for s_ in rp[0].shapes if s_.cmd == 'RECT_P'] if rp else []
okbar = (rsw == 0 or (12, 86, 12 + int(280 * rsw / rs + 0.5), 96, 0xC800C8, 0xC800C8) in bars) \
    and (rcw == 0 or (12, 134, 12 + int(280 * rcw / rc + 0.5), 144, BLUE, BLUE) in bars) \
    and (12 + 93 - 1, 83, 12 + 93 + 1, 99, RED, RED) in bars and (12 + 187 - 1, 131, 12 + 187 + 1, 147, RED, RED) in bars
check('B5 after 6 games (3 stays and 3 switches) the record shows the games, the wins each way as shares and as bars, and red marks at 1/3 and 2/3 '
      '(%s)' % [rg, rs, rsw, rc, rcw], len(rp) == 1 and rg == 6 and rs == 3 and all(w_ in alltext(rp[0]) for w_ in want) and okbar,
      (alltext(rp[0]) if rp else None, okbar))
h, res_, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([9]), h.tap(*K2), h.answer([10001]),
                              h.tap(*K2), h.answer([10.5]), h.tap(*K2), h.answer([50]), h.press('Enter'), h.tap(*K5), h.press('Esc'),
                              h.press('Esc')), seed=4)
mp = pages(h, 'mhManyDraw'); mb = [m_.text for m_ in h.msgboxes]
check('B6 Many makes 1,000 games; Set\'s Cancel and three refusals change nothing; Set with 50 makes them; Enter makes them again; Help and Esc come '
      'back; Esc goes back to the game (%d pages)' % len(mp),
      len(mb) == 3 and all('nothing was changed' in x for x in mb) and any('1,000 games; the host knows where the car is.' in alltext(p) for p in mp)
      and any('50 games; the host knows where the car is.' in alltext(p) for p in mp) and int(G(h, 'mhMK')) == 50 and len(mp) >= 4 and not err,
      (mb, [alltext(p)[:3] for p in mp], err))


def stopper(h):
    h.tap(*K4)
    h.press('Esc', anytime=True)


h, res_, err = run(stopper, seed=4)
mp = pages(h, 'mhManyDraw')
check('B7 Esc in the middle of many games stops them after 10 games or more, and the page says how many of how many were played',
      bool(mp) and 10 <= int(G(h, 'mhMP')) < 1000 and any('(stopped).' in t for t in alltext(mp[0])), [alltext(p)[:3] for p in mp])
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(4), h.choose(0), h.press('Enter'), h.choose(4), h.choose(1), h.answer(CANCEL),
                              h.press('Enter'), h.choose(4), h.choose(1), h.answer([2, None]), h.press('Enter'), h.choose(4), h.choose(1),
                              h.answer([11, None]), h.press('Enter'), h.choose(4), h.choose(1), h.answer([3, 0.5]), h.press('Enter'),
                              h.choose(4), h.choose(2), h.answer([None, None]), h.tap(*D1), h.press('Enter'), h.choose(4), h.choose(1),
                              h.answer([10, None])), seed=4)
mb = [m_.text for m_ in h.msgboxes]
notes = [t for p in pages(h, 'mhDraw') for t in alltext(p) if 'new settings' in t]
check('B8 Settings: Cancel on its menu and on its form change nothing; 2 doors, 11 doors and a seed of 0.5 are refused; the host who guesses, then 10 '
      'doors with the host who knows, each start a new game with a note (%s doors, host %s)' % (G(h, 'mhN'), G(h, 'mhKnow')),
      mb == ['The doors must be a whole number from 3 to 10, so nothing was changed.', 'The doors must be a whole number from 3 to 10, so nothing was changed.',
             'The seed must be a whole number from 0 to 9,999, so nothing was changed.'] and int(G(h, 'mhN')) == 10 and int(G(h, 'mhKnow')) == 1
      and len(notes) == 2 and any('The host does not know where the car is.' in alltext(p) for p in pages(h, 'mhDraw')), (mb, notes))


def seeded(h):
    h.press('Enter'); h.choose(4); h.choose(1); h.answer([None, 42])
    for i in range(4): h.tap(*DX[1 + i % 3]); h.tap(*K2); h.tap(*K1)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
caps = lambda h: [tuple(t for t in alltext(p) if 'new settings' not in t) for p in pages(h, 'mhDraw')[1:]]
check('B9 the same seed (42) gives the same games on two runs whose own seeds differ (%d pages alike)' % len(caps(h1)),
      caps(h1) == caps(h2) and len(caps(h1)) >= 10, (caps(h1)[:2], caps(h2)[:2]))


def voids(h):
    h.press('Enter'); h.choose(4); h.choose(2); h.answer([None, 7])
    for i in range(12): h.tap(*D1); h.tap(*K2); h.tap(*K1)
    h.tap(*K3); h.press('Enter')


h, res_, err = run(voids, seed=3)
vt = [p for p in pages(h, 'mhDraw') if 'This game does not count, because the host showed the car.' in alltext(p)]
rp = [p for p in h.pages if p.func == 'mhPgEnd' and 'MontyLab: your record' in alltext(p)]
check('B10 with the host who guesses, the games in which he showed the car do not count (%d of 12): the page says so, and again after its Switch '
      'key, which does nothing; and the record lists them' % int(G(h, 'mhRv')), 2 * int(G(h, 'mhRv')) == len(vt) > 0 and int(G(h, 'mhRg')) + int(G(h, 'mhRv')) == 12
      and bool(rp) and 'Games in which the host showed the car: %d' % int(G(h, 'mhRv')) in alltext(rp[0]) and not err, (len(vt), err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(6), h.press('Esc'), h.press('Enter'), h.choose(5),
                              h.press('Enter'), h.choose(3), h.press('Esc'), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(7)), seed=4)
check('B11 the menu: Esc closes it; Help (6) and Esc; Start a new game (5) with its note; Many games at once (3); Your record (2) with no game; '
      'Quit (7) ends the program with its line', any('A new game: no games played yet.' in alltext(p) for p in pages(h, 'mhDraw'))
      and bool(pages(h, 'mhManyDraw')) and len(h.msgboxes) == 1 and res_ == 'MontyLab: 0 games; won staying 0 of 0, switching 0 of 0; see MH_VALS'
      and not err, (res_, err))
okh, hp_titles = True, []
for stop in range(1, 7):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 6 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'mhPgEnd' for t in alltext(p) if t.startswith('MontyLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'mhDraw')) >= 2
    hp_titles = t_
check('B12 the six help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 6)
h, res_, err = run(lambda h: (h.tap(*D1), h.tap(*K1), h.tap(*K1), h.tap(*D2), h.tap(*K2)), seed=6)
tv = [float(x) for x in G(h, 'MH_VALS')]
rec = [int(G(h, n_)) for n_ in ('mhRg', 'mhRs', 'mhRsw', 'mhRc', 'mhRcw', 'mhRv')]
check('B13 MH_VALS holds the games, the stays and their wins, the switches and their wins, and the games not counted (%s); the program returns '
      '"MontyLab: 2 games; won staying ... of 1, switching ... of 1; see MH_VALS"' % tv,
      tv == rec and rec[:2] == [2, 1] and rec[3] == 1 and res_ == 'MontyLab: 2 games; won staying %d of 1, switching %d of 1; see MH_VALS' % (rec[2], rec[4]),
      (tv, res_))
# ---- the pages at their widest numbers, for part D ----
hw = fresh(seed=1)
setg(hw, 'mhN', 10.0); hw.execute('mhNew()'); setg(hw, 'mhCar', 9.0)
setg(hw, 'mhRg', 99998.0); setg(hw, 'mhRv', 99999.0); setg(hw, 'mhRs', 99999.0); setg(hw, 'mhRsw', 99999.0); setg(hw, 'mhRc', 99999.0); setg(hw, 'mhRcw', 99999.0)
hw.execute('mhDraw()'); hw.execute('mhPickDoor(10)'); hw.execute('mhDraw()'); hw.execute('mhChoose(1)'); hw.execute('mhDraw()')
setg(hw, 'mhKnow', 0.0); hw.execute('mhNew()'); setg(hw, 'mhCar', 9.0); setg(hw, 'mhSt', 3.0); setg(hw, 'mhPick', 10.0); setg(hw, 'mhLeft', 8.0); hw.execute('mhDraw()')
hw.press('Enter'); hw.execute('mhRecord()')
setg(hw, 'mhMK', 10000.0); hw.execute('mhManyRun()'); hw.execute('mhManyDraw()')
setg(hw, 'mhMK', 10001.0); hw.execute('mhManyDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B14 the pages at their widest numbers were drawn (10 doors, door 10 picked, 99,999 in each count, many games 10,000 with the host who guesses, '
      'and stopped): %d texts' % len(wide_txt),
      any('99,999 of 99,999 (100.0%)' in t for t in wide_txt) and 'The host opened every other door but door 9: goats.' in wide_txt
      and any(t.startswith('Won: staying 99,999 of ') for t in wide_txt) and any('of 10,001 games (stopped).' in t for t in wide_txt), wide_txt[-8:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['MontyLab', 'Which host?'], (_cut, titles_))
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
check('D5 the dialogs: no menu item longer than 30 characters, eight items at most; the forms\' labels (%s) within 14 characters and their help '
      'lines (the longest %d) within 47; their titles %s within 31' % (labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(l) for l in labs) <= 14 and max(len(x) for x in helps) <= 47
      and max(len(t) for t in ititles) <= 31 and len(ititles) == 2, (longi, labs, helps, ititles))
srcboxes = []
for mm in msgs:
    t_ = mm.strip('"')
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source '
      '(none has a number), the most lines %d; and the %d different boxes shown above' % (len(srcboxes), max(n_ for n_, t_ in srcboxes), len(shown)),
      all(n_ <= 5 for n_, t_ in srcboxes) and all(len(mb_lines(b_)) <= 5 for b_ in shown) and not any('mh' in t_ or '+' in t_ for n_, t_ in srcboxes),
      ([t_ for n_, t_ in srcboxes if n_ > 5], [b_ for b_ in shown if len(mb_lines(b_)) > 5]))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['MontyLab: %s; won staying %s of %s, switching %s of %s; see MH_VALS' % (pl(c_, 'game'), fx(Fr(a_), 0), fx(Fr(b_), 0), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 99999) for a_ in (0, 1, 99999) for b_ in (0, 1, 99999)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what MontyLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns of '
      'the runs and %d built at their widest (99,999 games; the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))),
      not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Stay', 'Switch', 'Record', 'Many', 'Help', 'Menu', 'Next', 'Again', 'Set', 'Back']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_),
      labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1975', '1990', '1991', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'MontyLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('MontyLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/MontyLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)

