# BetaDistLab beta ver02: the widest lines (round 140's script, on the new words).
# Runs the program with the longest numbers that its forms take (scores from -99,998.99 to 99,999, the smallest and
# the largest a and b, 100 questions, lists of 100 scores counted 9,999 times each), on every page and in both views,
# and looks at every text that was drawn: none over another, none off the screen, none wider than the room it was
# given (widths as GlyphProbe measured them on the Virtual Calculator).  It prints a form that the program refused,
# a text that does not fit, the count of texts and screens, and the widest line of the main page with its pixels (of 310).
#     python3 verify/betadistlab_ver02/widest_lines.py        from the repository's root (about half a minute)
import os, sys, re, json
REPO = sys.argv[1] if len(sys.argv) > 1 else '.'; os.chdir(REPO); sys.path.insert(0, os.path.join(os.getcwd(), 'tools')); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL
import text_overlap_v1 as OV
import label_fit_v1 as LF
import prime_facts_v1; prime_facts_v1.apply()
OV.install()
GW = json.load(open(os.path.join('verify', 'round11', 'glyph_widths_vc.json')))
def px(text, font=1): return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)
PROG = os.path.join('candidates', 'BetaDistLab_beta_ver02.txt')
if not os.path.exists(PROG): PROG = os.path.join('programs', 'BetaDistLab_beta_ver02.txt')
def K(i): return ('tap', 26 + 53 * (i - 1), 228)
def M(i): return [K(6), ('pick', i)]
def run(ev, app=None):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=3); h.max_screens = 6000
    for k_, v_ in (app or {}).items(): h.globals_[k_] = v_
    h.press(30)
    for e in ev:
        if isinstance(e, int): h.press(e)
        elif e[0] == 'tap': h.tap(e[1], e[2])
        elif e[0] == 'pick': h.choose(e[1])
        elif e[0] == 'form': h.answer(e[1])
    h.res = h.execute('BetaDistLab()'); return h
W = [(-99998.99, 99999, -12345.67, 54321.09, -88888.88), (-99998.99, 99999, 88888.88, 9999.99, 77777.77), (-99999, -99998, -99998.99, 0.07, -99998.88), (11111.11, 99999.99 - 1, 44444.44, 22222.22, 55555.55),
     (-99998.99, -88888.88, -90000.01, 1234.56, -99998.99), (0, 1, 0.01, 0.01, 0), (-99998.99, 99999, -97999, 2000.01, 99999),
     (0, 100, 1, 9.9, 50), (0, 1000, 99, 297.17, 500), (0, 100, 99, 9.9, 50), (0, 1000, 901, 297.17, 500), (0, 1000, 94, 290.36, 500)]
hs = []
for f in W:
    for v in ([], [K(3)]):
        h = run([K(2), ('form', list(f))] + v + [K(4), 30] + M(1) + [30] + M(4)); hs.append(h)
        if h.msgboxes: print('REFUSED', f, h.msgboxes[-1].text)
for f in [(100, 99, 9.9, 100), (100, 1, 1.05, 0), (100, 50.55, 49.74, 55), (99, 12.34, 11.11, 10)]:
    h = run(M(2) + [K(1), ('form', list(f))]); hs.append(h)
    if h.msgboxes: print('REFUSED', f, h.msgboxes[-1].text)
for f in [(-9999, 999, -14494.5 + 0.01, -5503.5 - 0.01), (9999, 999, 5503.51, 14494.49), (-9999.99 + 0.99, 123.45, -9999, -9900.11), (-9999, 999.0, -9999 - 4495.5, -9999 - 3995.99), (100, 0.1, 99.55, 100.45)]:
    for v in range(3):
        h = run(M(3) + [K(2), ('form', list(f))] + [K(1)] * v); hs.append(h)
        if h.msgboxes: print('REFUSED', f, h.msgboxes[-1].text)
big = [-99998.99 + i * 1999.99 for i in range(100)]
for app, sc in [({'D1': big, 'D2': [9999.0] * 100}, (-99998.99, 99999, 0, 50000, 0)), ({'C1': [-99998.99, -99998.98, -99998.97, -88888.88], 'C2': []}, (-99998.99, -88888.88, -90000.01, 1234.56, -99998.99))]:
    h = run([K(2), ('form', list(sc))] + M(4) + [K(1), ('pick', 2 if 'D1' in app else 3)], app=app); hs.append(h)
    if h.msgboxes: print('REFUSED', app.keys(), h.msgboxes[-1].text)
firm = []
for t_, f in OV.report().items():
    firm += [(c_['a'], c_['b']) for c_ in f['collisions'] if c_['firm']] + [(x['text'][:40], 'off the screen') for x in f['overruns'] if x['firm']] + [(x.get('text', '')[:30], 'straddles') for x in f.get('straddles', []) if x.get('firm')]
for x in sorted(set(firm)): print('FIRM', x)
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items), key=str)
for t_, f, w, x in dist:
    if (w is not None and px(t_, f) > w) or x + px(t_, f) > 320 or x < 0: print('WIDE', repr(t_), f, w, x, px(t_, f))
print(len(dist), 'texts;', sum(len(r_['screens']) for r_ in OV.RECORDS.values()), 'screens')
print(max((px(t_, f), t_) for t_, f, w, x in dist if f == 1 and w and w >= 290)[:2])
