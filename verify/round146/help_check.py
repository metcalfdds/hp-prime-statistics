#!/usr/bin/env python3
"""help_check.py: round 146, in the PC runner (a simulation, not the calculator).  Norm3 beta ver09 is run beside beta
ver08 (read from git at BASE) with the same keys:

  1. started from Home with three numbers, with three zeros (Run in the Program Catalog), and with calls that are
     refused: every box, every picture, every page and the sentence that comes back are the same, but for four lines;
  2. those are four of the nine lines of the page "Help: reading the result": the first says "Light red" where it said
     "Red", and all four say "proportion" where they said "share";
  3. the page: its nine lines in their order, each inside the frame, and nothing lies on another text;
  4. what the line says is what the picture shows: the program fills the area right of x0 with the colour it calls cCp,
     and that colour is a light red;
  5. Roger's rule for the screens (round 81): no text that a program of programs/ puts on the screen says "chance", and
     "share" is there only as a verb.  Four references to the magazine Chance stay.  One line of BayesTree and two of GaltonBoard
     are leftovers that this round found and left as they are (programs are frozen since 29 Dec 2026; the check names them).
Prints one line a check; exit 1 at any FAIL."""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
sys.path[:0] = [R + 'verify/standard/tests', R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
import ppl
ppl.FIRST_RUN = True
from ppl import tw
from ppl2 import visible
from kit_lab import Lab, K, P, S
import test_FirstRun as tf
BASE = 'd2ceb45'
W = 'Teaching aid only. Not validated for clinical, forensic or legal use.'
H9 = json.load(open(os.path.join(HERE, 'words.json'), encoding='utf-8'))['programs']['Norm3']['lines']
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
TMP = tempfile.mkdtemp(prefix='r146_'); N = [0, 0]
norm = lambda s: ' '.join(str(s).split())


def ok(name, good, detail=''):
    N[0] += 1; N[1] += not good; print('%s  %s%s' % ('PASS' if good else 'FAIL', name, ('  [%s]' % str(detail)[:400]) if detail != '' else '')); return good


def pair(name):
    b = B[name]; old = os.path.join(TMP, os.path.basename(b['old']))
    open(old, 'wb').write(subprocess.run(['git', '-C', R, 'show', BASE + ':' + b['old']], capture_output=True, check=True).stdout)
    return old, R + b['file']


def run(f, call, args, ev, **k):
    L = Lab(f, call)
    if args is not None: L.wrap(call, lambda g, *a: g(*args))
    return L.run(ev, prec=True, **k)


def texts(r):
    "what each screen shows, in order: ('MSGBOX', its text) for a box, else the texts drawn"
    out = []
    for kind, scr, *_ in r.screens:
        out.append(('MSGBOX', norm(kind[6:].strip(' :'))) if str(kind).startswith('MSGBOX') else ('page', tuple(norm(t[1]) for t in visible(scr))))
    return out


pages = lambda r: [t for t in texts(r) if t[0] != 'MSGBOX']
boxes = lambda r: [m for m in r.msgs]

old, new = pair('Norm3'); O9 = json.load(open(R + 'verify/round142/words.json', encoding='utf-8'))['programs']['Norm3']['lines']
CH = {o: n for o, n in zip(O9, H9) if o != n}; OLD1, NEW1 = O9[0], H9[0]
swap = lambda ps: [(k, tuple(CH.get(t, t) for t in v)) if k == 'page' else (k, v) for k, v in ps]
print('1. the same keys in both versions')
KEYS = [[K(4)], [K(8), K(50), K(45), K(2), K(12), K(4)], [K(30), P(1), K(30), K(30), K(30), K(4)], [K(30), P(2), K(30), P(2), K(4)], [('tap', 200, 100), S(5), S(3), K(4)],
        [K(50)] * 3 + [K(30), P(1), K(30), K(30), K(30), K(4)]]
n = seen = 0; bad = []
for a in ((100, 15, 115), (0, 1, 1.96), (3.1, 0.02, 3.115), (500, 100, 650), (0, 1, -40), (1000000, 0.01, 1000000.0125)):
    for ev in KEYS:
        o = run(old, 'NORM3', a, ev); w = run(new, 'NORM3', a, ev); n += 1; to, tn = texts(o), texts(w); seen += NEW1 in str(tn)
        if o.err or w.err or not w.ended or swap(to) != tn or (to != tn) != (OLD1 in str(to)) or boxes(o) != boxes(w) or boxes(w) != [W] or o.ret != w.ret: bad.append((a, ev[:2], o.err, w.err, o.ret, w.ret))
ok('%d sessions with numbers (6 calls, 6 runs of keys): boxes, pictures, pages and the sentence that comes back are the same but for the four lines, which %d of them show' % (n, seen), n == 36 and seen == 12 and not bad, bad[:2])
o = run(old, 'NORM3', (0, 0, 0), [K(30), K(30), P(1), K(30), K(4)]); w = run(new, 'NORM3', (0, 0, 0), [K(30), K(30), P(1), K(30), K(4)])
ok('three zeros (Run in the Program Catalog), then Help: the same but for the four lines', not o.err and not w.err and swap(texts(o)) == texts(w) and NEW1 in str(texts(w)) and o.ret == w.ret, (o.err, w.err, o.ret, w.ret))
bad = []
for a in ((5, 0, 1), (5, -1, 1), (0, 1, 1000001), (0, 1.0001e10, 0), (0, 1, 1e49), (0, 9.99e-10, 0), (1e6, 1e-3, 1e6)):
    o = run(old, 'NORM3', a, []); w = run(new, 'NORM3', a, [])
    if texts(o) or texts(w) or o.ret != w.ret or not isinstance(w.ret, str): bad.append((a, w.ret))
ok('7 calls that are refused: the same sentence comes back, with no box and no picture', not bad, bad[:2])

print('2. the lines, and 3. the page')
co, cn = open(old, encoding='utf-8').read(), open(new, encoding='utf-8').read()
code = lambda t: [l for l in t.replace('\r', '').split('\n') if not l.lstrip().startswith('//')]
ok('four of the nine lines changed; each new one stands once in the new file\'s code, and none of the old ones is left there: ' + ' / '.join(CH.values()), len(CH) == 4 and all(sum('"%s"' % n in l for l in code(cn)) == 1 for n in CH.values()) and not any('"%s"' % o in l for o in CH for l in code(cn)) and all(sum('"%s"' % o in l for l in code(co)) == 1 for o in CH))
w = run(new, 'NORM3', (100, 15, 115), [K(30), P(1), K(30), K(30), K(30), K(4)])
hs = [s for s in w.screens if not str(s[0]).startswith('MSGBOX') and any('Help: reading the result' == norm(t[1]) for t in visible(s[1]))]
if ok('Help opens with the page "Help: reading the result"', len(hs) == 1, len(hs)):
    v = sorted((t for t in visible(hs[0][1]) if norm(t[1])), key=lambda t: (t[3], t[2])); got = [norm(t[1]) for t in v]
    ok('it shows its title, the nine approved lines in their order, and "Any key or tap = Help pages"', got == ['Help: reading the result'] + H9 + ['Any key or tap = Help pages'] and len(H9) == 9, got)
    wide = [(norm(t[1]), t[2], int(tw(str(t[1]), t[4]) + 0.999)) for t in v]
    ok('each line ends inside the page (its frame is at dot 315): the new line ends at dot %d, the widest at dot %d' % (next(x + p for t, x, p in wide if t == NEW1), max(x + p for _, x, p in wide)), all(x + p <= 306 for _, x, p in wide), wide)
    ok('nothing on the page lies on another text or runs past an edge', not tf.fit(hs[0][1]), tf.fit(hs[0][1])[:3])

print('4. the colour of the picture')
m = re.search(r'cCp:=RGB\((\d+),(\d+),(\d+)\)', cn); s_ = re.search(r'cSh:=RGB\((\d+),(\d+),(\d+)\)', cn)
c, d = [int(x) for x in m.groups()], [int(x) for x in s_.groups()]
ok('the area above x0 is filled with RGB(%d,%d,%d), a light red: red is its strongest part and the other two are equal and near it' % tuple(c), c[0] == 255 and c[1] == c[2] and 200 <= c[1] < 255, c)
ok('the area at or below x0 is filled with RGB(%d,%d,%d): blue is its strongest part' % tuple(d), d[2] > d[1] > d[0], d)
print('5. the two words of round 81')
VERBS = ['if both groups share one curve', 'the two groups share one survival curve', 'Tied values share the average of the ranks', 'group, share ancestors', 'Many people share', '10,000 people share the', 'red squares share the highest count', 'in the same subpopulation share', 'Both panels share ONE x-axis']
NAMES = ['Chance 12(3)', 'faking data.  Chance', 'Chance 22(4)', 'automated.  Chance']                # the magazine
KNOWN = [('BayesTree_beta_ver11.txt', '   (agreement beyond chance)'), ('GaltonBoard_beta_ver08.txt', 'smaller: many chances to bounce right, each one unlikely.'),
         ('GaltonBoard_beta_ver08.txt', 'So counts of rare events with many chances, such as wrong')]         # found on 29 Dec 2026, for the next versions of the two
QT = re.compile(r'"((?:[^"\\\n]|\\.)*)"'); left = []; verbs = files = 0
for f in sorted(os.listdir(R + 'programs')):
    if not f.endswith('.txt'): continue
    files += 1
    for l in code(open(R + 'programs/' + f, encoding='utf-8').read()):
        for t in QT.findall(l):
            if re.search(r'\b(shares?|chances?)\b', t, re.I):
                if any(v in t for v in VERBS + NAMES): verbs += 1
                else: left.append((f, t))
ok('the quoted texts of the %d programs: "share" only as a verb and "Chance" only as the magazine\'s name (%d places), but for %d known leftovers' % (files, verbs, len(KNOWN)), left == KNOWN and files == 71 and verbs == len(VERBS) + 4, left[:4])

print('%d checks, %d failed' % (N[0], N[1])); sys.exit(1 if N[1] else 0)
