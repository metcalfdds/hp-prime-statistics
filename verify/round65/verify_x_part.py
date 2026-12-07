# ================================================================ X. the faults of Codex's review of pull request #87
print('=== X. the three faults that Codex\'s review of pull request #87 found in beta ver06, mended in beta ver07')
import tempfile  # noqa: E402
_t6 = tempfile.NamedTemporaryFile('w', suffix='_FinanceLab_beta_ver06.txt', delete=False, encoding='utf-8')
_t6.write(_v6); _t6.close()


def fresh6(seed=1):
    """beta ver06 as merged (b9a46ff), in the harness, started as fresh() starts beta ver07"""
    h = Harness(_t6.name, idle_key=4, home_minus=True, seed=seed)
    h.max_screens = 100000
    h.execute('fyInit()')
    return h


# ---------------------------------------------------------------- 1. a forecast below 2E-478, and a B beyond the range
X2 = mp.mpf(2) ** -1600                     # Codex's example: EXP through (0, 1) and (1, 0.5) at x = 1,600 gives y = 2^-1600
SET2 = 'fyFcExSet({0, 1}, {1, 0.5}, 3, 1, 1600)'
h6 = fresh6(); h6.execute(SET2); h6.execute('fyFcVals()')
f6 = (G(h6, 'fyFcOK'), G(h6, 'fyFcYv'), G(h6, 'fyFcEv'), list(G(h6, 'FIN_FCST')))
h7 = fresh(); h7.execute(SET2); why7 = G(h7, 'fyFcWhy'); ok7 = G(h7, 'fyFcOK'); h7.execute('fyFcVals()'); h7.execute('fyFcDraw()')
p7 = alltext(pages(h7, 'fyFcDraw')[-1])
h7.execute('fyFcPlSet()'); h7.execute('fyFcPlDraw()')
q7 = alltext(pages(h7, 'fyFcPlDraw')[-1])
WHY = 'That y is below 2E-478, too small to show.'
check('X1 Codex\'s first example (EXP through (0, 1) and (1, 0.5), x = 1,600, where y is %s): beta ver06 gave y = %s with a bound of %s '
      'and FIN_FCST %s; beta ver07 refuses it in a sentence on the page ("No forecast", "%s") and on the plot, and FIN_FCST holds the '
      'model, M, B and CORR without x and y (%s)' % (mp.nstr(X2, 6), f6[1], f6[2], [round(float(v), 6) for v in f6[3]], WHY,
                                                    [round(float(v), 6) for v in G(h7, 'FIN_FCST')]),
      f6[0] == 1 and f6[1] == 0 and f6[2] == 0 and len(f6[3]) == 6 and f6[3][5] == 0
      and ok7 == 2 and why7 == WHY
      and 'No forecast' in p7 and WHY in p7 and ('No forecast: ' + WHY) in q7 and len(G(h7, 'FIN_FCST')) == 4
      and abs(G(h7, 'FIN_FCST')[1] + float(mp.log(2))) < 1e-9, (f6, p7[-8:], q7[-4:], G(h7, 'FIN_FCST')))
xs_ = []
for set_, why_ in [('fyFcExSet({0, 1}, {1, 2}, 3, 1, 1600)', 'That y is above 5E477, too large to show.'),
                   ('fyFcExSet({1, 10}, {0, 1}, 2, 2, -500)', 'That x is below 2E-478, too small to show.'),
                   ('fyFcExSet({1, 10}, {0, 1}, 2, 2, 500)', 'That x is above 5E477, too large to show.'),
                   ('fyFcExSet({1, 1.0001}, {1, 0.0001}, 4, 1, 2)', 'That y is below 2E-478, too small to show.'),
                   ('fyFcExSet({1, 999999999}, {1, 1.0001}, 4, 2, 2)', 'That x is above 5E477, too large to show.'),
                   ('fyFcExSet({1, 999999999}, {1, 1.0001}, 4, 2, 0.5)', 'That x is below 2E-478, too small to show.')]:
    hx = fresh(); hx.execute(set_); hx.execute('fyFcDraw()')
    xs_.append((set_[10:-1], G(hx, 'fyFcOK'), G(hx, 'fyFcWhy'), why_))
check('X2 the other ends, y from x and x from y, by EXP, LOG and PWR, with values a student can type: each forecast beyond 2E-478 or '
      '5E477 is refused with its sentence '
      '(%s)' % [(x_[0], x_[2]) for x_ in xs_], all(x_[1] == 2 and x_[2] == x_[3] for x_ in xs_), xs_)
e_ = F12.edges()
check('X3 in the model of the 12 digits (round65/fcst12_model_v2.py, edges()), forecasts on both sides of e^(' + MINUS + '1,100) and e^(1,100) '
      'by EXP, LOG and PWR: %d shown, each with the exact value\'s digits and a bound of %s or more, far above 1E-499, the least the Prime '
      'holds; %d refused beyond the ends; %d faults (the harness, whose numbers stop near 1E-308, cannot show the values between)'
      % (e_['shown'], e_['least_bound'], e_['refused'], len(e_['bad'])),
      not e_['bad'] and e_['shown'] >= 10 and e_['refused'] >= 8 and e_['least_bound'] > Dc('1E-489'), e_['bad'])
SETB = 'fyFcExSet({1000000, 1000001}, {1, 2}, 3, 1, 1000000.5)'
h6 = fresh6(); h6.execute(SETB); h6.execute('fyFcVals()')
h7 = fresh(); h7.execute(SETB); h7.execute('fyFcVals()'); h7.execute('fyFcDraw()')
fit7 = [t_ for t_ in alltext(pages(h7, 'fyFcDraw')[-1]) if t_.startswith('M = ')]
mB = re.search(r'B = (e\^\([^)]*\))', fit7[0]) if fit7 else None
fc7 = list(G(h7, 'FIN_FCST'))
check('X4 a B of EXP beyond the range (pairs (1,000,000, 1) and (1,000,001, 2): B = e^(%s)): beta ver06 put B = %s into FIN_FCST; beta ver07 '
      'puts in the text the page shows, "%s", and the forecast at x = 1,000,000.5 (%s) is worked out as before'
      % (mp.nstr(-1000000 * mp.log(2), 12), list(G(h6, 'FIN_FCST'))[2], mB.group(1) if mB else '?', fc7[-1] if len(fc7) == 6 else '?'),
      list(G(h6, 'FIN_FCST'))[2] == 0 and mB is not None and fc7[2] == mB.group(1) and isinstance(fc7[2], str)
      and re.fullmatch('e\\^\\(' + MINUS + r'([\d,]+\.?\d*)\)', fc7[2]) is not None
      and digits_ok(fc7[2][4:-1], 1000000 * mp.log(2)) and len(fc7) == 6 and abs(fc7[5] - 2 ** 0.5) < 1e-6, (fit7, fc7))

# ---------------------------------------------------------------- 2. FIN_BKEV when no value can be worked out
h6 = fresh6(); h6.execute('fyBeCalc()')
setg(h6, 'fyBeV', [3200.0, 300.0, 300.0, 150000.0, 10000.0]); h6.execute('fyBeCalc()'); h6.execute('fyBeVals()')
b6 = (G(h6, 'fyBeOK'), list(G(h6, 'FIN_BKEV')))
h, res_, err = run_more(3, lambda h: (h.tap(*QROW[2]), h.answer([300])))
pgx = [alltext(p) for p in pages(h, 'fyBeDraw')]
bk7 = list(G(h, 'FIN_BKEV'))
h2, res2_, err2 = run_more(3, lambda h: (h.tap(*QROW[2]), h.answer([300]), h.tap(*QROW[2]), h.answer([250])))
check('X5 Codex\'s second example (UNITS worked out, 3,200, then COST typed as 300): beta ver06 left FIN_BKEV %s, whose numbers do not fit '
      'together; in beta ver07, through the keys, the page says that no UNITS can be worked out and FIN_BKEV is %s when the program ends; '
      'COST typed back as 250 works UNITS out again, and FIN_BKEV is %s' % (b6[1], bk7, list(G(h2, 'FIN_BKEV'))),
      b6[0] == 0 and b6[1] == [3200, 300, 300, 150000, 10000] and bk7 == [] and G(h, 'fyBeOK') == 0
      and any('No UNITS can be worked out' in p_ for p_ in pgx) and list(G(h2, 'FIN_BKEV')) == [3200, 300, 250, 150000, 10000]
      and not err and not err2, (b6, bk7, err, err2))

# ---------------------------------------------------------------- 3. the chart with FIXED below 0
V3 = [100.0, 1.0, 0.9999, 0.0, 10000.0]
h6 = fresh6(); setg(h6, 'fyBeV', list(V3)); setg(h6, 'fyBeLit', 4.0); h6.execute('fyBeCalc()')
ok6 = h6.execute('fyBeChSet()')
h6.execute('fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176)')      # the chart's geometry, as fyBeChDraw sets it first
_d6 = G(h6, 'fyBeV')[1] - G(h6, 'fyBeV')[2]; _e6 = G(h6, 'fyBeV')[3] / _d6
_y6 = h6.execute('ROUND(fyGy(%r), 0)' % (G(h6, 'fyBeV')[1] * _e6))
_x6 = h6.execute('ROUND(fyGx(%r), 0)' % _e6)
dashes6 = int(abs(176 - _y6) / 6) + 1
h, res_, err = run_more(3, lambda h: (h.tap(*K4), h.tap(*QROW[0]), h.answer([100]), h.tap(*QROW[1]), h.answer([1]),
                                      h.tap(*QROW[2]), h.answer([0.9999]), h.tap(*K6), h.press('Enter'), h.choose(2)))
mbs = [m.text for m in h.msgboxes]
pgx = [alltext(p) for p in pages(h, 'fyBeDraw')]
BOX3 = 'The chart needs values that a business can have, and FIXED came out below 0, so no chart was drawn.'
check('X6 Codex\'s third example (UNITS 100, PRICE 1, COST 0.9999, PROFIT 10,000; FIXED worked out): beta ver06 gave FIXED %s and drew the '
      'chart (fyBeChSet %s), with the break-even point at %s units, at the pixel (%s, %s), so its dashed line was %s dashes long; in beta '
      'ver07, through the keys, the page shows FIXED in red with why, and Chart and the menu\'s chart are refused with a sentence (%d boxes), '
      'and no chart is drawn' % (num_t(G(h6, 'fyBeV')[3]), ok6, num_t(_e6), _x6, _y6, '{:,}'.format(dashes6), len(mbs)),
      ok6 == 1 and abs(G(h6, 'fyBeV')[3] + 9999.99) < 1e-6 and dashes6 > 10000000 and G(h, 'fyBeOK') == 2
      and any('Solved: FIXED = ' + MINUS + '9,999.99' in p_ and 'Then FIXED is below 0, which cannot be: no business has it.' in p_ for p_ in pgx)
      and mbs == [BOX3] * 2 and not pages(h, 'fyBeChDraw') and not err, (mbs, err, [p_[-5:] for p_ in pgx]))
hb = fresh()
for V, lit in [([0.0, 300.0, 250.0, 0.0, -1000.0], 1), ([100.0, 0.0, 0.0, 0.0, -1000.0], 2), ([100.0, 1.0, 0.0, 1000.0, 0.0], 3),
               ([999999999.9999, 0.0001, 999999999.9999, 0.0, 999999999.9999], 4)]:
    setg(hb, 'fyBeV', V); setg(hb, 'fyBeLit', float(lit)); hb.execute('fyBeCalc()')
    hb.execute('fyBeChSet()')
bxs = [m.text for m in hb.msgboxes]
wide_boxes += bxs
check('X7 the new refusal for each of UNITS, PRICE, COST and FIXED worked out below 0 (%d boxes; part D measures them with the rest)' % len(bxs),
      bxs == ['The chart needs values that a business can have, and %s came out below 0, so no chart was drawn.' % n_
              for n_ in ['UNITS', 'PRICE', 'COST', 'FIXED']], bxs)
# the break-even point inside the chart whenever the chart is drawn
rngx = random.Random(6507)
hb = fresh(); inside, drawn, outside = 0, 0, []
for k in range(3000):
    V = [round(10 ** rngx.uniform(-4, 9), 4) for _ in range(4)] + [round(rngx.choice([-1, 1]) * 10 ** rngx.uniform(-4, 9), 4)]
    V = [min(v_, 999999999.9999) if j_ < 4 else max(-999999999.9999, min(v_, 999999999.9999)) for j_, v_ in enumerate(V)]
    lit = rngx.randint(1, 5)
    setg(hb, 'fyBeV', [float(v_) for v_ in V]); setg(hb, 'fyBeLit', float(lit)); hb.execute('fyBeCalc()')
    if G(hb, 'fyBeOK') != 1 or hb.execute('fyBeChSet()') != 1: continue
    drawn += 1
    hb.execute('fyGridP(fyCvR(1), fyCvR(2), fyCvR(3), fyCvR(4), 32, 176)')
    bv_ = G(hb, 'fyBeV'); d_ = bv_[1] - bv_[2]
    if d_ <= 0: continue
    e_x = bv_[3] / d_
    px_, py_ = hb.execute('ROUND(fyGx(%r), 0)' % e_x), hb.execute('ROUND(fyGy(%r), 0)' % (bv_[1] * e_x))
    if hb.execute('fyGeo(1)') <= px_ <= 312 and 32 <= py_ <= 176: inside += 1
    else: outside.append((V, lit, px_, py_))
check('X8 for 3,000 random break-even pages (each value from 0.0001 to 999,999,999.9999, PROFIT of either sign, each of the five worked '
      'out), every chart that is drawn (%d) has its break-even point inside the chart, where beta ver07 draws it (%d with a break-even '
      'point, %d outside)' % (drawn, inside, len(outside)), not outside and drawn > 300 and inside > 200, outside[:3])
