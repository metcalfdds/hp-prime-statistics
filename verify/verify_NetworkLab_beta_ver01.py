#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_NetworkLab_beta_ver01.py -- checks NetworkLab beta ver01 (5 Dec 2026, round 53), a candidate for the research methods part: a small
network of people and the ties between them, with the person who has the most ties and the go-between, the person who stands between the most
pairs of other people; the student taps to add or remove a tie or a person.

Roger, 5 Dec 2026, 20:13: "go ahead and work on the rest of the programs".

What this script checks, in the PC harness (ppl_run_v3e; nothing here is device evidence):
  S  static, as CorrLab's script, with help pages 2 and 4 against verify/round53/source_facts_NetworkLab.json.
  A  arithmetic: the network of the start against the header's list of ties; every number of the page against NetworkX for 400 random networks
     (each person's ties, each person's betweenness, the pieces of the network, the person with the most ties, the go-between, and the pieces
     without the go-between); the help pages' numbers and examples; the taps' routines against a model; and the page as drawn, tie by tie and
     person by person, with each of its sentences.
  B  behaviour: every soft key and tap in whole runs, a tie added and removed, a person added and removed, each refusal, the menu, the four
     help pages, NK_VALS and the returned line.
  D  layout, and Z the checked file, as CorrLab's script.

    python3 verify/verify_NetworkLab_beta_ver01.py            (under a minute)
    python3 verify/verify_NetworkLab_beta_ver01.py --no-zip   (before the checked file exists)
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

PROG = os.path.join('programs', 'NetworkLab_beta_ver01.txt')
NAME = 'NetworkLab_beta_ver01'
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
    """an exact number's text as zjF writes it: rounded once to d decimals, a half away from zero, with commas; the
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
    h.execute('zjInit()')
    return h


def run(script=None, seed=0, setup=None):
    """a whole run of NetworkLab(): the opening page takes the first key, then the script; when the script is used up the
    harness presses Esc whenever the program waits"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    if setup: setup(h)
    h.press('Enter')
    if script: script(h)
    try: res = h.execute('NetworkLab()'); err = None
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
check('S1 the first line is the pragma; the header names NetworkLab beta ver01, its date, Roger\'s words and this script; the welcome page '
      'says "beta ver01"; no line names a later version',
      lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// NETWORKLAB - beta ver01' in SRC
      and '// beta ver01 (5 Dec 2026): first version' in SRC and '"go ahead and work on the rest of the programs"' in SRC
      and 'verify_NetworkLab_beta_ver01.py checks every number' in SRC and 'TEXTOUT_P("beta ver01", G1, 244, 14, 1, zjGRAY, 64);' in SRC
      and not re.findall(r'beta ver0[2-9]', SRC))
m = re.search(r'EXPORT NetworkLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement of NetworkLab() after its LOCAL lines sets the book\'s four Home settings',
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
others = sorted(p_ for p_ in glob.glob('candidates/*.txt') if 'NetworkLab' not in p_)
fn2 = subprocess.run([sys.executable, os.path.join('tools', 'fleet_names_v2.py')] + sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)]) + others + [PROG],
                     capture_output=True, text=True)
check('S6 only NetworkLab() and NK_VALS are EXPORTed; the other %d routines begin with zj, none spelled like a built-in or the program\'s name '
      'ignoring case; case_scan_v3 --strict finds nothing; fleet_names_v2 over programs/, candidates/ and NetworkLab finds no clash (%s)'
      % (len(heads) - 1, fn2.stdout.strip()[-90:]),
      exports == ['NK_VALS', 'NetworkLab'] and all(n.startswith('zj') for n in heads if n != 'NetworkLab') and len(set(n.lower() for n in heads)) == len(heads)
      and not [n for n in heads if n.lower() in names_b] and cs3.returncode == 0 and 'CASE' not in cs3.stdout and 'SAME-NAME' not in cs3.stdout
      and '0 collisions, 0 untagged, 0 mixed-tag files, 0 built-in matches' in fn2.stdout, (exports, cs3.stdout[-300:], fn2.stdout[-300:]))
mine = set(n.lower() for n in heads + fvars if n != 'NetworkLab')
theirs = {}
for p_ in sorted([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others + glob.glob('extras/*/*.txt')):
    for w_ in set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', re.sub(r'"[^"\n]*"', '', re.sub(r'//[^\n]*', '', io.open(p_, encoding='utf-8', errors='ignore').read())))):
        if w_.lower() in mine or w_.lower() in ('nk_vals', 'networklab'): theirs.setdefault(w_.lower(), []).append(os.path.basename(p_))
check('S7 none of NetworkLab\'s %d routines, %d variables of the file, NK_VALS and NetworkLab is spelled, ignoring case, like any word of the other %d '
      'programs and the extras' % (len(heads), len(fvars), len([p_ for p_ in glob.glob('programs/*.txt') if os.path.basename(p_) != os.path.basename(PROG)] + others)), not theirs, theirs)
msgs = re.findall(r'zjMsg\((.*)\);', SRC)
check('S8 the program shows no message box: MSGBOX is called only in zjMsg, the helper, which nothing calls',
      len(msgs) == 0 and SRC.count('MSGBOX(') == 1 and SRC.count('zjMsg(') == 1, msgs)
called = set(re.findall(r'\b(zj[A-Za-z0-9]*)\(', code))
defined = set(n for n in heads if n.startswith('zj'))
check('S9 every routine is called somewhere and every routine called is defined before its first call (%d routines)' % len(defined),
      called >= defined and all(code.index(n + '(') == code.index('\n' + n + '(') + 1 for n in defined),
      (defined - called, [n for n in defined if code.index(n + '(') != code.index('\n' + n + '(') + 1]))
flsrc = subprocess.run(['git', 'show', '6e4359648907c3ae22f3616347ef9bf452c21d65:candidates/FishLab_beta_ver02.txt'], capture_output=True).stdout.decode('utf-8')


def body(src, nm):
    mm = re.search(r'\n' + nm + r'\(.*?\nEND;', src, re.S)
    return mm.group(0) if mm else None


diff_ = [nm for nm in ['Cm', 'F', 'Pw', 'TW', 'Pl', 'Nice', 'Share', 'Drain', 'After', 'WaitAny', 'Msg', 'Busy', 'Page', 'Ln', 'Rt', 'PgEnd']
         if body(SRC, 'zj' + nm) is None or body(SRC, 'zj' + nm).replace('zj', 'fj') != body(flsrc, 'fj' + nm)]
check('S10 the helpers are FishLab\'s word for word but the prefix', not diff_, diff_)
FACTS = json.load(open(os.path.join(HERE, 'round53', 'source_facts_NetworkLab.json'), encoding='utf-8'))
fr, br, bs = FACTS['freeman_1977'], FACTS['brandes_2001'], FACTS['bachman_schutt_2024']
cite = ['Freeman, L. C. (1977). A set of measures of centrality', 'based on betweenness. Sociometry, 40(1), 35-41.', 'Bachman, R. D., & Schutt, R. K. (2024). The practice of',
        'research in criminology and criminal justice (8th ed.). SAGE.', 'Researchers call this number betweenness (Freeman, 1977),']
check('S11 help pages 2 and 4 give Freeman (1977) and the textbook as source_facts_NetworkLab.json has them; the header gives Brandes (2001) for '
      'the method and says that both citations are from a list of references and that neither paper was read',
      all(s_ in SRC for s_ in cite) and fr['citation'] == 'Freeman, L. C. (1977). A set of measures of centrality based on betweenness. Sociometry, 40(1), 35-41.'
      and '25(2), 163-177' in br['citation'] and 'Journal of Mathematical Sociology 25(2), 163-177.' in SRC and 'neither paper was read' in SRC
      and '(8th ed.). SAGE.' in bs['citation'], [s_ for s_ in cite if s_ not in SRC])

# ================================================================ A. arithmetic
print('=== A. arithmetic')
import math
import random as _random
import networkx as nx
BLUE, GRN_, MAG_, ORNG_, GRAY_, RED_, WHT_, LBLU_ = 15560.0, 35900.0, 13107400.0, 16729344.0, 5921370.0, 16711680.0, float(0xFFFFFF), float(0xDCE6FF)
LT = 'ABCDEFGHIJKL'
START = 'AB AC AD AE AF BC BF CD DE EF GD GE GH GI HI HJ IJ IK JK'.split()
POS0 = dict(zip(LT, zip([70, 34, 86, 124, 124, 26, 168, 212, 212, 268, 274, 160], [98, 62, 50, 76, 122, 126, 98, 70, 126, 58, 118, 46])))


def rnd0(x): return int(math.floor(abs(x) + 0.5)) * (1 if x >= 0 else -1)
def FL(h, name): return [float(x) for x in G(h, name)]
def IL(h, name): return [int(x) for x in G(h, name)]
def pl(n, w): return '1 ' + w if n == 1 else '%d %ss' % (n, w)


def graph_of(h):
    ac, T = IL(h, 'zjAc'), IL(h, 'zjT'); g = nx.Graph(); g.add_nodes_from(i for i in range(12) if ac[i])
    g.add_edges_from((i, j) for i in range(12) for j in range(i + 1, 12) if ac[i] and ac[j] and T[12 * i + j])
    return g


def setnet(h, g):
    ac = [1.0 if i in g else 0.0 for i in range(12)]; T = [0.0] * 144
    for i, j in g.edges(): T[12 * i + j] = 1.0; T[12 * j + i] = 1.0
    setg(h, 'zjAc', ac); setg(h, 'zjT', T); setg(h, 'zjSel', 0.0); h.execute('zjStats()')


def facts(g):
    """what the page says of a network, from NetworkX"""
    n = g.number_of_nodes(); deg = dict(g.degree()); bt = nx.betweenness_centrality(g, normalized=False); people = sorted(g)
    topd = min(p for p in people if deg[p] == max(deg.values())); mb = max(bt.values())
    topb = min(p for p in people if abs(bt[p] - mb) <= 1e-6) if mb > 1e-6 else None
    pcs = nx.number_connected_components(g); h2 = g.copy()
    if topb is not None: h2.remove_node(topb)
    pct = lambda p: rnd0(200 * bt[p] / ((n - 1) * (n - 2)) + 1e-9)
    tops = lambda sel: (lambda L: ', '.join(LT[p] for p in L[:3]) + (' and others' if len(L) > 3 else ''))(sel)
    return dict(n=n, nt=g.number_of_edges(), deg=deg, bt=bt, topd=topd, topb=topb, pcs=pcs, pcb=nx.number_connected_components(h2) if topb is not None else pcs, pct=pct,
                tops_d=tops([p for p in people if deg[p] == deg[topd]]), tops_b=tops([p for p in people if abs(bt[p] - mb) <= 1e-6]) if topb is not None else '')


def lines_of(f, sel=None, note=''):
    out = ['NetworkLab: %d people, %s' % (f['n'], pl(f['nt'], 'tie'))]
    if f['nt'] == 0: out.append('Most ties: nobody has a tie yet.')
    else: out.append('Most ties: %s, with %s%s.' % (f['tops_d'], pl(f['deg'][f['topd']], 'tie'), '' if len(f['tops_d']) == 1 else ' each'))
    if f['topb'] is None: out.append('Go-between: nobody stands between two other people.')
    elif len(f['tops_b']) == 1: out.append('Go-between: %s, between %d%% of the pairs of others.' % (f['tops_b'], f['pct'](f['topb'])))
    else: out.append('Go-betweens: %s, each between %d%% of pairs.' % (f['tops_b'], f['pct'](f['topb'])))
    if f['pcs'] > 1: out.append('The network is in %d separate pieces.' % f['pcs'])
    elif f['topb'] is None: out.append('Everyone is tied to everyone else.')
    elif f['pcb'] > 1: out.append('Without %s the others fall into %d separate pieces.' % (LT[f['topb']], f['pcb']))
    else: out.append('Without %s the others still hang together.' % LT[f['topb']])
    if note: out.append(note)
    elif sel is not None: out.append('%s: %s, go-between for %d%%.  Tap a second person.' % (LT[sel], pl(f['deg'][sel], 'tie'), f['pct'](sel)))
    else: out.append('Blue: the most ties.  Magenta edge: the go-between.')
    return out


h = fresh(); g0 = graph_of(h); f0 = facts(g0)
want_e = sorted(tuple(sorted((LT.index(e[0]), LT.index(e[1])))) for e in START)
hdr = ['the left group   A-B A-C A-D A-E A-F B-C B-F C-D D-E E-F', 'the go-between   G-D G-E G-H G-I', 'the right group  H-I H-J I-J I-K J-K']
check('A1 the network of the start is the header\'s list: 11 people, A to K, and 19 ties; A has the most ties, 5, and nobody else has 5; G has 4 '
      'ties and stands between %d%% of the pairs of other people (the header and help page 2: 53%%), far more than anyone else (the next: %d%%), '
      'and A between %d%% (help page 2: 11%%); without G the network is in %d pieces; every path from the left group to the right group runs '
      'through G (help page 1)' % (f0['pct'](6), sorted(f0['pct'](p) for p in g0)[-2], f0['pct'](0), f0['pcb']),
      sorted(g0.edges()) == want_e and sorted(g0) == list(range(11)) and all(s_ in SRC for s_ in hdr) and f0['deg'][0] == 5 and sorted(f0['deg'].values())[-2] == 4
      and f0['topd'] == 0 and f0['topb'] == 6 and f0['deg'][6] == 4 and f0['pct'](6) == 53 and f0['pct'](0) == 11 and f0['pcb'] == 2 and f0['pcs'] == 1
      and all(6 in p_ for a_ in range(6) for b_ in range(7, 11) for p_ in nx.all_simple_paths(g0, a_, b_))
      and 'At the start G stands between 53% of the pairs of others,' in SRC and 'and A, with the most ties, between 11%.' in SRC
      and [IL(h, 'zjPX')[i] for i in range(12)] == [POS0[c][0] for c in LT] and [IL(h, 'zjPY')[i] for i in range(12)] == [POS0[c][1] for c in LT], (sorted(g0.edges())[:4], f0['pct'](6)))

rng = _random.Random(3); bad = []; miss = 0.0; kinds = collections.Counter()
for it in range(400):
    n = rng.randint(3, 12); people = sorted(rng.sample(range(12), n)); p_ = rng.choice([0.0, 0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 1.0])
    g = nx.Graph(); g.add_nodes_from(people); g.add_edges_from((a, b) for i, a in enumerate(people) for b in people[i + 1:] if rng.random() < p_)
    if it % 25 == 1: g = nx.relabel_nodes(nx.cycle_graph(n), dict(enumerate(people)))
    if it % 25 == 2: g = nx.relabel_nodes(nx.star_graph(n - 1), dict(enumerate(people)))
    if it % 25 == 3: g = nx.relabel_nodes(nx.path_graph(n), dict(enumerate(people)))
    setnet(h, g); f = facts(g); dg, bt = IL(h, 'zjDg'), FL(h, 'zjBt')
    miss = max(miss, max(abs(bt[p] - f['bt'][p]) for p in people))
    got = (int(G(h, 'zjN')), int(G(h, 'zjNT')), int(G(h, 'zjPc')), int(G(h, 'zjTopD')) - 1, (int(G(h, 'zjTopB')) - 1) if int(G(h, 'zjTopB')) else None, int(G(h, 'zjPcB')))
    ok = (got == (f['n'], f['nt'], f['pcs'], f['topd'], f['topb'], f['pcb']) and all(dg[p] == f['deg'][p] for p in people) and all(abs(bt[p] - f['bt'][p]) < 1e-9 for p in people)
          and all(int(h.execute('zjPct(%d)' % (p + 1))) == f['pct'](p) for p in people) and h.execute('zjTops(1)') == f['tops_d']
          and (f['topb'] is None or h.execute('zjTops(2)') == f['tops_b']) and all(int(h.execute('zjPieces(%d)' % (p + 1))) == nx.number_connected_components(nx.restricted_view(g, [p], [])) for p in people))
    kinds['pieces' if f['pcs'] > 1 else 'no go-between' if f['topb'] is None else 'falls apart' if f['pcb'] > 1 else 'hangs together'] += 1
    if not ok: bad.append((it, n, got, (f['n'], f['nt'], f['pcs'], f['topd'], f['topb'], f['pcb'])))
check('A2 every number of the page against NetworkX, for 400 random networks of 3 to 12 people (with rings, stars and chains among them): each '
      'person\'s ties; each person\'s betweenness (the largest difference %.1e); its percent of the pairs of other people; the people, the ties and '
      'the pieces; the first person with the most ties and everyone level with that person; the first go-between and everyone level; and the pieces '
      'of the network without each person in turn.  The four cases of the page\'s third line all came up: %s' % (miss, dict(kinds)),
      not bad and miss < 1e-9 and len(kinds) == 4 and min(kinds.values()) >= 10, (bad[:2], dict(kinds)))

ge = g0.copy(); ge.add_edge(4, 8); fe = facts(ge)
star = nx.star_graph(7); fs_ = facts(star); ring = nx.cycle_graph(8); frg = facts(ring)
check('A3 the examples of help page 3: with a tie between E and I added, G is no longer the only bridge and G\'s percent falls (from 53%% to %d%%), '
      'and the network hangs together without its go-between; in a star of 8 people the person tied to all the others is between %d%% of the pairs; '
      'in a ring of 8 everyone has 2 ties and all are level as go-betweens (%d%% each)' % (fe['pct'](6), fs_['pct'](0), frg['pct'](0)),
      fe['pct'](6) < 53 and fe['pcb'] == 1 and fs_['pct'](0) == 100 and set(frg['deg'].values()) == {2} and len({round(v, 9) for v in frg['bt'].values()}) == 1
      and all(s_ in SRC for s_ in ['Add a tie between E and I.  G is no longer the only bridge,', 'person tied to all the others is between 100% of the pairs.',
                                   'A ring: everyone has 2 ties, and nobody is more of a']), (fe['pct'](6), fs_['pct'](0)))

h = fresh(); badn = []
for x in range(0, 320, 3):
    for y in range(34, 161, 3):
        d2 = {i: (POS0[LT[i]][0] - x) ** 2 + (POS0[LT[i]][1] - y) ** 2 for i in range(11)}; best = min(d2, key=lambda i: (d2[i], i))
        if int(h.execute('zjNear(%d, %d)' % (x, y))) != (best + 1 if d2[best] < 145 else 0): badn.append((x, y))
r1 = int(h.execute('zjAdd(160, 140)')); n1 = G(h, 'zjNote'); h.execute('zjStats()'); p1 = (IL(h, 'zjPX')[11], IL(h, 'zjPY')[11], int(G(h, 'zjN')))
r2 = int(h.execute('zjAdd(100, 150)')); n2 = G(h, 'zjNote')
setnet(h, g0); r3 = int(h.execute('zjAdd(150, 98)')); n3 = G(h, 'zjNote'); r4 = int(h.execute('zjAdd(0, 0)')); p4 = (IL(h, 'zjPX')[11], IL(h, 'zjPY')[11]); r6 = int(h.execute('zjAdd(100, 150)'))
g5 = g0.copy(); g5.remove_node(1); setnet(h, g5); r5 = int(h.execute('zjAdd(300, 150)'))
check('A4 the taps\' routines: zjNear gives the nearest person within 12 pixels of a tap, or nobody, for %d places of a tap; a tap on empty space adds '
      'L at the tap, with a note, and a thirteenth person is refused with a note, also when the count of people has not been worked out again; a tap 18 pixels from G is refused as too close, with a note that '
      'names G; a tap in a corner adds the person inside the frame, at (16, 44); and with B taken out, the new person is B, the first free letter'
      % (len(range(0, 320, 3)) * len(range(34, 161, 3))),
      not badn and r1 == 12 and p1 == (160, 140, 12) and n1 == 'A new person, L.  Tap L and a second person for a tie.' and r2 == 0
      and n2 == 'Twelve people are the most, so nobody was added.' and r3 == 0 and n3 == 'Too close to G: tap where there is more room.' and r4 == 12 and p4 == (16, 44) and r5 == 2 and r6 == 0,
      (badn[:3], r1, p1, n1, r2, n2, r3, n3, r4, p4, r5))

badd = []
cases = [(g0, None, ''), (g0, 4, ''), (ge, None, 'A new tie between E and I.'), (nx.relabel_nodes(nx.cycle_graph(12), dict(enumerate(range(12)))), 3, ''),
         (nx.empty_graph(5), None, ''), (nx.complete_graph(4), 2, ''), (nx.relabel_nodes(nx.star_graph(5), {0: 7, 1: 0, 2: 1, 3: 2, 4: 3, 5: 4}), None, ''),
         (nx.Graph([(0, 1), (2, 3), (3, 4)]), None, '')]
for ci, (g, sel, note) in enumerate(cases):
    h = fresh(); setnet(h, g); setg(h, 'zjSel', float(sel + 1) if sel is not None else 0.0); setg(h, 'zjNote', note); f = facts(g)
    h.execute('zjDraw()'); p = h.pages[-1]; t = alltext(p); px_, py_ = IL(h, 'zjPX'), IL(h, 'zjPY')
    tl = sorted((tuple(int(a) for a in s.args[:4]), s.args[4]) for s in p.shapes if s.cmd == 'LINE_P')
    want_l = sorted(((px_[a], py_[a], px_[b], py_[b]), RED_ if sel in (a, b) else GRAY_) for a, b in (tuple(sorted(e)) for e in g.edges()))
    sq17 = {(int(s.args[0]) + 8, int(s.args[1]) + 8): (s.args[4], s.args[5]) for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 16}
    mag = sorted((int(s.args[0]) + 10, int(s.args[1]) + 10) for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 20 and s.args[4] == MAG_)
    red = sorted((int(s.args[0]) + 12, int(s.args[1]) + 12) for s in p.shapes if s.cmd == 'RECT_P' and s.args[2] - s.args[0] == 24 and s.args[4] == RED_)
    mb = max(f['bt'].values())
    want_sq = {(px_[q], py_[q]): ((BLUE, BLUE) if f['nt'] > 0 and f['deg'][q] == f['deg'][f['topd']] else (BLUE, LBLU_)) for q in g}
    want_mag = sorted((px_[q], py_[q]) for q in g if f['topb'] is not None and abs(f['bt'][q] - mb) <= 1e-6)
    lets = sorted(t_ for t_ in t if len(t_) == 1)
    ok = (tl == want_l and sq17 == want_sq and mag == want_mag and red == ([(px_[sel], py_[sel])] if sel is not None else []) and lets == sorted(LT[q] for q in g)
          and all(w_ in t for w_ in lines_of(f, sel, note)) and len(t) == len(g) + 6)
    if not ok: badd.append((ci, [w_ for w_ in lines_of(f, sel, note) if w_ not in t], tl[:2], want_l[:2], mag, want_mag, red))
check('A5 the page as drawn, for eight networks (the start, the start with E picked, a tie added, a ring of 12 with a person picked, five people '
      'with no ties, four people all tied to one another, a star, and a network in pieces): one line for each tie, gray, or red when it is the '
      'picked person\'s; one square with its letter for each person, filled blue for the most ties; a magenta edge on every go-between and a red edge '
      'on the picked person; the title with the people and the ties; and the four lines, each in the wording of its case', not badd, badd[:1])

# ================================================================ B. behaviour
print('=== B. behaviour')
P = lambda c: POS0[c]
QUIT = lambda h: (h.tap(*K6), h.choose(5))
h, res_, err = run(lambda h: (h.tap(*K3), h.tap(*K4), h.tap(160, 28), h.tap(160, 170), h.tap(160, 210)) + QUIT(h), seed=1)
dr = pages(h, 'zjDraw'); t0 = alltext(dr[0])
check('B1 the opening page, then the network of the start with its four lines; the two empty soft keys and taps above the frame and on the lines '
      'of text do nothing; Quit returns "%s"' % res_, all(w_ in t0 for w_ in lines_of(f0)) and graph_of(h).edges() == g0.edges() and int(G(h, 'zjSel')) == 0
      and res_ == 'NetworkLab: 11 people, 19 ties; most ties A, go-between G; see NK_VALS' and bool(pages(h, 'zjWelcome')) and not err, (res_, err, t0[-5:]))
h, res_, err = run(lambda h: (h.tap(*P('E')), h.tap(*P('I'))) + QUIT(h), seed=1); gA = graph_of(h); tA = [alltext(p) for p in pages(h, 'zjDraw')]
h2, res2, err2 = run(lambda h: (h.tap(*P('E')), h.tap(*P('I')), h.tap(*P('I')), h.tap(*P('E')), h.tap(*P('C')), h.tap(*P('C'))) + QUIT(h), seed=1); gB = graph_of(h2)
tB = [alltext(p) for p in pages(h2, 'zjDraw')]
check('B2 ties by taps: a tap on E picks E, with a red edge and E\'s numbers on the last line; a tap on I then adds the tie between E and I, with a '
      'note, and nobody is picked; the same two taps the other way round remove it again, with a note; a tap on C and a second tap on C picks C and '
      'lets go, and changes nothing', sorted(gA.edges()) == sorted(ge.edges()) and 'E: 4 ties, go-between for %d%%.  Tap a second person.' % f0['pct'](4) in tA[1]
      and 'A new tie between E and I.' in tA[2] and all(w_ in tA[2] for w_ in lines_of(fe, None, 'A new tie between E and I.')) and int(G(h, 'zjSel')) == 0
      and sorted(gB.edges()) == sorted(g0.edges()) and any('The tie between I and E was removed.' in t for t in tB) and int(G(h2, 'zjSel')) == 0
      and res_ == 'NetworkLab: 11 people, 20 ties; most ties A, go-between E; see NK_VALS' and not err and not err2, (res_, err, err2))
h, res_, err = run(lambda h: (h.tap(160, 140), h.tap(160, 140), h.tap(*P('G')), h.tap(100, 150)) + QUIT(h), seed=1); gC = graph_of(h)
tC = [alltext(p) for p in pages(h, 'zjDraw')]
check('B3 people by taps: a tap on empty space adds L there, with a note; a tap on L and a tap on G add a tie between them; with 12 people a tap on '
      'empty space is refused with a note (%s)' % res_,
      sorted(gC) == list(range(12)) and (6, 11) in gC.edges() and gC.number_of_edges() == 20 and 'A new person, L.  Tap L and a second person for a tie.' in tC[1]
      and any('A new tie between L and G.' in t for t in tC) and any('Twelve people are the most, so nobody was added.' in t for t in tC)
      and res_ == 'NetworkLab: 12 people, 20 ties; most ties A, go-between G; see NK_VALS' and not err, (res_, err))
h, res_, err = run(lambda h: (h.tap(*K2), h.tap(*P('G')), h.tap(*K2)) + QUIT(h), seed=1); gD = graph_of(h); tD = [alltext(p) for p in pages(h, 'zjDraw')]; fD = facts(gD)
h2, res2, err2 = run(lambda h: sum(((h.tap(*P(c)), h.tap(*K2)) for c in 'BCDEFHIJ'), ()) + (h.tap(*P('A')), h.tap(*K2), h.tap(*K1)) + QUIT(h), seed=1)
tE = [alltext(p) for p in pages(h2, 'zjDraw')]
check('B4 Delete: with nobody picked it asks for a tap first; with G picked it takes G out with G\'s four ties, and the page says that the network '
      'is in 2 separate pieces; after eight people were removed, three are left and the ninth is refused with a note; Start brings the network of '
      'the start back, with a note', 'Tap a person first, then Delete.' in tD[1] and any('G was removed, with every tie of G.' in t for t in tD)
      and sorted(gD) == [0, 1, 2, 3, 4, 5, 7, 8, 9, 10] and gD.number_of_edges() == 15 and 'The network is in 2 separate pieces.' in tD[-1] and fD['pcs'] == 2
      and any('Three people are the fewest, so nobody was removed.' in t for t in tE) and any('NetworkLab: 3 people, 0 ties' in t for t in tE)
      and any('The network is as at the start.' in t for t in tE) and sorted(graph_of(h2).edges()) == sorted(g0.edges()) and not err and not err2, (res_, err, err2, tD[-1][-5:]))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(0), h.tap(*P('K')), h.press('Enter'), h.choose(2), h.press('Enter'), h.choose(3), h.tap(*P('A')), h.tap(*P('B')),
                              h.press('Enter'), h.choose(4), h.press('Esc'), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(5)), seed=1)
tF = [alltext(p) for p in pages(h, 'zjDraw')]
check('B5 the menu: Esc closes it; Delete the picked person (2) takes K out; Delete every tie (3), with a note, leaves "nobody has a tie yet" and '
      '"The network is in 10 separate pieces."; one tie by two taps; Help (4) and Esc; Start again (1); Quit (5) ends the program',
      any('K was removed, with every tie of K.' in t for t in tF) and any('Every tie was removed.  Tap two people for a tie.' in t and 'Most ties: nobody has a tie yet.' in t
                                                                              and 'The network is in 10 separate pieces.' in t for t in tF)
      and any('NetworkLab: 10 people, 1 tie' in t and 'Most ties: A, B, with 1 tie each.' in t for t in tF) and sorted(graph_of(h).edges()) == sorted(g0.edges())
      and res_ == 'NetworkLab: 11 people, 19 ties; most ties A, go-between G; see NK_VALS' and not err, (res_, err))
h, res_, err = run(lambda h: (h.press('Enter'), h.choose(3)) + QUIT(h), seed=1); h2, res2, err2 = run(lambda h: (h.tap(*P('G')), h.press('Esc')), seed=1)
check('B6 with no ties the program returns "%s"; the Esc key ends the program from the main page' % res_,
      res_ == 'NetworkLab: 11 people, 0 ties; most ties A, no go-between; see NK_VALS' and res2 == 'NetworkLab: 11 people, 19 ties; most ties A, go-between G; see NK_VALS'
      and not err and not err2, (res_, res2))
okh, hp_titles = True, []
for stop in range(1, 5):
    h, res_, err = run(lambda h, s=stop: (h.tap(*K5), [h.press('Enter') for _ in range(s - 1)], h.press('Esc') if s < 4 else h.press('Enter')), seed=4)
    t_ = [t for p in h.pages if p.func == 'zjPgEnd' for t in alltext(p) if t.startswith('NetworkLab help')]
    okh = okh and len(t_) == stop and len(pages(h, 'zjDraw')) >= 2
    hp_titles = t_
check('B7 the four help pages, in order, each left by Esc back to the main page: %s' % hp_titles, okh and len(hp_titles) == 4)
h, res_, err = run(lambda h: (h.tap(*P('E')), h.tap(*P('I'))) + QUIT(h), seed=1); tv = [int(x) for x in G(h, 'NK_VALS')]
h2, res2, err2 = run(lambda h: (h.press('Enter'), h.choose(3)) + QUIT(h), seed=1); tv2 = [int(x) for x in G(h2, 'NK_VALS')]
check('B8 NK_VALS holds the people, the ties, the first person with the most ties, that person\'s ties, the first go-between, the go-between\'s '
      'percent and the pieces (%s after a tie between E and I; %s with no ties)' % (tv, tv2),
      tv == [11, 20, 1, 5, 5, fe['pct'](4), 1] and fe['topb'] == 4 and tv2 == [11, 0, 1, 0, 0, 0, 11], (tv, tv2))

# ---- the pages at their widest texts, for part D ----
hw = fresh(seed=1)
for g, sel, note in ((nx.cycle_graph(12), 11, ''), (nx.complete_graph(12), 11, ''), (nx.path_graph(12), None, ''), (nx.star_graph(11), None, ''), (nx.empty_graph(12), None, ''),
                     (nx.Graph([(0, 1), (2, 3), (3, 4), (5, 6), (7, 8), (9, 10), (10, 11)]), None, '')):
    setnet(hw, g); setg(hw, 'zjPX', [float(16 + 26 * i) for i in range(12)]); setg(hw, 'zjPY', [float(44 + (i % 4) * 34) for i in range(12)])
    setg(hw, 'zjSel', float(sel + 1) if sel is not None else 0.0); hw.execute('zjDraw()')
setnet(hw, nx.complete_graph(12)); setg(hw, 'zjSel', 12.0)
for nt_ in ('A new person, L.  Tap L and a second person for a tie.', 'Twelve people are the most, so nobody was added.', 'Too close to G: tap where there is more room.',
            'Three people are the fewest, so nobody was removed.', 'The tie between I and E was removed.', 'G was removed, with every tie of G.',
            'Every tie was removed.  Tap two people for a tie.', 'The network is as at the start.', 'Tap a person first, then Delete.'):
    setg(hw, 'zjNote', nt_); hw.execute('zjDraw()')
wide_txt = [t for p in hw.pages for t in alltext(p)]
check('B9 the pages at their widest texts were drawn (12 people with 66 ties; rings, chains and pieces, where three names "and others" are '
      'level; every note): %d texts' % len(wide_txt), 'NetworkLab: 12 people, 66 ties' in wide_txt and 'Most ties: A, B, C and others, with 11 ties each.' in wide_txt
      and any(t.startswith('Go-betweens: A, B, C and others, each between') for t in wide_txt) and 'L: 11 ties, go-between for 0%.  Tap a second person.' in wide_txt, wide_txt[-6:])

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
check('D3 no menu title is longer than the 31 characters a CHOOSE box shows (%s)' % titles_, not _cut and titles_ == ['NetworkLab'], (_cut, titles_))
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
    t_ = mm.strip('"').replace('" + zjMn + "', MINUS)
    srcboxes.append((len(mb_lines(t_)), t_))
shown = sorted(set(ALLM))
check('D6 no message box was shown in any run above, and the source has none', not srcboxes and not shown, (srcboxes, shown))
check('D7 no run above ended in an error (%d runs of the whole program)' % RUNS[0], not ERRS, ERRS[:3])
sweep = ['NetworkLab: %s; points: you %s, the rule %s; see NK_VALS' % (pl(c_, 'pond'), fx(Fr(a_), 0), fx(Fr(b_), 0))
         for c_ in (0, 1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 100, 999900)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['NetworkLab: no plot guessed; see NK_VALS'] + ['NetworkLab: %s; %s points; average miss %s; see NK_VALS' % (pl(c_, 'plot'), fx(Fr(a_), 0), fx(Fr(b_, 100), 2))
                                                      for c_ in (1, 2, 9999) for a_ in (0, 100, 999900) for b_ in (0, 5, 200)]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
sweep = ['NetworkLab: %d people, %s; most ties %s, %s; see NK_VALS' % (n_, pl(t_, 'tie'), a_, b_) for n_ in (3, 12) for t_ in (0, 1, 66) for a_ in 'AM' for b_ in ('go-between M', 'no go-between')]
bad_sweep = [r_ for r_ in sweep + RETS if len(returned_lines(NAME, r_)) > 5 or any(l_.rstrip()[-1:] in '<>=' for l_ in returned_lines(NAME, r_))]
longest_r = max(sweep, key=lambda r_: (len(returned_lines(NAME, r_)), len(r_)))
check('D8 what NetworkLab returns fits the Program Catalog\'s box (returned_lines(): five lines or fewer, none ending in a sign), for the %d returns '
      'of the runs and %d built with the widest words (the most lines %d)' % (len(RETS), len(sweep), len(returned_lines(NAME, longest_r))), not bad_sweep, bad_sweep[:2])
labels_ = sorted(set(l_ for mn_ in MENUS for l_ in mn_ if l_))
check('D9 every soft key\'s label fits its slot: none wider than "Chance" at the menu\'s glyph widths (font 3: %s)' % [(l_, px(l_, 3)) for l_ in labels_],
      labels_ == sorted(['Start', 'Delete', 'Help', 'Menu']) and all(px(l_, 3) <= px('Chance', 3) for l_ in labels_), labels_)
st_ = subprocess.run([sys.executable, os.path.join('tools', 'screen_text_v1.py'), PROG], capture_output=True, text=True)
check('D10 tools/screen_text_v1.py finds no place against the rules for a statistic\'s letter and for an expression in parentheses (%s)'
      % st_.stdout.strip().split('\n')[-1][:120], st_.returncode == 0 and 'against the rules: 0' in st_.stdout, st_.stdout[-400:])
years = {'1977', '2001', '2024', '2026'}
nocomma = sorted(set(t_ for t_, f, w, x in dist for m_ in re.finditer(r'(?<![\d.,])\d{4,}', t_) if m_.group(0) not in years)
                 | set(b_ for b_ in shown for m_ in re.finditer(r'(?<![\d.,])\d{4,}', b_)))
check('D11 every number of 1,000 or more on a screen or in a box has its commas (%d texts; the years are left alone)' % (len(dist) + len(shown)),
      not nocomma, nocomma[:5])
if not NOZIP:
    zp = os.path.join('verify', 'round72', 'checked', 'NetworkLab_beta_ver01_checked.zip')
    sys.path.insert(0, os.environ['HPKIT'])
    from hpkit import program as kitprog
    ok_z = os.path.exists(zp)
    if ok_z:
        with zipfile.ZipFile(zp) as z:
            data = z.read('NetworkLab_beta_ver01.hpprgm')
        text, _, start, end = kitprog.read(data)
        ok_z = kitprog.normalize_source(text).rstrip() == kitprog.normalize_source(SRC).rstrip() and kitprog.has_compiled_block(data, start)
    check('Z1 verify/round72/checked/NetworkLab_beta_ver01_checked.zip holds the file that the Virtual Calculator wrote back after Check, collected before anything '
          'ran: its source is this program character for character, and it has a compiled block', ok_z)
print('\n%d checks, %d failed   (%.0f s)' % (NPASS[0] + len(FAIL), len(FAIL), time.time() - T0))
sys.exit(1 if FAIL else 0)



