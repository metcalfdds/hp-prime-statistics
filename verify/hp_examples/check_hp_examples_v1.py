#!/usr/bin/env python3
"""check_hp_examples_v1.py -- Hewlett-Packard's own worked examples, 1974 to 1988, put through the Statisticles programs.

For every example this script does two things:
  1. it works the answer out again with SciPy and NumPy, and compares it with the answer that HP printed, at the digits HP printed;
  2. it types HP's data into the program as a user would (through the scripted sessions of verify/standard/tests and
     verify/round105/test), reads the program's result page (for RegressLab's coefficients, the list RG_B that the program leaves in
     Home), and compares the number with the exact one, at the digits that the program shows.
A line passes when the program's number is right. Where HP's printed number is not the exact one, or where the program answers
with another version of the quantity, the line says so, and the script checks that HP's number really is off.

The examples are Hewlett-Packard's. Every one is named with its book, HP's part number, the year where the book prints one, and
the page; where HP took the data from a textbook, that author is named too. Only numbers are used here, no text of the books.
Some of the books print the same answer with more digits than others; the number under "HP" is the one with the most digits,
unless the line is about one book.

Run from any folder:  python3 check_hp_examples_v1.py            (all of it; under a minute)
                      python3 check_hp_examples_v1.py --table    (one row for each example, as a Markdown table)
Needs Python 3 with SciPy and NumPy. No network is used."""
import sys, os, re, json, math, subprocess
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(HERE, '..', '..')
TESTS = os.path.join(REPO, 'verify', 'standard', 'tests'); R105 = os.path.join(REPO, 'verify', 'round105', 'test')

BOOKS = {
 '55':   ('HP-55 Statistics Programs', '00055-90004 Rev. C 5/75', '1974'),
 '65-1': ('HP-65 Stat Pac 1', '00065-90212 Rev. B 1/75', '1974'),
 '65-2': ('HP-65 Stat Pac 2', '00065-67053 (as printed on the back cover of the scan)', '1975'),
 '67':   ('HP-67/HP-97 Stat Pac I', '00097-90021 Revised 8-77', '1976'),
 '67T':  ("HP-67/HP-97 Users' Library Solutions: Test Statistics", '00097-90183 Revision B 12-77', '1977'),
 '33E':  ('HP-33E Statistics Applications', '00033-90031, February 1978', '1978'),
 '34C':  ('HP-34C Statistics Applications', '00034-90033 Rev. D 3/82', '1979'),
 '41':   ('HP-41 Stat Pac', '00041-90030 Rev. E 8/84', '1984'),
 '41T':  ("HP-41 Users' Library Solutions: Test Statistics", '00041-90082 Rev. B 7/82', '1982'),
 '41A':  ("HP-41C Users' Library Solutions: Applied Statistics II", '00041-90292', ''),
 '75S':  ("HP-75 Users' Library Solutions: Statistics (programs by George and Richard Rankin)", '00075-90067', ''),
 '75T':  ("HP-75 Users' Library Solutions: Test Statistics (programs by George and Richard Rankin)", '00075-90076', ''),
 '28C':  ('Step-by-Step Examples for Your HP-28C: Probability and Statistics', '00028-90043, printed 8/87', '1987'),
 '28S':  ('Step-by-Step Solutions: Probability and Statistics (HP-28S and HP-28C)', '00028-90104, Edition 2, October 1988', '1988'),
}
SHORT = {'55': 'HP-55', '65-1': 'HP-65 no. 1', '65-2': 'HP-65 no. 2', '67': 'HP-67/97', '67T': 'HP-67/97 Test', '33E': 'HP-33E', '34C': 'HP-34C', '41': 'HP-41', '41T': 'HP-41 Test', '41A': 'HP-41 Applied',
         '75S': 'HP-75', '75T': 'HP-75 Test', '28C': 'HP-28C', '28S': 'HP-28S'}

def cur(name):
    "the newest version of a program, so that this check goes on working when a program gets a new version"
    v = [f for f in os.listdir(os.path.join(REPO, 'programs')) if re.fullmatch(name + r'_beta_ver\d\d\.txt', f)]
    if not v: sys.exit('no program ' + name)
    return 'programs/' + max(v)

# ---------------------------------------------------------------- HP's data
SCHOOLS = [[88, 99, 96, 68, 85], [78, 62, 98, 83, 61, 88], [80, 61, 74, 92, 78, 54, 77], [71, 65, 90, 46]]
TREAT = [[10, 8, 5, 12, 14, 11], [6, 9, 8, 13], [14, 13, 10, 17, 16]]
BLK = [[7, 6, 8, 7], [2, 4, 4, 4], [4, 6, 5, 3]]
CELLS = [[[3, 3, 2], [2, 2, 1], [3, 1, 2]], [[9, 6, 7], [8, 6, 6], [9, 5]]]
PH197 = [[[65.2, 66.4], [69.5, 70.5]], [[68.7, 70.1], [73.8, 74.6]]]
PH133 = [[[42.4, 42.1, 43.0], [45.3, 45.1, 46.4]], [[43.3, 43.9, 44.6], [44.6, 44.2, 45.5]]]
KW = [[2.73, .45, 2.52, 1.19, 3.51, 2.75], [1.79, 1.83, 1, .87, 1.9, 1.62, 1.74, 1.92], [1.24, 2.68, .88, 2.5, 1.61, 1.55, 3.03, .38, .22],
      [.57, 2.54, .36, 1.56, 2.39, 1.23, -.1, 2.98, 2.15, 2.25]]
KWR = [[29, 5, 26, 10, 33, 30], [11, 12, 9, 7, 20, 18, 19, 21], [14, 28, 8, 25, 17, 15, 32, 4, 2], [6, 27, 3, 16, 24, 13, 1, 31, 22, 23]]
CONOVER = [[83, 91, 94, 89, 89, 96, 91, 92, 90], [91, 90, 81, 83, 84, 83, 88, 91, 89, 84], [101, 100, 91, 93, 96, 95, 94], [78, 82, 81, 77, 79, 81, 80, 81]]
KW41 = [[14, 5, 4, 10, 3, 1, 6, 2], [15, 8, 11, 12, 18, 7], [9, 16, 13, 17]]
MW1, MW2 = [14.9, 11.3, 13.2, 16.6, 17, 14.1, 15.4, 13, 16.9], [15.2, 19.8, 14.7, 18.3, 16.2, 21.2, 18.9, 12.2, 15.3, 19.4]
MA, MB = [18, 15, 13, 21, 11], [13, 6, 2, 5]
SA, SB = [7, 4, 6, 1, 8], [9, 5, 3, 2]
LA_ = [29.5, 24.5, 24.5, 16, 16, 16, 16, 12, 9.5, 9.5, 5, 5, 5, 5, 5, 1.5]
LB_ = [39, 38, 36, 36, 36, 33, 33, 33, 29.5, 29.5, 29.5, 24.5, 24.5, 24.5, 24.5, 20.5, 20.5, 16, 16, 16, 9.5, 9.5, 1.5]
WS = [7, 8, 4, 5, 6, 2, -1, -3]
WL = [4.5, 20, 20, 4.5, 4.5, 23, 16.5, 23, 16.5, 4.5, 23, 25.5, 11.5, 11.5, 11.5, 4.5, 20, 25.5, 11.5, 16.5, -11.5, -4.5, -4.5, -16.5, -11.5, -4.5]
FR = [[1, 2, 1, 1, 3, 2, 3, 1, 3, 3, 2, 2, 3, 2, 2.5, 3, 3, 2], [3, 3, 3, 2, 1, 3, 2, 3, 1, 1, 3, 3, 2, 3, 2.5, 2, 2, 3], [2, 1, 2, 3, 2, 1, 1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1]]
JUDGES = [[1, 1, 6], [6, 5, 3], [3, 6, 2], [2, 4, 5], [5, 2, 4], [4, 3, 1]]
RK1, RK2 = [6, 14, 3, 1, 11, 15, 4, 2, 9, 10, 5, 8, 13, 7, 12], [7, 11, 4, 2, 8, 15, 1, 9, 6, 10, 5, 13, 12, 3, 14]
P1, P2 = [14, 17.5, 17, 17.5, 15.4], [17, 20.7, 21.6, 20.9, 17.2]
T1, T2 = [79, 84, 108, 114, 120, 103, 122, 120], [91, 103, 90, 113, 108, 87, 100, 80, 99, 54]
ONE = [2.73, .45, 2.52, 1.19, 3.51, 2.75, 1.79, 1.83, 1, .87, 1.9, 1.62, 1.74, 1.92, 1.24, 2.68]
IQ = [109, 115, 125, 113, 103]
LX, LY = [26, 30, 44, 50, 62, 68, 74], [92, 85, 78, 81, 54, 51, 40]
MX, MY_ = [70, 75, 80, 80, 97, 99, 101], [88, 70, 90, 81, 91, 95, 93]
CUX, CUY = [.8, 1, 1.2, 1.4, 1.6], [24, 20, 10, 13, 12]
PAX, PAY = [1, 2, 3, 4, 5, 6, 7], [5, 12, 34, 50, 75, 84, 128]
M3X, M3Y = [[7, 1, 11, 11, 7], [25, 29, 56, 31, 52], [6, 15, 8, 8, 6]], [60, 52, 20, 47, 33]
M2X, M2Y = [[1.5, .45, 1.8, 2.8], [.7, 2.3, 1.6, 4.5]], [2.1, 4.0, 4.1, 9.4]
ICC = [[71, 71], [69, 72], [59, 65], [65, 64], [66, 60], [73, 72], [68, 67], [70, 68]]
GO, GE = [8, 50, 47, 56, 5, 14], [9.6, 46.75, 51.85, 54.4, 8.25, 9.15]
DIE = [25, 17, 15, 23, 24, 16]
BOYS = [118, 485, 750, 515, 132]
NINE = [2.1, 3.5, 4.2, 6.5, 4.1, 3.6, 5.3, 3.7, 4.9]
SCORES = [57, 62, 73, 48, 78, 54, 59, 75, 67, 81, 66]
EIGHT = [27, 15, 26, 17, 12, 9, 8, 27]

# ---------------------------------------------------------------- the sessions: each returns {example: text of its result pages}
def part_anova():
    sys.path.insert(0, TESTS)
    from kit_play import Many, K, P, SOFT
    M = Many('AnovaLab', mute=())
    D = lambda l: {'D%d' % i: (list(l[i - 1]) if i <= len(l) else []) for i in range(1, 10)}
    def two(c):
        y, a, b = [], [], []
        for i, r in enumerate(c):
            for j, z in enumerate(r):
                for v in z: y.append(v); a.append(i + 1); b.append(j + 1)
        return D([y, a, b])
    def go(n, h):
        p = M.run([K(30), P(6), P(n), SOFT(2)], home=h); assert not p.err, p.err
        return ' | '.join(' | '.join(map(str, s)) for s in p.shots[-3:])
    return {'schools': go(1, D(SCHOOLS)), 'treat': go(1, D(TREAT)), 'blocks': go(3, D([list(c) for c in zip(*BLK)])), 'cells': go(2, two(CELLS)),
            'ph197': go(2, two(PH197)), 'ph133': go(2, two(PH133))}

def part_rank():
    sys.path.insert(0, TESTS); import kit_sess
    from kit_sess import K, P, F, ESC, Lab
    class RK(kit_sess._T):       # as in test_RankLab.py: no key reaches the long calculation
        hold = False
        def enter(s, n):
            if n == 'rk_Compute': s.hold = True
            if n in ('rk_Draw', 'rk_Open', 'rk_WaitAny', 'rk_Welcome'): s.hold = False
            super().enter(n)
        def getkey(s): return -1 if s.hold else super().getkey()
        def mouse(s): return [[], []] if s.hold else super().mouse()
        def b_MSGBOX(s, *a): s.hold = False; return super().b_MSGBOX(*a)
    kit_sess._T = RK; L = Lab('RankLab')
    def go(t, l, *f):
        p = L.run([K(20), P('Use my data'), P(t)] + list(f) + [ESC, P(0)], H={'D%d' % (i + 1): list(v) for i, v in enumerate(l)}, tmax=60); assert not p.err, p.err
        return ' | '.join(' | '.join(map(str, q)) for e, q, _ in p.pages if q and 'results' in q[0])
    return {'kw': go(1, KW), 'kwr': go(1, KWR), 'conover': go(1, CONOVER), 'kw41': go(1, KW41), 'mw': go(1, [MW1, MW2]), 'mw75': go(1, [MA, MB]), 'mws': go(1, [SA, SB]),
            'mwl': go(1, [LA_, LB_]), 'ws': go(3, [WS], F(0)), 'wl': go(3, [WL], F(0)), 'friedman': go(5, FR), 'judges': go(5, JUDGES), 'spearman': go(4, [RK1, RK2])}

def part_ttest(nm):
    sys.path.insert(0, TESTS)
    from kit_sess import K, P, F, SK, ESC, Lab
    L = Lab(nm); flow = {1: [P(1), SK(1), SK(1), SK(6)], 2: [P(1), SK(1), SK(2), SK(6)], 3: [P(1), SK(2), SK(6)], 4: [P(2)]}
    def go(ty, way, form, H=None):
        p = L.run([P(1)] + flow[ty] + [P(way)] + ([F(*form)] if form else []) + [P(1), P(3), SK(1), SK(2), SK(3), SK(4), SK(5), ESC], H=H, tmax=60)
        assert not p.err and not p.said, (p.err, p.said)
        return ' | '.join(' | '.join(map(str, q)) for e, q, _ in p.pages[-5:])
    d = lambda a, b=(): {'D1': list(a), 'D2': list(b), 'C1': list(a), 'C2': list(b)}
    n = len(IQ); m = sum(IQ) / n; s = math.sqrt(sum((v - m) ** 2 for v in IQ) / (n - 1))
    return {'paired': go(3, 1, None, d(P1, P2)), 'two': go(1, 2, None, d(T1, T2)), 'bf': go(2, 2, None, d(T1, T2)), 'one': go(4, 2, [2], d(ONE)), 'iq': go(4, 1, [m, s, n, 100])}

def part_reg():
    sys.path.insert(0, R105)
    from sess5 import S, K, P, SK, new
    R = cur('RegressLab'); SL = cur('ScatterLab'); W, E, X = [K(20)], K(30), K(4)
    def go(f, ev, C):
        p = S(new(f), ev, pre=lambda s: s.H.update({a: list(b) for a, b in C.items()})).go(); assert not p.err, p.err
        t = ' | '.join(' | '.join(map(str, q)) for e, q, _ in p.pages if q)
        b = p.H.get('RG_B', p.G.get('RG_B')) if f == R else None
        return t + (' | RG_B ' + ' '.join('b%d=%.9g;' % (i, v) for i, v in enumerate(b)) if b else ' | ' + str(p.ret))
    curve = lambda x, y, d: go(R, W + [SK(1), P(1), P('C2'), P('C1')] + [K(50)] * (d - 1) + [SK(3), K(20), E, P('Show'), K(20), X], {'C1': x, 'C2': y})
    def sev(c, y):
        C = {'C%d' % (i + 1): v for i, v in enumerate(c)}; C['D0'] = y
        return go(R, W + [SK(1), P(2), P('D0')] + [P('C%d' % (i + 1)) for i in range(len(c))] + [SK(3), K(20), E, P('Show'), K(20), X], C)
    scat = lambda x, y: go(SL, [SK(5), P('Load'), E, P('Inference'), K(20), E, P('Quit')], {'C1': x, 'C2': y})
    return {'cubic': curve(CUX, CUY, 3), 'parabola': curve(PAX, PAY, 2), 'mlr3': sev(M3X, M3Y), 'mlr2': sev(M2X, M2Y), 'line': scat(LX, LY), 'math': scat(MX, MY_)}

def part_table():
    sys.path.insert(0, TESTS)
    from kit_number import Lab, K, F, S, pages, txt
    P = lambda n: ('pick', n)
    def text(r):
        assert not r.err and not r.left, (r.err, r.left)
        return ' | '.join(' | '.join(txt(r, i)) for i in pages(r))
    LC = Lab(cur('ChiTable'), 'CHITABLE')
    chi = lambda T, k: text(LC.run([K(1), P(k), K(50), F(*T), S(6)] + [S(2)] * 6 + [K(4), P(0)], tmax=60))
    o = {'fisher': chi([7, 10, 8, 5], 1), 'yates': chi([9, 21, 17, 13], 1), 't23': chi([2, 5, 4, 3, 8, 7], 2), 'props': chi([232, 260, 197, 168, 240, 203], 2),
         'sfisher': chi([1, 6, 4, 1], 1), 'ph47': chi([90, 10, 97, 3], 1), 'poll': chi([80, 120, 170, 130], 1)}
    LA = Lab(cur('AgreeLab'), 'AGREELAB')
    o['icc'] = text(LA.run([K(1), P(6), P(3), K(33), K(12), K(4), P(9)], H={'D1': [a for a, b in ICC], 'D2': [b for a, b in ICC]}, tmax=60))
    LB = Lab(cur('BiNorm3D'), 'BINORM3D')
    o['bvn'] = text(LB.run([K(1), K(30), P(1), F(.7), K(4)], tmax=60)).split('ρ = 0.70')[-1]
    LD = Lab(cur('DescribeLab'), 'DESCRIBELAB'); last = lambda r: text(r).split('Statistics: ')[-1]
    tab = lambda x, c: last(LD.run([K(1), S(5), P(5), P(1), P(1), S(4), K(4)], H={'C1': x, 'C2': c}, tmax=60))
    raw = lambda x: last(LD.run([K(1), S(5), P(4), P(1), S(4), K(4)], H={'C1': x}, tmax=60))
    o.update(g75=tab([2, 3, 4, 5, 6], [11, 4, 0, 1, 7]), g41=tab([1, 2, 3, 4, 5, 6], [1, 5, 4, 3, 0, 2]), scores=raw(SCORES), eight=raw(EIGHT))
    return o

def part_dist():
    sys.path.insert(0, TESTS)
    from kit_once import Once, new, P, F, T_, K, ESC, ENT
    O = Once(new(cur('StatDist')))
    def go(d, tail, *f):
        def pre(p): p.ns['f_ST_INIT'](); p.args = (d, p.ns['f_ST_DEF'](d), 0)
        p = O.run([P(tail), F(*f), T_(6), T_(4), ESC], call='st_Run', pre=pre); assert not p.err and not p.said, (p.err, p.said)
        return ' | '.join(' | '.join(map(str, q)) for e, q, _ in p.pages)
    o = {'n118': go(1, 2, 0, 1, 1.18), 'n228': go(1, 2, 0, 1, -2.28), 'f421': go(9, 2, 7, 6, 4.21), 'f225': go(9, 2, 4, 20, 2.25), 'f907': go(9, 2, 3, 5, .907),
         'f307': go(9, 2, 1, 15, 3.07), 't2201': go(7, 2, 11, 2.201), 't275': go(7, 2, 30, 2.75), 'c3141': go(8, 2, 20, 31.41), 'c9591': go(8, 1, 20, 9.591),
         'c15': go(8, 1, 20, 15), 'bin': go(15, 1, 6, .49, 4), 'poi': go(16, 1, 3.2, 7), 'nb': go(26, 1, 4, .9, 1), 'hyp': go(27, 1, 20, 8, 6, 3), 'ln': go(5, 1, 1, 1, 1)}
    O = Once(new(cur('FitCheck')))
    def fit(ev, a, b=()):
        p = O.run([ENT] + ev + [P(11)], {'D1': list(a), 'D2': list(b)}); assert not p.err, p.err
        return ' | '.join(' | '.join(map(str, q)) for e, q, _ in p.pages[1:])
    ev = [T_(5), T_(4), K(12), K(12), K(4)]
    o.update(gof=fit([P(9), P(5)] + ev, GO, GE), die=fit([P(9), P(4)] + ev, DIE), boys=fit([P(9), P(5)] + ev, BOYS, [1, 4, 6, 4, 1]),
             nine=fit([P(9), P(1), T_(3), K(12), K(12), K(4)], NINE))
    return o

def part_bayes():
    sys.path.insert(0, R105); sys.path.insert(0, os.path.join(REPO, 'tools'))
    from oldnew import S, K, P, F
    z = S(cur('BayesTree'), [P('Enter values'), F(.05, .995, .995, 100000), K(4)]).go()
    assert z.err is None and not z.msgs, (z.err, z.msgs)
    return {'bayes': ' | '.join([t for l in z.shots for t in l[1]][-60:])}

PARTS = {'AnovaLab': part_anova, 'RankLab': part_rank, 'TTestLab': lambda: part_ttest('TTestLab'), 'TTestLabG': lambda: part_ttest('TTestLabG'),
         'Reg': part_reg, 'Table': part_table, 'Dist': part_dist, 'BayesTree': part_bayes}
HOME = {'RegressLab': 'Reg', 'ScatterLab': 'Reg', 'ChiTable': 'Table', 'AgreeLab': 'Table', 'BiNorm3D': 'Table', 'DescribeLab': 'Table', 'StatDist': 'Dist', 'FitCheck': 'Dist'}

# ---------------------------------------------------------------- the examples
EX = []
def ex(key, prog, title, where, *rows, data=''): EX.append((key, prog, title, where, data, rows))
def row(what, hp, exact, pat, shows=None, why='', differs='', made=None):
    """what, HP's printed text, the exact value of HP's quantity, the pattern of the program's number, the value that the program
    should show when it gives another version of the quantity (and why), the reason when HP's printed number is not the exact one, and
    the value that this reason gives, which must agree with what HP printed"""
    return dict(what=what, hp=hp, exact=exact, pat=pat, shows=exact if shows is None else shows, why=why, differs=differs, made=made)

def build():
    import numpy as np
    from scipy import stats as st
    A = lambda v: np.array(v, float)
    # ---- analysis of variance
    def oneway(g):
        a = np.concatenate([A(q) for q in g]); gm = a.mean(); k, n = len(g), len(a)
        b = sum(len(q) * (np.mean(q) - gm) ** 2 for q in g); w = sum(((A(q) - np.mean(q)) ** 2).sum() for q in g)
        return b, w, b / (k - 1) / (w / (n - k)), k - 1, n - k
    def fact(c):         # balanced two-way table with repeats
        c = A(c); a, b, n = c.shape; g = c.mean(); m = c.mean(2)
        s1 = b * n * ((c.mean((1, 2)) - g) ** 2).sum(); s2 = a * n * ((c.mean((0, 2)) - g) ** 2).sum()
        ab = n * ((m - m.mean(1, keepdims=True) - m.mean(0) + g) ** 2).sum()
        return s1, s2, ab, ((c - m[:, :, None]) ** 2).sum(), ((c - g) ** 2).sum()
    b, w, F, d1, d2 = oneway(SCHOOLS); ms = w / d2
    ex('schools', 'AnovaLab', 'One-way analysis of variance, four schools', [('41', '21'), ('67', '06-06'), ('75S', '47')],
       row('sum of squares between', '930.44', b, r'Between \| ([\d,.]+)'), row('sum of squares within', '3599.562', w, r'Within \| ([\d,.]+)'),
       row('F', '1.55092', F, r'\| 310\.15 \| ([\d.]+)'), row('R squared (eta²)', '.20539', b / (b + w), r'eta² = ([\d.]+)'),
       row('omega squared', '.06988', (b - d1 * ms) / (b + w + ms), r'omega² = ([\d.]+)'))
    b, w, F, _, _ = oneway(TREAT)
    ex('treat', 'AnovaLab', 'One-way analysis of variance, three treatments', [('55', '87')], row('sum of squares between', '66.93', b, r'Between \| ([\d,.]+)'),
       row('sum of squares within', '106.00', w, r'Within \| ([\d,.]+)'), row('F', '3.79', F, r'Between(?: \| [\d.,]+){3} \| ([\d.]+)'))
    B = A(BLK); g = B.mean(); r_ = 4 * ((B.mean(1) - g) ** 2).sum(); c_ = 3 * ((B.mean(0) - g) ** 2).sum(); e_ = ((B - g) ** 2).sum() - r_ - c_
    ex('blocks', 'AnovaLab', 'Two-way table without repeats, 3 × 4', [('41', '24–25'), ('65-2', '44'), ('67', '07-05')],
       row('sum of squares, rows', '26.00', r_, r'Blocks \| ([\d.]+)'), row('sum of squares, columns', '3.33', c_, r'Treatment \| ([\d.]+)'), row('sum of squares, error', '6.67', e_, r'Error \| ([\d.]+)'),
       row('F for rows', '11.70', r_ / 2 / (e_ / 6), r'Blocks(?: \| [\d.]+){3} \| ([\d.]+)'), row('F for columns', '1.00', c_ / 3 / (e_ / 6), r'Treatment(?: \| [\d.]+){3} \| ([\d.]+)'))
    m = A([[np.mean(z) for z in q] for q in CELLS]); nh = 6 / sum(1 / len(z) for q in CELLS for z in q); g = m.mean()
    wi = sum(((A(z) - np.mean(z)) ** 2).sum() for q in CELLS for z in q)
    uB = nh * 2 * ((m.mean(0) - g) ** 2).sum(); uAB = nh * ((m - m.mean(1, keepdims=True) - m.mean(0) + g) ** 2).sum()
    y, a, b_ = [], [], []
    for i, q in enumerate(CELLS):
        for j, z in enumerate(q):
            for v in z: y.append(v); a.append(1 - 2 * i); b_.append(j)
    y, a, b_ = A(y), A(a), np.array(b_); E1 = np.c_[(b_ == 0) * 1. - (b_ == 2), (b_ == 1) * 1. - (b_ == 2)]; one = np.ones(len(y))
    def rss(*c): X = np.column_stack(c); e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]; return e @ e
    full = rss(one, a, E1, E1 * a[:, None]); t3 = 'HP used the cell means as if every cell had the same count; AnovaLab uses regression (Type III), and says so on the page'
    ex('cells', 'AnovaLab', 'Two-way analysis of variance with unequal cells', [('75T', '58–60')],
       row('sum of squares, A', '99.28205', nh * 3 * ((m.mean(1) - g) ** 2).sum(), r'A \(D2\) \| ([\d.]+)'),
       row('sum of squares, B', '1.94872', uB, r'B \(D3\) \| ([\d.]+)', rss(one, a, E1 * a[:, None]) - full, t3),
       row('sum of squares, A × B', '.10256', uAB, r'A×B \| ([\d.]+)', rss(one, a, E1) - full, t3), row('sum of squares within', '18.66667', wi, r'Error \| ([\d.]+)'))
    s1, s2, ab, E, T = fact(PH197)
    ex('ph197', 'AnovaLab', 'Two-way analysis of variance, two per cell', [('41A', '4')], row('sum of squares, first factor', '30.42', s1, r'A \(D2\) \| ([\d.]+)'),
       row('F, first factor', '48.29', s1 / (E / 4), r'A \(D2\)(?: \| [\d.]+){3} \| ([\d.]+)'), row('F, second factor', '64.286', s2 / (E / 4), r'B \(D3\)(?: \| [\d.]+){3} \| ([\d.]+)'),
       row('sum of squares, A × B', '0.18', ab, r'A×B \| ([\d.]+)'),
       row('p, A × B', '0.39', st.f.sf(ab / (E / 4), 1, 4), r'A×B(?: \| [\d.]+){4} \| ([\d.]+)', differs='the exact p for F = 0.286 with 1 and 4 degrees of freedom is 0.62'),
       row('sum of squares, total', '73.62', T, r'Total \| ([\d.]+)'), data='Philippe, p. 197')
    s1, s2, ab, E, T = fact(PH133)
    ex('ph133', 'AnovaLab', 'Two-way analysis of variance, three per cell', [('41A', '5')], row('sum of squares, first factor', '0.270', s1, r'A \(D2\) \| ([\d.]+)'),
       row('sum of squares, second factor', '11.603', s2, r'B \(D3\) \| ([\d.]+)'), row('sum of squares, A × B', '3.853', ab, r'A×B \| ([\d.]+)'),
       row('F, A × B', '9.838', ab / (E / 8), r'A×B(?: \| [\d.]+){3} \| ([\d.]+)'), row('p, A × B', '0.014', st.f.sf(ab / (E / 8), 1, 8), r'A×B(?: \| [\d.]+){4} \| ([\d.]+)'),
       row('sum of squares, error', '3.133', E, r'Error \| ([\d.]+)'), data='Philippe, p. 133')
    # ---- rank tests
    H = r'\| H = ([\d.]+)'
    ex('kw', 'RankLab', 'Kruskal-Wallis test, four samples', [('55', '123')],
       row('H', '2.29', st.kruskal(*KW).statistic, H, differs='HP gave the values 1.79 and 1.83 the ranks 11 and 12; their right ranks are 18 and 19, and the seven values from 1.23 to 1.74 are each two ranks too high', made=st.kruskal(*KWR).statistic))
    ex('kwr', 'RankLab', "The same test from HP's printed ranks", [('55', '123'), ('65-2', '77'), ('67T', '19'), ('41T', '23–24')], row('H', '2.29', st.kruskal(*KWR).statistic, H))
    tc = st.tiecorrect(st.rankdata(sum(CONOVER, []))); h = st.kruskal(*CONOVER).statistic; nt = 'HP made no correction for tied values; RankLab makes it'
    ex('conover', 'RankLab', 'Kruskal-Wallis test with tied values', [('75T', '32–34')], row('H', '25.46437', h * tc, H, h, nt + ' and shows the divisor C'), data='Conover, p. 258')
    h = st.kruskal(*KW41)
    ex('kw41', 'RankLab', 'Kruskal-Wallis test, three samples', [('41A', '58')], row('H', '7.90', h.statistic, H), row('p', '.019', h.pvalue, r'approximation: p = ([\d.]+)'))
    def mw(a, b, cc): return st.norm.isf(st.mannwhitneyu(a, b, method='asymptotic', use_continuity=cc).pvalue / 2)
    cc = 'RankLab adds the continuity correction, HP did not'; ct = 'RankLab corrects for ties and adds the continuity correction, HP did neither'
    ex('mw', 'RankLab', 'Mann-Whitney test, 9 and 10 values', [('55', '125'), ('65-1', '77')], row('U', '66.00', st.mannwhitneyu(MW2, MW1).statistic, r'U₂ = ([\d.]+)'),
       row('z', '1.71', mw(MW1, MW2, False), r'z = [-+]([\d.]+)', mw(MW1, MW2, True), cc))
    ex('mw75', 'RankLab', 'Mann-Whitney test, two training methods', [('75T', '42–43')], row('U', '1.5', st.mannwhitneyu(MB, MA).statistic, r'U₂ = ([\d.]+)'),
       row('z', '2.08207', 8.5 / math.sqrt(5 * 4 * 10 / 12), r'z = [-+]([\d.]+)', mw(MA, MB, True), ct))
    ex('mws', 'RankLab', 'Mann-Whitney test, small samples', [('41A', '56')], row('U', '9', st.mannwhitneyu(SB, SA).statistic, r'U₂ = ([\d.]+)'), data='Siegel, p. 120')
    z = 120 / math.sqrt(16 * 23 * 40 / 12); ap = 'the exact p for this z is smaller; HP’s digits are those of a short formula for the normal curve that can be wrong by 0.00025'
    short = lambda z: (1 + .196854 * z + .115194 * z ** 2 + .000344 * z ** 3 + .019527 * z ** 4) ** -4      # both sides of the curve
    ex('mwl', 'RankLab', 'Mann-Whitney test, 16 and 23 values', [('41A', '56')], row('U', '64', st.mannwhitneyu(LA_, LB_).statistic, r'U₁ = ([\d.]+)'),
       row('z', '3.43', z, r'z = [-+]([\d.]+)', mw(LA_, LB_, True), ct),
       row('p, two-sided', '.000927', 2 * st.norm.sf(z), r'z = \S+ p = ([\d.]+)', st.mannwhitneyu(LA_, LB_, method='asymptotic').pvalue, ct, ap, short(z)), data='Siegel, p. 122')
    ex('ws', 'RankLab', 'Wilcoxon signed-rank test, 8 pairs', [('41A', '57')], row('T', '4', 4, r'T- = ([\d.]+)'), data='Siegel, p. 79')
    z = (26 * 27 / 4 - 53) / math.sqrt(26 * 27 * 53 / 24); wz = st.wilcoxon(WL, correction=True, method='asymptotic').pvalue
    ex('wl', 'RankLab', 'Wilcoxon signed-rank test, 26 pairs', [('41A', '57')], row('T', '53', -sum(v for v in WL if v < 0), r'T- = ([\d.]+)'),
       row('z', '3.11', z, r'z = [-+]([\d.]+)', st.norm.isf(wz / 2), ct), row('p, two-sided', '.00230', 2 * st.norm.sf(z), r'z = \S+ p = ([\d.]+)', wz, ct, ap, short(z)), data='Siegel, p. 82')
    q = st.friedmanchisquare(*FR); C = 1 - 6 / (18 * 24)
    ex('friedman', 'RankLab', 'Friedman test, 18 blocks', [('41A', '59')], row('chi-square', '8.58', q.statistic * C, r'Friedman Q = ([\d.]+)', q.statistic, nt + ' and shows the divisor C'),
       row('p', '.014', st.chi2.sf(q.statistic * C, 2), r'approximation: p = ([\d.]+)', q.pvalue, nt), data='Siegel, p. 171')
    s = A(JUDGES).sum(1); W = 12 * ((s - s.mean()) ** 2).sum() / (9 * (216 - 6))
    ex('judges', 'RankLab', "Kendall's coefficient of concordance, three judges", [('75T', '8–9')], row('W', '.1619', W, r"Kendall's W = ([\d.]+)"),
       row('chi-square', '2.4286', 15 * W, r'Friedman Q = ([\d.]+)'), data='Siegel, p. 230')
    ex('spearman', 'RankLab', "Spearman's rank correlation, 15 students", [('55', '115'), ('65-1', '75'), ('67', '18-04 to 18-05'), ('41', '63–64')], row('rs', '.76', st.spearmanr(RK1, RK2).statistic, r'Spearman rs = \+([\d.]+)'))
    # ---- t tests
    for nm in ('TTestLab', 'TTestLabG'):
        r = st.ttest_rel(P1, P2)
        ex('paired', nm, 'Paired t test, five pairs', [('55', '89'), ('65-1', '65'), ('67', '15-04'), ('33E', '39'), ('34C', '49'), ('41', '53'), ('75S', '24–25'), ('28C', '62–63'), ('28S', '61–62')], row('t', '7.16', -r.statistic, r't obt = -([\d.]+) is'),
           row('p, two-sided', '.00201', r.pvalue, r'Report .*?p = ([\d.]+)', differs='HP looked up t rounded to 7.16; with all of its digits p is .00202', made=2 * st.t.sf(7.16, 4)))
        ex('two', nm, 't test for two means', [('55', '92'), ('65-1', '67'), ('67', '15-05'), ('34C', '50'), ('41', '53'), ('75S', '31'), ('28C', '66')], row('t', '1.73', st.ttest_ind(T1, T2).statistic, r't obt = ([\d.]+) is'))
        ex('bf', nm, 'Behrens-Fisher statistic: two means, unequal spreads', [('55', '109'), ('65-2', '74'), ('67T', '14')], row('d', '1.73', st.ttest_ind(T1, T2, equal_var=False).statistic, r't obt = ([\d.]+) is'))
        ex('one', nm, 'One-sample t test, 16 values against 2', [('55', '95'), ('65-2', '67'), ('67T', '2'), ('33E', '45')], row('mean', '1.86', np.mean(ONE), r'and 6 more \|[^|]*?= ([\d.]+)'),
           row('s', '.82', np.std(ONE, ddof=1), r',\s+s = ([\d.]+)'), row('t', '.6919', -st.ttest_1samp(ONE, 2).statistic, r't obt = -([\d.]+) is'))
        ex('iq', nm, 'One-sample t test, five IQ scores against 100', [('75T', '2')], row('t', '3.5781', st.ttest_1samp(IQ, 100).statistic, r't obt = ([\d.]+) is'))
    # ---- lines, curves, several variables
    r = st.linregress(LX, LY); res = A(LY) - r.intercept - r.slope * A(LX)
    ex('line', 'ScatterLab', 'Straight line, seven points', [('55', '39'), ('65-1', '51')], row('intercept', '121.04', r.intercept, r'ŷ = ([\d.]+) '), row('slope, sign left off', '1.03', -r.slope, r'ŷ = 121\.0 - ([\d.]+) x'),
       row('standard error of estimate', '6.34', math.sqrt((res ** 2).sum() / 5), r'√\([\d.]+/5\) = ([\d.]+)'), row('standard error of slope', '.14', r.stderr, r'√\(2,054\) = ([\d.]+)'))
    r = st.linregress(MX, MY_)
    ex('math', 'ScatterLab', 'Straight line, reading score from mathematics score', [('75S', '55–56')], row('intercept', '48.7638', r.intercept, r'ŷ = ([\d.]+) '),
       row('slope', '.4429', r.slope, r'ŷ = 48\.76 \+ ([\d.]+) x'), row('r', '.6477', r.rvalue, r'\| r = ([\d.]+) \|'),
       row('F', '3.6134', r.rvalue ** 2 / (1 - r.rvalue ** 2) * 5, r'0\.2330 = ([\d.]+)', r.slope / r.stderr, 'ScatterLab shows t; t squared is F'))
    def lsq(X, y): X = np.c_[np.ones(len(y)), A(X).T]; b = np.linalg.lstsq(X, A(y), rcond=None)[0]; e = A(y) - X @ b; return b, 1 - (e @ e) / ((A(y) - np.mean(y)) ** 2).sum()
    for k, t, w, X, Y_, hp, r2 in (
            ('cubic', 'Cubic curve, five points', [('41', '47'), ('28C', '57'), ('28S', '56')], [CUX, A(CUX) ** 2, A(CUX) ** 3], CUY, ('47.94', '-9.76', '-41.07', '20.83'), '.87'),
            ('parabola', 'Parabola, seven points', [('41', '49')], [PAX, A(PAX) ** 2], PAY, ('-4.00', '6.64', '1.64'), '.98'),
            ('mlr3', 'Regression on three variables', [('41', '41'), ('28C', '51–52'), ('28S', '50–51')], M3X, M3Y, ('103.4473', '-1.2841', '-1.0369', '-1.3395'), '.9989'),
            ('mlr2', 'Regression on two variables', [('41', '43'), ('65-1', '61'), ('67', '13-04')], M2X, M2Y, ('-.10', '.79', '1.63'), None)):
        b, q = lsq(X, Y_)
        ex(k, 'RegressLab', t, w, *([row('coefficient %d' % i, h_, b[i], r'b%d=([-\d.e]+);' % i) for i, h_ in enumerate(hp)] + ([row('R squared', r2, q, r'Total \| \d+ \| [\d.,]+ \| R² ([\d.]+)')] if r2 else [])))
    # ---- tables of counts, agreement, two variables at once
    al = 'ChiTable adds every table that is no likelier than this one'
    ex('fisher', 'ChiTable', "Fisher's exact test, 7 10 / 8 5", [('65-2', '92–94'), ('67T', '39'), ('41T', '47–48')],
       row('p, one side', '.23', st.hypergeom(30, 15, 17).cdf(7), r'two-sided: \| p = ([\d.]+)', st.fisher_exact([[7, 10], [8, 5]])[1], 'HP added one side; ' + al))
    ex('yates', 'ChiTable', "2 × 2 table with Yates' correction, 9 21 / 17 13", [('55', '105')], row('chi-square', '3.33', st.chi2_contingency([[9, 21], [17, 13]]).statistic, r'Yates corrected χ² = ([\d.]+)'))
    X2 = lambda T: st.chi2_contingency(T, correction=False).statistic; pat = r'\(O - E\)² / E = ([\d.]+)'; q = X2([[2, 5, 4], [3, 8, 7]])
    ex('t23', 'ChiTable', '2 × 3 table', [('41', '60'), ('65-1', '71')], row('chi-square', '.02', q, pat), row('contingency coefficient', '.03', math.sqrt(q / (q + 29)), r'coefficient C = ([\d.]+)'))
    ex('props', 'ChiTable', 'Differences among three proportions', [('65-2', '71')], row('chi-square', '6.47', X2([[232, 260, 197], [168, 240, 203]]), pat))
    ex('poll', 'ChiTable', '2 × 2 table, a television poll', [('67', '17-04 to 17-05')], row('chi-square', '13.33', X2([[80, 120], [170, 130]]), pat))
    ex('sfisher', 'ChiTable', "Fisher's exact test, 1 6 / 4 1", [('41A', '68')],
       row('p, two-sided', '.0909', 2 * st.hypergeom(12, 5, 7).cdf(1), r'two-sided: \| p = ([\d.]+)', st.fisher_exact([[1, 6], [4, 1]])[1], 'HP doubled one side; ' + al), data='Siegel, p. 98')
    q = st.chi2_contingency([[90, 10], [97, 3]])
    ex('ph47', 'ChiTable', "2 × 2 table with Yates' correction, 90 10 / 97 3", [('41A', '69')], row('chi-square', '2.96', q.statistic, r'Yates corrected χ² = ([\d.]+)'),
       row('p', '.085', q.pvalue, r'Yates corrected χ² = [\d.]+,\s+p = ([\d.]+)'), data='Philippe, p. 47')
    b, w, F, _, _ = oneway(ICC)
    ex('icc', 'AgreeLab', 'Intraclass correlation, eight pairs', [('65-2', '89–90'), ('67T', '33–34'), ('41T', '41'), ('75T', '22–24')], row('r', '.697446', (b / 7 - w / 8) / (b / 7 + w / 8), r'ICC\(1,1\) \| ([\d.]+)'))
    pk = 1 / (2 * math.pi * math.sqrt(1 - .49))
    ex('bvn', 'BiNorm3D', 'Bivariate normal density at its center, ρ = 0.7', [('55', '59'), ('65-1', '37')], row('f, spreads 1.5 and 0.5', '.30', pk / .75, r'peak ([\d.]+)', pk, 'BiNorm3D has spreads of 1 and 1; its peak divided by 1.5 × 0.5 is HP’s number'))
    # ---- describing data
    G = np.repeat([2, 3, 5, 6], [11, 4, 1, 7]); cut = 'the HP-75 cut the digits off instead of rounding'; off = lambda v: math.floor(v * 1e5) / 1e5; dn = 'HP divided by n; DescribeLab divides by n − 1'
    ex('g75', 'DescribeLab', 'Mean and spread of grouped data, n = 23', [('75S', '2')], row('mean', '3.52173', G.mean(), r'Mean[^|]*\| ([\d.]+)', differs=cut, made=off(G.mean())), row('s', '1.80578', G.std(ddof=1), r'\| s \| ([\d.]+)', differs=cut, made=off(G.std(ddof=1))),
       row('variance', '3.26086', G.var(ddof=1), r'\| s² \| ([\d.]+)', differs=cut, made=off(G.var(ddof=1))))
    G = np.repeat([1, 2, 3, 4, 6], [1, 5, 4, 3, 2])
    ex('g41', 'DescribeLab', 'Mean and spread of grouped data, n = 15', [('41', '17')], row('mean', '3.13', G.mean(), r'Mean[^|]*\| ([\d.]+)'), row('second moment', '1.98', G.var(), r'\| s² \| ([\d.]+)', G.var(ddof=1), dn))
    ex('scores', 'DescribeLab', 'Standard deviation of 11 scores', [('55', '43')], row('s', '10.54', np.std(SCORES, ddof=1), r'\| s \| [\d.]+ \| ([\d.]+)'))
    ex('eight', 'DescribeLab', 'Mean and spread of eight values', [('75T', '79–80')], row('mean', '17.625', np.mean(EIGHT), r'Mean[^|]*\| [\d.]+ \| ([\d.]+)'), row('s', '7.51561', np.std(EIGHT), r'\| s \| [\d.]+ \| ([\d.]+)', np.std(EIGHT, ddof=1), dn))
    # ---- distributions
    D = 'StatDist'; up, lo = r'P\(X > \S+\) = ([\d.]+)', r'P\(X ≤ \S+\) = ([\d.]+)'; pt = r'P\(X = \S+\) = ([\d.]+)'; de = r'f\(x\) = ([\d.]+)'
    ap2 = 'the HP-75 program used an approximation; HP’s book says that its p values are good to about two places'; side = 'HP counted both sides of the curve; StatDist shows one side'; sq = 'StatDist shows the standard deviation; its square is the variance'
    ex('n118', D, 'Normal curve above 1.18', [('75S', '18'), ('41', '66–68')], row('area', '.119', st.norm.sf(1.18), up), row('height', '.20', st.norm.pdf(1.18), de))
    ex('n228', D, 'Normal curve above −2.28', [('41', '66–68')], row('area', '.99', st.norm.sf(-2.28), up))
    ex('f421', D, 'F with 7 and 6 degrees of freedom, above 4.21', [('55', '54'), ('65-1', '35')], row('area', '.05', st.f.sf(4.21, 7, 6), up))
    ex('f421', D, 'The same F on the HP-75', [('75S', '18–19')], row('area', '.051', st.f.sf(4.21, 7, 6), up, differs=ap2))
    ex('f225', D, 'F with 4 and 20 degrees of freedom, above 2.25', [('55', '54'), ('65-1', '35'), ('34C', '43')], row('area', '.10', st.f.sf(2.25, 4, 20), up))
    ex('f907', D, 'F with 3 and 5 degrees of freedom, above 0.907', [('65-2', '18')], row('area', '.50', st.f.sf(.907, 3, 5), up))
    ex('f307', D, 'F with 1 and 15 degrees of freedom, above 3.07', [('65-2', '18')], row('area', '.10', st.f.sf(3.07, 1, 15), up))
    ex('t2201', D, 't with 11 degrees of freedom, 2.201', [('55', '57'), ('65-1', '33')], row('area between −2.201 and 2.201', '.95', 1 - 2 * st.t.sf(2.201, 11), up, st.t.sf(2.201, 11), side))
    ex('t2201', D, 'The same t on the HP-75', [('75S', '18–19')], row('area beyond ±2.201', '.048', 2 * st.t.sf(2.201, 11), up, st.t.sf(2.201, 11), side, ap2))
    ex('t275', D, 't with 30 degrees of freedom, 2.75', [('55', '57'), ('65-1', '33')], row('area between −2.75 and 2.75', '.99', 1 - 2 * st.t.sf(2.75, 30), up, st.t.sf(2.75, 30), side))
    ex('c3141', D, 'Chi-square with 20 degrees of freedom, above 31.41', [('75S', '18')], row('area', '.05', st.chi2.sf(31.41, 20), up))
    ex('c9591', D, 'Chi-square with 20 degrees of freedom, up to 9.591', [('55', '49 and 51'), ('65-1', '31')], row('area', '.03', st.chi2.cdf(9.591, 20), lo), row('height', '.02', st.chi2.pdf(9.591, 20), de))
    ex('c15', D, 'Chi-square with 20 degrees of freedom, up to 15', [('41', '72'), ('67', '10-03')], row('area', '.22', st.chi2.cdf(15, 20), lo), row('height', '.06', st.chi2.pdf(15, 20), de))
    ex('bin', D, 'Binomial, n = 6, p = 0.49', [('55', '65'), ('65-1', '43')], row('exactly 4', '.22', st.binom.pmf(4, 6, .49), pt), row('at most 4', '.90', st.binom.cdf(4, 6, .49), lo))
    ex('poi', D, 'Poisson, mean 3.2', [('55', '67'), ('65-1', '48')], row('exactly 7', '.03', st.poisson.pmf(7, 3.2), pt), row('at most 7', '.98', st.poisson.cdf(7, 3.2), lo))
    ex('nb', D, 'Negative binomial, r = 4, p = 0.9', [('55', '69'), ('65-1', '45')], row('exactly 1', '.26', st.nbinom.pmf(1, 4, .9), pt), row('at most 1', '.92', st.nbinom.cdf(1, 4, .9), lo), row('mean', '.44', 4 * .1 / .9, r'mean = ([\d.]+)'))
    Hg = st.hypergeom(20, 8, 6)
    ex('hyp', D, 'Hypergeometric, 6 drawn from 20, of which 8 count', [('55', '72'), ('65-1', '47')], row('exactly 3', '.32', Hg.pmf(3), pt), row('at most 3', '.86', Hg.cdf(3), lo), row('mean', '2.40', Hg.mean(), r'mean = ([\d.]+)'), row('variance', '1.06', Hg.var(), r'sd = ([\d.]+)', Hg.std(), sq))
    Ln = st.lognorm(1, scale=math.e)
    ex('ln', D, 'Lognormal, μ = 1, σ = 1', [('55', '61'), ('65-1', '39')], row('mean', '4.48', Ln.mean(), r'mean = ([\d.]+)'), row('variance', '34.51', Ln.var(), r'sd = ([\d.]+)', Ln.std(), sq), row('height at 1', '.24', Ln.pdf(1), de))
    # ---- goodness of fit, skewness, Bayes
    x2 = r'χ² = ([\d.]+), df'
    ex('gof', 'FitCheck', 'Goodness of fit, six cells', [('55', '101–102'), ('65-1', '68'), ('67', '16-02'), ('33E', '36'), ('34C', '54'), ('41', '56')], row('chi-square', '4.84', st.chisquare(GO, GE).statistic, x2))
    ex('die', 'FitCheck', 'Goodness of fit, a die thrown 120 times', [('65-1', '69'), ('67', '16-03'), ('34C', '54'), ('41', '57')], row('chi-square', '5.00', st.chisquare(DIE).statistic, x2))
    e = A([125, 500, 750, 500, 125]); g = 2 * (A(BOYS) * np.log(A(BOYS) / e)).sum(); q = st.chisquare(BOYS, e); gx = 'HP used the likelihood-ratio G, FitCheck uses Pearson’s χ²'
    ex('boys', 'FitCheck', 'Goodness of fit, boys in 2,000 families of four children', [('41A', '68')], row('G', '1.685', g, r'\(O - E\)²/E = ([\d.]+)', q.statistic, gx), row('p', '.794', st.chi2.sf(g, 4), r'df = 4, p = ([\d.]+)', q.pvalue, gx))
    ex('nine', 'FitCheck', 'Mean, skewness and kurtosis, nine values', [('55', '36'), ('41', '16')], row('mean', '4.21', np.mean(NINE), r'n = 9,\s+\S = ([\d.]+),\s+s = '), row('skewness', '.24', st.skew(NINE), r'Skewness g₁ = \+([\d.]+)'),
       row('kurtosis', '2.84', st.kurtosis(NINE, fisher=False), r'kurtosis g₂ = (-[\d.]+)', st.kurtosis(NINE), 'FitCheck shows the excess kurtosis: HP’s number less 3'))
    p = .95 * .005 / (.95 * .005 + .05 * .995)
    ex('bayes', 'BayesTree', "Bayes' formula: .95 and .005 against .05 and .995", [('55', '10–11')], row('P(first cause, given the event)', '.09', p, r'PPV = ([\d.]+)', 1 - p, 'BayesTree shows the other cause: 1 less HP’s number'))

# what the program's number is, where it is not HP's quantity
NAME = {('cells', 'sum of squares, B'): 'sum of squares, B (Type III)', ('cells', 'sum of squares, A × B'): 'sum of squares, A × B (Type III)', ('conover', 'H'): 'H, corrected for ties',
        ('mw', 'z'): 'z, with the continuity correction', ('mw75', 'z'): 'z, with both corrections', ('mwl', 'z'): 'z, with both corrections', ('mwl', 'p, two-sided'): 'its p, two-sided',
        ('wl', 'z'): 'z, with both corrections', ('wl', 'p, two-sided'): 'its p, two-sided', ('friedman', 'chi-square'): 'Q, corrected for ties', ('friedman', 'p'): 'its p', ('math', 'F'): 't, whose square is F',
        ('fisher', 'p, one side'): 'p, two-sided', ('sfisher', 'p, two-sided'): 'p, two-sided, by the other rule', ('bvn', 'f, spreads 1.5 and 0.5'): 'f, spreads 1 and 1', ('g41', 'second moment'): 's², dividing by n − 1',
        ('eight', 's'): 's, dividing by n − 1', ('t2201', 'area between −2.201 and 2.201'): 'area above 2.201', ('t2201', 'area beyond ±2.201'): 'area above 2.201', ('t275', 'area between −2.75 and 2.75'): 'area above 2.75',
        ('hyp', 'variance'): 'standard deviation', ('ln', 'variance'): 'standard deviation', ('boys', 'G'): 'χ²', ('boys', 'p'): 'its p', ('nine', 'kurtosis'): 'excess kurtosis', ('bayes', 'P(first cause, given the event)'): 'PPV, for the second cause'}

def page(p): return ('pp. ' if re.search('–| to | and ', p) else 'p. ') + p

def right(shown, exact):
    "is the text a correct rounding of the value, at the digits it has?"
    s = shown.replace(',', '').rstrip('.')
    if 'e' in s: return abs(float(s) - exact) <= 1e-7 * max(1, abs(exact))
    d = len(s.split('.')[1]) if '.' in s else 0
    return abs(float(s) - exact) <= .5 * 10 ** -d * (1 + 1e-6) + 1e-9

def main():
    if '--part' in sys.argv:
        o = PARTS[sys.argv[sys.argv.index('--part') + 1]](); print('\n@@' + json.dumps(o)); sys.stdout.flush(); os._exit(0)
    build(); env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONIOENCODING='utf-8')
    def one(n):
        r = subprocess.run([sys.executable, os.path.abspath(__file__), '--part', n], capture_output=True, text=True, encoding='utf-8', env=env, timeout=900)
        m = re.findall(r'^@@(.*)$', r.stdout or '', re.M); return n, json.loads(m[-1]) if m else None, (r.stderr or r.stdout or '')[-1500:]
    with ThreadPoolExecutor(4) as t: got = {n: (o, e) for n, o, e in t.map(one, PARTS)}
    table = '--table' in sys.argv; n = bad = 0; keys, progs, hpoff, other = set(), set(), set(), set(); last = ''
    for key, prog, title, where, data, rows in EX:
        o, err = got[HOME.get(prog, prog)]; progs.add(prog); keys.add(key); line = []
        if not table:
            src = '; '.join('%s, %s' % (BOOKS[b][0].split(' (')[0], page(p)) for b, p in where) + (' (data from %s)' % data if data else '')
            print('\n%s: %s\n   %s' % (prog, title, src))
        if o is None: bad += 1; print('   FAIL  the session did not run: ' + err); continue
        for r in rows:
            m = re.search(r['pat'], o[key]); s = m[1] if m else None; ok_hp = right(r['hp'], r['exact'])
            ok = s is not None and right(s, r['shows']) and ok_hp != bool(r['differs']) and (r['made'] is None or right(r['hp'], r['made']))
            n += 1; bad += not ok; ident = (key, title, r['what']); name = NAME.get((key, r['what']), r['what']); assert bool(r['why']) == ((key, r['what']) in NAME), ident
            if not ok_hp: hpoff.add(ident)
            if r['why']: other.add(ident)
            note = '; '.join(filter(None, [r['differs'] and 'HP’s number is off: ' + r['differs'], r['why']])); line.append((r['what'], r['hp'], s + ('' if ok else ' **WRONG**') if s else '**NONE**', name))
            if not table: print('   %s  %-31s HP %-9s exact %-9s program %-11s %s' % ('ok  ' if ok else 'FAIL', r['what'], r['hp'], '%.6g' % r['exact'], s, '(' + (name + '; ' if name != r['what'] else '') + note + ')' if note else ''))
        if table and prog != 'TTestLabG':
            if prog != last: print('\n**%s**\n\n| Example | HP printed it in | HP’s answer | The program shows |\n|---|---|---|---|' % (prog if prog != 'TTestLab' else 'TTestLab and TTestLabG'))
            last = prog; cell = lambda k: '; '.join('%s = %s' % (q[0 if k == 1 else 3], q[k].replace('-', '−')) for q in line)
            print('| %s | %s | %s | %s |' % (title, '; '.join('%s %s' % (SHORT[b], page(p)) for b, p in where) + (' (data from %s)' % data if data else ''), cell(1), cell(2)))
    print('\n%s%d numbers from %d programs, given the data of %d HP examples: %d right, %d wrong.' % ('' if table else 'RESULT  ', n, len(progs), len(keys), n - bad, bad))
    print('%s%d of HP\'s printed numbers are not the exact ones, and for %d numbers the program shows another version of the quantity; each has its reason beside it.' % ('' if table else '        ', len(hpoff), len(other)))
    if not table:
        print('\nThe books, all by Hewlett-Packard Company:')
        for t, pn, yr in BOOKS.values(): print('   %s. Part %s. %s' % (t, pn, 'Year printed: %s.' % yr if yr else 'No year in the scan.'))
    sys.exit(bad > 0)
if __name__ == '__main__': main()
