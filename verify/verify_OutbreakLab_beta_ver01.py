#!/usr/bin/env python3
"""verify_OutbreakLab_beta_ver01.py -- OutbreakLab beta ver01, a candidate (round 154, 1 January 2027).

S static; A the data and the arithmetic, beside Python's own counts of the 75 records and the table in Gross (1976), and the made-up suppers
against the rules in the header; B behavior, with every button, key, menu item, Cancel, and refusal; D the layout of every screen that B drew;
Z the checked file; M a short monkey test.        python3 verify/verify_OutbreakLab_beta_ver01.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'round154'))
from labkit import CANCEL, KEYS as K, Prog, REPO, Report, checked, layout, monkey, static
import make_outbreaklab as MK
R = Report(); P = Prog(os.path.join(REPO, 'candidates', 'OutbreakLab_beta_ver01.txt'), 'OutbreakLab')
NAMES = MK.NAMES; Y = lambda f: 38 + 13 * (f - 1)                       # the middle of food f's line in the list
has = lambda h, t: any(t in ' | '.join(P.words(s)) for s in h.screens)
last = lambda h: P.words(h.screens[-1])
box = lambda h: [str(e[1][0]) if isinstance(e[1], (list, tuple)) else str(e[1]) for e in h.log if e[0] == 'MSGBOX']

print('S  STATIC'); static(R, P, 'ob', ['OB_VALS', 'OutbreakLab'], lambda: MK.build()[0])

print('\nA  THE DATA AND THE ARITHMETIC')
D = MK.read_rec(os.path.join(HERE, 'round154', 'OSWEGO.REC')); ill = [d['ILL'] == 'Y' for d in D]
ate = [[{'Y': 1, 'N': 0, ' ': -1}[d[k]] for d in D] for k in MK.KEYS]
def tab(f, who=range(75)):
    a = [ill[i] for i in who if ate[f][i] == 1]; b = [ill[i] for i in who if ate[f][i] == 0]; return [sum(a), len(a), sum(b), len(b)]
h = P.new(); h.execute('obInit()'); G = h.globals_; num = lambda v: [int(x) for x in v]
R.check('A1 the lists of the program hold the 75 records: 1,050 answers, 46 sick people, ages, sexes, and hours', num(G['obE']) == [v for f in ate for v in f] and num(G['obS']) == [int(i) for i in ill] and sum(ill) == 46 and num(G['obAge']) == [int(d['AGE']) for d in D] and G['obSex'] == ''.join(d['SEX'] for d in D))
T = [num(h.execute('obTab(%d)' % (f + 1))) for f in range(14)]
R.check('A2 the numbers of all 14 foods are Python\'s', all(T[f][:4] == tab(f) and T[f][4] == 75 - T[f][1] - T[f][3] for f in range(14)))
R.check('A3 they are the numbers of the table in Gross (1976): vanilla 43 of 54 and 3 of 21, chocolate 25 of 47, fruit salad 4 of 6 and 42 of 69', T[11][:4] == [43, 54, 3, 21] and T[12][:2] == [25, 47] and T[13][:4] == [4, 6, 42, 69])
ok = True
for f in range(14):
    for g in range(14):
        if f != g:
            w = num(h.execute('obTwo(%d, %d)' % (f + 1, g + 1))); both = [i for i in range(75) if ate[f][i] >= 0 and ate[g][i] >= 0]
            ok &= w == tab(f, [i for i in both if ate[g][i] == 1]) + tab(f, [i for i in both if ate[g][i] == 0]) + [75 - len(both)]
R.check('A4 two foods together: the eight numbers of all 182 pairs are Python\'s', ok)
pc = lambda a: 100 * a[0] / a[1] - 100 * a[2] / a[3]; on = num(G['obOn']); at = num(G['obAt']); sick = [i for i in range(75) if ill[i]]
two = num(h.execute('obTwo(11, 12)')); wait = [on[i] - at[i] for i in sick if at[i] >= 0]
R.check('A5 what the help says: cakes 13.2 points; 54 people with vanilla ice cream, and 21 without; the cakes made almost no difference among the 54', '%.1f' % pc(tab(10)) == '13.2' and two[1] + two[3] == 54 and two[5] + two[7] == 21 and abs(100 * two[0] / two[1] - 100 * two[2] / two[3]) < 2)
R.check('A6 what the help says: 44 of the 46 got sick between 9 PM and 3 AM; 22 gave an hour of eating, 3 to 7 hours before; the boy of 8 ate at 11 AM and got sick at 3 PM', sum(1260 <= on[i] < 1620 for i in sick) == 44 and len(wait) == 22 and 180 <= min(wait) and max(wait) <= 420 and [(on[i], at[i], D[i]['SEX'], int(D[i]['AGE'])) for i in sick if on[i] < 1200] == [(900, 660, 'M', 8)], (len(wait), min(wait), max(wait)))
none = [i for i in sick if ate[11][i] == 0]
R.check('A7 what the help says: 3 sick people had no vanilla ice cream, and all 3 had the chocolate; 4 people had milk; one person gave no answer about the potatoes, and one about the chocolate', len(none) == 3 and all(ate[12][i] == 1 for i in none) and T[7][1] == 4 and [T[f][4] for f in range(14)] == [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0])
R.check('A8 the order of the squares on page 3 is the order in which they got sick', num(G['obOrd']) == [i + 1 for i in sorted(sick, key=lambda i: (on[i], i))])
bad, kinds, causes = [], [0, 0], set()
for sd in range(1, 241):
    h = P.new(sd); h.execute('obInit()'); h.globals_['obSeed'] = sd; h.execute('obStart()'); h.execute('obNew()'); G = h.globals_
    c, s, ty = int(G['obGu']), int(G['obCo']), int(G['obTyp']); E = num(G['obE']); S = num(G['obS']); kinds[ty] += 1; causes.add(c)
    t = [num(h.execute('obTab(%d)' % f)) for f in range(1, 15)]; d = [pc(x[:4]) for x in t]; w = num(h.execute('obTwo(%d, %d)' % (s, c)))
    d1, d2 = 100 * w[0] / w[1] - 100 * w[2] / w[3], 100 * w[4] / w[5] - 100 * w[6] / w[7]
    good = (c != s and sum(S) == int(G['obNS']) and all(15 <= x[1] <= 60 for x in t) and min(w[1], w[3], w[5], w[7]) >= 5 and d[c - 1] >= 30 and 20 <= d[s - 1] <= d[c - 1] - 5
            and (abs(d1) <= 15 and abs(d2) <= 15 if ty == 0 else d1 >= 15 and d2 >= 25) and all(abs(d[f]) <= d[s - 1] - 3 + 1e-9 for f in range(14) if f + 1 not in (c, s)))
    if not good: bad.append((sd, c, s, ty, [round(x, 1) for x in d]))
R.check('A9 240 made-up suppers keep every rule of the header (%d where the second suspect only came along, and %d where it made people sick, too; all 14 foods were the cause at least once)' % tuple(kinds), not bad and min(kinds) > 90 and len(causes) == 14, bad[:2])

print('\nB  BEHAVIOR')
h = P.run(lambda h: (h.press('Enter'), [h.press('Down') for _ in range(14)], [h.press('Up') for _ in range(14)], h.press('Esc')))
R.check('B1 the opening page, then the foods: 14 presses of Down go round the list, and 14 of Up go back; Esc ends the program', 'OutbreakLab' in P.words(h.screens[0]) and has(h, 'You have looked at all 14 foods. Tap') and all(has(h, n) for n in NAMES) and 'baked ham: 29 of 46 with, 17 of 29 without' in h.ret, h.ret)
h = P.run(lambda h: (h.press('Enter'), h.drag([(60, Y(f)) for f in range(1, 15)] + [(200, 100), (60, 10), (60, Y(3))]), h.press('Esc')))
R.check('B2 a finger that slides down the list picks each food under it; off the list nothing changes; the last food stays', all(has(h, n) for n in NAMES) and [int(x) for x in h.globals_['OB_VALS']][:2] == [0, 3], h.globals_['OB_VALS'])
h = P.run(lambda h: (h.press('Enter'), h.tap(60, Y(11)), h.tap(*K[1]), h.choose(12), h.tap(60, Y(1)), h.tap(60, Y(12)), h.press('Down'), h.tap(60, Y(11)), h.press('Down'), h.tap(*K[2]), h.tap(*K[1]), h.choose(12), h.tap(*K[1]), h.choose(0), h.tap(*K[1]), h.choose(4), h.drag([(60, Y(1)), (60, Y(4)), (60, Y(6))]), h.tap(*K[3]), h.tap(*K[1]), h.press('Esc'), h.press('Esc')))
R.check('B3 Split: the second food is asked for, a tap on it is refused in a box, the arrow keys pass over it, Swap exchanges the two, Second changes it, the food in the red frame is refused as the second one, Cancel changes nothing, and Back and Esc go back', has(h, '54 people had vanilla ice cream:') and has(h, '21 people had no vanilla ice cream:') and has(h, 'OutbreakLab: two foods together') and len(box(h)) == 2 and box(h)[0].startswith('That is the second food') and box(h)[1].startswith('The second food must differ'), box(h))
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[1]), h.choose(0), h.press('Esc')))
R.check('B4 Cancel at the list of Split stays on the page of one food', not has(h, 'OutbreakLab: two foods together'))
h = P.run(lambda h: (h.press('Enter'), h.tap(*K[2]), [h.press('Right') for _ in range(46)], [h.press('Left') for _ in range(2)], h.tap(*K[1]), h.choose(12), h.tap(*K[1]), h.choose(0), h.drag([(34, 140), (110, 140), (128, 140), (300, 60)]), h.tap(34, 140), h.press('Down'), h.tap(*K[2]), h.tap(*K[4]), h.tap(*K[3]), h.press('Esc')))
R.check('B5 Times: the arrow keys go through the 46 people and round, Food colors the squares (Cancel changes nothing), a finger slides over the squares, the two empty buttons do nothing, and Back goes back', has(h, 'A boy, 8.  Got sick at 3:00 PM on April 18.') and has(h, 'Ate at 11:00 AM.  Had some vanilla ice cream.') and has(h, 'had some chocolate ice cream') and 'food made them sick' in last(h)[0], last(h)[:1])
cnt = 0; ok = True
for f in range(1, 15):
    for second in (1, 2):
        def s(h):
            h.press('Enter'); h.tap(60, Y(f)); h.tap(*K[3]); h.choose(0); h.tap(*K[3]); h.choose(2); h.tap(*K[3]); h.choose(1); h.press('Enter')
            if f != 12: h.tap(60, Y(12)); h.tap(*K[3]); h.choose(1); h.press('Enter')
            h.tap(*K[3]); h.choose(0); h.tap(*K[1]); h.tap(*K[4]); h.choose(second); h.press('Enter'); h.tap(*K[3]); h.tap(*K[6]); h.choose(8)
        h = P.run(s); cnt += 1; v = [int(x) for x in h.globals_['OB_VALS']]
        ok &= has(h, 'Yes: the vanilla ice cream') and has(h, 'No: not the ' + NAMES[f - 1].lower()) == (f != 12) and has(h, 'No: it only came along' if second == 1 else 'Right: it only came along') and v[7:] == [1 if f == 12 and second == 2 else 0, 1] and has(h, '80% of those who had cakes got sick,') and has(h, 'and 79% of those who had none.') and len(box(h)) == 1
R.check('B6 the Answer button, %d ways: both Cancels, "No, go back," every wrong food, the right one, both answers about the cakes, the box after the end, and the score' % cnt, ok)
h = P.run(lambda h: (h.press('Enter'), h.tap(60, Y(12)), h.tap(*K[3]), h.choose(1), h.press('Enter'), h.tap(*K[4]), h.tap(*K[6]), h.choose(5), h.press('Esc')))
R.check('B7 the first answer about the supper of 1940 is kept while a made-up supper is on the screen', 'One more question, about' in last(h), last(h)[-4:])
def s(h):
    h.press('Enter'); h.tap(*K[4]); h.tap(*K[2]); h.tap(*K[6]); h.choose(3); h.tap(*K[4]); h.press('Esc')
h = P.run(s)
R.check('B8 New makes up a supper, and another one; Times says in a box that only the supper of 1940 has a record of the hours, and the menu says the same', has(h, 'Made-up supper 1: ') and has(h, 'Made-up supper 2: ') and len(box(h)) == 2 and all(b.startswith('Only the supper of 1940') for b in box(h)), box(h))
def s(h):
    h.press('Enter'); h.tap(*K[6]); h.choose(6); [h.answer({'seS': v}) for v in (-1, 10000, 2.5)]; h.answer(CANCEL); h.tap(*K[6]); h.choose(6); h.answer({'seS': 77}); h.tap(*K[4]); h.press('Esc')
h = P.run(s, 3); h2 = P.run(s, 9)
R.check('B9 Settings: a seed below 0, above 9,999, or with decimals is refused in a box, Cancel changes nothing, and seed 77 makes the same supper on two calculators', len(box(h)) == 3 and all('whole number from 0 to 9,999' in b for b in box(h)) and list(h.globals_['obE']) == list(h2.globals_['obE']) and list(h.globals_['obS']) == list(h2.globals_['obS']), box(h))
def s(h):
    h.press('Enter')
    for m in (1, 2, 1, 3, 1, 4, 5): h.tap(*K[6]); h.choose(m); (h.choose(5) if m == 2 else None)
    h.tap(*K[6]); h.choose(0); h.press('Enter'); h.choose(7); h.press('Esc'); h.tap(*K[6]); h.choose(8)
h = P.run(s)
R.check('B10 every item of the menu, its Cancel, and Enter as its key; Quit ends the program', h.ret.startswith('OutbreakLab: ') and h.ret.endswith('see OB_VALS'), h.ret)
def s(h):
    h.press('Enter'); h.tap(*K[5]); h.press('Enter'); [h.press('Right') for _ in range(3)]; [h.press('Left') for _ in range(5)]; [h.press('Right') for _ in range(6)]
    for p in range(1, 7): h.tap(*K[5]); h.tap(100, 100); [h.press('Right') for _ in range(p - 1)]; h.press('Esc')
    h.tap(*K[5]); h.press('Esc'); h.tap(*K[1]); h.choose(12); h.tap(*K[5]); h.press('Esc'); h.tap(*K[3]); h.tap(*K[2]); h.tap(*K[5]); h.press('Esc'); h.press('Esc'); h.press('Esc')
h = P.run(s); tops = [P.words(x)[0] for x in h.screens]
R.check('B11 Help: the page on the result, then pages 1 to 6, forward and back, Esc on each; Split opens page 3, and Times page 4', all(any(t.startswith('OutbreakLab help %d/6' % i) for t in tops) for i in range(1, 7)) and any(t.startswith('OutbreakLab help 3/6') and tops[i - 1].startswith('OutbreakLab: two') for i, t in enumerate(tops)) and any(t.startswith('OutbreakLab help 4/6') and tops[i - 1].startswith('OutbreakLab: when') for i, t in enumerate(tops)))
h = P.run(lambda h: (h.press('Enter'), h.tap(60, Y(11)), h.tap(*K[1]), h.choose(12), h.press('Esc'), h.press('Esc')))
R.check('B12 OB_VALS after the cakes and the vanilla ice cream: {0, 11, 27, 40, 19, 35, 12, 0, 0}; the returned line', [int(x) for x in h.globals_['OB_VALS']] == [0, 11, 27, 40, 19, 35, 12, 0, 0] and h.ret == 'OutbreakLab: cakes: 27 of 40 with, 19 of 35 without got sick; see OB_VALS', h.ret)
# ---- every pair of foods on the Split page, and made-up suppers at their ends, for the layout
for f in range(1, 15):
    first = 1 if f != 1 else 2
    P.run(lambda h: (h.press('Enter'), h.tap(60, Y(f)), h.tap(*K[1]), h.choose(first), [(h.tap(*K[1]), h.choose(g)) for g in range(1, 15) if g != first], h.tap(*K[2]), h.press('Esc'), h.press('Esc')))
for sd in range(1, 31):
    def s(h):
        h.press('Enter'); h.tap(*K[6]); h.choose(6); h.answer({'seS': sd}); h.tap(*K[4]); [h.press('Down') for _ in range(13)]
        h2 = P.new(sd); h2.execute('obInit()'); h2.globals_['obSeed'] = sd; h2.execute('obStart()'); h2.execute('obNew()'); c, t = int(h2.globals_['obGu']), int(h2.globals_['obTyp'])
        h.tap(60, Y(c)); h.tap(*K[3]); h.choose(1); h.press('Enter'); h.tap(*K[1]); h.tap(*K[4]); h.choose(2 - t if sd % 2 else 1 + t); h.press('Enter'); h.tap(*K[6]); h.choose(8)
    h = P.run(s, sd); v = [int(x) for x in h.globals_['OB_VALS']]
    if v[0] != 1 or v[7:] != [sd % 2, 1]: P.bad.setdefault(('a made-up supper was not scored right', sd), v)

print('\nD  THE SCREENS'); layout(R, P)
print('\nZ  THE CHECKED FILE'); checked(R, P)
print('\nM  RANDOM KEYS'); monkey(R, P)
R.end()
