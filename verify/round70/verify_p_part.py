# ================================================================ P. the soft keys of beta ver10: every plot opens from Plot
print('=== P. the soft keys of beta ver10: every plot opens from soft key 6, Plot')
# Roger, 8 Dec 2026, 09:52, after running beta ver09 on his G1: "for all the plots use soft key "Plot" for consistency...some use
# "Curve"".  Beta ver09 opened plots from soft keys named Curve (Bonds), NPV and Flows (Cash flows), Curve and Grow (Interest
# rates) and Chart (Break-even).


def _routines(src):
    """{routine name: its text}, from each line that starts a routine (a name and its parentheses, then BEGIN) to the next"""
    out, cur, buf = {}, None, []
    ls = src.split('\n')
    for k_, l_ in enumerate(ls):
        m_ = re.match(r'^(?:EXPORT )?(\w+)\(.*\)\s*$', l_)
        if m_ and k_ + 1 < len(ls) and ls[k_ + 1].strip() == 'BEGIN':
            if cur: out[cur] = '\n'.join(buf)
            cur, buf = m_.group(1), []
        buf.append(l_)
    if cur: out[cur] = '\n'.join(buf)
    return out


def _menu_of(body):
    """the labels of the one DRAWMENU of a routine, with IFTE(c, "a", "b") read as "a|b" """
    ms_ = re.findall(r'DRAWMENU\(\{(.*)\}\);', body)
    if len(ms_) != 1: return None
    t_ = re.sub(r'IFTE\([^,]*, "([^"]*)", "([^"]*)"\)', r'"\1|\2"', ms_[0])
    return re.findall(r'"([^"]*)"', t_)


RT = _routines(SRC)
# the eight pages with a plot: the page's drawing routine, its loop, the action of soft key 6 there, and the plot's routine
PAGES8 = [('Bonds', 'fyBdDraw', 'boAct', 'fyBdCurve', 'fyBdCvDraw'), ('Cash flows', 'fyCfDraw', 'clAct', 'fyCfCurve', 'fyCfCvDraw'),
          ('Interest rates', 'fyIcDraw', 'icAct', 'fyIcCurve', 'fyIcCvDraw'), ('Depreciation', 'fyDpDraw', 'dpAct', 'fyDpPlot', 'fyDpPlDraw'),
          ('Forecasting', 'fyFcDraw', 'fsAct', 'fyFcPlot', 'fyFcPlDraw'), ('Order size', 'fyEqDraw', 'eoAct', 'fyEqPlot', 'fyEqPlDraw'),
          ('Break-even', 'fyBeDraw', 'beAct', 'fyBeChart', 'fyBeChDraw'), ('Linear programming', 'fyOpDraw', 'oaAct', 'fyOpChart', 'fyOpChDraw')]
bad = []
for nm_, draw_, act_, plot_, pdraw_ in PAGES8:
    mn_ = _menu_of(RT.get(draw_, ''))
    if not mn_ or len(mn_) != 6 or mn_[5] != 'Plot' or 'Plot' in mn_[:5]: bad.append((nm_, mn_))
    if SRC.count('    IF %s == 6 THEN %s(); END;\n' % (act_, plot_)) != 1: bad.append((nm_, act_, plot_))
    if SRC.count('IF %s == 5 THEN' % act_) != 0 and nm_ in ('Cash flows', 'Interest rates'): bad.append((nm_, 'soft key 5 still acts'))
    pm_ = _menu_of(RT.get(pdraw_, ''))
    if not pm_ or pm_[5] != 'Back': bad.append((nm_, pdraw_, pm_))
allm_ = [_menu_of(b_) for b_ in RT.values() if 'DRAWMENU(' in b_]
alll_ = set(x_ for m_ in allm_ if m_ for l_ in m_ for x_ in l_.split('|'))
check('P1 the source: each of the eight pages with a plot (Bonds, Cash flows, Interest rates, Depreciation, Forecasting, Order size, '
      'Break-even, Linear programming) has Plot as its soft key 6 and nowhere else, soft key 6 opens the plot, and the plot\'s soft key 6 '
      'is Back; no soft key reads Curve, Chart or NPV any more, and soft key 5 of Cash flows and of Interest rates does nothing; the '
      'second plot of a page is soft key 5 of its first, as Stock already was: Flows on the NPV plot, Grow on the EFF%% plot (%d menus, '
      '%d labels)' % (len(allm_), len(alll_)),
      not bad and not (alll_ & {'Curve', 'Chart', 'NPV'}) and _menu_of(RT['fyCfCvDraw'])[4] == 'Flows'
      and _menu_of(RT['fyIcCvDraw'])[4] == 'Grow' and _menu_of(RT['fyEqPlDraw'])[4] == 'Stock'
      and _menu_of(RT['fyCfDraw']) == ['Insert', 'Delete', 'I%', 'IRR%', '', 'Plot']
      and _menu_of(RT['fyIcDraw']) == ['P', 'NOM%', 'EFF%', 'Cont', '', 'Plot']
      and 'IF ncK == 5 THEN fyCfDiag(); END;' in RT['fyCfCurve'] and 'IF cuA == 5 THEN fyIcGrow(); fyIcCvSet(); END;' in RT['fyIcCurve']
      and 'fyCfDiag()' not in RT['fyCflo'] and 'fyIcGrow()' not in RT['fyIcnv'], bad)


def _seq(h, names):
    return [p_.func for p_ in h.pages if p_.func in names]


def _collapse(seq):
    return [x_ for k_, x_ in enumerate(seq) if k_ == 0 or seq[k_ - 1] != x_]


# ---- P2: soft key 6 on each page opens its plot, and the plot's Back goes back ----
bad = []
for k_, (nm_, draw_, act_, plot_, pdraw_) in enumerate(PAGES8):
    if k_ < 3:
        h, res_, err = run_page([2, 3, 5][k_], lambda h: (h.tap(*K6), h.tap(*K6)))
    elif k_ == 3:
        h, res_, err = run_page(6, lambda h: (h.tap(*K6), h.tap(*K6)))
    else:
        h, res_, err = run_more(k_ - 3, lambda h: (h.tap(*K6), h.tap(*K6)))
    sq_ = _collapse(_seq(h, {draw_, pdraw_}))
    mns_ = [tuple(s_.menu) for s_ in h.screens if s_.menu]
    if sq_ != [draw_, pdraw_, draw_] or err or not any(m_[5] == 'Plot' for m_ in mns_): bad.append((nm_, sq_, err))
check('P2 on each of the eight pages, through the keys, soft key 6 (Plot) opens the page\'s plot and the plot\'s soft key 6 (Back) goes back '
      'to the page', not bad, bad)

# ---- P3: Cash flows: soft key 5 does nothing; Plot, then Flows, then Back, Back ----
h, res_, err = run_page(3, lambda h: (h.tap(*K5), h.tap(*K6), h.tap(*K5), h.tap(200, 100), h.tap(*K6), h.press('Left'),
                                      h.tap(*K5), h.press('Esc'), h.tap(*K6)))
sq_ = _collapse(_seq(h, {'fyCfDraw', 'fyCfCvDraw', 'fyCfDgDraw'}))
mns_ = [tuple(s_.menu) for s_ in h.screens if s_.menu]
fi_ = G(h, 'fyCfI')
check('P3 Cash flows: soft key 5 opens nothing; Plot opens the NPV plot, whose soft key 5, Flows, opens the arrows of the flows; Back on '
      'the arrows goes back to the NPV plot (drawn again whole), and Left there still moves I%% (10.50 to %s); Flows again, Esc back to the '
      'NPV plot, Back to the page (%s)' % (rate_t(fi_), sq_),
      sq_ == ['fyCfDraw', 'fyCfCvDraw', 'fyCfDgDraw', 'fyCfCvDraw', 'fyCfDgDraw', 'fyCfCvDraw', 'fyCfDraw']
      and len(pages(h, 'fyCfDraw')) == 3 and abs(fi_ - 10.4) < 1e-9
      and ('Insert', 'Delete', 'I%', 'IRR%', '', 'Plot') in mns_ and ('Wide', '', '', '', 'Flows', 'Back') in mns_
      and ('PV', '', '', '', '', 'Back') in mns_ and not err, (sq_, mns_[:4], err))

# ---- P4: Interest rates: soft key 5 does nothing; Plot, then Grow; P stepped on Grow is kept on the plot ----
h, res_, err = run_page(5, lambda h: (h.tap(*K5), h.tap(*K6), h.tap(*K5), h.press('Right'), h.press('Esc'), h.press('Right'),
                                      h.tap(*K5), h.tap(*K6), h.tap(*K6)))
sq_ = _collapse(_seq(h, {'fyIcDraw', 'fyIcCvDraw', 'fyIcGrDraw'}))
mns_ = [tuple(s_.menu) for s_ in h.screens if s_.menu]
cvt = [alltext(p_) for p_ in pages(h, 'fyIcCvDraw')]
grt = [alltext(p_) for p_ in pages(h, 'fyIcGrDraw')]
h2 = fresh()
setg(h2, 'fyIcP', 52.0); setg(h2, 'fyIcCo', 0.0); setg(h2, 'fyIcLit', 2.0); h2.execute('fyIcCalc()'); h2.execute('fyIcCvSet()')
rows_fresh = list(G(h2, 'fyCvP'))
check('P4 Interest rates: soft key 5 opens nothing; Plot opens the EFF%% plot, whose soft key 5, Grow, opens the growth of 100; Right '
      'there steps P from 4 to 12, Esc goes back to the EFF%% plot, which shows P 12, Right steps it to 52, Grow shows 52, and Back, Back '
      'go back to the page with P %s; the curve set again after Grow is the one a fresh start draws (%d columns) (%s)'
      % (num_t(G(h, 'fyIcP')), len(rows_fresh), sq_),
      sq_ == ['fyIcDraw', 'fyIcCvDraw', 'fyIcGrDraw', 'fyIcCvDraw', 'fyIcGrDraw', 'fyIcCvDraw', 'fyIcDraw']
      and len(pages(h, 'fyIcDraw')) == 3 and G(h, 'fyIcP') == 52
      and any('At P = 12, EFF% is ' in t_ for t_ in cvt[1]) and any('At P = 52, EFF% is ' in t_ for t_ in cvt[2])
      and any(t_.startswith('Blue: monthly, 12 times a year') for t_ in grt[1]) and any(t_.startswith('Blue: weekly, 52 times a year') for t_ in grt[-1])
      and list(G(h, 'fyCvP')) == rows_fresh and ('P', 'NOM%', 'EFF%', 'Cont', '', 'Plot') in mns_ and ('', '', '', '', 'Grow', 'Back') in mns_
      and not err, (sq_, [c_[:2] for c_ in cvt], err))

# ---- P5: the words that name the keys ----
h, res_, err = run_more(3, lambda h: (h.press('Enter'), h.choose(2), h.tap(*K6), h.press('Enter'), h.choose(0)))
mi = [c_.items for c_ in h.chooses if c_.title == 'Break-even']
sq_ = _collapse(_seq(h, {'fyBeDraw', 'fyBeChDraw'}))
words_ = ['  fyLn("Plot draws the price at every yield.  Drag a finger", 100, fyBLUE);',
          '  fyLn("takes the chosen one away.  On the plot, Flows draws the", 157, fyGRN);',
          '  fyLn("flows as arrows: up for money in, down for money out.", 170, fyGRN);',
          '  fyLn("at which the NPV is 0.  Plot draws the NPV at every rate,", 43, fyBLK);',
          '  fyLn("Plot draws EFF% against P, from 1 to 10,000 times a", 30, fyBLUE);',
          '  fyLn("On the plot, Grow draws 100 over one year: a step each", 87, fyMAG);',
          '  fyLn("Plot draws the revenue (blue) and the cost (magenta)", 74, fyMAG);']
old_ = [l_ for l_ in SRC.split('\n') if re.search(r'"[^"]*(?<!plot, )\b(Curve|Chart|NPV|Flows|Grow) draws', l_)]
check('P5 the break-even menu\'s item 2 reads "Plot: revenue and cost" and opens the plot; the help pages name Plot, and Flows and Grow '
      '"on the plot" (%d lines); no help line says that Curve, Chart, NPV, Flows or Grow draws from the page (%s)' % (len(words_), old_),
      mi and mi[0] == ['Examples', 'Plot: revenue and cost', 'Help'] and sq_ == ['fyBeDraw', 'fyBeChDraw', 'fyBeDraw']
      and all(SRC.count(w_ + '\n') == 1 for w_ in words_) and not old_ and not err, (mi, sq_, err))
