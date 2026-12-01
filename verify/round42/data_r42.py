#!/usr/bin/env python3
"""data_r42.py -- the two sets of studies that MetaLab beta ver01 carries, read from the R package metadat's own files,
and checked against a second publication where one prints them (Lessons Learned v7zzt, rules 59, 69 and 70).

  BCG vaccine: the 13 trials of dat.bcg (Colditz et al., 1994, JAMA 271(9), 698-702), as metadat 1.6-0 holds them.
    Checked against Viechtbauer (2010, Journal of Statistical Software 36(3)), which prints the data set (p. 9), the
    log risk ratio and its variance of every trial (p. 10), the random-effects model fitted by REML (p. 14) and the
    tau-squared of ML (p. 34): verify/round42/source_numbers.json holds those printed numbers.
  CBT for young offenders: the 8 randomized trials with juveniles in dat.landenberger2005 (Landenberger & Lipsey,
    2005, Journal of Experimental Criminology 1, 451-476), whose counts metadat has from the authors ("Personal
    communication"). The review that reports them (Lipsey, Landenberger & Wilson, 2007, Campbell Systematic Reviews)
    shows them only in a figure, so no second publication prints these counts, and they are not checked against one.

    python3 verify/round42/data_r42.py PATH/TO/metadat_1.6-0.tar.gz      (writes verify/round42/data_r42.json)

The package: https://cran.r-project.org/package=metadat, version 1.6-0 (Date/Publication 2026-04-29), downloaded on
1 Dec 2026; this script checks the sha256 of the file it is given.  pyreadr reads the .rda files.
"""
import hashlib, io, json, math, os, sys, tarfile, tempfile
import pyreadr

HERE = os.path.dirname(os.path.abspath(__file__))
TAR_SHA = 'f5f2bb245d2241ed876e17b038c856732684f1884993546721b097b554c6e305'
SRC = json.load(io.open(os.path.join(HERE, 'source_numbers.json'), encoding='utf-8'))
FAIL = []


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok or detail == '' else '   ' + str(detail)[:600]))
    if not ok: FAIL.append(name)


def read_rda(tar, member):
    b = tar.extractfile(member).read()
    with tempfile.NamedTemporaryFile(suffix='.rda', delete=False) as f:
        f.write(b); p = f.name
    try:
        r = pyreadr.read_r(p)
    finally:
        os.unlink(p)
    return list(r.values())[0], hashlib.sha256(b).hexdigest()


def short(author):
    """the first author's surname: 'Ferguson & Simes' -> 'Ferguson', 'Frimodt-Moller et al' -> 'Frimodt-Moller'"""
    return author.split(' & ')[0].split(' et al')[0].strip()


def fmt(x, d):
    s = '%.*f' % (d, x)
    return s


def reml(y, v, it=10000):
    """REML tau-squared by the usual fixed-point iteration, its standard error from the information, and the estimate"""
    t2 = 0.0
    for _ in range(it):
        w = [1 / (vi + t2) for vi in v]; sw = sum(w)
        mu = sum(wi * yi for wi, yi in zip(w, y)) / sw
        new = sum(wi * wi * ((yi - mu) ** 2 - vi) for wi, yi, vi in zip(w, y, v)) / sum(wi * wi for wi in w) + 1 / sw
        new = max(0.0, new)
        if abs(new - t2) < 1e-15: t2 = new; break
        t2 = new
    w = [1 / (vi + t2) for vi in v]; sw = sum(w); sw2 = sum(wi * wi for wi in w); sw3 = sum(wi ** 3 for wi in w)
    mu = sum(wi * yi for wi, yi in zip(w, y)) / sw
    trPP = sw2 - 2 * sw3 / sw + sw2 * sw2 / (sw * sw)
    return t2, math.sqrt(2 / trPP), mu, math.sqrt(1 / sw)


def ml(y, v, it=10000):
    t2 = 0.0
    for _ in range(it):
        w = [1 / (vi + t2) for vi in v]; sw = sum(w)
        mu = sum(wi * yi for wi, yi in zip(w, y)) / sw
        new = max(0.0, sum(wi * wi * ((yi - mu) ** 2 - vi) for wi, yi, vi in zip(w, y, v)) / sum(wi * wi for wi in w))
        if abs(new - t2) < 1e-15: t2 = new; break
        t2 = new
    return t2


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'metadat_1.6-0.tar.gz')
    raw = open(path, 'rb').read()
    sha = hashlib.sha256(raw).hexdigest()
    check('D1 the file given is metadat 1.6-0 as downloaded from CRAN on 1 Dec 2026 (sha256 %s...)' % sha[:16], sha == TAR_SHA, sha)
    with tarfile.open(path) as t:
        desc = t.extractfile('metadat/DESCRIPTION').read().decode('utf-8')
        bcg, sha_b = read_rda(t, 'metadat/data/dat.bcg.rda')
        lan, sha_l = read_rda(t, 'metadat/data/dat.landenberger2005.rda')
    check('D2 its DESCRIPTION says version 1.6-0, published on CRAN on 2026-04-29, licence GPL (>= 2)',
          'Version: 1.6-0' in desc and 'Date/Publication: 2026-04-29' in desc and 'License: GPL (>= 2)' in desc)

    # ---------------- BCG
    rows = []
    for _, r in bcg.iterrows():
        rows.append(dict(trial=int(r['trial']), author=str(r['author']), year=int(r['year']), tpos=int(r['tpos']),
                         tneg=int(r['tneg']), cpos=int(r['cpos']), cneg=int(r['cneg']), ablat=int(r['ablat']),
                         alloc=str(r['alloc'])))
    printed = SRC['viechtbauer_2010']['dat_bcg_printed_p9']
    mine = ['%d %s %d %d %d %d %d %d %s' % (r['trial'], r['author'], r['year'], r['tpos'], r['tneg'], r['cpos'], r['cneg'],
                                             r['ablat'], r['alloc']) for r in rows]
    check('D3 metadat\'s dat.bcg is the 13 trials that Viechtbauer (2010, p. 9) prints, line for line (trial, author, year, '
          'the four counts, latitude, allocation)', mine == printed, [(a, b) for a, b in zip(mine, printed) if a != b][:3])
    y = [math.log((r['tpos'] / (r['tpos'] + r['tneg'])) / (r['cpos'] / (r['cpos'] + r['cneg']))) for r in rows]
    v = [1 / r['tpos'] - 1 / (r['tpos'] + r['tneg']) + 1 / r['cpos'] - 1 / (r['cpos'] + r['cneg']) for r in rows]
    pr = SRC['viechtbauer_2010']['escalc_rr_printed_p10']
    got = ['%d %s %d %d %s %s %s' % (r['trial'], r['author'], r['year'], r['ablat'], r['alloc'], fmt(yi, 8), fmt(vi, 9))
           for r, yi, vi in zip(rows, y, v)]
    check('D4 the log risk ratio of every trial, ln((a/n1)/(c/n2)), and its variance, 1/a - 1/n1 + 1/c - 1/n2, are the ones '
          'printed on p. 10 to all their 8 and 9 decimals (13 of 13)', got == pr, [(a, b) for a, b in zip(got, pr) if a != b][:3])
    k = len(y)
    w = [1 / vi for vi in v]; sw = sum(w); mu_f = sum(wi * yi for wi, yi in zip(w, y)) / sw
    Q = sum(wi * (yi - mu_f) ** 2 for wi, yi in zip(w, y))
    t2, t2se, mu, se = reml(y, v)
    s2 = (k - 1) * sw / (sw * sw - sum(wi * wi for wi in w))
    I2 = 100 * t2 / (t2 + s2); H2 = (t2 + s2) / s2
    z = mu / se
    P = SRC['viechtbauer_2010']['rma_reml_printed_p14']
    calc = {'tau2': fmt(t2, 4), 'tau2_se': fmt(t2se, 4), 'tau': fmt(math.sqrt(t2), 4), 'I2_percent': fmt(I2, 2), 'H2': fmt(H2, 2),
            'Q': fmt(Q, 4), 'estimate': fmt(mu, 4), 'se': fmt(se, 4), 'zval': fmt(z, 4),
            'ci_lb': fmt(mu - 1.959963984540054 * se, 4), 'ci_ub': fmt(mu + 1.959963984540054 * se, 4)}
    bad = {kk: (calc[kk], P[kk]) for kk in calc if calc[kk] != P[kk]}
    check('D5 from these 13 log risk ratios, Q and the random-effects model fitted by REML (tau-squared, its SE, tau, I-squared, '
          'H-squared, the estimate, its SE, z and the 95%% CI) are what p. 14 prints, digit for digit (Q = %s, tau-squared = %s)'
          % (calc['Q'], calc['tau2']), not bad and P['Q_df'] == k - 1, bad)
    ex = [fmt(math.exp(mu), 2), fmt(math.exp(mu - 1.959963984540054 * se), 2), fmt(math.exp(mu + 1.959963984540054 * se), 2)]
    check('D6 the risk ratio and its CI, exp of the estimate and its limits, are 0.49, 0.34 and 0.70, as p. 14 says', ex == P['exp_estimate_and_ci'], ex)
    t2ml = ml(y, v)
    check('D7 tau-squared by ML is 0.2800 and Q is 152.2330, as the anova() lines on p. 34 print (%s)' % fmt(t2ml, 4),
          fmt(t2ml, 4) == SRC['viechtbauer_2010']['rma_ml_printed_p34']['tau2'] and fmt(Q, 4) == SRC['viechtbauer_2010']['rma_ml_printed_p34']['QE'])
    bcg_out = [dict(name='%s %d' % (short(r['author']), r['year']), author=r['author'], year=r['year'],
                    e1=r['tpos'], n1=r['tpos'] + r['tneg'], e2=r['cpos'], n2=r['cpos'] + r['cneg']) for r in rows]
    names = [b['name'] for b in bcg_out]
    check('D8 the short names (the first author\'s surname and the year) are all different: %s' % ', '.join(names),
          len(set(names)) == len(names))

    # ---------------- CBT for young offenders
    sel = lan[(lan['design'] == 'rct') & (lan['group'] == 'juveniles')]
    cbt = []
    for _, r in sel.iterrows():
        st = str(r['study']); nm = st.replace(' (', ' ').replace(')', '')
        cbt.append(dict(name=nm, study=st, e1=int(r['n.cbt.rec']), n1=int(r['n.cbt.rec'] + r['n.cbt.non']),
                        e2=int(r['n.ctrl.rec']), n2=int(r['n.ctrl.rec'] + r['n.ctrl.non']), interval=int(r['interval']),
                        setting=str(r['setting']), pubtype=str(r['pubtype'])))
    check('D9 dat.landenberger2005 has 58 studies, 19 of them randomized trials (design "rct") and 17 with juveniles; 8 are both: %s'
          % ', '.join(c['name'] for c in cbt),
          len(lan) == 58 and (lan['design'] == 'rct').sum() == 19 and (lan['group'] == 'juveniles').sum() == 17 and len(cbt) == 8)
    yo = [math.log((c['e1'] * (c['n2'] - c['e2'])) / ((c['n1'] - c['e1']) * c['e2'])) for c in cbt]
    vo = [1 / c['e1'] + 1 / (c['n1'] - c['e1']) + 1 / c['e2'] + 1 / (c['n2'] - c['e2']) for c in cbt]
    wo = [1 / x for x in vo]; mo = sum(a * b for a, b in zip(wo, yo)) / sum(wo); Qo = sum(a * (b - mo) ** 2 for a, b in zip(wo, yo))
    check('D10 no cell of the 8 tables is 0 (the smallest count is %d), so no study needs the 0.5 that is added to a table with a 0'
          % min(min(c['e1'], c['n1'] - c['e1'], c['e2'], c['n2'] - c['e2']) for c in cbt),
          all(min(c['e1'], c['n1'] - c['e1'], c['e2'], c['n2'] - c['e2']) > 0 for c in cbt))
    out = dict(
        _what='The two sets of studies of MetaLab beta ver01, written by verify/round42/data_r42.py from metadat 1.6-0.',
        package=dict(name='metadat', version='1.6-0', url='https://cran.r-project.org/package=metadat', sha256=sha,
                     dat_bcg_rda_sha256=sha_b, dat_landenberger2005_rda_sha256=sha_l, licence='GPL (>= 2)'),
        bcg=dict(title='BCG vaccine', source='Colditz et al. (1994), JAMA 271(9), 698-702; metadat dat.bcg',
                 group1='vaccinated', group2='not vaccinated', event='tuberculosis', studies=bcg_out,
                 checked_against='Viechtbauer (2010), J. Statistical Software 36(3), pp. 9, 10, 14 and 34'),
        cbt=dict(title='CBT for young offenders', source='Landenberger & Lipsey (2005), J. Experimental Criminology 1, 451-476; '
                 'metadat dat.landenberger2005 ("Personal communication"), the 8 randomized trials with juveniles',
                 group1='cognitive-behavioral therapy (CBT)', group2='control', event='re-offended', studies=cbt,
                 checked_against='none: no publication prints the counts'),
        checks=dict(bcg_Q=Q, bcg_reml_tau2=t2, bcg_ml_tau2=t2ml, cbt_fixed_log_or=mo, cbt_Q=Qo))
    io.open(os.path.join(HERE, 'data_r42.json'), 'w', encoding='utf-8').write(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    print('%d checks, %d failed; wrote verify/round42/data_r42.json' % (10, len(FAIL)))
    return 1 if FAIL else 0


if __name__ == '__main__':
    sys.exit(main())
