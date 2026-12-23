"""test_VCCheck.py: the faults that only the Virtual Calculator showed (22 Dec 2026, comment on pull request 125), so that each is looked
for in every program from now on.  Parts 1 to 4 read the source of every program; part 5 plays the entries that showed the others.
The runner itself now stops when a program draws in G1 to G9 before DIMGROB_P has given it a size (the theta plot of DNAMixLR never came
on a freshly started calculator), and when a help line of a form is wider than the screen; so those two are part of every other test too.
OPEN names what is known and not mended yet; a name that no longer has the fault makes this test fail, so the list stays true."""
import glob, os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); sys.path.insert(0, os.path.join(R, 'verify', 'round105', 'test'))
from fin5 import *
FILES = sorted(glob.glob(R + '/programs/*.txt') + glob.glob(R + '/math-theory-claude/*_Claude.txt') + glob.glob(R + '/extras/*/*_beta_ver[0-9][0-9].txt'))
SRC = {re.sub(r'(_beta_ver\d+)?\.txt$', '', os.path.basename(f)): open(f, encoding='utf-8').read() for f in FILES}
CODE = {n: re.sub(r'(?m)//.*$', '', t) for n, t in SRC.items()}
OPEN = {'the 0 key': (set() if os.path.exists(R + '/programs/GaltonBoard_beta_ver05.txt') else {'GaltonBoard'}) | (set() if os.path.exists(R + '/programs/TrendTest_beta_ver04.txt') else {'TrendTest'}) | ({'NormExplorer'} if not os.path.exists(R + '/programs/NormExplorer_beta_ver04.txt') else set()) | ({'PowerViz'} if not os.path.exists(R + '/programs/PowerViz_beta_ver04.txt') else set()),
        'whole numbers for Python': (set() if os.path.exists(R + '/extras/showcase/MandelLab_beta_ver02.txt') else {'MandelLab'}) | (set() if os.path.exists(R + '/programs/GaltonBoard_beta_ver05.txt') else {'GaltonBoard'}) | ({'ErrorRate'} if not os.path.exists(R + '/programs/ErrorRate_beta_ver06.txt') else set()) | ({'NormExplorer'} if not os.path.exists(R + '/programs/NormExplorer_beta_ver04.txt') else set()), 'help lines': set(), 'touch keys': set() if os.path.exists(R + '/programs/DrugSampLab_beta_ver03.txt') else {'DrugSampLab'}}
def same(what, found):
    f = set(found); T('%s: no program but those listed as open (%s)' % (what, ', '.join(sorted(OPEN[what])) or 'none'), f == OPEN[what], sorted(f ^ OPEN[what]))
print('%d programs' % len(FILES)); print('1. 42 is the number of the 1 key; the 0 key is 47')
def keyvars(t): return set(re.findall(r'(\w+) ?:= ?GETKEY\b', t)) | set(re.findall(r'(\w+) ?:= ?\w*(?:Wait|Poll|Key|Touch)\w*\(', t))
same('the 0 key', [n for n, t in CODE.items() if any(re.search(r'\b%s ?== ?42\b|POS\(\{[^}]*\b42\b[^}]*\}, ?%s\b' % (re.escape(v), re.escape(v)), t) for v in keyvars(t))])
print('2. a whole number read by MicroPython is rounded, never cut (2,000 came through as 1,999)')
def pyint(t): return [m for b in re.findall(r'(?ms)^#PYTHON.*?^#END', t) for m in re.findall(r'\bint\((?:num|ppl|ev)\("\w+"\)\)|\bint\(float\((?:num|ppl|ev)\("\w+"\)\)\)', b)]
same('whole numbers for Python', [n for n, t in SRC.items() if pyint(t)])
print('3. help lines under a form: 262 pixels at most')
def args(s):
    o = []; d = 0; q = False; b = 0
    for k, c in enumerate(s):
        if c == '"': q = not q
        elif not q:
            if c in '({[': d += 1
            elif c in ')}]':
                d -= 1
                if d < 0: return o + [s[b:k]]
            elif c == ',' and d == 0: o.append(s[b:k]); b = k + 1
    return o
wide = {n: [z for m in re.finditer(r'\bINPUT\(', t) for a in [args(t[m.end():m.end() + 3000])] if len(a) > 3 for z in re.findall(r'"([^"]*)"', a[3]) if tw(z, 2) > 262] for n, t in CODE.items()}
same('help lines', [n for n, z in wide.items() if z])
def fields(t):
    "the number of fields of each form"
    for m in re.finditer(r'\bINPUT\(\s*(?=\{)', t):
        a = args(t[m.end():m.end() + 3000]); yield len(args(a[0][1:-1] + ')')) if a and a[0].endswith('}') else 0
over7 = sorted({n for n, t in CODE.items() if any(k > 7 for k in fields(t))}); T('3b. no form has more than seven fields: the calculator shows seven to a page, and the 7th Enter goes back to the first (DNAMixLR, 22 Dec 2026)', not over7 and sum(1 for t in CODE.values() for _ in fields(t)) > 200 and list(fields('INPUT({{a,[0]}, b, {c,[0]}, d, e, f, g, h}, "x")')) == [8], over7)
print('4. touch keys: "Numbers" and "Formula" lost their last letter')
def keys(t):
    for m in re.finditer(r'\{(?:"[^"{}]*",? ?){2,6}\}', t):
        z = re.findall(r'"([^"]*)"', m.group(0))
        if t[max(0, m.start() - 9):m.start()].endswith('DRAWMENU(') or len(z) == 6 and max(map(len, z)) <= 8 and {'More', 'Menu', 'Back', 'Quit', 'Help'} & set(z): yield from z
same('touch keys', [n for n, t in CODE.items() if any(tw(z, 1) >= 38 and z != 'Random' for z in keys(t))])
b = [os.path.basename(f) for f in FILES for m in [re.search(r'// [A-Z0-9 ]+ - beta ver(\d\d)', SRC[re.sub(r'(_beta_ver\d+)?\.txt$', '', os.path.basename(f))][:700])] if m and '_ver' + m[1] + '.' not in os.path.basename(f)]; T('the version in the header comment is the one in the file name', not b, b)
print('5. the entries that showed the others'); f = lambda n: next(z for z in FILES if os.path.basename(z).startswith(n + '_beta'))
def fresh(n, call, *a, pre=None, init=None, ev=()):
    p = S(f(n), list(ev), call=call, args=a, maxst=10 ** 9); p.cur = {}; p.q = []; p.ln = 0
    if init: p.ns['f_' + init]()
    if pre: pre(p.G)
    return p
p = fresh('FinanceLab', 'FYAMCALC', init='FYINIT'); p.ns['f_FYAMCALC'](); w = p.G['FYAMWHY'][0]; T('FinanceLab just started: Amortization says that PMT is not worked out yet', 'PMT is ? on the Classic 12C page' in w, w)
def lab(z, *a):
    import kit_games
    q = kit_games.fresh(f('Roulette')); q.ns['f_RWINIT'](); q.busy = 1; q.G.update(RWBK=a[0], RWBN=a[1], RWMP=a[2], RWMS=a[3]); q.ns['f_RWMANYRUN'](); q.ns['f_RWMANYDRAW'](); q.snap('x'); return [t[1] for t in visible(q.screens[-1][1]) if t[3] == 154]
bad = []
for bk, bn, w in ((8, 17, 36), (1, 0, 2)):
    for ms in (10, 100, 1000):
        z = lab(0, bk, bn, 200, ms); v = [int(re.sub('[^0-9-]', '', t.replace('\u2212', '-'))) for t in z]
        if any((x + ms) % w or not -ms <= x <= ms * (w - 1) for x in v): bad.append((bk, ms, z))
T('Roulette, Many: both ends of the scale are nets that a player can have', not bad, bad)
t = SRC['BurrLab']; i = t.index('\nbu_Results()'); T('BurrLab: the results page sets its own touch keys each time it is drawn', re.search(r'WHILE rsRun == 1 DO\s+(?://[^\n]*\s+)?buSK := \{\{"Table"', t[i:i + 900]) is not None)
def bill(t):       # the MicroPython of StudRange, with numbers that arrive a hair too small, as on the calculator
    import types, sys as s_
    G = dict(SR_MODE=6, SR_K=3, SR_M=5, SR_N=2000, SR_A=.05, SR_TC=2.178813, SR_Q=3.7729, SR_DF=12, EP_SRSIM=[-1] * 45, SR_PZ='')
    def ev(x):
        m = re.match(r'(\w+)\((\d+)\):=(\S+)$', x)
        if m: G[m[1]][int(m[2]) - 1] = float(m[3]); return 0
        m = re.match(r'(\w+):="?([^"]*)"?$', x)
        if m: G[m[1]] = m[2]; return 0
        if x == 'TICKS': return 123456
        if x == 'RANDOM' or x.startswith('RAND'): import random; return random.random()
        v = G[x]; return v * (1 - 1e-13) if isinstance(v, (int, float)) else v
    hp = types.ModuleType('hpprime'); hp.eval = ev; u = types.ModuleType('urandom'); import random; r = random.Random(4); u.random = r.random; u.seed = r.seed; u.getrandbits = r.getrandbits; u.randint = r.randint
    s_.modules['hpprime'] = hp; s_.modules['urandom'] = u; b = re.search(r'(?ms)^#PYTHON srq\n(.*?)^#END', t)[1]
    try: exec(compile(b, 'srq', 'exec'), {'__name__': 'x'})
    except Exception as x: return repr(x)
    return G['EP_SRSIM']
g = bill(SRC['StudRange']); ok = isinstance(g, list) and round(g[44]) == 2000; T('StudRange: the simulation draws 2,000 and says so, with numbers that arrive a hair too small', ok, g if not ok else (g[40], g[41], g[44]))
T('  about 5%% of the q values pass q crit (%s), more of the t values pass t crit (%s)' % (g[40], g[41]) if ok else '  its counts', ok and 60 <= g[40] <= 140 and g[41] > g[40])
end()
