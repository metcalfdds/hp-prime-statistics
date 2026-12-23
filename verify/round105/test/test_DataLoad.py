"""test_DataLoad.py -- round 105: DataLoad beta ver03 against beta ver02. One check for each fault that was fixed.  (Since round 107 the new file is beta ver04.)"""
from fin5 import *
import subprocess
sys.path.insert(0, ROOT + 'tools')
from msgbox_fit_v1 import box_lines
N = new('programs/DataLoad_beta_ver04.txt'); V = old('programs/DataLoad_beta_ver02.txt'); B = 9.99999999999e499 if False else 1e300
def pre(M=None, D={}):
    def g(s):
        s.H.update({'M%d' % k: Mat([[0]]) for k in range(10)}); s.H.update({'D%d' % k: [] for k in range(10)}); s.H.update({'C%d' % k: [] for k in range(10)})
        if M: s.H['M1'] = Mat([list(r) for r in M])
        s.H.update({k: list(v) for k, v in D.items()})
    return g
def lt(p, y): return [i for i in visible(p.scr[y]) if i[0] == 'T']
LOOK = [P(3), XY(60, 50), K(30), K(4), P(7)]     # look at the lists, tap row 1, back, leave, quit
def looks(f, L): return S(f, LOOK, pre=pre(D={'D1': L})).go()
print('1. five numbers of 100,000 and more')
L = [212400, 255300, 301250, 344100, 398000, 402500, 455250]; o = looks(V, L); n = looks(N, L)
O('texts past the right edge', widths(o)); T('nothing past the edge; max whole', not widths(n) and n.has('max 455,250'), [t for t in n.pages[2][1] if 'max' in t or 'min' in t])
r = subprocess.run(['Rscript', '-e', 'x<-c(%s);cat(median(x[1:3]),median(x),median(x[5:7]),mean(x),sd(x))' % ','.join(map(str, L))], capture_output=True, text=True).stdout
T('the five numbers by R (quartiles with the median left out)', n.has('Q1 255,300   med 344,100') and n.has('Q3 402,500') and r.startswith('255300 344100 402500'), r)
bad = set(); rng = random.Random(3)
for i in range(150):
    sc = 10 ** rng.uniform(-4, 8); L = [float('%.*g' % (rng.choice([3, 5, 8]), rng.gauss(rng.choice([0, 3, 30]), 1) * sc)) for _ in range(rng.choice([2, 5, 12, 40]))]
    p = looks(N, L); bad |= set(widths(p)) | ({p.err} - {None})
    ax = sorted([i for i in visible(p.scr[2]) if i[3] == 173], key=lambda i: i[2]); bad |= {'axis labels touch %r %r' % (a[1], b_[1]) for a, b_ in zip(ax, ax[1:]) if a[2] + tw(a[1], 1) > b_[2]}
T('150 random lists, 1E-4 to 1E10: nothing past an edge, no two axis labels touch', not bad, sorted(bad)[:4] or '')
L = [52, 45.85, 60, 71.5, 49]; a, b = looks(V, L), looks(N, L); T('an ordinary list reads as before', [t for t in a.pages[2][1]] == b.pages[2][1])
print('2. one value has no SD'); o = looks(V, [52]); n = looks(N, [52]); q = lambda p: [t for t in p.pages[2][1] if t.startswith('n ')][0]
O('D1 = {52}', q(o)); T('s --', ' s --' in q(n), q(n)); T('two values: s as before', q(looks(N, [52, 54])) == q(looks(V, [52, 54])), q(looks(N, [52, 54])))
print('3. rounding of large and small values'); L = [1240.5, 1238.25, 1243.75, 1239.5]; mn = lambda p: ' '.join(t for t in p.pages[2][1] if 'min' in t or 'max' in t)
O('1238.25 1239.5 1240.5 1243.75', mn(looks(V, L))); T('the decimals that tell close values apart', 'min 1,238.25' in mn(looks(N, L)) and 'max 1,243.75' in mn(looks(N, L)), mn(looks(N, L)))
L = [0.0005125, 0.0004875, 0.000533, 0.0005]; O('0.0004875 to 0.000533', mn(looks(V, L))); T('four figures', 'min 0.0004875' in mn(looks(N, L)) and 'max 0.000533' in mn(looks(N, L)), mn(looks(N, L)))
print('4. what a list holds, from an earlier run'); M = [[k, 2 * k] for k in range(1, 7)]
for f in (V, N):
    p = S(f, [P(1), P(1), K(4), P(7)], pre=pre(M, {'D1': [1]})).go(); assert p.err is None, p.err
    p.H['D1'] = [7, 7, 8]; p.q2 = [P(3), K(4), P(7)]; p.pages = []; p.scr = []; p.go(); t = [x for x in p.pages[1][1] if 'col 1' in x or 'earlier' in x]
    if f == V: O('second run, D1 typed over', t)
    else: T('"(earlier data)"', t == ['(earlier data)'] * 2 and p.err is None, [t, p.err])
print('5. columns of different lengths'); M = [[k, k + 1] for k in range(1, 10)] + [[10, B]]
import ppl2
src = lambda f: open(f, encoding='utf-8').read().replace('1E499', '1E299')     # the runner has no 1E499
tmp = {}
for f in (V, N): tmp[f] = os.path.join(__import__('tempfile').gettempdir(), 'fix_DataLoad_%s' % os.path.basename(f)); open(tmp[f], 'w', encoding='utf-8').write(src(f))
o = S(tmp[V], [P(1), K(4), P(7)], pre=pre(M)).go(); n = S(tmp[N], [P(1), K(4), P(7)], pre=pre(M)).go()
O('10 rows, the last "after" blank', o.said); T('a box says so', len(n.said) == 1 and n.said[0].startswith('D1 has 10 values and D2 has 9.') and n.err is None and [len(n.H['D1']), len(n.H['D2'])] == [10, 9], n.said)
w = n.said[0].replace('D1 has 10', 'D1 has 10,000').replace('has 9.', 'has 9,999.'); T('the box takes 5 lines or fewer at its widest', len(box_lines(w)) <= 5, len(box_lines(w)))
n = S(N, [P(1), K(4), P(7)], pre=pre(M[:9])).go(); T('columns of one length: no box', n.said == [] and n.err is None)
print('6. time, 5 lists of 432'); rng = random.Random(1); M = [[rng.randint(0, 60) for _ in range(5)] for _ in range(432)]
for f in (V, N):
    p = S(f, [P(1), XY(60, 50), K(30), K(4), P(3), K(4), P(7)], pre=pre(M)).go(); c = [round(z[2] * G1, 2) for z in p.pages]; assert p.err is None, p.err
    if f == V: O('seconds: load, histogram, back to the lists, look again', [c[1], c[2], c[3], c[5]]); co = c
    else: T('back from a histogram in under half a second; the rest no slower', c[3] < .5 and c[1] <= co[1] * 1.02 and c[2] < co[2], [c[1], c[2], c[3], c[5]])
class W2(S):
    def b_TEXTOUT_P(s, t, *a):
        if 'ing' in str(t) and str(t).endswith('...'): s.busy.append((t, s.nst - s.mark))
        return Prog.b_TEXTOUT_P(s, t, *a)
p = W2(N, [P(1), K(4), P(3), K(4), P(7)], pre=pre(M)).go(); T('a note before the long work: in the load and in Look at', [t for t, _ in p.busy] == ['Reading 432 rows ...', 'Loading 432 rows ...', 'Working ...', 'Working ...'] and all(k < 120 for t, k in p.busy if t[0] == 'R'), p.busy)
print('7. the colors are named'); T('the lists page', p.has('red line = median, green square = mean') and not widths(p))
print('8. what a list holds, cut'); M = [[k] + [0] * 10 + [(100, 200, 1000, 123456)[k % 4]] for k in range(1, 9)]
for f in (V, N):
    p = S(f, [P(2), F(1, 12), K(4), P(7)], pre=pre(M)).go(); t = [i[1] for i in p.scr[2] if i[0] == 'T' and i[2] == 34]
    if f == V: O('holds', t)
    else:
        T('no number cut', t[1:] == ['M1 col 12 = 100', 'M1 col 12 = 200', 'col 12 = 1,000', '= 123,456'] , t); T('clear of the n column at x = 114', all(34 + tw(z, 1) <= 113 for z in t))
print('9. random use, plain and with lists typed')
for li in ('', '1'):
    os.environ.pop('LISTS', None)
    if li: os.environ['LISTS'] = '1'
    e = set(); l = set()
    for sd in range(1, 9): w = Walker(N, seed=sd, events=300).go(); e |= {w.err} - {None}; l |= set(w.overs)
    T('8 random walks of 300 events' + (' with lists' if li else ''), not e and not l, [e, l] if e or l else '')
end()
