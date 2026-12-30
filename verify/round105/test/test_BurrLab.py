"""test_BurrLab.py -- round 105: one check for each fault fixed in BurrLab beta ver04, beside what beta ver03 did.
The runner has no MicroPython, so every fit here is the PPL engine's. R (optim on the 41 BJS values): C 10.84, K 0.898, S 150.1,
P(X > 216) = 0.0284869; the starting shape C 2, K 1.5, S 10 gives 0.0000989.  (Since round 125 the new file is beta ver06.)"""
from play_beta import *
O, N = old('BurrLab_beta_ver03'), new('BurrLab_beta_ver12'); t = T()
FIT = ('bu_Fit',)
def both(ev, **k): return play(O, ev, mute=FIT, **k), play(N, ev, mute=FIT, **k)
def line(p, *w): return [x for x in p.scr if all(q in str(x) for q in w)]
M = [K(30)]                                                             # the opening page
bjs = M + [P(3), P(1), K(30)]                                           # Fit, BJS, its data page, the results
ros = M + [P(3), P(2), K(30)]
# 1. fit BJS, Explore, Reset (key page 2, slot 1), back, How rare is this?
ev = bjs + [SOFT(6), SOFT(4), SOFT(6), SOFT(1), K(4), K(4), P(5)]
a, b = both(ev); t.old([line(a, 'How rare')[:1], line(a, 'P(X > x) =')])
C, S0, Kk = b.G['BUFC'], b.G['BUFS'], b.G['BUFK']; sf = (1 + (216 / S0) ** C) ** -Kk
t.ok('1 after a Reset in Explore the page still uses the fitted model (R: 0.0285)', not b.err and line(b, 'P(X > x) = 0.0285') and line(b, '1 in 35') and abs(sf - .0284869) < 2e-6, [b.err, line(b, 'P(X > x) =')[-1:], line(b, '1 in'), round(sf, 7)])
b = play(N, ev + [K(4), P(1)], mute=FIT); t.ok('1 and Explore has its own shape again', any('C = 2.00' in x for x in b.scr) and any('K = 1.50' in x for x in b.scr), b.scr[:4])
c, d = both(bjs + [SOFT(6), SOFT(3)]); t.ok('1 straight after the fit the page is the same as in beta ver03', c.scr == d.scr and not d.err)
c, d = both(ros + [SOFT(6), SOFT(3)]); t.ok('1 the same at the Weibull limit (Rossi)', c.scr == d.scr and line(d, 'model: Weibull-equivalent, K = 50'))
# 2. the hazard page of the Rossi fit; the hazard itself rises over the page
a, b = both(ros + [SOFT(5)]); t.old(line(a, 'C > 1'))
h = [b.ns['f_BU_HAZ'](x, b.G['BUFC'], b.G['BUFK'], b.G['BUFS']) for x in range(1, 55)]
t.ok('2 at the Weibull limit the hazard keeps rising', line(b, 'Weibull limit, C > 1: the hazard keeps rising') and all(x < y for x, y in zip(h, h[1:])) and b.G['BUFLAG'] == 1)
a, b = both(bjs + [SOFT(5)]); t.ok('2 a fit inside the box keeps its line', line(b, 'C > 1: Burr hazard rises, peaks, then FALLS') and b.scr == a.scr)
# 3. the animation's first and last frames
def frames(path):
    p = fn(path); L = []; p.f('bu_Init'); q = p.ns['f_BU_SHOW']; p.getkey = lambda: -1
    p.G['BUPB'] = 153; p.G['BUPR'] = 200; p.G['BUNC'] = 164; p.G['BUPDF'] = [0] * 164; p.G['BUSKPG'] = 1; p.G['BUSK'] = [[''] * 6] * 2
    p.ns['f_BU_SHOW'] = lambda *a: L.extend(i[1] for i in p.cur['G1'] if i[0] == 'T' and str(i[1]).startswith('K = ') and 'Weibull(' in i[1])
    p.f('bu_MapGrob'); p.f('bu_WeibAnim'); return L
a, b = frames(O), frames(N); t.old(a[0])
t.ok('3 "moving toward" while K < 64, "near" from 64', all(('moving toward' in x) == (int(x.split()[2].strip(',')) < 64) for x in b) and len(b) == len(a) >= 8 and max(tw(x, 1) for x in b) < 308, b[0] + ' | ' + b[-1])
# 4. a data set and no fit
ev = M + [P(3), P(2), K(4), P(5)]
a, b = both(ev); t.old(a.boxes); t.ok('4 with data and no fit the page opens and says whose shape it is', not b.boxes and line(b, "no fit yet: the explorer's shape") and line(b, 'How rare is this?'), b.err or b.scr[:3])
# 5. the messages of a fit
def piles(path):
    p = fn(path); p.f('bu_Init'); p.getkey = lambda: -1; p.cur['G0'] = []
    for s in ('Fitting the Burr XII', 'Burr XII fit (MicroPython)', 'Fitting the rivals (PPL)', 'Standard errors (Hessian)'): p.G['BUPROGT'] = s; p.f('bu_Prog', .5)
    return [i[1] for i in visible(p.cur['G0'])]
a, b = piles(O), piles(N); t.old('%d messages on one line' % len(a)); t.ok('5 one message at a time', b == ['Standard errors (Hessian).  Press Esc to stop.'], b)
# 6. K+ after the animation
for nm, sel in (('Family', None), ('Explore', 2)):
    r = []
    for path in (O, N):
        if sel:
            p = fn(path); p.f('bu_Init'); p.G.update(BUK=128, BUSEL=2); p.f('bu_ExpStep', 1); up = p.G['BUK']; p.G['BUK'] = 128; p.f('bu_ExpStep', -1); r.append((up, p.G['BUK']))
        else:
            q = play(path, M + [P(2), K(2)], pre=lambda z: z.ns.__setitem__('f_BU_MAPGROB', lambda g=z.ns['f_BU_MAPGROB'], z=z: (z.G.update(BUK=128), g())[1])); r.append(q.G['BUK'])
    t.old('%s: K = 128, up: %s' % (nm, r[0])); t.ok('6 %s: a step up leaves K = 128, a step down goes down' % nm, r[1] == ((128, 127.9) if sel else 128), r[1])
q = fn(N); q.f('bu_Init'); q.G.update(BUK=49.95, BUSEL=2); q.f('bu_ExpStep', 1); t.ok('6 K from below still stops at 50', q.G['BUK'] == 50)
# 7. the hourglass at the start of the three pages
def first(path, rt):
    p = play(path, bjs, mute=FIT); L = []; g = p.ns['f_BU_BUSY']; p.ns['f_BU_BUSY'] = lambda *a: (L.append((p.nst - z, a[0])), g(*a))[1]; z = p.nst; p.ev = [K(4)] * 3
    try: p.f_ = p.ns['f_' + rt.upper()]()
    except Done: pass
    return L
for rt in ('bu_HazPage', 'bu_HistPage', 'bu_Surv'):
    a, b = first(O, rt), first(N, rt); t.ok('7 %s lights the hourglass before it works' % rt, b and b[0][1] == 1 and b[0][0] < 60, 'old %s, new %s' % (a[:1], b[:1]))
# 8. the help line; 9. more likely than not
p = play(N, bjs + [SOFT(6), SOFT(3), SOFT(3), F(None)], mute=FIT); t.ok('8 the help line', p.formsq[-1][2] == ['Above 0, at most 10,000'], p.formsq[-1])
a, b = fn(O), fn(N); f = lambda q, v: q.f('bu_OneIn', v); t.old('p = 0.62: ' + f(a, .62))
t.ok('9 above one half is more likely than not, one half is 1 in 2', f(b, .62) == 'more likely than not' and f(b, .5) == '1 in 2' and all(f(a, v) == f(b, v) for v in (.7, .5, .0285, .0001)))
# 10. Python only, no Python here: the engine's own message, and no word of Esc
a = play(O, M + [P(3), P(7), P(3), P(3), P(1), K(30)], mute=FIT); b = play(N, M + [P(3), P(8), P(3), P(3), P(1), K(30)], mute=FIT)   # since beta ver09 Engine is item 8
t.old([x[:30] for x in a.boxes])
t.ok('10 a failed engine is not called a stop by Esc', len(b.boxes) == 1 and 'Python engine failed' in b.boxes[0] and any('Esc' in x for x in a.boxes), [x[:30] for x in b.boxes])
# 11. the keys after the box that refuses a seed
import re as _re
i = N and open(N, encoding='utf-8').read(); j = i.index('MSGBOX("The seed is 0'); t.ok('11 the keys and the finger are drained after the box (house rule, Lessons Learned 7)', _re.search(r'UNTIL smK == -1;\s+bu_Drain\(\);\s+smSd := buSeed', i[j:j + 260]) is not None)
t.end()
