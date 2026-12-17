#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_Blackjack_beta_ver01.py -- checks Blackjack beta ver01 (17 Dec 2026), a bonus game just for fun, not one of the
Statisticles: blackjack against the dealer with an endless shoe, basic strategy's Hint and a count of decisions by the book,
a histogram of the student's nets beside basic strategy's exact probabilities, and a histogram of many players' nets with
the normal curve's probability of coming out ahead.

Roger, 17 Dec 2026, 07:21 to 07:54 (the header of the program quotes him).

What it checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as Roulette's script.
  A  arithmetic: the tables of basic strategy against extras/games/build/blackjack_model.py (exact fractions), bqBasic for
     every total and dealer's card, bqTot on 600 random hands, the distributions and expected values in the program, an
     independent deal of 300,000 hands of each strategy in Python, 300 hands finished by Stand, Hit and Double against the
     rules, 3,000 deals and their blackjacks, the sampler of many players (mean and variance of a sum of hands for each
     strategy), and the numbers of the page of many players worked out again.
  B  behaviour: every soft key in both states, the forms with every Cancel and refusal, the notes, Esc and Quit during a
     hand, the record page, many players with Esc in the middle, the settings and the seed, the menu, the nine help pages,
     what the program returns, and the pages at their widest numbers.
  D  layout, as Roulette's script.

    python3 extras/games/verify_Blackjack_beta_ver01.py
"""
import os, sys, io, re, json, time, warnings, subprocess, itertools
from fractions import Fraction as Fr
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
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

PROG = os.path.join('extras', 'games', 'Blackjack_beta_ver01.txt')
NAME = 'Blackjack_beta_ver01'
SRC = io.open(PROG, encoding='utf-8').read()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
FAIL, NPASS = [], [0]
MINUS = chr(8722)
K1, K2, K3, K4, K5, K6 = (26, 228), (80, 228), (133, 228), (186, 228), (240, 228), (293, 228)
T0 = time.time()
REDS = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}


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
def unknown_glyphs(text): return [c for c in text if str(ord(c)) not in GW]
def alltext(pg): return [t.text for t in pg.texts]
def pages(h, func): return [p for p in h.pages if p.func == func]
def L(v): return [float(x) for x in v]


ALLC, ALLI, ALLM, ERRS, RUNS, RETS, MENUS = [], [], [], [], [0], [], set()


def fresh(seed=1):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('bqInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of Blackjack(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits, which leaves every page and then the program"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 20000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('Blackjack()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


OV.install()

# ================================================================ S. static
print('=== S. static')
lines = SRC.split('\n')
check('S1 the first line is the pragma, and the header names Blackjack beta ver01, Roger\'s words and the coin', lines[0] == '#pragma mode( separator(.,;) integer(h32) )'
      and 'BLACKJACK - beta ver01' in SRC and 'A casino with only a coin' in SRC and 'written new, from the rules' in SRC)
exp_body = SRC[SRC.index('EXPORT Blackjack()'):]
check('S2 the four Home settings are the first statement after the LOCAL lines of EXPORT Blackjack()',
      re.search(r'EXPORT Blackjack\(\)\nBEGIN\n  LOCAL [^\n]*\n  HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;', SRC) is not None)
code_lines = []
for ln in lines:
    c = re.sub(r'"[^"]*"', '""', ln)
    c = c.split('//')[0]
    code_lines.append(c)
nonascii = [i + 1 for i, c in enumerate(code_lines) if any(ord(ch) > 127 for ch in c)]
check('S3 the code outside strings and comments is ASCII', not nonascii, nonascii[:5])
loc = [(i + 1, len(l.split(';')[0].replace('LOCAL', '').split(','))) for i, l in enumerate(code_lines) if l.strip().startswith('LOCAL ')]
check('S4 every LOCAL line has six names or fewer (%d lines)' % len(loc), all(n <= 6 for _, n in loc), [x for x in loc if x[1] > 6])
inputs_src = re.findall(r'INPUT\(\{(.*?)\}, "', SRC)
check('S5 every field of every INPUT takes numbers only, {name,[0]} (%d forms)' % len(inputs_src),
      inputs_src and all(re.fullmatch(r'(\{\w+,\[0\]\},?)+', f.replace(' ', '')) for f in inputs_src), inputs_src)
defs = [(m.start(), m.group(1)) for m in re.finditer(r'^(bq\w+)\(', SRC, re.M)]
pos = dict((n, p) for p, n in defs)
late = []
for p, n in defs:
    for m in re.finditer(r'\b' + n + r'\(', SRC):
        if m.start() < p and not SRC[max(0, m.start() - 3):m.start()].endswith('// ') and SRC.rfind('\n', 0, m.start()) != m.start() - 1:
            line = SRC[SRC.rfind('\n', 0, m.start()) + 1:SRC.find('\n', m.start())]
            if not line.strip().startswith('//'): late.append((n, SRC.count('\n', 0, m.start()) + 1))
check('S6 every routine is defined above its first call (%d routines)' % len(defs), not late, late[:6])
cs = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', PROG], capture_output=True, text=True)
check('S7 case_scan_v3 --strict reports no error', cs.returncode == 0 and 'ERROR' not in cs.stdout.upper().replace('0 ERRORS', ''), cs.stdout[-600:])
others = sorted(set(os.path.join('programs', f) for f in os.listdir('programs') if f.endswith('.txt')))
others += [os.path.join('extras', 'sudoku', 'Sudoku_beta_ver01.txt')] + sorted(os.path.join('extras', 'showcase', f) for f in os.listdir(os.path.join('extras', 'showcase')) if f.endswith('.txt') and 'beta_ver' in f)
fn = subprocess.run([sys.executable, 'tools/fleet_names_v2.py'] + others + [PROG], capture_output=True, text=True)
mcol = re.search(r'(\d+) collisions', fn.stdout)
check('S8 fleet_names_v2 over the main set, Sudoku, the showcase and Blackjack: 0 collisions (%s)' % (mcol.group(0) if mcol else '?'),
      mcol is not None and mcol.group(1) == '0', fn.stdout[-800:])
quoted = re.findall(r'"([^"]*)"', '\n'.join(l.split('//')[0] if not l.strip().startswith('//') else '' for l in lines))
bad_words = [q for q in quoted if re.search(r'\b(chances?|shares?)\b', q, re.I)]
check('S9 no quoted text says "chance" or "share" (%d texts)' % len(quoted), not bad_words, bad_words)

code_ = '\n'.join(l.split('//')[0] for l in SRC.split('\n'))
code_ = re.sub(r'"[^"]*"', '""', code_)
decl = set()
for m in re.finditer(r'LOCAL ([^;]*);', code_): decl |= {x.strip() for x in m.group(1).split(',')}
for m in re.finditer(r'^(\w+)\(([^)]*)\)\s*\nBEGIN', code_, re.M): decl |= {x.strip() for x in m.group(2).split(',') if x.strip()}
assigned = {m.group(1) for m in re.finditer(r'\b([A-Za-z]\w*)(?:\([^()]*\))?\s*:=', code_)}
undecl = sorted(assigned - decl - {'HSeparator', 'HFormat', 'HAngle', 'Entry'})
check('S10 every name the program assigns is declared, in a LOCAL line or as a parameter (%d names assigned)' % len(assigned), not undecl, undecl)

# ================================================================ A. arithmetic
print('=== A. arithmetic')
sys.path.insert(0, os.path.join(HERE, 'build'))
import blackjack_model as M  # noqa: E402
import random as _r
dists = [M.hand_dist(M.STRATS[k]) for k in ('basic', 'copy', 'nobust')]
evs = [float(M.ev(d)) for d in dists]
hard, soft, hardL, softL = M.basic_tables()
code = {1: 'H', 2: 'S', 3: 'D'}
h = fresh()
tabs = {'bqHard': [hard[t] for t in range(5, 22)], 'bqSoft': [soft[t] for t in range(13, 22)],
        'bqHardL': [hardL[t] for t in range(5, 22)], 'bqSoftL': [softL[t] for t in range(13, 22)]}
okt = all([str(x) for x in G(h, k)] == [''.join(code[a] for a in row) for row in v] for k, v in tabs.items())
check('A1 the four tables of basic strategy in the program are blackjack_model.py\'s, which works out every decision\'s expected value in '
      'exact fractions', okt)
ups = list(range(2, 11)) + [1]
bad = []
for up in ups:
    for t in range(5, 21):
        for can in (0, 1):
            cards = [10, t - 10] if t >= 12 else [t - 2, 2] if t > 4 else [2, 2]
            if t in (12, 13) and False: pass
            if t >= 12 and t - 10 == 1: cards = [9, 3]
            if t >= 12 and t - 10 >= 2: cards = [10, t - 10] if t - 10 <= 10 else [10, t - 10]
            if t < 12: cards = [t - 2, 2] if t - 2 != 1 else [3, 2]
            if sum(min(c, 10) for c in cards) != t or 1 in cards: continue
            setg(h, 'bqYou', [float(c) for c in cards]); setg(h, 'bqDlr', [float(up), 5.0])
            got = int(h.execute('bqBasic(%d)' % can))
            want = M.basic_action(t, False, up, bool(can))
            if got != want: bad.append(('hard', t, up, can, got, want))
    for t in range(13, 21):
        for can in (0, 1):
            setg(h, 'bqYou', [1.0, float(t - 11)]); setg(h, 'bqDlr', [float(up), 5.0])
            got = int(h.execute('bqBasic(%d)' % can))
            want = M.basic_action(t, True, up, bool(can))
            if got != want: bad.append(('soft', t, up, can, got, want))
check('A2 bqBasic gives basic strategy\'s action for every hard total from 5 to 20 and soft total from 13 to 20, against every dealer\'s card, '
      'with doubling allowed and not', not bad, bad[:6])
rng = _r.Random(5); bad = []
for _ in range(600):
    cards = [rng.randint(1, 13) for _ in range(rng.randint(1, 8))]
    tot, s_ = M.add(0, False, min(cards[0], 10))
    for c in cards[1:]: tot, s_ = M.add(tot, s_, min(c, 10))
    got = [int(x) for x in h.execute('bqTot({%s})' % ', '.join(map(str, cards)))]
    if got != [tot, int(s_)]: bad.append((cards, got, tot, s_))
check('A3 bqTot gives the total and the softness of 600 random hands of 1 to 8 cards as the model counts them', not bad, bad[:4])
dl = [L(x) for x in G(h, 'bqDist')]
err1 = max(abs(dl[0][i] - float(dists[0][o])) for i, o in enumerate(M.OUT))
errc = max(abs(dl[3 + s][i] - float(sum(dists[s][o2] for o2 in M.OUT[:i + 1]))) for s in range(3) for i in range(6))
check('A4 the exact distributions in the program (basic strategy\'s probabilities and the three strategies\' cumulative ones, each ending at '
      '1) agree with the fractions to 1E-11 (worst %.1e, %.1e); the nets are -2, -1, 0, 1, 1.5 and 2 bets' % (err1, errc),
      err1 < 1e-11 and errc < 1e-11 and all(dl[3 + s][5] == 1 for s in range(3)) and dl[1] == [-2, -1, 0, 1, 1.5, 2] and dl[2] == [-4, -2, 0, 2, 3, 4])
check('A5 the expected values in the program: %s' % L(G(h, 'bqEV')), max(abs(a - b) for a, b in zip(L(G(h, 'bqEV')), evs)) < 1e-11
      and max(abs(a - b) for a, b in zip(L(G(h, 'bqSD')), [float(M.var(d)) ** .5 for d in dists])) < 1e-11)


# an independent check of the model: hands dealt card by card in Python, by the rules, and played by the strategies
def play(rng, strat):
    card = lambda: min(rng.randint(1, 13), 10)
    def tot(cs):
        t = sum(cs); return (t + 10, True) if 1 in cs and t + 10 <= 21 else (t, False)
    p = [card(), card()]; d = [card(), card()]
    pt, dt = tot(p)[0], tot(d)[0]
    if dt == 21: return 0 if pt == 21 else -1
    if pt == 21: return 1.5
    mult = 1
    while True:
        t, s_ = tot(p)
        if t > 21: return -mult
        a = strat(t, s_, d[0], len(p) == 2) if t < 21 else 2
        if a == 2: break
        p.append(card())
        if a == 3:
            mult = 2
            if tot(p)[0] > 21: return -2
            break
    while tot(d)[0] < 17: d.append(card())
    t, dt = tot(p)[0], tot(d)[0]
    if dt > 21 or t > dt: return mult
    return -mult if t < dt else 0


mc = []
for k, nm in enumerate(('basic', 'copy', 'nobust')):
    rng = _r.Random(100 + k)
    tbl = {}
    st = M.STRATS[nm]
    fast = lambda t, s_, u, f, st=st: tbl.setdefault((t, s_, u, f), st(t, s_, u, f))
    xs = [play(rng, fast) for _ in range(300000)]
    m_ = sum(xs) / len(xs); sd_ = (sum((x - m_) ** 2 for x in xs) / (len(xs) - 1)) ** .5
    mc.append((nm, m_, abs(m_ - evs[k]) / (sd_ / len(xs) ** .5)))
check('A6 300,000 hands of each strategy dealt card by card in Python, by the rules, agree with the exact expected values (%s)'
      % '; '.join('%s %.5f against %.5f, z = %.2f' % (n, m, e, z) for (n, m, z), e in zip(mc, evs)), all(z < 3.5 for n, m, z in mc))


def outcome(you, dlr, mult):
    t = M.add(0, False, 0)
    def tot(cs):
        cs = [min(c, 10) for c in cs]; t = sum(cs); return t + 10 if 1 in cs and t + 10 <= 21 else t
    pt, dt = tot(you), tot(dlr)
    if pt > 21: return -mult
    if dt > 21 or pt > dt: return mult
    return -mult if pt < dt else 0


rng = _r.Random(9); bad = []
VALS = [-2, -1, 0, 1, 1.5, 2]
for i in range(300):
    h = fresh(seed=i)
    you = [rng.randint(1, 13) for _ in range(2)]
    while min(sum(min(c, 10) for c in you), 99) >= 21 or (1 in you and 10 in [min(c, 10) for c in you]): you = [rng.randint(1, 13) for _ in range(2)]
    dlr = [rng.choice([2, 3, 4, 5, 6, 7, 8, 9]), rng.randint(2, 9)]
    setg(h, 'bqYou', [float(c) for c in you]); setg(h, 'bqDlr', [float(c) for c in dlr]); setg(h, 'bqYouS', [1.0, 2.0]); setg(h, 'bqDlrS', [3.0, 4.0])
    setg(h, 'bqSt', 1); setg(h, 'bqHole', 1); setg(h, 'bqBetA', 5.0)
    act = ['bqStand()', 'bqHit()', 'bqDouble()'][i % 3]
    h.execute(act)
    y2 = [int(x) for x in G(h, 'bqYou')]; d2 = [int(x) for x in G(h, 'bqDlr')]
    out = [int(x) for x in G(h, 'bqOut')]
    mult = 2 if act == 'bqDouble()' else 1
    if act == 'bqHit()' and int(G(h, 'bqSt')) == 1: continue
    want = outcome(y2, d2, mult)
    got = VALS[out.index(1)] if sum(out) == 1 else None
    dsum = lambda cs: (lambda t: t + 10 if 1 in [min(c, 10) for c in cs] and t + 10 <= 21 else t)(sum(min(c, 10) for c in cs))
    ok_ = got == want and float(G(h, 'bqChips')) == 100 + 5 * want and (dsum(d2) >= 17 or dsum(y2) > 21) and int(G(h, 'bqHole')) == 0
    if not ok_: bad.append((act, you, dlr, y2, d2, got, want, G(h, 'bqChips')))
check('A7 300 hands set up and finished by Stand, Hit or Double: the dealer draws to 17 or more, and the net and the chips are as the rules give '
      'them from the final cards', not bad, bad[:3])
h = fresh(seed=3)
cnt = {'dbj': 0, 'pbj': 0, 'both': 0, 'open': 0}; bad = []
for i in range(3000):
    setg(h, 'bqSt', 0); setg(h, 'bqChips', 100.0); setg(h, 'bqOut', [0.0] * 6)
    bj0 = int(G(h, 'bqBJs'))
    h.execute('bqDeal()')
    you = [min(int(x), 10) for x in G(h, 'bqYou')]; dlr = [min(int(x), 10) for x in G(h, 'bqDlr')]
    pbj = sorted(you) == [1, 10]; dbj = sorted(dlr) == [1, 10]
    out = [int(x) for x in G(h, 'bqOut')]
    st_ = int(G(h, 'bqSt'))
    if dbj and pbj: k = 'both'; good = st_ == 0 and out[2] == 1
    elif dbj: k = 'dbj'; good = st_ == 0 and out[1] == 1
    elif pbj: k = 'pbj'; good = st_ == 0 and out[4] == 1
    else: k = 'open'; good = st_ == 1 and sum(out) == 0
    good = good and int(G(h, 'bqBJs')) - bj0 == int(pbj)
    cnt[k] += 1
    if not good: bad.append((you, dlr, out, st_))
check('A8 3,000 deals: a dealer\'s blackjack ends the hand at once (a push against yours: %d; a loss: %d), yours pays 3 to 2 (%d), and the '
      'rest wait for you (%d); every blackjack of yours is counted' % (cnt['both'], cnt['dbj'], cnt['pbj'], cnt['open']), not bad and cnt['pbj'] > 100, bad[:3])
okm = []
for ms in (1, 2, 3):
    h = fresh(seed=20 + ms)
    setg(h, 'bqMS', float(ms)); setg(h, 'bqMP', 500.0); setg(h, 'bqMH', 40.0)
    h.execute('bqManyRun()')
    md = [int(x) / 2 for x in G(h, 'bqMD')]
    m_ = sum(md) / len(md); v_ = sum((x - m_) ** 2 for x in md) / (len(md) - 1)
    z = (m_ - 40 * evs[ms - 1]) / ((40 * float(M.var(dists[ms - 1]))) ** .5 / len(md) ** .5)
    vr = v_ / (40 * float(M.var(dists[ms - 1])))
    okm.append((ms, round(z, 2), round(vr, 3), abs(z) < 3.5 and 0.85 < vr < 1.15 and all(float(2 * x).is_integer() for x in md)))
check('A9 Many players draws each hand from the strategy\'s distribution: 500 players of 40 hands each, for each strategy, have the expected mean '
      '(z) and variance (ratio) of a sum of 40 hands: %s' % okm, all(x[3] for x in okm), okm)
h = fresh(seed=7)
h.execute('bqManyRun()'); h.execute('bqManyDraw()')
mp = pages(h, 'bqManyDraw')[0]
md = [int(x) / 2 for x in G(h, 'bqMD')]
m_ = sum(md) / len(md); sd = (sum((x - m_) ** 2 for x in md) / (len(md) - 1)) ** 0.5; hw = 1.959964 * sd / len(md) ** 0.5
sg = lambda v: ('+%.2f' % v) if round(v, 2) > 0 else (MINUS + '%.2f' % -v) if round(v, 2) < 0 else '0.00'
ahead = sum(1 for x in md if x > 0)
e50 = 50 * evs[0]
pn = SS.norm.cdf((e50 - 0.25) / (float(M.var(dists[0])) ** .5 * 50 ** .5))
want = ['Average net %s; 95%% CI %s to %s' % (sg(m_), sg(m_ - hw), sg(m_ + hw)),
        'Expected net %s (dashed); the CI %s it.' % (sg(e50), 'holds' if m_ - hw <= e50 <= m_ + hw else 'misses'),
        'Ahead: %d of 200 (%.1f%%); the normal curve: %.3f' % (ahead, 100 * ahead / 200, pn)]
check('A10 Many players (200 players of 50 hands, basic strategy): the average net, its 95%% CI, the expected net, and the players ahead beside '
      'the normal curve\'s probability (%.3f), worked out again from the players\' nets' % pn, len(md) == 200 and all(w in alltext(mp) for w in want), (alltext(mp), want))

# ================================================================ B. behaviour
print('=== B. behaviour')


h = fresh(seed=6)
rng = _r.Random(6); nets = 0.0; bets = 0
for i in range(400):
    bet = rng.choice([1, 2, 5, 10]); setg(h, 'bqBetA', float(bet)); setg(h, 'bqChips', 1000.0)
    out0 = [int(x) for x in G(h, 'bqOut')]
    h.execute('bqDeal()')
    while int(G(h, 'bqSt')) == 1:
        h.execute(rng.choice(['bqHit()', 'bqStand()', 'bqDouble()', 'bqHint()']))
    out1 = [int(x) for x in G(h, 'bqOut')]
    k = [a - b for a, b in zip(out1, out0)].index(1)
    nets += VALS[k] * bet; bets += bet
    if abs(float(G(h, 'bqChips')) - (1000 + VALS[k] * bet)) > 1e-9: break
check('B1 400 hands of random bets, played with Hit, Stand, Double and Hint at random: each hand changes the chips by its net times its bet, and the '
      'record counts the hands (%d), the chips bet (%d) and the decisions (%d, %d by the book)' % (int(G(h, 'bqHands')), int(G(h, 'bqBetT')), int(G(h, 'bqDec')), int(G(h, 'bqBook'))),
      i == 399 and int(G(h, 'bqHands')) == 400 and int(G(h, 'bqBetT')) == bets and 0 < int(G(h, 'bqBook')) < int(G(h, 'bqDec')))
hpg = [t for p in h.pages for t in alltext(p) if t.startswith('Basic strategy says')]
hints = set()
for sd in range(12):
    h, res, err = run(lambda h: (h.tap(*K1), h.tap(*K4), h.tap(*K2)), seed=sd)
    hints |= set(t for p in h.pages for t in alltext(p) if t.startswith('Basic strategy says'))
hints = sorted(hints)
h = fresh(seed=1)
setg(h, 'bqYou', [10.0, 6.0]); setg(h, 'bqDlr', [10.0, 5.0]); setg(h, 'bqSt', 1); h.execute('bqHint()'); n16 = G(h, 'bqNote')
setg(h, 'bqYou', [6.0, 5.0]); setg(h, 'bqDlr', [6.0, 5.0]); h.execute('bqHint()'); n11 = G(h, 'bqNote')
setg(h, 'bqYou', [10.0, 3.0]); setg(h, 'bqDlr', [4.0, 5.0]); h.execute('bqHint()'); n13 = G(h, 'bqNote')
hints += [n16, n11, n13]
check('B2 Hint names basic strategy\'s action in the note on the table (in 12 runs: %s), and for 16 against a 10, 11 against a 6 and 13 against a 4 '
      'it says hit, double and stand' % hints[:-3], hints[:-3] and set(hints[:-3]) <= {'Basic strategy says: hit.', 'Basic strategy says: stand.', 'Basic strategy says: double.'}
      and hints[-3:] == ['Basic strategy says: hit.', 'Basic strategy says: double.', 'Basic strategy says: stand.'], hints)
h, res, err = run(lambda h: (h.tap(*K2), h.answer(CANCEL), h.tap(*K2), h.answer([0]), h.tap(*K2), h.answer([101]), h.tap(*K2), h.answer([2.5]),
                             h.tap(*K2), h.answer([100]), h.tap(*K1), h.tap(*K2)), seed=4)
mb = [m.text for m in h.msgboxes]
check('B3 Bet: Cancel changes nothing; 0, 101 and 2.5 are refused with a sentence; 100 is taken and a hand of 100 is played', mb == ['The bet must be a whole number of chips from 1 to 100, so it was not changed.'] * 3
      and int(G(h, 'bqBetA')) == 100 and int(G(h, 'bqHands')) == 1 and not err, (mb, err))
h, res, err = run(lambda h: (h.tap(*K2), h.answer([60]), h.tap(*K1), h.tap(*K3), [h.tap(*K2) for _ in range(3)], h.tap(*K1), h.tap(*K3), h.tap(*K2), h.tap(*K2)), seed=31)
notes = sorted(set(t for p in h.pages for t in alltext(p) if t.startswith('Doubling needs') or t.startswith('The bet is more') or t.startswith('No chips')))
check('B4 with a bet of 60 and 100 chips, Double is refused for want of chips, with a note; a bet above the chips is not dealt (%s)' % notes,
      any(n.startswith('Doubling needs 120 chips') for n in notes) and not err, notes)
h = fresh(seed=4)
setg(h, 'bqYou', [2.0, 3.0, 4.0]); setg(h, 'bqDlr', [5.0, 6.0]); setg(h, 'bqSt', 1); setg(h, 'bqBetA', 1.0)
h.execute('bqDouble()'); n1 = G(h, 'bqNote')
setg(h, 'bqChips', 0.0); setg(h, 'bqSt', 0); setg(h, 'bqNote', ''); h.execute('bqDeal()'); n2 = G(h, 'bqNote')
setg(h, 'bqChips', 1000000.0); setg(h, 'bqNote', ''); h.execute('bqDeal()'); n3 = G(h, 'bqNote')
setg(h, 'bqChips', 100.0); setg(h, 'bqHands', 99999.0); setg(h, 'bqNote', ''); h.execute('bqDeal()'); n4 = G(h, 'bqNote')
check('B5 the notes: Double after two cards, no chips, 1,000,000 chips and 99,999 hands (%s; %s; %s; %s)' % (n1, n2, n3, n4),
      n1.startswith('You can double only') and n2.startswith('No chips left') and n3.startswith('You broke the bank') and n4.startswith('99,999 hands'))
h, res, err = run(lambda h: (h.tap(*K1), h.press('Esc'), h.tap(*K6), h.choose(7), h.tap(*K6), h.choose(5), h.tap(*K2)), seed=8)
nn = [t for p in h.pages for t in alltext(p) if t.startswith('Finish this hand first')]
ne = [t for p in h.pages for t in alltext(p) if t.startswith('Esc again to leave; this hand will not count.')]
check('B6 during a hand, one Esc says that a second leaves (%d), Quit and Start a new game say to finish the hand first (%d), and the hand goes on' % (len(ne), len(nn)),
      len(ne) == 1 and len(nn) >= 2 and int(G(h, 'bqHands')) == 1 and not err, (ne, nn, err))
h, res, err = run(lambda h: (h.tap(*K1), h.press('Esc'), h.press('Esc')), seed=8)
check('B6b during a hand, two Escs leave the game, the hand not counted (%s)' % res,
      str(res).startswith('Blackjack: 0 hands; chips 100; net 0') and not err, (res, err))
h, res, err = run(lambda h: (h.tap(*K1), h.press('Esc'), h.tap(*K4), h.press('Esc'), h.tap(*K2)), seed=8)
check('B6c an Esc, then another key, then an Esc: the second Esc only warns again, and the hand goes on',
      sum(1 for p in h.pages for t in alltext(p) if t.startswith('Esc again to leave')) == 2 and int(G(h, 'bqHands')) == 1 and not err, err)
h, res, err = run(lambda h: (h.tap(*K3), h.tap(*K5), h.press('Esc'), h.tap(*K6), [(h.tap(*K1), h.tap(*K2)) for _ in range(6)], h.tap(*K3), h.tap(*K6)), seed=4)
rp = pages(h, 'bqRecDraw')
check('B7 Hands: with no hands it says so; Help and Esc come back; after 6 hands it shows the record; Back goes back (%d pages)' % len(rp),
      len(rp) >= 3 and 'No hands yet: play a few, then come back.' in alltext(rp[0]) and any('Your hands: 6 hands' in alltext(p) for p in rp) and not err)
rec = [p for p in rp if 'Your hands: 6 hands' in alltext(p)][0]
out = [int(x) for x in G(h, 'bqOut')]
avg = sum(o * v for o, v in zip(out, VALS)) / 6
sg3 = lambda v: ('+%.3f' % v) if round(v, 3) > 0 else (MINUS + '%.3f' % -v) if round(v, 3) < 0 else '0.000'
check('B8 the record\'s average net a hand (%s) and its blackjacks, worked out again from the counts' % sg3(avg),
      any(t.startswith('Your average net a hand: %s bets; basic strategy: %s0.0109.' % (sg3(avg), MINUS)) for t in alltext(rec))
      and any(t.startswith('Blackjacks: %d of 6 hands' % int(G(h, 'bqBJs'))) for t in alltext(rec)), alltext(rec))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.choose(0), h.tap(*K2), h.choose(2), h.answer(CANCEL), h.tap(*K2), h.choose(2), h.answer([19, None]),
                             h.tap(*K2), h.choose(2), h.answer([None, 201]), h.tap(*K2), h.choose(2), h.answer([500, 100]), h.tap(*K2), h.choose(3), h.answer([100, 100]),
                             h.tap(*K1), h.press('Enter'), h.tap(*K5), h.press('Esc'), h.tap(*K6)), seed=4)
mp = pages(h, 'bqManyDraw'); mb = [m.text for m in h.msgboxes]
check('B9 Many players: Esc on Set\'s menu and Cancel on its form change nothing; 19 players, 201 hands and 500 times 100 are refused; never bust '
      'with 100 players of 100 hands is played; Again and Enter play again; Help and Back (%d pages)' % len(mp),
      mb == ['The players must be a whole number from 20 to 500, so nothing was changed.', 'Each player\'s hands must be a whole number from 10 to 200, so nothing was changed.',
             'The players times their hands must be 20,000 or fewer, to keep the wait short, so nothing was changed.']
      and any('Each played 100 hands of 1 chip: never bust.' in alltext(p) for p in mp) and len(mp) >= 4 and not err, (mb, [alltext(p)[:2] for p in mp]))
h, res, err = run(lambda h: (h.tap(*K4), h.tap(*K2), h.choose(1), h.answer([500, 40]), h.press('Esc', anytime=True)), seed=4)
mk = int(G(h, 'bqMK'))
check('B10 Esc in the middle of 500 players stops them after 20 or more, and the page counts the players who played (%d)' % mk,
      20 <= mk < 500 and any(('Many players: %d players' % mk) in alltext(p) for p in pages(h, 'bqManyDraw')) and not err)
h, res, err = run(lambda h: (h.tap(*K6), h.choose(0), h.tap(*K6), h.choose(4), h.answer(CANCEL), h.tap(*K6), h.choose(4), h.answer([0.5]),
                             h.tap(*K6), h.choose(4), h.answer([42])), seed=4)
mb = [m.text for m in h.msgboxes]
check('B11 Settings: Esc on the menu and Cancel on the form change nothing; a seed of 0.5 is refused; seed 42 starts a new game with a note',
      mb == ['The seed must be a whole number from 0 to 9,999, so nothing was changed.'] and int(G(h, 'bqSeed')) == 42
      and any('A new game with the new seed.' in alltext(p) for p in h.pages) and not err, mb)


def seeded(h):
    h.tap(*K6); h.choose(4); h.answer([42])
    for _ in range(5): h.tap(*K1); h.tap(*K2)


h1, r1, e1 = run(seeded, seed=1); h2, r2, e2 = run(seeded, seed=2)
check('B12 the same seed (42) gives the same cards on two runs whose own seeds differ (%s)' % [int(x) for x in G(h1, 'bqOut')],
      [int(x) for x in G(h1, 'bqOut')] == [int(x) for x in G(h2, 'bqOut')] and float(G(h1, 'bqChips')) == float(G(h2, 'bqChips')) and int(G(h1, 'bqHands')) == 5)
h, res, err = run(lambda h: (h.tap(*K6), h.choose(3), h.press('Esc'), h.tap(*K6), h.choose(5), h.tap(*K6), h.choose(1), h.press('Esc'),
                             h.tap(*K6), h.choose(2), h.press('Esc'), h.tap(*K6), h.choose(6), h.press('Esc'), h.tap(*K6), h.choose(7)), seed=4)
why = [p for p in h.pages if 'Why the casino comes out ahead' in alltext(p)]
check('B13 the menu: Why the casino comes out ahead (3); Start a new game (5) with its note; Your hands (1); Many players (2); Help (6); Quit (7) '
      'ends the program with its line', len(why) == 1 and any('A new game: 100 chips again.' in alltext(p) for p in h.pages)
      and bool(pages(h, 'bqRecDraw')) and bool(pages(h, 'bqManyDraw')) and res is not None and res.startswith('Blackjack: 0 hands; chips 100') and not err, (res, err))
okh, hp_titles = True, []
for stop in range(1, 10):
    h, res, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 9 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'bqPgEnd' for t in alltext(p) if re.match(r'(Blackjack help )?\d/9:', t)]
    okh = okh and len(t_) == stop and not err
    hp_titles = t_
check('B14 the nine help pages, in order, each left by Esc: %s' % hp_titles, okh and len(hp_titles) == 9 and 'A casino with only a coin' in hp_titles[2]
      and 'Where probability began' in hp_titles[7] and 'Gosset and the brewery' in hp_titles[8])
h, res, err = run(lambda h: (h.press('Esc'),), seed=4)
check('B15 Esc between hands ends the program with its line (%r)' % res, res == 'Blackjack: 0 hands; chips 100; net 0; basic strategy expects 0.00' and not err)
# the widest pages
h = fresh(seed=9)
setg(h, 'bqChips', 1003399.5); setg(h, 'bqBetA', 100.0); setg(h, 'bqHands', 99999.0); setg(h, 'bqBetT', 9999900.0); setg(h, 'bqSt', 0)
setg(h, 'bqYou', [1.0, 1.0, 1.0, 1.0, 2.0, 2.0, 2.0, 2.0, 3.0, 3.0, 4.0]); setg(h, 'bqYouS', [1.0, 2.0, 3.0, 4.0] * 2 + [1.0, 2.0, 3.0])
setg(h, 'bqDlr', [6.0, 1.0, 1.0, 1.0, 1.0, 2.0, 2.0, 2.0]); setg(h, 'bqDlrS', [1.0, 2.0, 3.0, 4.0] * 2)
setg(h, 'bqRes', "The dealer's 21 beats 20. You lose 100."); setg(h, 'bqResC', 0xFFC8C8)
setg(h, 'bqNote', 'You broke the bank, 1,000,000 chips: a new game?')
h.execute('bqTable()')
setg(h, 'bqNote', ''); setg(h, 'bqChips', 0.5); setg(h, 'bqRes', 'You doubled and bust. You lose 200.'); h.execute('bqTable()')
setg(h, 'bqOut', [9999.0, 40000.0, 10000.0, 30000.0, 5000.0, 5000.0]); setg(h, 'bqHands', 99999.0); setg(h, 'bqDec', 199999.0); setg(h, 'bqBook', 199998.0); setg(h, 'bqBJs', 5000.0)
h.execute('bqRecDraw()')
for ms, mp_, mh in ((1, 100, 200), (2, 500, 40), (3, 20, 10), (1, 500, 40)):
    setg(h, 'bqMS', float(ms)); setg(h, 'bqMP', float(mp_)); setg(h, 'bqMH', float(mh))
    h.execute('bqManyRun()'); h.execute('bqManyDraw()')
h.execute('bqWhy()')
wide_txt = [t for p in h.pages for t in alltext(p)]
check('B16 the pages at their widest numbers were drawn (1,003,399.5 chips, 9,999,900 chips bet, 11 cards in a hand, 99,999 hands in the record, '
      '500 players and 200 hands): %d texts' % len(wide_txt), any('Chips 1,003,399.5' in t for t in wide_txt) and any('99,999 hands' in t for t in wide_txt), wide_txt[-10:])
cardx = [s.args[0] for p in h.pages for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 33]
check('B17 the cards of a hand of 11 fit the table: every card from x = 10 to 309 (%d cards drawn)' % len(cardx), cardx and min(cardx) >= 10 and max(cardx) + 33 <= 309)

# ================================================================ D. layout
print('=== D. layout over every screen above')
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']]
    firm += [(x['text'][:30], 'off the screen') for x in f['overruns'] if x['firm']]
    firm += [(x.get('text', '')[:30], 'straddles a frame') for x in f.get('straddles', []) if x.get('firm')]
check('D1 no overlap, no row too close to the next, no text across a frame\'s edge and none off the screen (text_overlap_v1 over %d different screens)'
      % sum(len(r_['screens']) for r_ in OV.RECORDS.values()), not firm, firm[:6])
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t_, f, w, px(t_, f)) for t_, f, w, x in dist if w is not None and px(t_, f) > w]
off = [(t_, f, x, px(t_, f)) for t_, f, w, x in dist if x + px(t_, f) > 320 or x < 0]
unk = sorted(set(c_ for t_, f, w, x in dist for c_ in unknown_glyphs(t_)))
wid = [(t_, w) for t_, f, w, x in dist if w is not None and (w != int(w) or w < 0)]
check('D2 every text drawn above (%d different ones) is no wider than its width argument and ends inside the screen, at the glyph widths measured on '
      'the Virtual Calculator; every glyph was measured; every width is whole and 0 or more' % len(dist), not over and not off and not unk and not wid,
      (over[:6], off[:4], unk, wid[:3]))
longi = sorted(set(i for c_ in ALLC for i in c_.items if len(i) > 30))
ctitles = sorted(set(c_.title for c_ in ALLC))
labs = sorted(set(l for i in ALLI for l in i.labels)); helps = sorted(set(x for i in ALLI for x in i.helps)); ititles = sorted(set(i.title for i in ALLI))
check('D3 the dialogs: no menu item longer than 30 characters, eight items at most; menu titles %s within 31; the forms\' labels %s within 14, '
      'their help lines (the longest %d) within 47, their titles %s within 31' % (ctitles, labs, max(len(x) for x in helps), ititles),
      not longi and max(len(c_.items) for c_ in ALLC) <= 8 and max(len(t) for t in ctitles) <= 31 and max(len(l) for l in labs) <= 14
      and max(len(x) for x in helps) <= 47 and max(len(t) for t in ititles) <= 31, (longi, labs, helps, ititles))
msgs = re.findall(r'bqMsg\("([^"]*)"\)', SRC)
srcboxes = [(len(mb_lines(t_)), t_) for t_ in msgs]
shown = sorted(set(ALLM))
check('D4 every message box takes five lines or fewer as the calculator sets its words: the %d boxes of the source (the most lines %d) and the %d '
      'different boxes shown' % (len(srcboxes), max(n for n, t in srcboxes), len(shown)), all(n <= 5 for n, t in srcboxes) and all(len(mb_lines(b)) <= 5 for b in shown),
      [t for n, t in srcboxes if n > 5])
check('D5 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['Blackjack: %s; chips %s; net %s; basic strategy expects %s' % (s, c, n, e) for s in ('0 hands', '1 hand', '99,999 hands')
         for c, n in (('0.5', MINUS + '99.5'), ('1,003,399.5', '1,003,299.5'), ('100', '0')) for e in ('0.00', MINUS + '108,672.11')]
bad_sweep = [r for r in sweep + RETS if len(returned_lines(NAME, r)) > 5 or any(l.rstrip()[-1:] in '<>=' for l in returned_lines(NAME, r))]
check('D6 what Blackjack returns fits the Program Catalog\'s box (five lines or fewer, none ending in a sign), for the %d returns of the runs and %d '
      'built at their widest' % (len(RETS), len(sweep)), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D7 every soft key\'s label fits its slot, none wider than "Double" at font 3: %s' % [(l_, px(l_, 3)) for l_ in labels_],
      all(px(l_, 3) <= 48 for l_ in labels_) and 'Double' in labels_, labels_)
st = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D8 screen_text_v1 finds no text against the rules for a statistic\'s letter', st.returncode == 0, st.stdout[-500:])

print('\n%d passed, %d failed (%.0f s)' % (NPASS[0], len(FAIL), time.time() - T0))
for f in FAIL: print('  FAILED: ' + f)
sys.exit(1 if FAIL else 0)
