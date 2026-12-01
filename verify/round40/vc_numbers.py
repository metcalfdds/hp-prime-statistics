# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 40: every text with a digit on the final file's captures (verify/round40/vc/) set beside the
text that the exact numbers give for the same page, as BenfordLab writes it.  tesseract reads each capture whole;
vcdrive.norm keeps its letters and digits, and each expected text, normalized the same way, must be found in it.

  Arizona v. Nelson and the growth set: the four lines under the chart (chi-square and its p-value, the MAD and
    Nigrini's words, the picked bar's count, shares and z, the note), the line of how many values, and every row of
    every page of every number, from verify/round40/benford_ref.py (exact digits, mpmath, SciPy);
  the page that changes the units: the factor and chi-square at that factor (the first digits of every value times
    10^s worked out at 50 digits);
  the 23 values that diagnostics/BjSeed_beta1.txt puts into D1 (20 above 0): every page of every test, from the exact
    digits of the values as written, so that the ends of the Prime's range, 1E499, 9.99999999999E499 and 1E-499, are
    read on the calculator, where the PC harness cannot hold them;
  the made-up amounts, which are HP's own random numbers: checked against the page itself, the counts of the page of
    every number giving the chart's chi-square, p-value and MAD;
  the help pages: every line with a digit, as the source writes it; the returned lines.

    python3 verify/round40/vc_numbers.py [--dir verify/round40/vc] [--src the file whose help pages the tour showed]
"""
import os, sys, re, io, math
from decimal import Decimal, ROUND_HALF_UP
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import mpmath  # noqa: E402
import benford_ref as REF  # noqa: E402
import make_bjseed  # noqa: E402
import vcdrive as V  # noqa: E402
D = sys.argv[sys.argv.index('--dir') + 1] if '--dir' in sys.argv else os.path.join(HERE, 'vc')
SRC = io.open(sys.argv[sys.argv.index('--src') + 1] if '--src' in sys.argv else os.path.join(ROOT, 'candidates', 'BenfordLab_beta_ver01.txt'),
              encoding='utf-8').read()


def commas(s):
    def f(m):
        r = m.group(0)
        if m.start() > 0 and s[m.start() - 1] == '.': return r
        k = len(r) % 3 or 3
        out = r[:k]
        while k < len(r):
            out += ',' + r[k:k + 3]; k += 3
        return out
    return re.sub(r'\d{4,}', f, s)


def fx(x, d):
    q = Decimal(mpmath.nstr(mpmath.mpf(x), 40, min_fixed=-50, max_fixed=50))
    return commas(str(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)))


def pv(p):
    return 'p < 0.0001' if p < mpmath.mpf('0.0001') else 'p = ' + fx(p, 4)


SETS = {'N': [REF.digits_dec(s)[:2] for s in REF.nelson()],
        'G': [REF.digits_frac(q)[:2] for q in REF.growth()],
        'D': [REF.digits_dec(s)[:2] for s in make_bjseed.VALUES if Decimal(s) > 0]}
TITLES = {'N': 'Arizona v. Nelson', 'G': '$100 at 7% a year', 'D': 'My values in D1'}
SRCLINE = {'N': '23 checks in State of Arizona v. Wayne James Nelson', 'G': '201 values: $100 growing 7% a year, for 200 years',
           'D': '20 values from D1; 3 values of 0 or below left out'}
VALS = {'N': REF.nelson(), 'G': ['%.12g' % float(q) for q in REF.growth()], 'D': [s for s in make_bjseed.VALUES if Decimal(s) > 0]}
KIND = {1: 'First digits', 2: 'Second digits', 3: 'First two digits'}


def lab(kind, i):
    return str(i) if kind == 1 else (str(i - 1) if kind == 2 else str(i + 9))


def page(st, kind, sel):
    cnt = REF.counts(SETS[st], kind); t = REF.tests(cnt, kind); N = t['N']
    w = t['words']
    l2 = 'MAD = ' + fx(t['mad'], 5 if kind == 3 else 4) + (': %s (Nigrini)' % w if w else '; no words for the second digit (see Help)')
    o = cnt[sel - 1]
    l3 = '%s %s: %s (%s%%); law %s%%; z = %s' % ({1: 'Digit', 2: 'Second digit', 3: 'Digits'}[kind], lab(kind, sel),
                                                ('1 value' if o == 1 else commas('%d values' % o)), fx(mpmath.mpf(100) * o / N, 1),
                                                fx(100 * t['P'][sel - 1], 1), fx(t['z'][sel - 1], 2))
    return ['%s: %s' % (KIND[kind], TITLES[st]), commas('%d values.' % N), '= %s with %d df, %s' % (fx(t['chi'], 2), t['df'], pv(t['p'])), l2, l3]


def every(st, kind, pg):
    cnt = REF.counts(SETS[st], kind); t = REF.tests(cnt, kind); N = t['N']
    out = [SRCLINE[st]]
    for i in range((pg - 1) * 10 + 1, min(len(cnt), pg * 10) + 1):
        out.append(' '.join([lab(kind, i), commas(str(cnt[i - 1])), fx(N * t['P'][i - 1], 2), fx(mpmath.mpf(100) * cnt[i - 1] / N, 1) + '%',
                             fx(100 * t['P'][i - 1], 1) + '%', fx(t['z'][i - 1], 2)]))
    return out


def first_after(v, s):
    with mpmath.workdps(50):
        x = mpmath.mpf(str(v)) * mpmath.power(10, mpmath.mpf(s))
        return int(mpmath.floor(x / mpmath.power(10, mpmath.floor(mpmath.log10(x)))))


def units(st, s):
    if s == 0:
        cnt = REF.counts(SETS[st], 1)
    else:
        cnt = [0] * 9
        for v in VALS[st]: cnt[first_after(v, s) - 1] += 1
    t = REF.tests(cnt, 1)
    f = fx(mpmath.power(10, mpmath.mpf(s)), 2)
    return [f + ': the first digits', '= %s with 8 df, %s' % (fx(t['chi'], 2), pv(t['p']))]


HELP = {}
for m in re.finditer(r'bjPage\("BenfordLab help (\d)/8: [^"]*"', SRC):
    k = int(m.group(1)); body = SRC[m.end():SRC.find('bjPgEnd', m.end())]
    HELP[k] = [re.sub(r'" \+ (bjMn|CHAR\(\d+\)) \+ "', '', l) for l in re.findall(r'bjLn\("(.*?)", \d+, bj\w+\);', body)]
    HELP[k] = [l for l in HELP[k] if re.search(r'\d', l)]

S1 = (122 - 40) / 272; S5 = (230 - 40) / 272
CAP = {
    'start_nelson': page('N', 1, 1), 'nelson_bar8': page('N', 1, 8), 'nelson_bar9': page('N', 1, 9), 'nelson_bar1': page('N', 1, 1),
    'nelson_second': page('N', 2, 1), 'nelson_firsttwo': page('N', 3, 1), 'nelson_bar99': page('N', 3, 90), 'nelson_first': page('N', 1, 1),
    'units_units_1': units('N', 0), 'units_units_102': units('N', 0.01), 'units_units_2': units('N', S1), 'units_units_5': units('N', S5),
    'units_units_left': units('N', round(S5 - 0.01, 4)), 'units_back': page('N', 1, 1),
    'every_every_first': every('N', 1, 1), 'every_back1': page('N', 1, 1), 'every_every_two_1': every('N', 3, 1),
    'every_every_two_2': every('N', 3, 2), 'every_every_two_1b': every('N', 3, 1), 'every_back2': page('N', 3, 1), 'every_first': page('N', 1, 1),
    'growth_growth': page('G', 1, 1) + ['$100 growing 7% a year: 201 values.'], 'growth_growth_second': page('G', 2, 1),
    'growth_growth_firsttwo': page('G', 3, 1), 'growth_growth_first': page('G', 1, 1),
    'mine_mine': page('D', 1, 1), 'mine_mine_every': every('D', 1, 1), 'mine_mine_back': page('D', 1, 1), 'help_back': page('D', 1, 1),
    'quit_returned': ['BenfordLab: first digits, MAD %s, nonconformity; see BJ_VALS' % fx(REF.tests(REF.counts(SETS['D'], 1), 1)['mad'], 4)],
    'seeded_mine': page('D', 1, 1), 'seeded_mine_every1': every('D', 1, 1), 'seeded_mine_second': page('D', 2, 1),
    'seeded_mine_every2': every('D', 2, 1), 'seeded_mine_firsttwo': page('D', 3, 1), 'seeded_mine_back3': page('D', 3, 1),
    'seeded_mine_units1': units('D', 0), 'seeded_mine_units2': units('D', 0.01), 'seeded_mine_back4': page('D', 1, 1),
    'seeded_quit_returned': ['BenfordLab: first digits, MAD %s, nonconformity; see BJ_VALS' % fx(REF.tests(REF.counts(SETS['D'], 1), 1)['mad'], 4)],
}
for k in range(1, 10): CAP['seeded_mine_every3_%d' % k] = every('D', 3, k)
for k in range(1, 9): CAP['help_help_%d' % k] = HELP[k]
# a line of the main page that the box of a returned line or a box of the catalog's rows may cut: the note at y = 199
# is left out where a returned box covers it

if __name__ == '__main__':
    tot, miss, rows = 0, [], []
    for cap, exp in CAP.items():
        p = os.path.join(D, cap + '.png')
        if not os.path.exists(p):
            miss.append((cap, 'NO CAPTURE')); continue
        got = V.norm(V.ocr(p, None, 6))
        got2 = V.norm(V.ocr(p, None, 4))
        n_ok = 0
        for e in exp:
            ne = V.norm(e)
            if not re.search(r'\d', e): continue
            tot += 1
            if ne in got or ne in got2: n_ok += 1
            else: miss.append((cap, e))
        rows.append('%-26s %2d of %2d texts with a digit found' % (cap, n_ok, sum(1 for e in exp if re.search(r'\d', e))))
    # the made-up amounts: the page of every number gives the chart's numbers
    made_ok = None
    pe = os.path.join(D, 'made_made_every.png'); pm = os.path.join(D, 'made_made.png')
    if os.path.exists(pe) and os.path.exists(pm):
        raw = V.ocr(pe, None, 6)
        cnt = {}
        for line in raw.split('\n'):
            m = re.match(r'\s*(\d)\s+(\d+)\s+[\d.,]+\s+[\d.]+%\s+[\d.]+%\s+[\d.]+', line)
            if m: cnt[int(m.group(1))] = int(m.group(2))
        if sorted(cnt) == list(range(1, 10)):
            c = [cnt[i] for i in range(1, 10)]; t = REF.tests(c, 1)
            want = ['%d values.' % sum(c), '= %s with 8 df, %s' % (fx(t['chi'], 2), pv(t['p'])),
                    'MAD = %s: %s (Nigrini)' % (fx(t['mad'], 4), t['words'])]
            gm = V.norm(V.ocr(pm, None, 6))
            made_ok = (sum(c) == 200 and all(V.norm(w) in gm for w in want), c, want)
        else:
            made_ok = (False, cnt, 'the nine rows were not all read')
    print('\n'.join(rows))
    print('made-up amounts: the counts of the page of every number, %s, sum to 200 and give the chart\'s %s: %s'
          % (made_ok[1] if made_ok else None, made_ok[2] if made_ok else None, 'yes' if made_ok and made_ok[0] else 'NO'))
    print('%d texts with a digit; %d not found by tesseract:' % (tot, len(miss)))
    for m in miss: print('   %s: %r' % m)
