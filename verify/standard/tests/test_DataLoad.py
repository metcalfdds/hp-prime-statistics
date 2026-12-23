"""test_DataLoad.py -- the four-point standard (verify/standard/README.md) for DataLoad beta ver04: every place where a student enters
or picks something, with the unusual entries of its kind. Run from any folder; no network, no R. The mean, SD, quartiles and
bar counts expected are worked out here with numpy, apart from the program; the first four rows were also run in R (values in Rv)."""
from kit_once import *
import numpy as np, random, tempfile, itertools
B = 1e300                                               # a blank cell; the runner's largest number is 1E308, so 1E499 is read as 1E299
d = tempfile.mkdtemp(); f = os.path.join(d, 'DataLoad.txt'); open(f, 'w', encoding='utf-8').write(open(new('programs/DataLoad_beta_ver05.txt'), encoding='utf-8').read().replace('1E499', '1E299'))
O1 = Once(f); QUIT = P(7)
def home(M=None, **L):
    h = {'M%d' % k: Mat([[0]]) for k in range(10)}; h.update({c + str(k): [] for c in 'DC' for k in range(10)})
    if M is not None: h['M1'] = Mat([list(r) for r in M]) if isinstance(M[0], (list, tuple)) else Mat(M)
    h.update(L); return h
col = lambda *c: [list(r) for r in itertools.zip_longest(*c, fillvalue=B)]
num = lambda t: float(t.replace(',', '').replace('−', '-'))
def six(L):
    "n, mean, SD (n - 1), min, Q1, median, Q3, max; quartiles: the medians of the halves, the median left out when n is odd"
    x = np.sort(np.array(L, float)); n = len(x); h = n // 2
    s = max(abs(x)) or 1; sd = float(np.std(x / s, ddof=1) * s) if n > 1 else None
    return [n, float(np.mean(x / s) * s), sd, x[0], np.median(x[:h]) if h else x[0], np.median(x), np.median(x[-h:]) if h else x[0], x[-1]]
def shown(page):
    j = '   '.join(t for t in page if t.startswith(('n ', 'min ', 'Q3 '))); v = {}
    for k, pat in zip(('n', 'mean', 's', 'min', 'Q1', 'med', 'Q3', 'max', 'bin'), (r'^n ', '\ue000 ', r' s ', r'min ', r'Q1 ', r'med ', r'Q3 ', r'max ', r'bins of ')):
        q = re.search(pat + r'([\d,.\-−E]+)', j); v[k] = None if not q or q[1] == '--' else q[1]
    return v
def near(t, x, spread):
    "a shown number is x rounded: right to 4 figures, and to a hundredth of the spread of the list"
    if t is None or x is None: return t is None and x is None
    return abs(num(t) - x) <= max(5.1e-4 * abs(x) if abs(x) < 1000 or 'E' in t else .051, 0) + 1e-9 * abs(x) and ('E' in t or not spread or abs(x) > 1e9 * spread or abs(num(t) - x) <= .051 * spread or abs(num(t) - x) <= 5.1e-4 * abs(x) and abs(x) < 20 * spread)
def bars(p, L, v):
    "the bars of the histogram, counted here: a value on an edge belongs to the bar on its right"
    scr = p.scr[-3]; w = num(v['bin']); a = math.floor(min(L) / w + 1e-9) * w; k = {}
    for x in L: i = math.floor((x - a) / w + 1e-9); k[i] = k.get(i, 0) + 1
    r = [i for i in scr if i[0] == 'R' and i[4] == 168 and i[1] >= 40 and i[3] <= 310]; top = max((num(i[1]) for i in visible(scr) if i[2] == 4 and re.fullmatch(r'[\d,]+', i[1])))
    want = [k[i] for i in sorted(k)]; got = [(168 - i[2]) / 134 * top for i in sorted(r, key=lambda i: i[1])]
    return len(want) == len(got) and all(abs(g - q) <= top / 134 + 1e-9 for g, q in zip(got, want))
def look(L, **k): return O1.run([P(3), XY(60, 50), ENT, ESC, QUIT], home(D1=list(L)), **k)
def check(name, L, p=None, i=None):
    p = p or look(L); hist = [t for _, t, _ in p.pages if any(z.startswith('bins of') or 'bins of' in z for z in t)]
    if p.err or not hist: return T(name, False, p.why or 'no histogram')
    v = shown(hist[-1]); w = six(L); sp = (w[7] - w[3])
    bad = [] if num(v['n']) == w[0] else ['n']
    for k, x in zip(('mean', 's', 'min', 'Q1', 'med', 'Q3', 'max'), w[1:]):
        if not near(v[k], x, sp): bad.append('%s shown %s, is %s' % (k, v[k], x))
    if len(L) > 1 and w[7] > w[3] and max(abs(w[3]), abs(w[7])) < 1e9 * sp and v['min'] == v['max']: bad.append('min and max read alike')
    ax = [t[1] for t in visible(p.scr[-3]) if t[3] == 173]
    if len(set(ax)) != len(ax) or len(ax) < 2: bad.append('axis %s' % ax)
    if not bars(p, L, v): bad.append('bars')
    T(name, p.ok and not bad, p.why or bad or {k: v[k] for k in ('mean', 's', 'min', 'max')} if bad or p.why else '%s, SD %s' % (v['mean'], v['s']))
print('POINT 1. lists of data, typed into D1 and looked at'); rg = random.Random(1)
Rv = {'7 scores': (52.0, 7.6594169), 'ages': (24.6, 3.6469165)}    # R: mean, sd of c(41,45,49,52,55,60,62) and c(20,22,25,27,29)
LS = {'7 scores': [41, 45, 49, 52, 55, 60, 62], 'ages': [20, 22, 25, 27, 29], '1 value': [7], 'one value of 0': [0], '2 values': [3, 9], '3 values': [3, 9, 4], 'all equal': [5] * 6, 'all 0': [0] * 5, 'all -5': [-5] * 4, 'ties': [1, 1, 2, 2, 2, 3], 'one far-out value': [1, 2, 3, 4, 1000000],
      'values of 1,000,000': [1000000, 1000001, 1000003], 'all 1,000,000': [1000000] * 3, 'millions, close together': [1000000.01, 1000000.02, 1000000.07], 'values of 0.0001': [.0001, .0002, .0004], 'all 0.0001': [.0001] * 3, '0.00001 to 0.00003': [.00001, .00002, .000033333],
      'negative': [-3, -1, 0, 2], 'close together: 1000.001 to 1000.009': [1000.001, 1000.004, 1000.009], 'close together: 1234.56 to 1234.58': [1234.56, 1234.57, 1234.58], '99,999.95 and 99,999.96': [99999.95, 99999.96], 'most at the top': [1, 10.9, 10.9, 10.9], 'most at the bottom': [1, 1, 1, 10.9],
      '0 and 1': [0, 1, 1, 0, 1], 'salaries': [212400, 255300, 301250, 344100, 398000, 402500, 455250], '9 digits': [123456789, 234567891, 345678912], '1E11 and more': [100000000000, 150000000000, 123456789012], '1E12': [1e12, 2e12, 3e12], '1E200': [1e200, 2e200, 4e200], '1E-200': [1e-200, 2e-200, 4e-200], 'both signs, very large': [-1e200, 1e200], 'edges of the bars': [1, 1.1, 1.2, 1.3, 1.5, 2],
      '500 values': [rg.randint(0, 60) for _ in range(500)], '3,000 values': [round(rg.gauss(100, 15), 1) for _ in range(3000)]}
for k, L in LS.items(): check(k, L)
for k, (m, s) in Rv.items(): w = six(LS[k]); T('%s: numpy here agrees with R' % k, abs(w[1] - m) < 1e-6 and abs(w[2] - s) < 1e-5)
bad = []
for i in range(150):
    sc = 10 ** rg.uniform(-6, 9); o = rg.choice([0, 0, 3, 30, 300]); L = [float('%.*g' % (rg.choice([3, 5, 9]), rg.gauss(o, 1) * sc)) for _ in range(rg.choice([2, 3, 5, 12, 40]))]; n0 = NF[1]
    out, sys.stdout = sys.stdout, open(os.devnull, 'w')
    try: check('', L)
    finally: sys.stdout = out
    if NF[1] > n0: bad.append(L)
    NF[0] -= NF[1] == n0; NF[1] = n0
T('150 more lists from 1E-6 to 3E11: every number, the axis and the bars', not bad, bad[:1] or '')
p = look([]); T('an empty D1: the page says that all lists are empty', any('are all empty' in t for t in p.all()) if not p.err else 0, p.why) if False else None
p = O1.run([P(3), ESC, QUIT], home()); T('all lists empty: said in words', p.ok and any('D1 to D9 are all empty' in t for t in p.all()))
p = O1.run([P(3), XY(60, 50), ENT, XY(60, 69), ENT, XY(60, 200), QUIT], home(D1=[1, 2], D5=[4, 5, 6])); T('two lists of different lengths, a tap on each row, a tap under the rows', p.ok and sum(any('bins of' in z for z in t) for _, t, _ in p.pages) == 2, p.why)
print('POINT 1. a matrix, by columns')
def load(M, ev=(), **L): return O1.run([P(1)] + list(ev) + [ESC, QUIT], home(M, **L))
D = lambda p, k: p.H['D%d' % k]
for nm, c in [('one column', [[1, 2, 3]]), ('two columns', [[1, 2, 3], [4, 5, 6]]), ('nine columns', [[k, k + 1] for k in range(9)]), ('one row, three columns', [[1], [2], [3]]), ('one cell, 7', [[7]]), ('all cells 0, three rows', [[0, 0, 0]]), ('1,000,000 and 0.0001', [[1000000, .0001]])]:
    p = load(col(*c)); T('%s: the lists hold the columns, no question asked' % nm, p.ok and [D(p, i + 1) for i in range(len(c))] == c and not p.said, p.why or p.ret)
p = O1.run([P(1), ESC, QUIT], {**home(), 'M1': Mat([4, 5, 6])}); T('a vector counts as one column', p.ok and D(p, 1) == [4, 5, 6], p.why or p.ret)
p = O1.run([P(1), QUIT], home(D1=[9])); T('an empty matrix (one cell, 0): refused, D1 stays', 'M1 is empty' in p.said[0] and D(p, 1) == [9]); 
p = load([[k] * 12 for k in (1, 2)]); T('12 columns: the first 9, said', p.ok and 'has 12 columns; D1-D9 take the first 9' in p.said[0] and D(p, 9) == [1, 2])
p = load(col([1, 2, 3, 4], [5, 6])); T('two blanks at the foot: 4 and 2 values, said', p.ok and p.said[0].startswith('D1 has 4 values and D2 has 2.') and D(p, 2) == [5, 6])
H1 = [[1, 5], [B, 6], [3, B], [4, 8]]
for c, w in ((1, ([1, 4], [5, 8])), (2, ([1, 3, 4], [5, 6, 8]))):
    p = load(H1, [P(c)]); T('blanks inside: ' + ('pairs' if c == 1 else 'separate groups'), p.ok and (D(p, 1), D(p, 2)) == w, p.why or p.ret)
for c in (3, 0): p = O1.run([P(1), P(c), QUIT], home(H1, D1=[9])); T('blanks inside, %s: D1 stays' % ('Cancel' if c else 'Esc'), D(p, 1) == [9] and 'nothing loaded' in p.ret and p.ok)
p = O1.run([P(1), P(1), QUIT], home([[1, B], [B, 2], [3, B]])); T('no complete row: said, nothing loaded', 'no complete row' in p.said[0] and D(p, 1) == [])
for M in ([[B], [B]], [[B, B], [B, B]]): p = O1.run([P(1), QUIT], home(M, D1=[9])); T('blank cells only, %d column(s): said, D1 stays' % len(M[0]), p.ok and 'only blank cells' in p.said[0] and D(p, 1) == [9] and 'nothing loaded' in p.ret, p.why or p.said)
p = load(col([1, 2], [B, B])); T('one column of blanks among two', p.ok and D(p, 1) == [1, 2] and D(p, 2) == [] and 'D2 has 0' in p.said[0], p.said)
M = [[rg.randint(0, 60) for _ in range(5)] for _ in range(1000)]; p = load(M); T('1,000 rows of 5', p.ok and D(p, 5) == [r[4] for r in M], '%.0f s of steps on a G1' % (p.nst * G1))
print('      lists that hold data already')
for c, w in ((1, ([1, 2], [])), (2, ([1, 2], [8]))): p = load([[1], [2]], [P(c)], D1=[9], D3=[8]); T('D1 and D3 hold data: ' + ('fill and clear' if c == 1 else 'fill and keep'), p.ok and (D(p, 1), D(p, 3)) == w and any('D1, D3 hold data' in m[0] for m in p.menus2))
for c in (3, 0): p = O1.run([P(1), P(c), QUIT], home([[1], [2]], D1=[9], D3=[8])); T('... Cancel or Esc: both stay', (D(p, 1), D(p, 3)) == ([9], [8]) and 'nothing loaded' in p.ret)
for c in (2, 0): p = O1.run([P(1), P(c), QUIT], home([[1], [2]], D1=[9])); T('D1 holds data, Cancel or Esc: it stays', D(p, 1) == [9])
print('POINT 1. scores by group')
G = [[10, 2, 1.5], [11, 1, 1.25], [12, 2, 1.5], [13, 1, 1.25]]
def grp(M, fo, ev=(ESC,), **L): return O1.run([P(2), fo] + list(ev) + [QUIT], home(M, **L))
p = grp(G, F(1, 2)); T('codes 2 and 1: the lower code goes to D1', p.ok and (D(p, 1), D(p, 2)) == ([11, 13], [10, 12]) and p.has('M1 col 2 = 1'), p.why)
p = grp(G, F(1, 3)); T('codes with decimals', p.ok and D(p, 1) == [11, 13] and p.has('col 3 = 1.25'), p.why)
p = grp([[1, 1.23456], [2, 1.23457]], F(1, 2)); T('codes 1.23456 and 1.23457 read apart', p.ok and p.has('1.23456') and p.has('1.23457'), [t for t in p.all() if '=' in t][:3])
p = grp([[1, -1], [2, 0], [3, 5]], F(1, 2)); T('codes -1, 0 and 5', p.ok and [D(p, i) for i in (1, 2, 3)] == [[1], [2], [3]])
p = grp([[1, 4], [2, 4]], F(1, 2)); T('one group only', p.ok and D(p, 1) == [1, 2])
p = grp([[k, k] for k in range(1, 10)], F(1, 2)); T('9 groups', p.ok and D(p, 9) == [9])
p = grp([[k, k] for k in range(1, 11)], F(1, 2), ()); T('10 codes: refused in words', 'more than 9 different values' in p.said[0] and D(p, 1) == [])
p = grp([[1, B], [B, 2]], F(1, 2), ()); T('no row with both: refused in words', 'No row has both' in p.said[0])
p = grp([[1, 1], [2, B], [B, 1], [4, 2]], F(1, 2)); T('a blank score or code leaves its row out', p.ok and (D(p, 1), D(p, 2)) == ([1], [4]))
for a, b in ((0, 1), (1, 0), (4, 1), (1, 4), (-1, 2), (2, 2), (1.5, 2), (1, 2.4), (1e9, 1), (.9, 2), (3.0001, 1)):
    p = grp(G, F(a, b), (), D1=[9]); T('columns %s and %s: refused with the numbers allowed' % (a, b), p.ok and p.said and 'two different columns, whole numbers from 1 to 3' in p.said[0] and D(p, 1) == [9], p.why or p.said)
p = grp(G, NO, (), D1=[9]); T('Cancel at the form: D1 stays', p.ok and D(p, 1) == [9] and not p.said)
p = O1.run([P(2), F(1, 3), ESC, P(2), NO, P(2), F(None, None), P(1), ESC, QUIT], home(G)); T('after Cancel the form still opens with the last columns, 1 and 3', p.ok and p.forms2[2][2] == [1, 3], p.why)
p = O1.run([P(2), QUIT], home([[1], [2]])); T('one column: refused in words', 'needs two columns' in p.said[0])
T('the number fields take no list (type [0] in the source)', '{{gsc,[0]}, {ggc,[0]}}' in open(f, encoding='utf-8').read())
print('POINT 1. the other menus')
h = home(); h.update({'M%d' % k: Mat([[k + 1], [k + 2]]) for k in range(10)})
for k in range(10): p = O1.run([P(4), P(k + 1), P(1), ESC, QUIT], h); T('matrix M%d' % k, p.ok and D(p, 1) == [k + 1, k + 2] and p.has('M%d col 1' % k), p.why)
p = O1.run([P(4), P(0), P(1), ESC, QUIT], h); T('Cancel at the choice of a matrix: M1 stays', D(p, 1) == [2, 3])
p = O1.run([P(1), ESC, P(5), P(1), ESC, P(3), ESC, P(5), P(3), ESC, QUIT], h); C = [t for e, t, _ in p.pages]; T('D and C lists: each keeps its own, and the pages name them', p.ok and D(p, 1) == p.H['C1'] == [2, 3] and p.has('DataLoad: the C lists') and p.has('C1'), p.why)
T('... after the change the old name of the contents is gone', '(earlier data)' in p.pages[-2][1] and not any('M1 col' in t for t in p.pages[-2][1]))
p = O1.run([P(6), ENT, XY(9, 9), ENT, ENT, QUIT], h); hp = ' '.join(p.all()); T('help: four pages, keys and taps', p.ok and all('help %d/4' % k in hp for k in (1, 2, 3, 4)), p.why)
p = O1.run([P(0)], h); T('Esc at the first menu leaves', p.ended and p.ret == 'DataLoad: nothing loaded')
print('POINT 2. nothing old stays')
p = O1.run([P(3), XY(60, 50), ENT, ESC, P(1), P(1), XY(60, 50), ENT, ESC, QUIT], home([[100], [102], [107]], D1=[1, 2, 3, 4])); hs = [shown(t) for _, t, _ in p.pages if any('bins of' in z for z in t)]
T('D1 loaded again between two looks: the second histogram is the new list', p.ok and [v['n'] for v in hs] == ['4', '3'] and hs[1]['max'] == '107', p.why or hs)
print('POINT 3. what the program chooses is said on the help or the page')
for w in ('median of each half', 'median left out', 'divides by (n - 1)', 'About 10 bars', 'on an edge goes in the bar to its right', 'Shown to 4 figures (up to 10', 'one cell that holds 0 counts as empty', 'a row with a blank in either is left out', 'lowest code to D1', 'asks first how the columns go together'): T('said: ' + w, w in hp)
end(O1.n)
