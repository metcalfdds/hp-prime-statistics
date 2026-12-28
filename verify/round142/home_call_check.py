#!/usr/bin/env python3
"""home_call_check.py: round 142, in the PC runner (a simulation, not the calculator).  Each program is run beside the
version before the round (read from git at BASE) with the same keys:

  1. the approved line, set as the calculator's message box sets a text (box_lines of tools/msgbox_fit_v1.py): its
     lines and their widths; a message box shows five lines of up to 225 dots;
  2. Norm3 typed in Home with three numbers: the new version shows one box with the line before its first picture, the
     old one none; every picture, every page of Help after the first, and the sentence that comes back are the same;
     three zeros (Run in the Program Catalog) and the refused calls show no box in either;
  3. EpiStats2x2 typed in Home with four counts: one box before the first page; every page and the value that comes
     back are the same; the refused calls show their refusal alone, as before;
  4. the first page of Norm3's Help: the nine approved lines, each inside the page; nothing lies on another text;
  5. AnovaLab's first screen: only the third sentence differs, it stands in two lines inside the screen, and nothing
     lies on another text.
Prints one line a check; exit 1 at any FAIL."""
import glob, importlib.util, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
sys.path[:0] = [R + 'verify/standard/tests', R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
import ppl
ppl.FIRST_RUN = True
from ppl import tw
from ppl2 import visible
from kit_lab import Lab, K, P, S
import test_FirstRun as tf
sp = importlib.util.spec_from_file_location('mf', R + 'tools/msgbox_fit_v1.py'); mf = importlib.util.module_from_spec(sp)
argv, sys.argv = sys.argv, ['msgbox_fit_v1.py']
try: sp.loader.exec_module(mf)
except SystemExit: pass
sys.argv = argv
BASE = '1bfcd7a'
E = json.load(open(os.path.join(HERE, 'edits.json'), encoding='utf-8')); W = E['line']
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
TMP = tempfile.mkdtemp(prefix='r142_'); N = [0, 0]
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

print('1. the line in a message box')
bl = mf.box_lines(W); px = [int(mf.px(b) + 0.999) for b in bl]
ok('"%s" takes %d lines in a message box: %s' % (W, len(bl), ' / '.join('"%s" (%d dots)' % (b, p) for b, p in zip(bl, px))), len(bl) <= 5 and max(px) <= 225, (len(bl), px))

print('2. Norm3, typed in Home')
old, new = pair('Norm3'); n = 0; bad = []
KEYS = [[K(4)], [K(8), K(50), K(45), K(2), K(12), K(4)], [K(30), P(2), K(30), P(2), K(4)], [K(30), P(1), K(30), K(30), K(30), K(4)], [('tap', 200, 100), S(5), S(3), K(4)]]
for a in ((100, 15, 115), (0, 1, 1.96), (3.1, 0.02, 3.115), (500, 100, 650), (0, 1, -40), (1000000, 0.01, 1000000.0125)):
    for ev in KEYS:
        o = run(old, 'NORM3', a, ev); w = run(new, 'NORM3', a, ev); n += 1
        po, pw = pages(o), pages(w)
        if 'Help: reading the result' in str(pw): po = [p for p in po if 'Help: reading the result' not in p[1]]; pw = [p for p in pw if 'Help: reading the result' not in p[1]]
        if o.err or w.err or boxes(o) or boxes(w) != [W] or texts(w)[0] != ('MSGBOX', W) or po != pw or o.ret != w.ret or not w.ended: bad.append((a, ev[:2], o.err, w.err, boxes(o), boxes(w), o.ret, w.ret, len(po), len(pw)))
ok('%d sessions with numbers (6 calls, 5 runs of keys): the new version opens with one box that holds the line, the old with none; pictures, pages and the sentence that comes back are the same' % n, not bad and n == 30, bad[:2])
o = run(old, 'NORM3', (0, 0, 0), [K(30), K(4)]); w = run(new, 'NORM3', (0, 0, 0), [K(30), K(4)])
ok('three zeros (Run in the Program Catalog): no box; the first page carries the line; the same in both', not boxes(o) and not boxes(w) and pages(o) == pages(w) and W in pages(w)[0][1] and o.ret == w.ret and w.ended, (boxes(w), o.ret, w.ret))
bad = []
for a in ((5, 0, 1), (5, -1, 1), (0, 1, 1000001), (0, 1.0001e10, 0), (0, 1, 1e49), (0, 9.99e-10, 0), (1e6, 1e-3, 1e6)):
    o = run(old, 'NORM3', a, []); w = run(new, 'NORM3', a, [])
    if boxes(o) or boxes(w) or pages(w) or o.ret != w.ret or not isinstance(w.ret, str): bad.append((a, boxes(w), w.ret))
ok('7 calls that are refused: the sentence comes back, no box, no picture, as before', not bad, bad[:2])

print('3. EpiStats2x2, typed in Home')
old, new = pair('EpiStats'); n = 0; bad = []
for a in ((20, 80, 10, 90), (12, 5, 8, 30), (0, 10, 5, 5), (10, 0, 0, 10), (1, 0, 0, 0), (900, 600, 400, 300)):
    for ev in ([K(4)], [K(8)] * 6 + [K(4)], [K(8), K(12), K(8), K(7), K(4)]):
        o = run(old, 'EPISTATS2X2', a, ev); w = run(new, 'EPISTATS2X2', a, ev); n += 1
        if o.err or w.err or boxes(o) or boxes(w) != [W] or texts(w)[0] != ('MSGBOX', W) or pages(o) != pages(w) or o.ret != w.ret or not w.ended or not isinstance(w.ret, (int, float)): bad.append((a, len(ev), o.err, w.err, boxes(w), o.ret, w.ret))
ok('%d sessions with counts (6 tables, 3 runs of keys): the new version opens with one box that holds the line, the old with none; every page and the value that comes back are the same' % n, not bad and n == 18, bad[:2])
bad = []
for a in ((-1, 2, 3, 4), (1.5, 2, 3, 4), (0, 0, 0, 0), ([1, 2], 2, 3, 4), (1, 2, 3, 100001)):
    o = run(old, 'EPISTATS2X2', a, []); w = run(new, 'EPISTATS2X2', a, [])
    if boxes(o) != boxes(w) or len(boxes(w)) != 1 or W in boxes(w) or pages(w) or w.ret != -1 or o.ret != -1: bad.append((a, boxes(w), w.ret))
ok('5 calls that are refused: the refusal alone in its box, -1 comes back, as before', not bad, bad[:2])
o = run(old, 'EPISTATS', None, [K(30), P(1), K(4)]); w = run(new, 'EPISTATS', None, [K(30), P(1), K(4)])
ok('EpiStats itself: no box; its first page carries the line; the same pages in both', not boxes(o) and not boxes(w) and W in pages(w)[0][1] and pages(o) == pages(w) and len(pages(w)) > 1 and not w.err, (boxes(w), w.err, len(pages(o)), len(pages(w)), pages(w)[0][1][:2]))

print('4. the first page of Norm3\'s Help')
old, new = pair('Norm3'); H9 = [t for t in re.findall(r'"([^"]*)"', '\n'.join(next(o for o in E['programs']['Norm3']['ops'] if 'measure' in o)['new'])) if t not in ('Help: reading the result', 'Any key or tap = Help pages', '')]
w = run(new, 'NORM3', (100, 15, 115), [K(30), P(1), K(30), K(30), K(30), K(4)]); o = run(old, 'NORM3', (100, 15, 115), [K(30), P(1), K(30), K(30), K(30), K(4)])
hs = [s for s in w.screens if not str(s[0]).startswith('MSGBOX') and any('Help: reading the result' == norm(t[1]) for t in visible(s[1]))]
ho = [p for p in pages(o) if 'Help: reading the result' in p[1]]
if ok('Help opens with the page "Help: reading the result" in both versions', len(hs) == 1 and len(ho) == 1, (len(hs), len(ho))):
    v = sorted((t for t in visible(hs[0][1]) if norm(t[1])), key=lambda t: (t[3], t[2])); got = [norm(t[1]) for t in v]
    ok('it shows its title, the nine approved lines in their order, and "Any key or tap = Help pages"', got == ['Help: reading the result'] + H9 + ['Any key or tap = Help pages'] and len(H9) == 9, got)
    wide = [(norm(t[1]), t[2], int(tw(str(t[1]), t[4]) + 0.999)) for t in v]
    ok('each line ends inside the page (its frame is at dot 315): the widest ends at dot %d' % max(x + p for _, x, p in wide), all(x + p <= 306 for _, x, p in wide), wide)
    ok('nothing on the page lies on another text or runs past an edge', not tf.fit(hs[0][1]), tf.fit(hs[0][1])[:3])
    print('      the page before the round: ' + ' | '.join(ho[0][1][1:-1]))

print('5. AnovaLab\'s first screen')
old, new = pair('AnovaLab'); o = run(old, 'ANOVALAB', None, []); w = run(new, 'ANOVALAB', None, [])
so, sw = pages(o)[0][1], pages(w)[0][1]
lab = lambda s: tuple(re.sub(r'beta ver\d\d', 'beta verNN', t) for t in s)
ok('the screens differ in the third sentence alone', lab(so[:3]) == lab(sw[:3]) and so[3] == 'On the one-way ANOVA plot, compare counts for the six sprays.' and sw[3:5] == ('When the table opens, tap Dots to compare', 'the insect counts for the six sprays.') and so[4:] == sw[5:], (so[3:5], sw[3:6]))
scr = next(s for s in w.screens if not str(s[0]).startswith('MSGBOX'))[1]; v = [t for t in visible(scr) if norm(t[1]) in sw[3:5]]
ok('its two lines: %s' % '; '.join('"%s" at (%d, %d), %d dots, ends at dot %d' % (norm(t[1]), t[2], t[3], int(tw(str(t[1]), t[4]) + 0.999), t[2] + int(tw(str(t[1]), t[4]) + 0.999)) for t in v), len(v) == 2 and all(t[2] + tw(str(t[1]), t[4]) <= 316 for t in v))
ok('nothing on the screen lies on another text or runs past an edge', not tf.fit(scr), tf.fit(scr)[:3])
w = run(new, 'ANOVALAB', None, [K(30), P(5), P(4), S(4), K(4)]); p_ = pages(w)
ok('Load a preset, Insect sprays (6): the table opens; a tap on Dots shows the dots of the six sprays', not w.err and any(p[1][:1] == ('One-way ANOVA: N = 72, k = 6',) for p in p_) and any(p[1][:1] == ('Dots: Insect counts by spray',) for p in p_), (w.err, [p[1][:1] for p in p_]))
print('%d checks, %d failed' % (N[0], N[1])); sys.exit(1 if N[1] else 0)
