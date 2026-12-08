
# ================================================================ L. the new page of beta ver09: Linear programming
print('=== L. the new page of beta ver09: Linear programming')
sys.path.insert(0, os.path.join(HERE, 'round67'))
import lp_reference_v1 as LPR  # noqa: E402
from fractions import Fraction as Fq  # noqa: E402
LROW = [(150, 36 + 23 * k) for k in range(4)]          # the four rows' middles: 23 px apart from y = 26
REGION = 0xBEE6C8
UNDEC = []
LE, GE = chr(8804), chr(8805)


def lp_set(h, mx, g, C, S):
    setg(h, 'fyOpMx', float(mx)); setg(h, 'fyOpG', [float(v) for v in g])
    setg(h, 'fyOpC', [float(v) for v in C]); setg(h, 'fyOpS', [float(v) for v in S])
    h.execute('fyOpCalc()')


def lp_state(h):
    return dict(ok=int(G(h, 'fyOpOK')), b=int(G(h, 'fyOpB')), t=int(G(h, 'fyOpT')), kx=[float(v) for v in G(h, 'fyOpKx')],
                ky=[float(v) for v in G(h, 'fyOpKy')], kp=[float(v) for v in G(h, 'fyOpKp')], qx=[float(v) for v in G(h, 'fyOpQx')],
                qy=[float(v) for v in G(h, 'fyOpQy')], qp=[float(v) for v in G(h, 'fyOpQp')], ub=int(G(h, 'fyOpUb')),
                rl=[int(v) for v in G(h, 'fyOpRl')])


def fl(f): return float(f)


def lp_page(h):
    """the last linear-programming page: its texts as (text, x, y, font, color)"""
    return [(t.text, t.x, t.y, int(t.font), int(t.color)) for t in pages(h, 'fyOpDraw')[-1].texts]


def lp_same(st, ex):
    """the harness's corners, best and tie against the exact method's: as many corners, each within its bounds of one exact
    corner; the status; the best P within its bound; a tie exactly when two exact corners share the best P"""
    if st['ok'] == 3:
        UNDEC.append(1)
        return True
    stat = {1: 'best', 0: 'none', 2: 'unbounded'}[st['ok']]
    if stat != ex['status']: return False
    if len(st['kx']) != len(ex['corners']): return False
    for k in range(len(st['kx'])):
        if not any(abs(st['kx'][k] - fl(xe)) <= st['qx'][k] + 1e-13 * (1 + abs(fl(xe))) and abs(st['ky'][k] - fl(ye)) <= st['qy'][k] + 1e-13 * (1 + abs(fl(ye)))
                   for xe, ye in ex['corners']): return False
    if st['ok'] == 1:
        b = st['b'] - 1
        if abs(st['kp'][b] - fl(ex['best'])) > st['qp'][b] + 1e-13 * (1 + abs(fl(ex['best']))): return False
        if (st['t'] > 0) != (len(ex['ties']) > 1): return False
    return True


def on_common_line(p, q, C, S):
    """two exact corners lie on one of the region's lines: x = 0, y = 0 or a limit in use"""
    lines = [(0, 1, 0), (1, 0, 0)] + [(Fq(str(C[3 * k + 1])), Fq(str(C[3 * k])), Fq(str(C[3 * k + 2]))) for k in range(3) if S[k] != 0]
    for b, a, d in lines:
        if a * p[0] + b * p[1] == d and a * q[0] + b * q[1] == d: return True
    return False


def nearest_exact(x, y, ex):
    return min(ex['corners'], key=lambda c: abs(fl(c[0]) - x) + abs(fl(c[1]) - y))


# ---------------------------------------------------------------- L1: the references beside each other
_t = time.time()
_sw = LPR.sweep(500, seed=671)
check('L1 round67/lp_reference_v1.py: on 2,000 problems of four kinds (small whole numbers; four decimals up to 999,999; lines through '
      'one point, parallel lines and goals along an edge; limits nearly parallel), the exact corner-point method and SciPy\'s linprog '
      'agree on every status (a best mix, no region, or no end) and best P where linprog gives one; the model of the 12 digits finds the same corners, status, '
      'best P within its bound and tie, and every x, y and P text it would show has the exact value\'s digits (%s; linprog gave no '
      'answer, status 4, on %d, which are counted apart; the model said "12 digits cannot decide" on %d; %.0f s)'
      % ({k: v[6] for k, v in _sw.items()}, sum(v[7] for v in _sw.values()), sum(v[8] for v in _sw.values()), time.time() - _t),
      all(v[0] + v[7] == 500 and v[1] == 500 and v[4] == 500 and v[5] == 500 and v[2] == 0 for v in _sw.values())
      and sum(v[7] for v in _sw.values()) <= 2 and sum(v[8] for v in _sw.values()) <= 10
      and sum(v[6].get('best', 0) for v in _sw.values()) > 300 and sum(v[6].get('none', 0) for v in _sw.values()) > 100
      and sum(v[6].get('unbounded', 0) for v in _sw.values()) > 100, _sw)

# ---------------------------------------------------------------- L2: the harness beside the exact method
_rng = random.Random(6701)
_bad, _nt, _ns, _order_bad, _vals_bad = [], 0, collections.Counter(), [], []
hL = fresh()
for _i in range(2400):
    pr = LPR.rand_problem(_rng, _i % 4)
    lp_set(hL, *pr)
    st = lp_state(hL); ex = LPR.exact(*pr)
    _ns[ex['status']] += 1
    if len(ex['ties']) > 1: _nt += 1
    if not lp_same(st, ex): _bad.append(pr); continue
    hL.execute('fyOpVals()')
    fv = [float(v) for v in G(hL, 'FIN_LP')]
    want_ = [st['kx'][st['b'] - 1], st['ky'][st['b'] - 1], st['kp'][st['b'] - 1]] if st['ok'] == 1 else []
    if fv != want_: _vals_bad.append(pr)
    # the corners in their order around the region: each next one shares a line with the one before (and the last with the
    # first, when the region has an end)
    if len(st['kx']) >= 3:
        cs = [nearest_exact(st['kx'][k], st['ky'][k], ex) for k in range(len(st['kx']))]
        pairs = list(zip(cs, cs[1:])) + ([(cs[-1], cs[0])] if not ex['ub'] else [])
        if True:
            nshare = sum(on_common_line(p, q, pr[2], pr[3]) for p, q in pairs)
            if (not ex['ub'] and nshare != len(pairs)) or (ex['ub'] and nshare < len(pairs) - 1): _order_bad.append(pr)
check('L2 in the harness, on 2,400 problems of the same four kinds (%s, %d with a tie), fyOpCalc finds every corner (each within its bounds '
      'of an exact one, and no more), the status, the best P within its bound and the tie exactly as the exact method does, but where it '
      'says that 12 digits cannot decide (%d); FIN_LP is {x, y, P} of the best corner, or {}; and fyOpSort lists the corners around the '
      'region, each next to the one before it (%d, %d, %d differ)' % (dict(_ns), _nt, len(UNDEC), len(_bad), len(_vals_bad), len(_order_bad)),
      not _bad and not _vals_bad and not _order_bad and _nt >= 40 and min(_ns.values()) >= 300 and len(UNDEC) <= 10,
      (_bad[:2], _vals_bad[:2], _order_bad[:2]))

# ---------------------------------------------------------------- L3: the five examples, as the comments say
EXL = {1: (1, [700, 600], [6, 4, 240, 2, 4, 160, 1, 0, 30], [1, 1, 1]), 2: (1, [600, 400], [6, 4, 240, 2, 4, 160, 1, 0, 30], [1, 1, 1]),
       3: (0, [300, 250], [2, 1, 60, 2, 4, 120, 1, 1, 100], [2, 2, 0]), 4: (1, [5, 4], [1, 1, 10, 1, 1, 20, 1, 0, 8], [1, 2, 0]),
       5: (1, [2, 3], [1, 1, 10, 1, -1, 4, 0, 1, 20], [2, 1, 0])}
_ex_pages, _ex_ok = {}, []
for k in range(1, 6):
    h, res_, err = run_more(4, lambda h, k=k: (h.press('Enter'), h.choose(1), h.choose(k)))
    _ex_pages[k] = (lp_page(h), [float(v) for v in G(h, 'FIN_LP')], res_, err)
    mx_, g_, C_, S_ = EXL[k]
    _ex_ok.append([float(G(h, 'fyOpMx'))] + [float(v) for v in G(h, 'fyOpG')] + [float(v) for v in G(h, 'fyOpC')] + [float(v) for v in G(h, 'fyOpS')]
                  == [float(v) for v in [mx_] + g_ + C_ + S_])
T1 = [t[0] for t in _ex_pages[1][0]]
grn = lambda k: [t[0] for t in _ex_pages[k][0] if t[4] == 0x008C3C and t[2] >= 137]
check('L3 the five examples put in the values their comment gives, and their pages show what it says: the crime lab\'s week, best 20 DNA '
      'and 30 toxicology cases, P = 32,000 (its five corners around the region); the tie of (30, 15) and (20, 30) at 24,000, both '
      'green; the cheapest training, 20 and 20 at 11,000, C3 off; the plan that cannot be met; the goal with no largest P; FIN_LP each '
      'time, and the returned line names the last best P (%s)' % [r_[2][25:60] for r_ in _ex_pages.values()],
      all(_ex_ok)
      and T1[:14] == ['Linear programming: the best mix, by its corners', 'x ' + GE + ' 0 and y ' + GE + ' 0 always; a gray row is off', 'MAX',
                      'P = 700x + 600y', 'x DNA, y toxicology cases', 'C1', '6x + 4y ' + LE + ' 240', 'analyst hours', 'C2',
                      '2x + 4y ' + LE + ' 160', 'instrument hours', 'C3', 'x ' + LE + ' 30', 'DNA test kits']
      and T1[14:20] == ['Best: x = 20, y = 30, P = 32,000.00', 'P(0, 0) = 0.00;', 'P(30, 0) = 21,000.00;', 'P(30, 15) = 30,000.00;',
                        'P(20, 30) = 32,000.00;', 'P(0, 40) = 24,000.00'] and grn(1) == ['P(20, 30) = 32,000.00;']
      and _ex_pages[1][1] == [20, 30, 32000] and _ex_pages[1][2] == 'FinanceLab: last answer, largest P 32,000.00; see the ten FIN_ lists in Home'
      and 'Best: P = 24,000.00, a tie of the two green corners' in [t[0] for t in _ex_pages[2][0]]
      and grn(2) == ['P(30, 15) = 24,000.00;', 'P(20, 30) = 24,000.00;'] and _ex_pages[2][1] == [30, 15, 24000]
      and 'Best: x = 20, y = 20, P = 11,000.00' in [t[0] for t in _ex_pages[3][0]] and 'MIN' in [t[0] for t in _ex_pages[3][0]]
      and ('x + y ' + LE + ' 100', 58.0, 97.0, 3, 0x5A5A5A) in [tuple(t) for t in _ex_pages[3][0]] and _ex_pages[3][1] == [20, 20, 11000]
      and _ex_pages[3][2] == 'FinanceLab: last answer, smallest P 11,000.00; see the ten FIN_ lists in Home'
      and [t[0] for t in _ex_pages[4][0] if t[2] >= 118 and t[2] < 200] == ['No mix meets every limit', 'No point keeps every limit, with x '
          + GE + ' 0 and y ' + GE + ' 0,', 'so there is no green region, and so no best mix.'] and _ex_pages[4][1] == []
      and [t[0] for t in _ex_pages[5][0] if t[2] >= 118 and t[2] < 200] == ['P has no largest value: the region goes on forever',
          'P(0, 10) = 30.00;', 'P(7, 3) = 23.00'] and _ex_pages[5][1] == [] and ('y ' + LE + ' 20', 58.0, 97.0, 3, 0x5A5A5A) in [tuple(t) for t in _ex_pages[5][0]]
      and all(r_[3] is None for r_ in _ex_pages.values()),
      ({k: [t[0] for t in v[0]][14:] for k, v in _ex_pages.items()}, {k: v[1:] for k, v in _ex_pages.items()}))

# ---------------------------------------------------------------- L4: the soft keys, the rows, the refusals and every Cancel
h, res_, err = run_more(4, lambda h: (h.tap(*K1), h.tap(*K2), h.tap(*K2), h.tap(*K2), h.tap(*K3), h.tap(*K3), h.tap(*K3), h.tap(*K1),
                                      h.tap(*K5)))
pl = [lp_page(p_) for p_ in [h]][0]
seq = [[t.text for t in p_.texts if t.y in (28.0, 51.0, 74.0) and t.x == 58.0] for p_ in pages(h, 'fyOpDraw')]
lab = [[t.text for t in p_.texts if t.x == 9.0] for p_ in pages(h, 'fyOpDraw')]
mn_ = [s_.menu[0] for s_ in h.screens if s_.func == 'fyOpPage' and s_.menu]
gray = [[hex(int(t.color)) for t in p_.texts if t.x == 9.0 and t.text == 'C1'] for p_ in pages(h, 'fyOpDraw')]
check('L4 the soft keys: To Min makes the goal MIN (the label MIN, the key To Max, and the best becomes (0, 0)); C1 ' + LE + GE + ' turns C1\'s ' + LE
      + ' into ' + GE + ', then off (a gray row), then back into ' + LE + ', and C2\'s the same; the fifth key does nothing (%s; %s)' % (seq[:4], mn_[:3]),
      [l_[0] for l_ in lab][:3] == ['MAX', 'MIN', 'MIN'] and mn_[:2] == ['To Min', 'To Max']
      and [s_[1] for s_ in seq][1:5] == ['6x + 4y ' + LE + ' 240', '6x + 4y ' + GE + ' 240', '6x + 4y ' + LE + ' 240', '6x + 4y ' + LE + ' 240']
      and [g_[0] for g_ in gray][1:5] == ['0x3cc8', '0x3cc8', '0x5a5a5a', '0x3cc8']
      and [t.text for t in pages(h, 'fyOpDraw')[1].texts if t.y == 121.0] == ['Best: x = 0, y = 0, P = 0.00']
      and len(pages(h, 'fyOpDraw')) == 10 and not err, (seq, lab, mn_, gray, err))
CANC = lambda h: h.answer(CANCEL)
h, res_, err = run_more(4, lambda h: (h.tap(*LROW[0]), h.answer(CANCEL), h.tap(*LROW[0]), h.answer([0, 0]), h.tap(*LROW[0]),
                                      h.answer([1000000, 1]), h.tap(*LROW[0]), h.answer([1, 1.23456]), h.tap(*LROW[0]), h.answer([500, -800]),
                                      h.tap(*LROW[1]), h.answer(CANCEL), h.tap(*LROW[1]), h.answer([0, 0, 5]), h.tap(*LROW[1]),
                                      h.answer([1, 1, 1000000]), h.tap(*LROW[1]), h.answer([-999999.5, 1, 5]), h.tap(*LROW[1]),
                                      h.answer([1, -1, 0]), h.tap(*K4), h.tap(*K4), h.tap(*LROW[3]), h.answer([0, 1, 25])))
ins = h.inputs
mbs = [m.text for m in h.msgboxes]
pgl = pages(h, 'fyOpDraw')
rows_last = [t.text for t in pgl[-1].texts if t.x == 58.0]
notes_last = [t.text for t in pgl[-1].texts if int(t.font) == 1 and t.y in (31.0, 54.0, 77.0, 100.0)]
check('L5 typing the rows: Cancel changes nothing; the goal refuses 0 before both x and y, a number past 999,999 and five decimals, '
      'each with its own sentence, and takes 500 and ' + MINUS + '800 (P = 500x - 800y, with the hyphen between the terms); C1 the '
      'same, with its limit d, and takes x - y ' + LE + ' 0, and its gray note goes; C3 turned off and then typed comes back on as ' + LE + ' (%d forms: %s; %d boxes)' % (len(ins), ins[1].title if len(ins) > 1 else '', len(mbs)),
      [i.title for i in ins] == ['The goal: P = a x + b y'] * 5 + ['C1: c1 x + c2 y, limit d'] * 5 + ['C3: c1 x + c2 y, limit d']
      and ins[0].labels == ['a:', 'b:'] and ins[5].labels == ['c1:', 'c2:', 'd:']
      and ins[5].helps == ['The number before x; ' + MINUS + '999,999 to 999,999', 'The number before y; ' + MINUS + '999,999 to 999,999',
                           'The limit, after ' + LE + ' or ' + GE + '; ' + MINUS + '999,999 to 999,999']
      and mbs == ['The goal needs a number other than 0 before x or before y, because P would be 0 for every mix, so nothing was changed.',
                  'The goal\'s number before x must be from ' + MINUS + '999,999 to 999,999, so nothing was changed.',
                  'The goal\'s number before y can have at most four decimals, so nothing was changed.',
                  'C1 needs a number other than 0 before x or before y, because it would then be no line at all, so nothing was changed.',
                  'C1\'s limit d must be from ' + MINUS + '999,999 to 999,999, so nothing was changed.',
                  'C1\'s number before x must be from ' + MINUS + '999,999 to 999,999, so nothing was changed.']
      and rows_last == ['P = 500x - 800y', 'x - y ' + LE + ' 0', '2x + 4y ' + LE + ' 160', 'y ' + LE + ' 25']
      and notes_last == ['x DNA, y toxicology cases', 'instrument hours'] and [float(v) for v in G(h, 'fyOpS')] == [1, 1, 1] and not err,
      ([i.title for i in ins], mbs, rows_last, notes_last, err))
h, res_, err = run_more(4, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.press('Esc'), h.press('Enter'), h.choose(3), h.tap(160, 100), h.press('Esc'), h.press('Enter'),
                                      h.choose(3), h.tap(160, 100), h.tap(160, 100), h.tap(160, 100)))
mi = [c.items for c in h.chooses if c.title == 'Linear programming']
ei = [c.items for c in h.chooses if c.title == 'Linear programming examples']
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('L6 the menu (%s): Cancel; Examples (%s) and its Cancel; Help\'s three pages, Esc on page 1 and on page 2 going back, and all three '
      'in turn (%s)' % (mi[0] if mi else '', ei[0] if ei else '', ht),
      mi and mi[0] == ['Examples', 'Plot: the region and P', 'Help'] and len(mi) == 5
      and ei == [['A crime lab\'s weekly mix', 'The lab\'s tie: two best mixes', 'The cheapest training', 'A plan that cannot be met',
                  'A goal with no largest P']]
      and ht == ['Linear programming help 1/3: The best mix', 'Linear programming help 1/3: The best mix',
                 'Linear programming help 2/3: Corner points', 'Linear programming help 1/3: The best mix',
                 'Linear programming help 2/3: Corner points', 'Linear programming help 3/3: The page and its plot']
      and [float(v) for v in G(h, 'fyOpG')] == [700, 600] and not err, (mi, ei, ht, err))
hp_ = [alltext(p) for p in pages(h, 'fyPgEnd')]
_hl = [(t_, px(t_)) for p_ in hp_ for t_ in p_[1:] if px(t_) > 296]
check('L7 every line of the three help pages fits the page (296 px at the measured glyph widths; the widest %d px), and none is a clipped '
      'sentence: each page ends with a full stop' % max(px(t_) for p_ in hp_ for t_ in p_[1:-1]),
      not _hl and all(p_[-2].endswith('.') for p_ in hp_[3:]), (_hl, [p_[-2] for p_ in hp_]))

# ---------------------------------------------------------------- L8: the plot, its red line, and what it says
def plot_texts(h):
    return [[t.text for t in p_.texts if t.y == 13.0][0] for p_ in pages(h, 'fyOpChDraw')]


h, res_, err = run_more(4, lambda h: (h.tap(*K6),) + tuple(h.press('Up') for _ in range(18)) + (h.press('Down'), h.tap(*K5), h.press('Esc'),
                                      h.press('Enter'), h.choose(2), h.drag([(100, 150), (150, 120), (200, 90)]), h.press('Enter'),
                                      h.tap(*K6), h.tap(*K6)))
pt = plot_texts(h)
lv = [float(G(h, 'fyOpL'))]
check('L8 Plot (the soft key and the menu\'s item): the red line starts at P = 16,000, halfway between the best P and the frame\'s worst; Up '
      'steps it by 1,000, crosses the region, touches it at its best corner (32,000) and passes it; Down comes back; Best puts it at the '
      'best; a drag moves it to P at the finger; Esc, Enter and Back go back (%s ... %s)' % (pt[:2], pt[-3:]),
      pt[0] == 'P = 16,000.00 crosses the green region: P can be larger' and 'P = 32,000.00 touches the region at its best corner' in pt
      and 'P = 33,000.00 is past the best: no allowed mix gives it' in pt and pt[pt.index('P = 32,000.00 touches the region at its best corner') + 1].startswith('P = 33,000.00')
      and pt.count('P = 32,000.00 touches the region at its best corner') >= 2 and len(set(pt)) >= 12
      and [s_.menu for s_ in h.screens if s_.func == 'fyPlotWait' and s_.menu][0] == ['', '', '', '', 'Best', 'Back']
      and [t.text for t in pages(h, 'fyOpChDraw')[0].texts if t.y == 1.0] == ['MAX P = 700x + 600y, the red dashes'] and not err,
      (pt, err))
geo = [float(v) for v in G(h, 'fyGeo')]
fx_ = lambda X: geo[4] + (X - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4])
fyv = lambda Y: geo[6] + (geo[3] - Y) / (geo[3] - geo[2]) * (geo[7] - geo[6])
_want = 'P = %s' % fx(round((700 * fx_(200) + 600 * fyv(90)) / 1000) * 1000, 2)
_shown = [t for t in pt if t.startswith(_want + ' ')]
check('L9 the drag set P to a x + b y at the finger, in steps of 1,000 (at (200, 90): 700 x + 600 y = %.0f, shown "%s")'
      % (700 * fx_(200) + 600 * fyv(90), _shown[0] if _shown else ''), bool(_shown), pt[-4:])

# the other statuses: a MIN with a top-less region, a tie, no region, no best P, and the line past the worst side
outs = {}
for nm, sc in [('min3', lambda h: (h.press('Enter'), h.choose(1), h.choose(3), h.tap(*K6)) + tuple(h.press('Down') for _ in range(22))
                + tuple(h.press('Up') for _ in range(45))),
               ('tie', lambda h: (h.press('Enter'), h.choose(1), h.choose(2), h.tap(*K6), h.tap(*K5))),
               ('none', lambda h: (h.press('Enter'), h.choose(1), h.choose(4), h.tap(*K6), h.press('Up'))),
               ('noend', lambda h: (h.press('Enter'), h.choose(1), h.choose(5), h.tap(*K6), h.press('Up'), h.tap(*K5))),
               ('miss', lambda h: (h.tap(*K1), h.tap(*K6)) + tuple(h.press('Up') for _ in range(60)))]:
    h, res_, err = run_more(4, sc)
    outs[nm] = (plot_texts(h), [s_.menu for s_ in h.screens if s_.func == 'fyPlotWait' and s_.menu], err)
check('L10 what the red line meets: the cheapest training (MIN) touches at 11,000, passes below it, and crosses for every P above it, '
      'because the region has no top; the tie touches along the best edge; no region; no best P (no Best key); and the far side of a '
      'MIN (%s)' % [v[0][-1] for v in outs.values()],
      'P = 11,000.00 touches the region at its best corner' in outs['min3'][0] and 'P = 10,000.00 is past the best: no allowed mix gives it' in outs['min3'][0]
      and outs['min3'][0][-1] == 'P = 49,000.00 crosses the green region: P can be smaller'
      and outs['tie'][0][-1] == 'P = 24,000.00 touches the region along its best edge'
      and set(outs['none'][0]) == {'No green region: no mix meets every limit'} and outs['none'][1][0] == ['', '', '', '', '', 'Back']
      and all(t.endswith('crosses the green region: P can be larger') for t in outs['noend'][0]) and outs['noend'][1][0][4] == ''
      and outs['miss'][0][-1] == 'P = 56,000.00: the red line misses the green region'
      and not any(v[2] for v in outs.values()), {k: (v[0][:2], v[0][-2:], v[2]) for k, v in outs.items()})

# ---------------------------------------------------------------- L11: the plot's region, lines and corners, against exact arithmetic
_geo_bad, _np = [], 0
_rng = random.Random(6711)
hP = fresh()
for _i in range(60):
    pr = LPR.rand_problem(_rng, [0, 2][_i % 2]) if _i else EXL[1]
    lp_set(hP, *pr)
    if hP.execute('fyOpChSet()') != 1: continue
    hP.execute('fyOpChDraw()')
    _np += 1
    pg = pages(hP, 'fyOpChDraw')[-1]
    geo = [float(v) for v in G(hP, 'fyGeo')]
    gx = lambda v: geo[0] + (v - geo[4]) / (geo[5] - geo[4]) * (geo[1] - geo[0])
    gy = lambda v: geo[3] - (v - geo[6]) / (geo[7] - geo[6]) * (geo[3] - geo[2])
    cols = {int(s_.args[0]): (min(s_.args[1], s_.args[3]), max(s_.args[1], s_.args[3])) for s_ in pg.shapes
            if s_.cmd == 'LINE_P' and int(s_.args[4]) == REGION}
    mx_, g_, C_, S_ = pr
    lim = [(Fq(str(C_[3 * k])), Fq(str(C_[3 * k + 1])), Fq(str(C_[3 * k + 2])), S_[k]) for k in range(3) if S_[k] != 0]
    for X in range(int(geo[0]) + 1, 312):
        x = Fq(repr(geo[4] + (X - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4])))
        lo, hi = Fq(0), Fq(repr(geo[7]))
        for a, b, d, s in lim:
            if b == 0:
                if (s == 1 and a * x > d) or (s == 2 and a * x < d): hi = lo - 1
            else:
                w = (d - a * x) / b
                if (s == 1) == (b > 0): hi = min(hi, w)
                else: lo = max(lo, w)
        want = None if lo > hi else (max(33, min(175, gy(fl(hi)))), max(33, min(175, gy(fl(lo)))))
        got = cols.get(X)
        if want is None and got is not None and lo - hi <= Fq(1, 10 ** 9) * Fq(repr(geo[7])): continue    # a column where the region pinches to a point
        if (want is None) != (got is None) or (want and (abs(got[0] - want[0]) > 1 or abs(got[1] - want[1]) > 1)):
            _geo_bad.append((pr, X, want, got)); break
    # the corners' dots, at their places, the best green
    dots = [s_ for s_ in pg.shapes if s_.cmd == 'FILLPOLY_P']
    st = lp_state(hP)
    if len(dots) != len(st['kx']): _geo_bad.append((pr, 'dots', len(dots), len(st['kx'])))
check('L11 the plot of the crime lab\'s week and of %d random problems: every column of the green region runs, to a pixel, from the '
      'lowest to the highest y that keeps every limit at that x (exact arithmetic), and a column is empty exactly where no y does; one '
      'dot for each corner (%d differ)' % (_np - 1, len(_geo_bad)), not _geo_bad and _np >= 40, _geo_bad[:2])
_line_bad = []
for _i in range(300):
    pr = LPR.rand_problem(_rng, _i % 4)
    lp_set(hP, *pr)
    if hP.execute('fyOpChSet()') != 1: continue
    hP.execute('fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176)')
    geo = [float(v) for v in G(hP, 'fyGeo')]
    for k in range(3):
        a, b, d = pr[2][3 * k: 3 * k + 3]
        cl = [float(v) for v in hP.execute('fyOpClip(%r, %r, %r)' % (float(a), float(b), float(d)))]
        X0, X1, Y0, Y1 = geo[4], geo[5], geo[6], geo[7]
        # the exact segment of the line inside the frame
        pts = []
        if b != 0: pts += [(X, (d - a * X) / b) for X in (X0, X1) if Y0 - 1e-9 * Y1 <= (d - a * X) / b <= Y1 * (1 + 1e-9)]
        if a != 0: pts += [((d - b * Y) / a, Y) for Y in (Y0, Y1) if X0 - 1e-9 * X1 <= (d - b * Y) / a <= X1 * (1 + 1e-9)]
        if (len(pts) >= 2) != (len(cl) == 4):
            if not (len(pts) >= 2 and max(abs(p[0] - q[0]) / X1 + abs(p[1] - q[1]) / Y1 for p in pts for q in pts) < 1e-7): _line_bad.append((pr, k, pts, cl))
            continue
        if cl:
            for (u, v) in ((cl[0], cl[1]), (cl[2], cl[3])):
                xv = geo[4] + (u - geo[0]) / (geo[1] - geo[0]) * (geo[5] - geo[4]); yv = geo[6] + (geo[3] - v) / (geo[3] - geo[2]) * (geo[7] - geo[6])
                # the pixel is within a pixel of the line: the line's distance from it, in pixels
                dpx = abs(a * xv + b * yv - d) / max(1e-300, (abs(a) * (geo[5] - geo[4]) / (geo[1] - geo[0]) + abs(b) * (geo[7] - geo[6]) / (geo[3] - geo[2])))
                on_frame = min(abs(u - geo[0]), abs(u - 312), abs(v - 32), abs(v - 176)) <= 0.5
                if dpx > 1.0 or not on_frame: _line_bad.append((pr, k, (u, v), dpx)); break
check('L12 fyOpClip, on the three limits of 300 random problems: a line that crosses the plot\'s frame is drawn between two points of the '
      'frame, each within a pixel of the line, and a line that misses the frame is not drawn (%d differ)' % len(_line_bad), not _line_bad,
      _line_bad[:2])

# ---------------------------------------------------------------- L13: the widest pages, for part D
_rng = random.Random(6713)
_wide, _wl = [], 0
hW = fresh()
for _i in range(3000):
    pr = LPR.rand_problem(_rng, 1 if _i % 3 else 3)
    lp_set(hW, *pr)
    n_ = len(G(hW, 'fyOpKx'))
    w_ = sum(len(hW.execute('fyOpCn(%d)' % (k + 1))) for k in range(n_))
    _wide.append((w_, pr))
_wide.sort(key=lambda t: -t[0])
wide_lp = [pr for w_, pr in _wide[:12]] + [
    (1, [-999999.9999 + 0.9999, -999998.9999], [-999998.9999, -999999.9999, -999999.9999, 999998.1234, -999997.4321, 999999,
                                                -0.0001, 999999, 999999], [2, 1, 1]),
    (0, [-999999, 999999], [999999, -999999, 999999, -999999, 999999, -999999, 0.0001, 0.0001, 999999], [1, 2, 0])]
_lines_used = []
for pr in wide_lp:
    for nt in (['x DNA, y toxicology cases', 'analyst hours', 'instrument hours', 'DNA test kits'], ['', '', '', '']):
        hW2 = hW; lp_set(hW2, *pr); setg(hW2, 'fyOpNt', nt); n0_ = len(hW2.msgboxes)
        hW2.execute('fyOpDraw()')
        ys_ = sorted(set(t.y for t in pages(hW2, 'fyOpDraw')[-1].texts if 137 <= t.y < 200))
        _lines_used.append(len(ys_))
        if hW2.execute('fyOpChSet()') == 1:
            hW2.execute('fyOpChDraw()')
        wide_boxes += [m.text for m in hW2.msgboxes[n0_:]]
check('L13 the widest pages: the 12 of 3,000 random problems with the longest corner lists, and two of numbers at the ends of their '
      'ranges, each with and without notes, drawn with the page and the plot for part D: the corners never need more than the panel\'s '
      'five lines (the most %d)' % max(_lines_used), max(_lines_used) <= 5 and len(_lines_used) == 28, _lines_used)
# two limits nearly parallel, -999,999 x + 0.0001 y >= 1 and -999,998.999 x + 0.0001 y <= 999,999, meet near y = 1E19 (found by a
# search in the model of the 12 digits)
h_ = fresh(); lp_set(h_, 1, [1, 1], [-999999, 0.0001, 1, -999998.999, 0.0001, 999999, 0, 1, 1], [2, 1, 0])
_big = max([float(v) for v in G(h_, 'fyOpKy')] + [0])
setg(h_, 'fyCvR', [0.0, 1.0, 0.0, 1.0])
rr_ = h_.execute('fyOpChSet()')
wide_boxes += [m.text for m in h_.msgboxes]
check('L14 a region that reaches past 100,000,000,000 (a corner at y = %.6g) is not plotted, with a sentence (%s), and the plot\'s '
      'ranges are left alone' % (_big, [m.text for m in h_.msgboxes]), _big > 1e18 and rr_ == 0 and [m.text for m in h_.msgboxes] == ['The plot draws x and y below 100,000,000,000, and this '
      'region, or these limits, reach farther, so no plot was drawn.'] and [float(v) for v in G(h_, 'fyCvR')] == [0, 1, 0, 1],
      [m.text for m in h_.msgboxes])

# ---------------------------------------------------------------- L15: Codex's review of pull request #89
_c89 = LPR.codex89()
_hc = fresh()
_c89h = []
for name, pr, exs, mok in _c89:
    lp_set(_hc, *pr)
    _c89h.append((name, exs, mok, int(G(_hc, 'fyOpOK'))))
check('L15 Codex\'s case (MAX P = x + y with x ' + LE + ' 999,998.9999, x ' + GE + ' 999,999 and y ' + LE + ' 1) and others like it: a corner is '
      'tested without dividing, so the harness and the model of the 12 digits both find no mix where the exact method finds none, and '
      'the best mix where three lines meet at (2/3, 1/3) (%s)' % [(c[0][:30], c[1], c[2], c[3]) for c in _c89h],
      [(c[2], c[3]) for c in _c89h] == [(0, 0), (0, 0), (0, 0), (1, 1), (1, 1), (1, 1)]
      and [c[1] for c in _c89h] == ['none', 'none', 'none', 'best', 'best', 'best'], _c89h)
h, res_, err = run_more(4, lambda h: (h.tap(*LROW[1]), h.answer([1, 0, 999998.9999]), h.tap(*LROW[2]), h.answer([1, 0, 999999]), h.tap(*K3),
                                      h.tap(*LROW[3]), h.answer([0, 1, 1]), h.tap(*K6)))
_pg = [t[0] for t in lp_page(h) if 118 <= t[2] < 200]
check('L16 through the keys, Codex\'s case: C2 turned to ' + GE + ', and the page says "No mix meets every limit" (%s), where the first file '
      'gave the best mix (999,998.9999, 1); FIN_LP is {} (the returned line keeps the last answer that was worked out, %s, from '
      'before C2 was turned)' % (_pg[:1], (res_ or '')[25:45]),
      _pg[0] == 'No mix meets every limit' and [float(v) for v in G(h, 'FIN_LP')] == [] and not err,
      (_pg, G(h, 'FIN_LP'), res_, err))
# a problem that 12 digits cannot decide: three long limits nearly through one point (found by a search in the model)
PR3 = (1, [1, 1], [43068.6737, 505206.5774, 418698.0774, 247948.8486, -769131.7115, -334274.3907, 403935.1181, 82996.1634, 452528.6552], [1, 1, 2])
_m3 = LPR.model12(*PR3)
h3 = fresh(); lp_set(h3, *PR3)
h3.execute('fyOpDraw()')
_t3 = [t.text for t in pages(h3, 'fyOpDraw')[-1].texts if 118 <= t.y < 200]
_rr3 = h3.execute('fyOpChSet()')
h3.execute('fyOpChDraw()')
_s3 = [t.text for t in pages(h3, 'fyOpChDraw')[-1].texts if t.y == 13.0]
h3.execute('fyOpVals()')
check('L17 a problem that 12 digits cannot decide (three long limits nearly through one point, which the exact method says leave no mix): '
      'the model and the harness both give the fourth outcome; the page says "12 digits cannot decide this problem" in three lines and '
      'lists no corners; the plot says so too; FIN_LP is {} (%s; %s)' % (_t3[:1], _s3),
      _m3['ok'] == 3 and int(G(h3, 'fyOpOK')) == 3 and LPR.exact(*PR3)['status'] == 'none'
      and _t3 == ['12 digits cannot decide this problem', 'A corner lies too near one of the limits, or the goal lies',
                  'too near an edge that has no end, for 12 digits to tell, so', 'the page names no best mix rather than one that may be wrong.']
      and _rr3 == 1 and len(_s3) == 1 and _s3[0].endswith(': 12 digits cannot decide the best mix')
      and [float(v) for v in G(h3, 'FIN_LP')] == [], (_m3['ok'], G(h3, 'fyOpOK'), _t3, _s3))
