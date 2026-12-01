# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 42: the texts of the final file's captures on the Virtual Calculator (verify/round42/vc/) set
beside the texts that the exact numbers give for the same page, as MetaLab writes them (verify/round42/meta_ref.py:
mpmath, from the sources' formulas).  tesseract reads each capture whole; vcdrive.norm keeps its letters and digits,
and each expected text, normalized the same way, must be found in it.

  the forest plot: its title, the combined result of the model in use, Q with I-squared and tau-squared, and the picked
    study, on every capture of the stages start, bcg, cbt and seeded;
  the funnel plot: Egger's line; the table: every cell of every row and the page of results;
  One study: the lines with a number of each of its seven pages, with the forms' first answers;
  the studies that diagnostics/MlSeedC_beta1.txt and MlSeedM_beta1.txt put into the lists (verify/round42/make_mlseed.py);
  the help pages: every line with a digit, as the source writes it; the returned lines.

A text that tesseract cannot read is counted and listed, never skipped in silence.

    python3 verify/round42/vc_numbers.py [--dir verify/round42/vc] [--src the file whose pages the tour showed]
"""
import os, sys, re, io
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import json  # noqa: E402
import mpmath as mp  # noqa: E402
import meta_ref as REF  # noqa: E402
import make_mlseed  # noqa: E402
import vcdrive as V  # noqa: E402
D = sys.argv[sys.argv.index('--dir') + 1] if '--dir' in sys.argv else os.path.join(HERE, 'vc')
SRC = io.open(sys.argv[sys.argv.index('--src') + 1] if '--src' in sys.argv else os.path.join(ROOT, 'candidates', 'MetaLab_beta_ver01.txt'),
              encoding='utf-8').read()
DATA = json.load(io.open(os.path.join(HERE, 'data_r42.json'), encoding='utf-8'))
MINUS, TAU2, I2S = chr(8722), chr(964) + chr(178), 'I' + chr(178)
MEAS = {1: 'RR', 2: 'OR', 3: 'RD', 4: 'g', 5: 'MD', 6: 'Effect'}
COLS = {'bcg': [[s[k] for s in DATA['bcg']['studies']] for k in ('e1', 'n1', 'e2', 'n2')],
        'cbt': [[s[k] for s in DATA['cbt']['studies']] for k in ('e1', 'n1', 'e2', 'n2')]}
NAMES = {'bcg': [s['name'] for s in DATA['bcg']['studies']], 'cbt': [s['name'] for s in DATA['cbt']['studies']]}
TITLE = {'bcg': 'BCG vaccine', 'cbt': 'CBT for young offenders', 'c': 'My counts (D1 to D4)', 'm': 'My means (D1 to D6)', 'e': 'My effects (D1, D2)'}
SEEDC = [[float(v) for v in make_mlseed.COUNTS[k]] for k in ('D1', 'D2', 'D3', 'D4')]
SEEDM = [[float(v) for v in make_mlseed.MEANS[k]] for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')]
KIND = {'bcg': 1, 'cbt': 1, 'c': 1, 'm': 2, 'e': 3}
CO = {'bcg': COLS['bcg'], 'cbt': COLS['cbt'], 'c': SEEDC, 'm': SEEDM, 'e': SEEDC[:2]}
NM = {'bcg': NAMES['bcg'], 'cbt': NAMES['cbt'], 'c': [], 'm': [], 'e': []}
FOUND, MISSED = [0], []


def n(t): return V.norm(t).lower()


def boxtext(path):
    """the words of a message box alone: the capture cut to the extent of the box's fill, RGB(232,241,246)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


def ocr(name, box=False):
    p = os.path.join(D, name + '.png')
    if not os.path.exists(p): return None
    return n(boxtext(p) if box else V.ocr(p, None, 6))


def parts(x):
    """a line cut at the glyphs that tesseract does not read (I squared, tau squared, the root sign), each part checked alone"""
    out = []
    for piece in re.split('I?[' + chr(178) + chr(964) + chr(8730) + ']+', x):
        if len(n(piece)) >= 3: out.append(piece)
    return out


def expect(name, texts, box=False):
    t = ocr(name, box)
    if t is None:
        MISSED.append((name, 'no capture')); return
    for x in texts:
        for piece in parts(x):
            if n(piece) in t: FOUND[0] += 1
            else: MISSED.append((name, piece))


def mq_tw(s):
    """mqTW, the program's estimate of a text's width in font 1"""
    w = 0
    for c in s:
        if c in " !'(),.:;I[]fijlt": w += 3
        elif c in "/?rz{}": w += 4
        elif c in "*EFJLSTXYZ^acegksvxy" or c == MINUS: w += 5
        elif c in "&DGHNOQUw": w += 7
        elif c in "@MWm": w += 9
        else: w += 6
    return w


def state(setn, meas, mod, sel, use=None):
    k = len(CO[setn][0]); use = use or [1] * k
    eff = REF.effects(KIND[setn], meas, CO[setn]); r = REF.pool(eff, use)
    ratio = meas <= 2
    out = ['%s: %s, %d of %d %s' % (MEAS[meas], TITLE[setn], r['k'], k, 'trials' if setn in ('bcg', 'cbt') else 'studies')]
    if r['k'] >= 2:
        m, s = (r['mF'], r['sF']) if mod == 1 else (r['mR'], r['sR'])
        out.append('%s (%d): %s = %s, %s' % ('Fixed' if mod == 1 else 'Random', r['k'], MEAS[meas], REF.tri(ratio, m, m - REF.Z12 * s, m + REF.Z12 * s),
                                             REF.pv(2 * mp.ncdf(-abs(m / s)))))
        out.append('Q = %s with %d df, %s; %s = %s%%; %s = %s' % (REF.st(r['Q']), r['df'], REF.pv(r['pQ']), I2S, REF.F(r['I2'], 1), TAU2, REF.num(r['t2'])))
    e = eff[sel - 1]
    who = ('%d %s' % (sel, NM[setn][sel - 1])) if NM[setn] else 'Study %d' % sel
    if e['ok'] == 0:
        out.append(who + ': no events in either group, so no ' + MEAS[meas])
    else:
        # made to fit as mqSelS does: by mqTW, 306 pixels at most
        fl = ', left out' if use[sel - 1] == 0 else ''
        ad = ' (0.5 added)' if e['add'] else ''
        se = mp.sqrt(e['v'])
        tr = ': %s %s' % (MEAS[meas], REF.tri(ratio, e['y'], e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se))
        wt = ''
        if use[sel - 1] == 1 and r['k'] >= 2:
            w = r['wF'][sel - 1] if mod == 1 else r['wR'][sel - 1]
            wt = ', weight %s%%' % REF.F(w, 1)
        s_ = who + fl + ad + tr + wt
        if mq_tw(s_) > 306:
            who = 'Study %d' % sel; s_ = who + fl + ad + tr + wt
        if mq_tw(s_) > 306: s_ = who + fl + ad + tr
        if mq_tw(s_) > 306: s_ = who + fl + tr
        out.append(s_)
    return out, eff, r


def table(setn, meas, mod=1, use=None):
    """the cells of each page of the table and the lines of its page of results"""
    k = len(CO[setn][0]); use = use or [1] * k
    eff = REF.effects(KIND[setn], meas, CO[setn]); r = REF.pool(eff, use)
    ratio = meas <= 2
    pages, rows = [], []
    for i in range(k):
        e = eff[i]
        if e['ok'] == 0: cells = []
        else:
            se = mp.sqrt(e['v'])
            lo, hi = e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se
            if ratio: cells = [REF.numT(mp.exp(e['y'])), REF.numT(mp.exp(lo)), REF.numT(mp.exp(hi))]
            else:
                m = max(abs(e['y']), abs(lo), abs(hi))
                if m >= 100000 or m < mp.mpf('0.001'): cells = [REF.numT(e['y']), REF.numT(lo), REF.numT(hi)]
                else: cells = [REF.F(x, REF.dec(m)) for x in (e['y'], lo, hi)]
            if i in r.get('wF', {}): cells += [REF.F((r['wF'] if mod == 1 else r['wR'])[i], 1) + '%']
        rows.append(cells)
        if len(rows) == 12 or i == k - 1:
            pages.append([c for rw in rows for c in rw]); rows = []
    res = []
    if r['k'] >= 2:
        res.append('Fixed effect: %s = %s' % (MEAS[meas], REF.tri(ratio, r['mF'], r['mF'] - REF.Z12 * r['sF'], r['mF'] + REF.Z12 * r['sF'])))
        res.append('Random effects: %s = %s' % (MEAS[meas], REF.tri(ratio, r['mR'], r['mR'] - REF.Z12 * r['sR'], r['mR'] + REF.Z12 * r['sR'])))
        res.append('Q = %s with %d df, %s; %s = %s%%' % (REF.st(r['Q']), r['df'], REF.pv(r['pQ']), I2S, REF.F(r['I2'], 1)))
        if 'PIlo' in r:
            lo, hi = (mp.exp(r['PIlo']), mp.exp(r['PIhi'])) if ratio else (r['PIlo'], r['PIhi'])
            res.append('95%% prediction interval: %s to %s' % (REF.num(lo), REF.num(hi)))
    return pages, res


def egger(setn, meas, use=None):
    k = len(CO[setn][0]); use = use or [1] * k
    eff = REF.effects(KIND[setn], meas, CO[setn]); e = REF.egger(eff, use)
    return 'Egger\'s test: intercept = %s, t = %s with %d df, %s' % (REF.num(e['b0']), REF.st(e['t']), e['df'], REF.pv(e['p']))


# ---- the stages start, bcg, cbt
expect('start_bcg', state('bcg', 1, 1, 1)[0])
for nm, (meas, mod, sel, use) in {'pick4': (1, 1, 4, None), 'pick5': (1, 1, 5, None), 'pick4b': (1, 1, 4, None), 'pick8': (1, 1, 8, None),
                                  'drop8': (1, 1, 8, [1] * 7 + [0] + [1] * 5), 'putin8': (1, 1, 8, None), 'random': (1, 2, 8, None),
                                  'fixed': (1, 1, 8, None), 'or': (2, 1, 8, None), 'rd': (3, 1, 8, None), 'rr': (1, 1, 8, None),
                                  'tap_random': (1, 2, 8, None), 'tap_fixed': (1, 1, 8, None), 'pick7': (1, 1, 7, None)}.items():
    expect('bcg_' + nm, state('bcg', meas, mod, sel, use)[0])
expect('funnel_funnel', [egger('bcg', 1)])
tp, tr = table('bcg', 1)
expect('table_table1', ['Every study: RR, fixed effect'] + tp[0]); expect('table_table2', tp[1]); expect('table_table3', ['The results: RR'] + tr)
expect('cbt_cbt', state('cbt', 2, 1, 1)[0]); expect('cbt_random', state('cbt', 2, 2, 1)[0]); expect('cbt_fixed', state('cbt', 2, 1, 1)[0])
expect('cbt_funnel', [egger('cbt', 2), 'Fewer than 10 studies: Sterne et al. (2011) advise against the test.'])
tp, tr = table('cbt', 2)
expect('cbt_table1', ['Every study: OR, fixed effect'] + tp[0]); expect('cbt_table2', ['The results: OR'] + tr)
two = [0] * 6 + [1, 1]
expect('cbt_two', state('cbt', 2, 1, 7, two)[0]); expect('cbt_after_drop', state('cbt', 2, 1, 7, two)[0])
expect('cbt_after_funnel', state('cbt', 2, 1, 7, two)[0]); expect('cbt_rd2', state('cbt', 3, 1, 7, two)[0])
# ---- One study, with the forms' first answers
d_, md_, mse_ = REF.d_means(44, 15.89, 1.45, 31, 16.57, 1.11); gp_ = REF.g_page(44, 31, d_)
expect('one_means', ['d = %s; with Hedges\' correction, g = %s' % (REF.num(d_), REF.num(gp_['g'])),
                     '95%% CI of g: %s; SE of g: %s' % (REF.duo(0, gp_['g'], gp_['g'] - REF.Z12 * gp_['se'], gp_['g'] + REF.Z12 * gp_['se']), REF.num(gp_['se'])),
                     'MD = %s, in the data\'s units' % REF.tri(0, md_, md_ - REF.Z12 * mse_, md_ + REF.Z12 * mse_),
                     '%s%% of group 2, if both groups are normal with one SD.' % REF.F(100 * gp_['u3'], 1)])
gt_ = REF.g_page(44, 31, REF.d_t(-2.2, 44, 31))
expect('one_t', ['d = %s; with Hedges\' correction, g = %s' % (REF.num(gt_['d']), REF.num(gt_['g'])),
                 '%s%% of group 2, if both groups are normal with one SD.' % REF.F(100 * gt_['u3'], 1)])
tp_ = REF.t_from_p(0.031, 44, 31); gq_ = REF.g_page(44, 31, REF.d_t(tp_, 44, 31))
expect('one_p', ['d = %s; with Hedges\' correction, g = %s' % (REF.num(gq_['d']), REF.num(gq_['g'])),
                 'From t = %s; if group 1\'s mean is smaller, d is negative.' % REF.num(tp_)])
t22 = REF.table22(48, 216, 66, 216); w22 = []
for mm_ in (1, 2, 3):
    e = t22[mm_]; se = mp.sqrt(e['v'])
    w22.append('%s = %s' % (MEAS[mm_], REF.tri(mm_ <= 2, e['y'], e['y'] - REF.Z12 * se, e['y'] + REF.Z12 * se)))
expect('one_table', ['Group 1: 48 of 216', 'Group 2: 66 of 216'] + w22)
cr_ = REF.corr(0.5, 50)
expect('one_r', ['r = 0.500, 95%% CI %s to %s, from n = 50' % (REF.F(cr_['lo'], 3), REF.F(cr_['hi'], 3)),
                 'Fisher\'s z = %s' % REF.num(cr_['z']), 'SE = 1/' + chr(8730) + '(n ' + MINUS + ' 3) = ' + REF.num(cr_['se'])])
for nm, (k_, e_, l_, h_) in {'one_dci': (0, 1.9, -0.6, 4.3), 'one_rci': (1, 0.81, 0.7, 0.94)}.items():
    c_ = REF.from_ci(k_ == 1, e_, l_, h_)
    expect(nm, ['z = estimate/SE = %s, and the two-sided %s' % (REF.st(c_['z']), REF.pv(c_['p'])), REF.num(c_['se'])])
# ---- the seeded lists
expect('seeded_counts', state('c', 1, 1, 1)[0]); expect('seeded_counts_s1', state('c', 1, 1, 1)[0])
expect('seeded_counts_s4', state('c', 1, 1, 4)[0]); expect('seeded_counts_or', state('c', 2, 1, 4)[0])
expect('seeded_counts_rd', state('c', 3, 1, 4)[0])
tp, tr = table('c', 3)
expect('seeded_counts_table1', ['Every study: RD, fixed effect'] + tp[0]); expect('seeded_counts_table2', ['The results: RD'] + tr)
expect('seeded_counts_funnel', [egger('c', 3)])
expect('seeded_effects', state('e', 6, 1, 1)[0])
tp, tr = table('e', 6)
expect('seeded_effects_table1', ['Every study: Effect, fixed effect'] + tp[0]); expect('seeded_effects_table2', ['The results: Effect'] + tr)
expect('seeded_means', state('m', 4, 1, 1)[0])
tp, tr = table('m', 4)
expect('seeded_means_table1', ['Every study: g, fixed effect'] + tp[0]); expect('seeded_means_table2', ['The results: g'] + tr)
expect('seeded_means_md', state('m', 5, 1, 1)[0]); expect('seeded_means_md_random', state('m', 5, 2, 1)[0])
tp, tr = table('m', 5, 2)
expect('seeded_means_md_table1', ['Every study: MD, random effects'] + tp[0]); expect('seeded_means_md_table2', ['The results: MD'] + tr)
# ---- the help pages: every line with a digit, as the source writes it
helps = []
for m in re.finditer(r'mqHelp\(\)\s*BEGIN(.*?)^END;', SRC, re.S | re.M):
    body = m.group(1)
    pages = re.split(r'mqPgEnd\(', body)
    for i, pg in enumerate(pages[:13]):
        lines = [x.replace('" + mqMn + "', MINUS) for x in re.findall(r'mqLn\("((?:[^"]|" \+ mqMn \+ ")*)"', pg)]
        expect('help_help_%d' % (i + 1), [x for x in lines if re.search(r'\d', x)])
# ---- the returned lines
def returned(setn, meas, mod):
    k = len(CO[setn][0])
    eff = REF.effects(KIND[setn], meas, CO[setn]); r = REF.pool(eff, [1] * k)
    m, s_ = (r['mF'], r['sF']) if mod == 1 else (r['mR'], r['sR'])
    return 'MetaLab: %s, %s %s, %d %s; see ML_VALS' % ('fixed effect' if mod == 1 else 'random effects', MEAS[meas],
                                                     REF.tri(meas <= 2, m, m - REF.Z12 * s_, m + REF.Z12 * s_), r['k'],
                                                     'trials' if setn in ('bcg', 'cbt') else 'studies')


for nm, (setn, meas, mod) in (('quit_returned', ('bcg', 1, 1)), ('seeded_quit_counts', ('e', 6, 1)), ('seeded_quit_means', ('m', 5, 2))):
    expect(nm, [returned(setn, meas, mod)], box=True)
print('%d texts found on the captures, %d not found' % (FOUND[0], len(MISSED)))
for x in MISSED:
    print('  NOT FOUND  %-26s %s' % x)
