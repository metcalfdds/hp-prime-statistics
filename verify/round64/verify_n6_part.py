# ================================================================ N6. the three new pages of beta ver06
print('=== N6. the new pages of beta ver06: Forecasting, Order size, Break-even')
sys.path.insert(0, os.path.join(HERE, 'round64'))
import fcst_eoq_brev_reference_v1 as RF6  # noqa: E402
import fcst12_model_v1 as F12  # noqa: E402
from decimal import Decimal as Dc  # noqa: E402
import collections  # noqa: E402
mp.mp.dps = 50
FROW = [(100, 35 + 19 * k) for k in range(6)]          # the forecasting page's six rows: 19 px apart from y = 26
QROW = ROW                                             # the order-size and break-even pages' five rows: 23 px apart from y = 26


def run_more(sub, script=None, seed=0):
    """a whole run of FinanceLab(): the opening page, FinanceLab's item 7 (the three new pages), its item `sub` (1 Forecasting,
    2 Order size, 3 Break-even), then the script; when the script is used up, Esc goes back, and the menus are cancelled"""
    h = Harness(PROG, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 6000
    h.press('Enter')
    h.choose(7)
    h.choose(sub)
    if script: script(h)
    try: res = h.execute('FinanceLab()'); err = None
    except Exception as e: res, err = None, '%s: %s' % (type(e).__name__, str(e)[:400])
    ALLC.extend(h.chooses); ALLI.extend(h.inputs); ALLM.extend(m.text for m in h.msgboxes); RUNS[0] += 1
    for s_ in h.screens:
        if s_.menu: MENUS.add(tuple(s_.menu))
    if err: ERRS.append(err)
    if res is not None: RETS.append(res)
    return h, res, err


def digits_ok(t, x):
    """the text t that a page shows (commas, the Prime's minus, a power of ten or "?") has the digits of the exact value x"""
    t2 = t.replace(',', '').replace(MINUS, '-')
    if t2 == '?': return True
    if 'E' in t2:
        mant, ex = t2.split('E')
        k = len(mant.replace('-', '').replace('.', ''))
        return F12.shown(Dc(t2), ('s', k)) == F12.shown(x, ('s', k))
    d = len(t2.split('.')[1]) if '.' in t2 else 0
    return Dc(t2) == F12.shown(x, ('d', d))


def book_ok(t, printed):
    """the text shown, rounded to the decimals the book prints, is the book's number"""
    d = len(printed.split('.')[1]) if '.' in printed else 0
    return RF6.rnd(mp.mpf(t.replace(',', '').replace(MINUS, '-')), d) == printed


def fc_panel(h):
    """the forecast's panel on the last forecasting page: (its first line, its second, the CORR line)"""
    t = alltext(pages(h, 'fyFcDraw')[-1])
    i = [k for k, s_ in enumerate(t) if s_.startswith('Forecast: ') or s_.startswith('No ')][0]
    return t[i], t[i + 1], t[i + 2]


def has_fc(pgs, kind, exact):
    """some forecasting page's panel shows "Forecast: <kind> = <value>" whose digits are the exact value's"""
    for p_ in pgs:
        for t_ in p_:
            if t_.startswith('Forecast: ' + kind + ' = ') and digits_ok(t_.split(' = ')[1], exact): return True
    return False


def fcv(h, x_from_y=False):
    """the value the forecasting page works out, as the panel shows it"""
    return fc_panel(h)[0].split(' = ')[1]


# ---------------------------------------------------------------- forecasting: the books
rfc = RF6.checks()
check('NF0 round64/fcst_eoq_brev_reference_v1.py reproduces every answer that the 17BII and 19BII manuals, the 12c guide and the 10bII+ '
      'guide print for the three pages (%d checks, mpmath at 50 digits, each rounded as the book rounds it), the best fit of the 10bII+\'s '
      'six models included' % len(rfc), all(o_ == p_ for s_, w_, o_, p_ in rfc) and len(rfc) == 26, [c_ for c_ in rfc if c_[2] != c_[3]])
# (data, model, way: 1 y from x, 2 x from y, the value typed, the book, the printed answer)
FCX = [(RF6.ADS, 1, 1, 7, '17BII p. 126', '3,357.38'), (RF6.ADS, 1, 2, 3000, '17BII p. 126', '6.16'),
       (RF6.ADS, 1, 1, 8, '10bII+ p. 124', '3,783.25'), (RF6.HOURS, 1, 2, 48, '12C p. 97', '28,818.93'),
       (RF6.DRINKS3, 4, 2, 800, '10bII+ p. 117', '39.49'), (RF6.DRINKS3, 4, 1, 43, '10bII+ p. 117', '1,053.49'),
       (RF6.DRINKS5, 4, 1, 45, '10bII+ p. 118', '1,204.67'), (RF6.DRINKS5, 1, 1, 45, '10bII+ p. 118', '1,128.12'),
       (RF6.SALES5, 1, 1, 6, '10bII+ p. 138', '22,000.50'), (RF6.SALES5, 1, 1, 7, '10bII+ p. 138', '24,605.00')]
hf = fresh()
bad, shown_ = [], []
for (xs, ys), m, way, v, src, pr in FCX:
    hf.execute('fyFcExSet({%s}, {%s}, %d, %d, %r)' % (', '.join(map(str, xs)), ', '.join(map(str, ys)), m, way, float(v)))
    hf.execute('fyFcDraw()')
    t = fcv(hf)
    F_ = RF6.fit(xs, ys, m); ex = RF6.y_of(F_, v) if way == 1 else RF6.x_of(F_, v)
    shown_.append(t)
    if not (digits_ok(t, ex) and book_ok(t, pr)): bad.append((src, t, mp.nstr(ex, 15), pr))
    m12 = F12.fit12([Dc(x) for x in xs], [Dc(y) for y in ys], m); g12 = F12.go12(m, m12, way, Dc(v))
    if not F12.same_text(g12[0], g12[1], ex)[0] or F12.v4(g12[0], g12[1]) == ('?', 0): bad.append(('12 digits', src, str(g12[0])))
check('NF1 every forecast that the books print, through fyFcExSet and the page: %s; each text has the exact digits, rounds to the book\'s '
      'number, and in a model of the 12 digits (round64/fcst12_model_v1.py) shows the same digits' % shown_, not bad, bad)
cr_ = []
for (xs, ys), m, pr in [(RF6.ADS, 1, '0.90'), (RF6.HOURS, 1, '0.90'), (RF6.DRINKS3, 4, '0.988080878')]:
    hf.execute('fyFcExSet({%s}, {%s}, %d, 1, 1)' % (', '.join(map(str, xs)), ', '.join(map(str, ys)), m)); hf.execute('fyFcDraw()')
    cr_.append((fc_panel(hf)[2], [t for t in alltext(pages(hf, 'fyFcDraw')[-1]) if t.startswith('M = ')][0], pr))
check('NF2 CORR, M and B as the page shows them (%s): CORR 0.8995 for the radio ads (the books print 0.90), 0.9005 for the 12C\'s hours (0.90), '
      'and 0.9881 for the 10bII+\'s drinks (the guide prints 0.988080878); M 425.875 and B 376.25 (the 10bII+ prints 425.88 and 376.25), '
      'and the 12C\'s 0.001126 and 15.5492 (15.55 and 0.001)' % cr_,
      'CORR: LIN 0.8995, LOG 0.8398, EXP 0.9097, PWR 0.8704' == cr_[0][0] and 'M = 425.875, B = 376.25, CORR = 0.8995' == cr_[0][1]
      and cr_[1][1].startswith('M = 0.001126, B = 15.5492, CORR = 0.9005') and 'PWR 0.9881' in cr_[2][0], cr_)
# ---- random pairs: the program in the harness, and the model of the 12 digits ----
rng = random.Random(6401)
nh, badh, worst_h = 0, [], 0.0
nbig = [0]
for it in range(250):
    xs, ys = F12.rand_data(rng)
    xs = xs[:rng.randint(2, 12)]; ys = ys[:len(xs)]
    if len(set(xs)) < 2: continue
    for m in (1, 2, 3, 4):
        if not F12.ok_model(xs, ys, m): continue
        setg(hf, 'fyFcX', [float(x) for x in xs]); setg(hf, 'fyFcY', [float(y) for y in ys])
        try:
            hf.execute('fyFcExSet(fyFcX, fyFcY, %d, 1, %r)' % (m, float(xs[0])))
        except Exception:
            nbig[0] += 1; continue        # e^b beyond 1.8E308, which the harness's doubles cannot hold (the Prime's reach 1E499)
        if G(hf, 'fyFcOK') == 0: continue
        # the harness holds each typed value as the nearest binary number, so the exact answer is worked out from those
        Fh = list(G(hf, 'fyFcF')); X = F12.fit_exact([mp.mpf(float(x)) for x in xs], [mp.mpf(float(y)) for y in ys], m)
        for nm, vh, eh, vx in (('M', Fh[0], Fh[4], X['M']), ('CORR', Fh[3], Fh[16], X['r'])):
            if nm == 'CORR' and Fh[3] > 1: continue
            nh += 1; worst_h = max(worst_h, float(abs(vx - mp.mpf(vh)) / eh))
            if abs(vx - mp.mpf(vh)) > eh: badh.append((it, m, nm, vh, mp.nstr(vx, 15), eh))
        for way in (1, 2):
            v = float(xs[-1]) if way == 1 else float(ys[-1])
            if v == 0: continue
            setg(hf, 'fyFcLit', float(way)); setg(hf, 'fyFcXv' if way == 1 else 'fyFcYv', v)
            try:
                hf.execute('fyFcCalc()')
            except Exception:
                nbig[0] += 1; continue
            if G(hf, 'fyFcOK') != 1 or X['M'] == 0: continue
            vh = G(hf, 'fyFcYv' if way == 1 else 'fyFcXv'); eh = G(hf, 'fyFcEv'); vx = F12.go_exact(m, X, way, mp.mpf(v))
            if eh == 0: continue
            nh += 1; worst_h = max(worst_h, float(abs(vx - mp.mpf(vh)) / eh))
            if abs(vx - mp.mpf(vh)) > eh: badh.append((it, m, way, vh, mp.nstr(vx, 15), eh))
check('NF3 %d values of random pairs (M, CORR and the forecasts both ways, by every model the pairs allow) worked out by the program in '
      'the harness are within their bounds of mpmath at 50 digits: the largest error is %.3g of its bound (%d sets left out, whose e^b passes '
      'the 1.8E308 of the harness\'s doubles, which the Prime\'s numbers hold)' % (nh, worst_h, nbig[0]),
      not badh and nh > 1000, badh[:4])
r12s = F12.sweep(1500, seed=6402)
check('NF4 in a model of the 12 digits (round64/fcst12_model_v1.py, each step in the program\'s order), %d values of 1,500 random sets of '
      'pairs (2 to 50 pairs, from near 0 to near 1,000,000,000, spread wide or crowded close together) and %d CORRs: each within its bound '
      '(the largest error %s of it), and each text shows the exact value\'s digits, or "?" where no digit is known; %d fits were refused because '
      'the x were too close together for 12 digits' % (r12s['values'], r12s['corr'], mp.nstr(mp.mpf(str(r12s['worst'])), 3), F12.NCL[0]),
      not r12s['bad'] and not r12s['badcorr'] and r12s['values'] > 15000 and r12s['worst'] < 1, (r12s['bad'][:3], r12s['badcorr'][:3]))
# ---- ordinary pairs: what a student sees ----
rng = random.Random(6403)
nq, badq, dq = 0, [], collections.Counter()
for it in range(400):
    n = rng.randint(3, 30); sx = 10 ** rng.uniform(-1, 4); cx = rng.uniform(1, 30) * sx
    xs = [F12.r12(Dc(repr(round(cx + rng.uniform(-sx, sx), 2)))) for _ in range(n)]
    sy = 10 ** rng.uniform(0, 5)
    ys = [F12.r12(Dc(repr(round(abs(sy * (3 + (float(x) - cx) / sx + rng.gauss(0, 0.4))) + 0.01, 2)))) for x in xs]
    for m in (1, 2, 3, 4):
        if not F12.ok_model(xs, ys, m): continue
        Fm = F12.fit12(xs, ys, m)
        for nm, g in (('M', (Fm[0], Fm[4])), ('y', F12.go12(m, Fm, 1, xs[0])), ('x', F12.go12(m, Fm, 2, ys[0]))):
            if not g: continue
            nq += 1
            how = F12.v4(g[0], g[1])
            if abs(g[0]) >= 1: dq[(m, how[0], how[1])] += 1
            if how[0] == '?' or (m == 1 and nm in ('M', 'y') and abs(g[0]) >= 1 and (how[0] != 'd' or how[1] < 2)):
                badq.append((it, m, nm, str(g[0]), str(g[1]), how))
_few = {k_: sum(v_ for (mm, kk, dd), v_ in dq.items() if mm == k_ and kk == 'd' and dd < 2) for k_ in (1, 2, 3, 4)}
_all = {k_: sum(v_ for (mm, kk, dd), v_ in dq.items() if mm == k_) for k_ in (1, 2, 3, 4)}
check('NF5 for %d values of 400 sets of ordinary pairs (3 to 30 pairs with two decimals, spread over a tenth or more of their size), the '
      'model of the 12 digits shows a digit of every value (no "?"), and two decimals or more of every LIN slope and LIN forecast of y of 1 '
      'or more; values of 1 or more shown with fewer than two decimals, because the bound does not decide them: LIN %d of %d, LOG %d of %d, '
      'EXP %d of %d, PWR %d of %d (each ln, rounded to 12 digits, counts in the bound)' % (nq, _few[1], _all[1], _few[2], _all[2], _few[3],
      _all[3], _few[4], _all[4]), not badq and nq > 3000, badq[:4])
# ---- the page through its keys ----
h, res_, err = run_more(1, lambda h: (h.tap(*FROW[1]), h.tap(*FROW[1]), h.answer(CANCEL), h.tap(*FROW[1]), h.answer([1000000000, 920]),
                                      h.tap(*FROW[1]), h.answer([1, 1.23456]), h.tap(*FROW[1]), h.answer([1.5, 920]),
                                      h.press('Down'), h.press('Down'), h.press('Up'), h.tap(*K3), h.answer([8]), h.tap(*K4), h.answer([-0.00001]),
                                      h.tap(*K4), h.answer([3000]), h.tap(*K1), h.answer([6, 3100]), h.tap(*K2)))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyFcDraw')]
A15 = RF6.fit([2, 1.5, 3, 5, 5, 4], [1400, 920, 1100, 2265, 2890, 2200], 1)
check('NF6 the forecasting page through its keys: the first page is the 17BII\'s radio ads, y for x = 7 (3,357.375, the books\' 3,357.38); '
      'a tap chooses pair 2 and a second one types it (Cancel; x of 1,000,000,000 and y of 1.23456 are refused with a sentence each, %d boxes); '
      'x 1.5 then gives %s; Down, Down, Up choose pair 3; x types 8 (%s); y of -0.00001 is refused (five decimals), and y 3,000 gives x %s; '
      'Insert puts (6, 3,100) '
      'after pair 3 and Delete takes it away again; FIN_FCST %s' % (len(mbs), dec4(RF6.y_of(A15, 7)), dec4(RF6.y_of(A15, 8)),
      dec4(RF6.x_of(A15, 3000)), [round(x, 4) for x in G(h, 'FIN_FCST')]),
      'Forecast: y = 3,357.375' in pg[0] and 'for x = 7.00, by LIN: y = B + M x' in pg[0] and '6 pairs (x, y); LIN: y = B + M x' in pg[0]
      and len(mbs) == 3 and 'x must be from ' + MINUS + '999,999,999 to 999,999,999, so nothing was changed.' == mbs[0]
      and mbs[1:] == ['y can have at most four decimals, so nothing was changed.'] * 2
      and has_fc(pg, 'y', RF6.y_of(A15, 7)) and has_fc(pg, 'y', RF6.y_of(A15, 8)) and has_fc(pg, 'x', RF6.x_of(A15, 3000)) and any('7 pairs (x, y); LIN: y = B + M x; rows 1 to 6' in p_ for p_ in pg)
      and G(h, 'fyFcSel') == 4 and len(G(h, 'fyFcX')) == 6 and list(G(h, 'fyFcX')) == [2, 1.5, 3, 5, 5, 4] and G(h, 'fyFcLit') == 2
      and len(G(h, 'FIN_FCST')) == 6 and G(h, 'FIN_FCST')[5] == 3000 and not err, (mbs, [p_[-6:-1] for p_ in pg], err))
h, res_, err = run_more(1, lambda h: (h.tap(*K5), h.choose(0), h.tap(*K5), h.choose(3), h.tap(*K5), h.choose(5), h.tap(*FROW[0]), h.answer([-2, 1400]), h.tap(*K5), h.choose(2), h.tap(*K5), h.choose(4), h.tap(*K5), h.choose(1)))
mi = [c.items for c in h.chooses if c.title == 'Curve-fitting model']
pg = [alltext(p) for p in pages(h, 'fyFcDraw')]
check('NF7 Model lists the four models with their CORR, and the best fit (%s); Cancel changes nothing; EXP gives y %s for 7 minutes; the '
      'best fit is EXP, whose CORR %s is farthest from 0; with x = -2 in pair 1, LOG and PWR cannot be fitted, their items say why (%s), and '
      'choosing LOG shows "No LOG fit" and the reason; PWR the same; LIN fits again' % (mi[0], dec4(RF6.y_of(RF6.fit(*RF6.ADS, 3), 7)),
      dec4(RF6.fit(*RF6.ADS, 3)['r']), mi[3][1:4:2]),
      len(mi) == 6 and mi[0] == ['LIN: B + M x, CORR 0.8995', 'LOG: B + M ln x, CORR 0.8398', 'EXP: B e^(M x), CORR 0.9097',
                                 'PWR: B x^M, CORR 0.8704', 'Best fit: the largest |CORR|']
      and has_fc(pg, 'y', RF6.y_of(RF6.fit(*RF6.ADS, 3), 7)) and any('6 pairs (x, y); EXP: y = B e^(M x)' in p_ for p_ in pg)
      and mi[3][1] == 'LOG: needs every x above 0' and mi[3][3] == 'PWR: needs every x above 0'
      and any('No LOG fit' in p_ and "LOG needs every x above 0, and pair 1's is not." in p_ and 'No LOG fit: no M, B or CORR' in p_ for p_ in pg)
      and any('No PWR fit' in p_ for p_ in pg) and G(h, 'fyFcMd') == 1 and G(h, 'fyFcOK') == 1 and not err, (mi, err))
h, res_, err = run_more(1, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(3), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.choose(6), h.press('Enter'), h.choose(5), h.press('Esc'), h.press('Enter'), h.choose(1), h.answer([1, 2]),
                                      h.press('Enter'), h.choose(6), h.tap(*K5), h.choose(5), h.press('Enter'), h.choose(2), h.tap(*K2),
                                      h.tap(*K1), h.answer([2, 4]), h.tap(*K3), h.answer([3])))
mi = [c.items for c in h.chooses if c.title == 'Forecasting']
pg = [alltext(p) for p in pages(h, 'fyFcDraw')]
mbs = [m.text for m in h.msgboxes]
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NF8 the forecasting menu (%s): Cancel; Examples\' Cancel; the 10bII+\'s five days by the best fit (LIN, %s); Help, whose first page Esc '
      'leaves; "Type the chosen pair"; "Clear all pairs" leaves one pair (0, 0), and the page says that a curve needs two pairs or more; Model\'s '
      'best fit and the menu\'s are refused with a sentence when no model can be fitted (%d boxes), and so is Delete of the last pair; two '
      'pairs (0, 0) and (2, 4) then give y = 6.00 for x = 3' % (mi[0], dec4(RF6.y_of(RF6.fit(*RF6.DRINKS5, 1), 45)), len(mbs)),
      mi[0] == ['Type the chosen pair', 'Best fit: the largest |CORR|', 'Examples', 'Plot: the pairs and the curve', 'Help', 'Clear all pairs']
      and has_fc(pg, 'y', RF6.y_of(RF6.fit(*RF6.DRINKS5, 1), 45)) and any('5 pairs (x, y); LIN: y = B + M x' in p_ for p_ in pg)
      and ht == ['Forecasting help 1/2: Curve fits'] and any('No LIN fit' in p_ and 'A curve needs two pairs or more, and there is one.' in p_ for p_ in pg)
      and mbs == ['No model can be fitted to these pairs, so nothing was changed.'] * 2
      + ['The last pair stays, because the page always holds one; type new values for it instead, so nothing was changed.']
      and 'Forecast: y = 6.00' in pg[-1] and list(G(h, 'fyFcX')) == [0, 2] and not err, (mi, mbs, pg[-1][-6:], err))
h, res_, err = run_more(1, lambda h: [x for k in range(7, 52) for x in (h.tap(*K1), h.answer([k, 100 * k]))])
mbs = [m.text for m in h.msgboxes]
check('NF9 Insert stops at 50 pairs, with a sentence, and nothing changes (%d pairs; %s)' % (len(G(h, 'fyFcX')), mbs[-1:]),
      len(G(h, 'fyFcX')) == 50 and mbs == ['There can be 50 pairs, and there are 50 already, so nothing was changed.'] * 1 and not err, (len(G(h, 'fyFcX')), mbs, err))
# ---- the seven examples ----
exs = []
for k in range(1, 8):
    h, res_, err = run_more(1, lambda h: (h.press('Enter'), h.choose(3), h.choose(k)))
    exs.append((fc_panel(h)[0], err))
want = [('y', RF6.y_of(RF6.fit(*RF6.ADS, 1), 7), '3,357.38'), ('x', RF6.x_of(RF6.fit(*RF6.ADS, 1), 3000), '6.16'),
        ('x', RF6.x_of(RF6.fit(*RF6.HOURS, 1), 48), '28,818.93'), ('x', RF6.x_of(RF6.fit(*RF6.DRINKS3, 4), 800), '39.49'),
        ('y', RF6.y_of(RF6.fit(*RF6.DRINKS3, 4), 43), '1,053.49'), ('y', RF6.y_of(RF6.fit(*RF6.DRINKS5, 1), 45), '1,128.12'),
        ('y', RF6.y_of(RF6.fit(*RF6.SALES5, 1), 6), '22,000.50')]
okx = [e_[0].startswith('Forecast: %s = ' % k_) and digits_ok(e_[0].split(' = ')[1], x_) and book_ok(e_[0].split(' = ')[1], p_)
       and len(e_[0].split(' = ')[1].split('.')[1]) >= 2 for e_, (k_, x_, p_) in zip(exs, want)]
check('NF10 the seven examples through the keys show the books\' answers worked out, each with the exact digits, two decimals or more, and '
      'rounding to the book\'s number: %s (the books print 3,357.38, 6.16, 28,818.93, 39.49, 1,053.49, 1,128.12 and 22,000.50)'
      % [e_[0][10:] for e_ in exs], all(okx) and len(okx) == 7 and not any(e_[1] for e_ in exs), (exs, okx))
# ---- the plot ----
h, res_, err = run_more(1, lambda h: (h.tap(*K6), h.drag([(120, 100), (200, 100), (290, 100)]), h.press('Left'), h.press('Right'),
                                      h.press('Right'), h.tap(*K5), h.tap(*K3), h.tap(*K5), h.tap(*K6)))
pl = [alltext(p) for p in pages(h, 'fyFcPlDraw')]
xs_ = [re.search(r'x = ([\d,.]+) gives y = ([\d,.?E]+)', ' '.join(t)) for t in pl]
okx = all(m_ is None or digits_ok(m_.group(2), RF6.y_of(RF6.fit(*RF6.ADS, 1 if 'LIN:' in ' '.join(t) else 3),
                                                        mp.mpf(m_.group(1).replace(',', '')))) for m_, t in zip(xs_, pl))
check('NF11 Plot draws the pairs and the LIN curve with the forecast in red; a finger moves x (%s), Left and Right step it; each y is the '
      'reference\'s at its x; All draws the four curves (the legend names their colours), EXP changes the model, One draws only its curve, '
      'Back goes back; the pairs\' x stay 1 to 5' % [m_.group(1) for m_ in xs_ if m_],
      len(pl) >= 8 and okx and len(set(m_.group(1) for m_ in xs_ if m_)) >= 4 and 'Magenta: the LIN curve, CORR 0.8995' in pl[0]
      and any('Blue LIN, green LOG, orange EXP, magenta PWR' in t for t in pl) and 'Magenta: the EXP curve, CORR 0.9097' in pl[-1]
      and G(h, 'fyFcMd') == 3 and G(h, 'fyFcLit') == 1 and not err, ([t[-3:-1] for t in pl], err))
h, res_, err = run_more(1, lambda h: (h.press('Enter'), h.choose(5), h.tap(160, 100), h.press('Esc'), h.tap(*K4), h.answer([0]), h.tap(*K5),
                                      h.choose(3), h.tap(*K6), h.press('Esc')))
ht = [alltext(p) for p in pages(h, 'fyPgEnd')]
pl = [alltext(p) for p in pages(h, 'fyFcPlDraw')]
check('NF12 the forecasting help\'s two pages (%s); with y = 0 the plot says why there is no forecast (EXP needs a y above 0 to work out x); '
      'Esc leaves the plot' % [t[0] for t in ht],
      [t[0] for t in ht] == ['Forecasting help 1/2: Curve fits', 'Forecasting help 2/2: The four models']
      and any('No forecast: EXP forecasts x only for a y above 0.' in t for t in pl) and not err, (pl[-1][-4:], err))

# ---------------------------------------------------------------- order size: the book and the 12 digits
hq = fresh()
hq.execute('fyEqDraw()')
qt = alltext(pages(hq, 'fyEqDraw')[-1])
e19 = RF6.eoq(35, 10000, 20, 4.73); c19 = RF6.costs(35, 10000, 20, 4.73, e19)
check('NQ1 the order-size page opens on the 19BII\'s example (page 261): EOQ %s worked out in the orange row (the manual prints 860.21), '
      '%s orders a year, one every %s days, and ordering %s + carrying %s = %s a year, the two equal' % (dec4(e19), dec4(10000 / e19),
      dec4(365 * e19 / 10000), dec4(c19[0]), dec4(c19[1]), dec4(c19[2])),
      'Solved: EOQ = ' + dec4(e19) in qt and dec4(e19) == '860.2079' and book_ok(dec4(e19), '860.21')
      and dec4(10000 / e19) + ' orders a year, one every ' + dec4(365 * e19 / 10000) + ' days' in qt
      and 'A year: ordering ' + dec4(c19[0]) + ' + carrying ' + dec4(c19[1]) + ' = ' + dec4(c19[2]) in qt
      and qt[2:17] == ['FIXCO', '35.00', 'each order', 'SALES', '10,000.00', 'units a year', 'CARY%', '20.00', '% a year', 'PRICE', '4.73',
                       'each unit', 'EOQ', '860.2079', 'units an order'], qt)
qm = F12.sweep_eoq_be(1500, seed=6404)
check('NQ2 in a model of the 12 digits, %d values of 1,500 random order sizes and break-evens (each of the five worked out from the other '
      'four, from 0.01 to near 1,000,000,000): each within its bound (the largest error %s of it), each text the exact value\'s digits'
      % (qm['values'], mp.nstr(mp.mpf(str(qm['worst'])), 3)), not qm['bad'] and qm['values'] > 10000 and qm['worst'] < 1, qm['bad'][:3])
h, res_, err = run_more(2, lambda h: (h.tap(*K1), h.tap(*K5), h.tap(*K4), h.tap(*QROW[3]), h.tap(*QROW[4]), h.answer([1000]), h.tap(*K2),
                                      h.tap(*QROW[0]), h.answer(CANCEL), h.tap(*QROW[0]), h.answer([0]), h.tap(*QROW[2]), h.answer([1000.5]),
                                      h.tap(*QROW[0]), h.answer([35.00001]), h.tap(*QROW[3]), h.answer([1000000000]), h.tap(*K3), h.tap(*K5)))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyEqDraw')]
fx1 = RF6.eoq(35, 10000, 20, 4.73) ** 2 * mp.mpf('0.2') * mp.mpf('4.73') / (2 * 10000)
pr4 = 2 * 35 * 10000 / (mp.mpf(1000) ** 2 * mp.mpf('0.2'))
check('NQ3 the order-size page through its keys: FIXCO\'s key works FIXCO out from the other four (%s, the 35 it was: the equation turned '
      'around); EOQ\'s key works EOQ out again, and PRICE\'s works PRICE out; a tap on the orange row is refused (it is worked out), EOQ 1,000 '
      'typed gives PRICE %s; SALES\' key; FIXCO of 0, CARY%% of 1,000.5, FIXCO of 35.00001 and PRICE of 1,000,000,000 are refused (%d boxes); '
      'CARY%%\'s key, then EOQ\'s; FIN_EOQ %s' % (dec4(fx1), dec4(pr4), len(mbs), [round(x, 4) for x in G(h, 'FIN_EOQ')]),
      any('Solved: FIXCO = 35.00' in p_ for p_ in pg) and any('Solved: PRICE = ' + dec4(pr4) in p_ for p_ in pg)
      and len(mbs) == 5 and mbs[0].startswith('PRICE is worked out from the other four (the orange row), so it is not typed, and nothing was changed.')
      and mbs[1] == 'FIXCO must be from 0.01 to 999,999,999, so nothing was changed.' and mbs[2] == 'CARY% must be from 0.01 to 1,000, so nothing was changed.'
      and mbs[3] == 'FIXCO can have at most four decimals, so nothing was changed.' and mbs[4].startswith('PRICE must be from 0.01 to 999,999,999')
      and G(h, 'fyEqLit') == 5 and len(G(h, 'FIN_EOQ')) == 5 and not err, (mbs, [p_[-7:-4] for p_ in pg], err))
h, res_, err = run_more(2, lambda h: (h.tap(*K6), h.drag([(120, 100), (180, 100), (250, 100)]), h.press('Left'), h.press('Right'), h.press('Right'),
                                      h.tap(*K5), h.press('Right'), h.press('Left'), h.press('Left'), h.tap(*K6), h.tap(*K6)))
pq = [alltext(p) for p in pages(h, 'fyEqPlDraw')]
ps = [alltext(p) for p in pages(h, 'fyEqStDraw')]
qs = [re.search(r'Order ([\d,.]+): ([\d,.]+) \+ ([\d,.]+) = ([\d,.]+)', ' '.join(t)) for t in pq]
okq = all(m_ is None or m_.group(1) == '860.2079' or all(digits_ok(m_.group(k + 2), RF6.costs(35, 10000, 20, 4.73,
          mp.mpf(m_.group(1).replace(',', '')))[k]) for k in range(3)) for m_ in qs)
sts = [re.search(r'Orders of ([\d,.]+): ([\d,.]+) a year, one every ([\d,.]+) days', ' '.join(t)) for t in ps]
oks = all(m_ and digits_ok(m_.group(2), 10000 / mp.mpf(m_.group(1).replace(',', ''))) and digits_ok(m_.group(3), 365 * mp.mpf(m_.group(1).replace(',', '')) / 10000)
          for m_ in sts)
check('NQ4 Plot draws the two costs and their total against the order size, the EOQ in green ("EOQ 860.2079 (green): %s a year, the least"); a '
      'finger tries other sizes (%s), each with its costs as the reference gives them, and how much more they cost; Left and Right step; '
      'Stock draws the stock over a year for the size tried (%s), and Left and Right change it; Back, Back' % (dec4(c19[2]),
      [m_.group(1) for m_ in qs if m_], [m_.group(0)[:40] for m_ in sts]),
      len(pq) >= 6 and okq and len(set(re.search(r'Order ([\d,.]+):', ' '.join(t)).group(1) for t in pq)) >= 4 and 'EOQ 860.2079 (green): ' + dec4(c19[2]) + ' a year, the least' in pq[0]
      and any(' more' in ' '.join(t) for t in pq[1:]) and len(ps) == 4 and oks and len(set(m_.group(1) for m_ in sts)) >= 2
      and any(t_.startswith('Green: the average stock, half an order: ') for t_ in ps[0]) and not err, ([t[-3:-1] for t in pq], err))
h, res_, err = run_more(2, lambda h: (h.press('Enter'), h.choose(0), h.tap(*K3), h.tap(*QROW[4]), h.answer([5]), h.press('Enter'), h.choose(3),
                                      h.press('Esc'), h.press('Enter'), h.choose(1), h.press('Enter'), h.choose(4), h.tap(160, 100),
                                      h.tap(160, 100), h.tap(*QROW[0]), h.answer([999999999]), h.tap(*QROW[1]), h.answer([999999999]),
                                      h.tap(*QROW[2]), h.answer([0.01]), h.tap(*QROW[3]), h.answer([0.01]), h.tap(*K6), h.press('Enter'), h.choose(3)))
mi = [c.items for c in h.chooses if c.title == 'Order size (EOQ)']
ps = [alltext(p) for p in pages(h, 'fyEqStDraw')]
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
mbs = [m.text for m in h.msgboxes]
check('NQ5 the order-size menu (%s): Cancel; with CARY%% worked out and EOQ 5, Stock draws more than 120 orders a year as a band; the '
      'example puts the 19BII\'s back; Help\'s two pages (%s); FIXCO and SALES of 999,999,999 and CARY%% and PRICE of 0.01 give an EOQ of '
      'over 1,000,000,000,000, so Plot and the menu\'s Stock are refused with a sentence (%d boxes)' % (mi[0], ht, len(mbs)),
      mi[0] == ["Example: the 19BII's, p. 261", 'Plot: the costs a year', 'Stock over a year (plot)', 'Help']
      and any('More than 120 orders a year: the blue band' in t for t in ps) and ht == ['Order size help 1/2: The EOQ', 'Order size help 2/2: The page and its plots']
      and mbs == ['The plots draw values below 100,000,000,000, and these are larger, so no plot was drawn.'] * 2
      and not err, (mi, ht, mbs, err))

# ---------------------------------------------------------------- break-even
hb = fresh()
hb.execute('fyBeDraw()')
bt = alltext(pages(hb, 'fyBeDraw')[-1])
check('NE1 the break-even page opens on the 10bII+\'s item at 300 (page 110): UNITS 3,200.00 worked out (the guide prints 3,200.00), the '
      'break-even point FIXED / (PRICE - COST) = 3,000.00 units, each unit earning 50.00, revenue 960,000.00',
      'Solved: UNITS = 3,200.00' in bt and 'Break-even: FIXED / (PRICE - COST) = 3,000.00 units' in bt
      and 'Each unit earns (PRICE - COST) = 50.00 toward FIXED.' in bt and 'Revenue (UNITS × PRICE) is 960,000.00.' in bt
      and bt[2:17] == ['UNITS', '3,200.00', 'sold', 'PRICE', '300.00', 'of each unit', 'COST', '250.00', 'to make each one', 'FIXED',
                       '150,000.00', 'to develop and sell', 'PROFIT', '10,000.00', 'after every cost'], bt)
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(1), h.choose(2), h.tap(*K5), h.tap(*K2), h.tap(*K3), h.tap(*K1),
                                      h.tap(*QROW[0]), h.tap(*QROW[2]), h.answer([45]), h.tap(*K6), h.tap(*K2), h.tap(*QROW[0]), h.answer([0]),
                                      h.tap(*K4), h.tap(*QROW[4]), h.answer([-1000000000]), h.tap(*QROW[4]), h.answer([10.12345]),
                                      h.tap(*QROW[4]), h.answer([5000])))
mbs = [m.text for m in h.msgboxes]
pg = [alltext(p) for p in pages(h, 'fyBeDraw')]
check('NE2 the break-even page through its keys: the example menu\'s water filters give FIXED 220,000.00 (the guide prints 220,000.00); '
      'PROFIT\'s, PRICE\'s and COST\'s keys work each out from the other four (the same values back); UNITS\' key; a tap on the orange row is '
      'refused; COST 45 makes PRICE equal COST, so no UNITS can be worked out ("?", and why), and the chart is refused; PRICE\'s key, then '
      'UNITS 0: no PRICE; PROFIT below -999,999,999 and with five decimals are refused (%d boxes); FIXED worked out below 0 (PROFIT 5,000) '
      'is shown in red with why' % len(mbs),
      any('Solved: FIXED = 220,000.00' in p_ for p_ in pg) and any('Solved: PROFIT = 0.00' in p_ for p_ in pg)
      and any('Solved: PRICE = 45.00' in p_ for p_ in pg) and any('Solved: COST = 23.00' in p_ for p_ in pg)
      and any('Solved: UNITS = 10,000.00' in p_ for p_ in pg) and any('Solved: PRICE = 67.00' in p_ for p_ in pg)
      and any('No UNITS can be worked out' in p_ and 'PRICE equals COST, so a unit earns nothing toward FIXED.' in p_ and '?' in p_ for p_ in pg)
      and any('No PRICE can be worked out' in p_ and 'UNITS is 0, so no PRICE changes the profit.' in p_ for p_ in pg)
      and any('Then FIXED is below 0, which cannot be: no business has it.' in p_ for p_ in pg)
      and len(mbs) == 4 and mbs[0].startswith('UNITS is worked out from the other four')
      and mbs[1] == 'The chart needs every value, and UNITS could not be worked out, so no chart was drawn.'
      and mbs[2].startswith('PROFIT must be from ' + MINUS + '999,999,999') and mbs[3] == 'PROFIT can have at most four decimals, so nothing was changed.'
      and G(h, 'fyBeLit') == 4 and G(h, 'fyBeOK') == 2 and not err, (mbs, [p_[-6:-3] for p_ in pg], err))
h, res_, err = run_more(3, lambda h: (h.tap(*K6), h.drag([(300, 100), (200, 100), (70, 100)]), h.press('Left'), h.press('Right'), h.press('Right'),
                                      h.tap(*K6)))
ch = [alltext(p) for p in pages(h, 'fyBeChDraw')]
us = [re.search(r'([\d,.]+) units \(red\): a (profit|loss) of ([\d,.]+)', ' '.join(t)) for t in ch]
okb = all(m_ and digits_ok(m_.group(3), abs(mp.mpf(m_.group(1).replace(',', '')) * 50 - 150000)) and (m_.group(2) == 'loss') ==
          (mp.mpf(m_.group(1).replace(',', '')) < 3000) for m_ in us)
pgb = [alltext(p) for p in pages(h, 'fyBeDraw')]
check('NE3 Chart draws revenue and cost against the units, the break-even point in green ("Break-even at 3,000.00 units (green): revenue = '
      'cost"); a finger moves UNITS (%s), each with its profit or loss as the reference gives it; Left and Right step; PROFIT is then the orange '
      'row, worked out (%s)' % ([m_.group(1) for m_ in us if m_], pgb[-1][pgb[-1].index('PROFIT') + 1]),
      len(ch) >= 6 and okb and len(set(m_.group(1) for m_ in us)) >= 4 and 'Break-even at 3,000.00 units (green): revenue = cost' in ch[0]
      and '3,200.00 units (red): a profit of 10,000.00' in ch[0] and any('a loss of' in ' '.join(t) for t in ch)
      and G(h, 'fyBeLit') == 5 and not err, ([t[-3:-1] for t in ch], err))
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(0), h.press('Enter'), h.choose(1), h.choose(0), h.press('Enter'), h.choose(3),
                                      h.tap(160, 100), h.tap(160, 100), h.tap(*K5), h.tap(*QROW[0]), h.answer([999999999]), h.tap(*K6),
                                      h.press('Enter'), h.choose(2)))
mi = [c.items for c in h.chooses if c.title == 'Break-even']
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
mbs = [m.text for m in h.msgboxes]
check('NE4 the break-even menu (%s): Cancel; the examples\' Cancel; Help\'s two pages (%s); with PROFIT worked out, 999,999,999 UNITS would '
      'need a chart of revenue over 100,000,000,000, so Chart and the menu\'s chart are refused with a sentence (%d boxes)' % (mi[0], ht, len(mbs)),
      mi[0] == ['Examples', 'Chart: revenue and cost', 'Help'] and ht == ['Break-even help 1/2: Profit and loss', 'Break-even help 2/2: The page and its chart']
      and mbs == ['The chart draws values below 100,000,000,000, and these are larger, so no chart was drawn.'] * 2 and not err, (mi, ht, mbs, err))

# ---------------------------------------------------------------- the three pages at their widest, for part D
hw6 = fresh()
W9 = 999999999
for xs, ys, m, lit, v in [([-W9, W9, -99999999.9999, 1.2345], [W9, -W9, 0.0001, -12345678.1234], 1, 1, -W9),
                          ([0.0001, W9, 50, 7], [0.0001, W9, 3, 9], 4, 2, W9), ([1, 2], [W9, 0.0001], 3, 1, W9),
                          ([1, 2, 3], [5, 5, 5], 1, 2, 5), ([100000000, 100000000.001], [1, 2], 2, 1, 3)] + \
                         [([k + 0.1234 for k in range(1, 51)], [W9 - k for k in range(50)], 1, 1, -W9)]:
    setg(hw6, 'fyFcX', [float(x) for x in xs]); setg(hw6, 'fyFcY', [float(y) for y in ys])
    hw6.execute('fyFcExSet(fyFcX, fyFcY, %d, %d, %r)' % (m, lit, float(v)))
    setg(hw6, 'fyFcSel', float(len(xs))); hw6.execute('fyFcDraw()')
    hw6.execute('fyFcPlSet()'); setg(hw6, 'fyFcAOn', 1.0); hw6.execute('fyFcPlDraw()'); setg(hw6, 'fyFcAOn', 0.0); hw6.execute('fyFcPlDraw()')
for V, lit in [([999999999, 999999999, 1000, 999999999, 0], 5), ([0.01, 0.01, 0.01, 999999999, 999999999], 1), ([999999999, 0.01, 1000, 0.01, 1], 4),
               ([35, 10000, 20, 4.73, 860], 3), ([0.01, 999999999, 0.01, 0.01, 0.01], 2)]:
    setg(hw6, 'fyEqV', [float(x) for x in V]); setg(hw6, 'fyEqLit', float(lit)); hw6.execute('fyEqCalc()'); hw6.execute('fyEqDraw()')
for V, lit in [([999999999, 999999999, 0, 999999999, -999999999], 5), ([999999999, 999999999, 999999999, 0, 999999999], 1),
               ([0.0001, 999999999, 0, 999999999, -999999999], 3), ([123456789.1234, 0.0001, 999999999, 0, 0], 4)]:
    setg(hw6, 'fyBeV', [float(x) for x in V]); setg(hw6, 'fyBeLit', float(lit)); hw6.execute('fyBeCalc()'); hw6.execute('fyBeDraw()')
for V in [[99999999, 999999999, 999, 9999, 99999], [1, 0.0001, 0.0001, 99999999, -99999999], [9999, 9999.9999, 0.0001, 99999999, 0]]:
    setg(hw6, 'fyBeV', [float(x) for x in V]); setg(hw6, 'fyBeLit', 5.0); hw6.execute('fyBeCalc()')
    if hw6.execute('fyBeChSet()') == 1: hw6.execute('fyBeChDraw()')
for V, q in [([999999, 99999, 0.01, 0.01, 0], 1), ([0.01, 999999999, 1000, 999999999, 0], 0.0001), ([35, 10000, 20, 4.73, 0], 2580.6)]:
    setg(hw6, 'fyEqV', [float(x) for x in V]); setg(hw6, 'fyEqLit', 5.0); hw6.execute('fyEqCalc()')
    if hw6.execute('fyEqPlOK()') == 1:
        setg(hw6, 'fyCvR', [0.0, 3 * G(hw6, 'fyEqV')[4], 0.0, 2 * hw6.execute('fyEqCost(fyEqV(5))')[2]])
        setg(hw6, 'fyEqQ', float(q)); hw6.execute('fyEqPlDraw()'); hw6.execute('fyEqStDraw()')
wide6 = [t for p in hw6.pages for t in alltext(p)]
check('NW7 the three new pages and their plots at their widest numbers were drawn (pairs of -999,999,999 and 999,999,999, 50 pairs, a '
      'flat curve, x 0.001 apart near 100,000,000; every value of the order-size and break-even pages at its ends): %d texts' % len(wide6),
      len(wide6) > 400 and MINUS + '999,999,999.00' in wide6, wide6[-5:])
hm6 = fresh()
for r_, v_ in [(1, [1000000000, 1]), (1, [1, 1.00001])]:
    hm6.answer(v_); hm6.execute('fyFcEdit()')
for r_, v_ in [(1, 1000000000), (2, 0.123456)]:
    hm6.answer([v_]); hm6.execute('fyFcTyp(%d)' % r_)
hm6.execute('fyFcExSet({0}, {0}, 1, 1, 0)'); hm6.execute('fyFcBest()'); hm6.execute('fyFcDel()')
hm6.execute('fyEqType(5)')
for r_, v_ in [(3, 1000.0001), (1, 0.001), (4, 1000000000), (2, 1.00001)]:
    hm6.answer([v_]); hm6.execute('fyEqType(%d)' % r_)
hm6.execute('fyBeType(1)')
for r_, v_ in [(5, -1000000000), (2, 1000000000), (3, -1), (4, 0.00001)]:
    hm6.answer([v_]); hm6.execute('fyBeType(%d)' % r_)
wide_boxes += [m.text for m in hm6.msgboxes]
check('NW8 the three new pages\' widest message boxes were shown (%d)' % len(hm6.msgboxes), len(hm6.msgboxes) == 16, [m.text for m in hm6.msgboxes])

# ---------------------------------------------------------------- FinanceLab's menu, its help and what it returns
h, res_, err = run_page(8, lambda h: (h.choose(0), h.choose(8), h.choose(2), h.press('Esc'), h.choose(8), h.choose(3), h.press('Esc'),
                                      h.choose(8), h.choose(4), h.press('Esc'), h.choose(8), h.choose(5), h.press('Esc'), h.choose(8),
                                      h.choose(6), h.press('Esc'), h.choose(8), h.choose(1), h.press('Esc'),
                                      h.choose(8), h.choose(7), h.choose(1), h.press('Esc'), h.choose(8), h.choose(7), h.choose(2), h.press('Esc'),
                                      h.choose(8), h.choose(7), h.choose(3), h.press('Esc'), h.choose(8), h.choose(7), h.choose(0),
                                      h.choose(7), h.choose(0), h.choose(0)))
ht = [alltext(p)[0] for p in pages(h, 'fyPgEnd')]
check('NM1 FinanceLab\'s menu lists the six pages, the three new ones (item 7) and Help, eight items, all in sight, and its title says that '
      'Cancel or Esc quits (%s); Help asks which page\'s help, and its item 7 which of the three new pages\' (Cancel; Bonds, Cash flows, '
      'Amortization, Interest rates, Depreciation, Classic 12C, Forecasting, Order size, Break-even: each one\'s first page); item 7\'s '
      'Cancel; Cancel returns "%s"' % (h.chooses[0].items, res_),
      h.chooses[0].title == 'FinanceLab: Cancel or Esc quits'
      and h.chooses[0].items == ['Classic 12C (money over time)', 'Bonds: price and yield', 'Cash flows: NPV and IRR%', 'Amortization of a loan',
                                 'Interest rates: NOM% and EFF%', 'Depreciation: DB, SOYD, SL', 'Forecast, EOQ, break-even', 'Help']
      and h.chooses[1].title == 'Help' and h.chooses[1].items == ['Classic 12C', 'Bonds', 'Cash flows', 'Amortization', 'Interest rates',
                                                                  'Depreciation', 'Forecast, EOQ, break-even']
      and [c.items for c in h.chooses if c.title == 'Forecast, EOQ, break-even'][0] == ['Forecasting: curve fits', 'Order size: EOQ',
                                                                                        'Break-even: units and profit']
      and [c.items for c in h.chooses if c.title == 'Help' and len(c.items) == 3][0] == ['Forecasting', 'Order size (EOQ)', 'Break-even']
      and ht == ['Bonds help 1/3: What a bond is', 'Cash flows help 1/3: Flows and times', 'Amortization help 1/2: Where it goes',
                 'Interest rates help 1/2: Nominal, effective', 'Depreciation help 1/2: Three methods',
                 'FinanceLab help 1/6: Five registers', 'Forecasting help 1/2: Curve fits', 'Order size help 1/2: The EOQ',
                 'Break-even help 1/2: Profit and loss'] and res_ == 'FinanceLab: no answer worked out; see the nine FIN_ lists in Home'
      and not err, ([c.items for c in h.chooses[:2]], ht, res_, err))
h, res_, err = run_page(2, lambda h: (h.press('Esc'), h.choose(3), h.tap(*K4), h.press('Esc'), h.choose(2), h.tap(*K5), h.answer([110])))
y110 = dec4(BR.yld_from(D_(2004, 4, 28), D_(2018, 6, 4), 6.75, 110))
check('NM2 the last answer of any page is the one the program returns: "%s"; FIN_BOND and FIN_CFLO stay in Home' % res_,
      res_ == 'FinanceLab: last answer, YLD% ' + y110 + '; see the nine FIN_ lists in Home'
      and len(G(h, 'FIN_CFLO')) == 5 and len(G(h, 'FIN_BOND')) == 4 and not err, (res_, err))
rets_ = []
for sub, sc in [(1, lambda h: (h.tap(*K3), h.answer([8]))), (2, lambda h: (h.tap(*K1),)), (3, lambda h: (h.tap(*K5),))]:
    h, res_, err = run_more(sub, sc)
    rets_.append((res_, list(G(h, ['FIN_FCST', 'FIN_EOQ', 'FIN_BKEV'][sub - 1])), err))
check('NM3 the three new pages\' last answers are what the program returns (%s), and FIN_FCST {model, M, B, CORR, x, y}, FIN_EOQ {FIXCO, '
      'SALES, CARY%%, PRICE, EOQ} and FIN_BKEV {UNITS, PRICE, COST, FIXED, PROFIT} stay in Home' % [r_[0][24:44] for r_ in rets_],
      rets_[0][0] == 'FinanceLab: last answer, LIN y 3,783.25; see the nine FIN_ lists in Home'
      and rets_[1][0] == 'FinanceLab: last answer, FIXCO 35.00; see the nine FIN_ lists in Home'
      and rets_[2][0] == 'FinanceLab: last answer, PROFIT 10,000.00; see the nine FIN_ lists in Home'
      and rets_[0][1][0] == 1 and rets_[0][1][4] == 8 and abs(rets_[0][1][5] - 3783.25) < 1e-9 and abs(rets_[0][1][1] - 425.875) < 1e-9 and abs(rets_[0][1][2] - 376.25) < 1e-9
      and abs(rets_[1][1][0] - 35) < 1e-9 and rets_[1][1][1:4] == [10000, 20, 4.73] and rets_[2][1] == [3200, 300, 250, 150000, 10000]
      and not any(r_[2] for r_ in rets_), rets_)
