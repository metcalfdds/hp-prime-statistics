#!/usr/bin/env python3
"""Round 37: the counts behind LineupLab's two studies, read from their sources and checked.

1. Seale-Carlisle, T. M., and Mickes, L. (2016).  US line-ups outperform UK line-ups.  Royal Society Open Science 3,
   160300.  doi:10.1098/rsos.160300.  Published under the Creative Commons Attribution License 4.0, which permits
   unrestricted use, provided the original author and source are credited.  Its full text, as Europe PMC serves it
   (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5043314/fullTextXML, 30 Nov 2026), is
   sources/SealeCarlisle_Mickes_2016_PMC5043314.xml.  Its Table 1 holds the counts themselves: for every level of
   confidence from 0 to 100, how many witnesses chose the suspect, a filler or no one, in target-present and
   target-absent line-ups, for Experiments 1a and 1b, in US and UK line-ups.  This script reads the table's cells
   from the XML, adds the two experiments together as the article does, and checks the sums against the numbers of
   line-ups that the article's text gives (571, 554, 577 and 503) and the rates of its Table 2 (two decimals).

2. Mickes, L., Flowe, H. D., and Wixted, J. T. (2012).  Receiver operating characteristic analysis of eyewitness
   memory: Comparing the diagnostic accuracy of simultaneous versus sequential lineups.  Journal of Experimental
   Psychology: Applied 18(4), 361-376.  doi:10.1037/a0030609.  Its Table 3 (p. 372) gives, for Experiment 2, the hit
   rate and the false alarm rate at each level of confidence, with three decimals, and its text gives the number of
   participants, 556, but not the counts.  The rates are typed below from the article's PDF (read with pdftotext;
   `--pdftext FILE` checks them against that text again).  The numbers of line-ups of each kind, from 1 to 556, that
   give whole counts reproducing every rate are searched for, and only one combination of them adds up to 556:
   135, 132, 141 and 148.  At those numbers each rate has exactly one whole count, and the counts give back the
   table's diagnosticity ratios (one decimal) too.

Writes scm2016_table1.json and mfw2012_exp2.json beside this script.

    python3 verify/round37/read_sources.py [--pdftext mfw2012.txt]
"""
import os, re, sys, json
import xml.etree.ElementTree as ET
from fractions import Fraction as F
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
XML = os.path.join(HERE, 'sources', 'SealeCarlisle_Mickes_2016_PMC5043314.xml')
FAILS = []


def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '   ' + str(detail)))
    if not ok:
        FAILS.append(name)


def text(e):
    return ' '.join(''.join(e.itertext()).split())


def r(x, d):
    """x rounded to d decimals, half up, as a Decimal"""
    return (Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


# ---------------------------------------------------------------- 1. Seale-Carlisle and Mickes (2016)
def scm2016():
    root = ET.parse(XML).getroot()
    lic = [text(l) for l in root.iter('license')]
    check('S1 the article is published under CC BY 4.0', any('creativecommons.org/licenses/by/4.0' in l for l in lic), lic)
    tables = {}
    for tw in root.iter('table-wrap'):
        lab = text(tw.find('label'))
        tables[lab] = [[text(c) for c in tr if c.tag in ('td', 'th')] for tr in tw.iter('tr')]
    t1 = tables['Table 1.']
    head = t1[2]
    check('S2 Table 1 has the columns confidence, SIDs, FIDs, no IDs, FIDs, no IDs, twice',
          head == ['confidence', 'SIDs', 'FIDs', 'no IDs', 'FIDs', 'no IDs', 'SIDs', 'FIDs', 'no IDs', 'FIDs', 'no IDs'], head)
    check('S3 its two header rows say US and UK, target-present and target-absent',
          t1[0][1:] == ['US condition', 'UK condition'] and t1[1][1:] == ['target-present', 'target-absent'] * 2, t1[:2])
    exps, cur = {}, None
    for row in t1[3:]:
        if len(row) == 1:
            cur = row[0]; exps[cur] = []
            continue
        exps[cur].append([int(v) for v in row])
    check('S4 Table 1 has Experiments 1a and 1b, each with 11 levels from 0 to 100',
          sorted(exps) == ['Experiment 1a', 'Experiment 1b'] and all([r_[0] for r_ in exps[e]] == list(range(0, 101, 10)) for e in exps))
    cols = {'US': {'TP': {'SID': 1, 'FID': 2, 'NoID': 3}, 'TA': {'FID': 4, 'NoID': 5}},
            'UK': {'TP': {'SID': 6, 'FID': 7, 'NoID': 8}, 'TA': {'FID': 9, 'NoID': 10}}}
    out = {'source': 'Seale-Carlisle, T. M., and Mickes, L. (2016). US line-ups outperform UK line-ups. Royal Society '
                     'Open Science 3, 160300. doi:10.1098/rsos.160300. CC BY 4.0. Table 1.',
           'levels': list(range(0, 101, 10)), 'lineup_size': {'US': 6, 'UK': 9}, 'experiments': {}, 'pooled': {}}
    for e, rows in exps.items():
        d = {}
        for lu, kinds in cols.items():
            d[lu] = {k: {c: [row[i] for row in rows] for c, i in cs.items()} for k, cs in kinds.items()}
        out['experiments'][e] = d
    for lu, kinds in cols.items():
        out['pooled'][lu] = {k: {c: [a + b for a, b in zip(out['experiments']['Experiment 1a'][lu][k][c],
                                                             out['experiments']['Experiment 1b'][lu][k][c])]
                                 for c in cs} for k, cs in kinds.items()}
    # ---- the numbers of line-ups that the text gives ----
    body = text(root.find('.//body'))
    m = re.search(r'Of the (\d+) remaining, (\d+) were in the US target-present condition, (\d+) were in the UK '
                  r'target-present condition, (\d+) were in the US target-absent condition and (\d+) were in the UK '
                  r'target-absent condition', body)
    check('S5 the text gives the numbers of line-ups', m is not None)
    n = {'US': {'TP': int(m.group(2)), 'TA': int(m.group(4))}, 'UK': {'TP': int(m.group(3)), 'TA': int(m.group(5))}}
    out['n_lineups'] = n
    for lu in ('US', 'UK'):
        for k in ('TP', 'TA'):
            tot = sum(sum(v) for v in out['pooled'][lu][k].values())
            check('S6 %s %s: the counts of Table 1 add up to the %d line-ups of the text' % (lu, k, n[lu][k]), tot == n[lu][k], tot)
    check('S7 the four add up to the %s remaining' % m.group(1), sum(n[l][k] for l in n for k in n[l]) == int(m.group(1)))
    mx = re.search(r'excluded from all analyses \(n=(\d+)\)', body)
    my = re.search(r'N=(\d+);', body)
    check('S8 2,249 participants less the 44 excluded are the 2,205 remaining',
          mx and my and int(my.group(1)) - int(mx.group(1)) == int(m.group(1)), (mx and mx.group(1), my and my.group(1)))
    # ---- Table 2: the rates at each level and above, both experiments together ----
    t2 = tables['Table 2.']
    rows2 = t2[2:]
    check('S9 Table 2 has 22 rows', len(rows2) == 22, len(rows2))
    lev = out['levels']
    bad = []
    for half, k in ((rows2[:11], 'TP'), (rows2[11:], 'TA')):
        for row in half:
            c = int(row[1]); j = lev.index(c)
            for lu, base in (('US', 2), ('UK', 5)):
                P = out['pooled'][lu]; N = n[lu][k]; size = out['lineup_size'][lu]
                if k == 'TP':
                    sid = F(sum(P['TP']['SID'][j:]), N)
                    fid = F(sum(P['TP']['FID'][j:]), N)
                else:
                    sid = F(sum(P['TA']['FID'][j:]), size * N)
                    fid = F(sum(P['TA']['FID'][j:]) * (size - 1), size * N)
                for val, cell in ((sid, row[base]), (fid, row[base + 1])):
                    if str(r(val, 2)) != cell:
                        bad.append((k, lu, c, str(r(val, 2)), cell))
                if row[base + 2]:
                    noid = F(sum(P[k]['NoID']), N)
                    if str(r(noid, 2)) != row[base + 2]:
                        bad.append((k, lu, c, 'no ID', str(r(noid, 2)), row[base + 2]))
    check('S10 every rate of Table 2 (88 of them, and the 4 rates of no IDs) comes back from the counts, to two decimals',
          not bad, bad[:6])
    out['checks'] = 'the counts add up to the numbers of line-ups in the text, and give back every rate of Table 2'
    return out


# ---------------------------------------------------------------- 2. Mickes, Flowe and Wixted (2012), Experiment 2
LEVELS2 = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10]
TABLE3 = {  # Table 3, p. 372, Experiment 2: HR, FAR and DR at each level and above, from 100 down to 10
    'Simultaneous': {'HR': [.126, .244, .311, .400, .444, .444, .467, .489, .489, .496],
                     'FAR': [.064, .085, .106, .170, .199, .206, .206, .248, .262, .262],
                     'DR': [2.0, 2.9, 2.9, 2.4, 2.2, 2.2, 2.3, 2.0, 1.9, 1.9]},
    'Sequential': {'HR': [.159, .159, .159, .235, .318, .356, .379, .394, .394, .417],
                   'FAR': [.054, .054, .054, .088, .128, .176, .203, .203, .216, .223],
                   'DR': [2.9, 2.9, 2.9, 2.7, 2.5, 2.0, 1.9, 1.9, 1.8, 1.9]},
}


def counts_for(rates, n):
    """the whole counts k with k / n within half a unit of the third decimal of each rate, or None"""
    out = []
    for x in rates:
        R_ = F(str(x))
        lo, hi = (R_ - F(1, 2000)) * n, (R_ + F(1, 2000)) * n
        ks = [k for k in range(max(0, int(lo) - 1), int(hi) + 2) if lo <= k <= hi]
        if len(ks) != 1:
            return None
        out.append(ks[0])
    return out


def mfw2012(pdftext=None):
    if pdftext:
        lines = open(pdftext, encoding='utf-8').read().split('\n')
        t3 = [k for k, l in enumerate(lines) if l.startswith('Table 3')][0]
        i = [k for k, l in enumerate(lines) if k > t3 and l.strip().startswith('Experiment 2')][0]
        got = {'Simultaneous': {'HR': [], 'FAR': [], 'DR': []}, 'Sequential': {'HR': [], 'FAR': [], 'DR': []}}
        for l in lines[i + 1:]:
            f = l[:76].split()
            if len(f) == 7 and f[0].isdigit():
                for (key, a), v in zip([('Simultaneous', 'HR'), ('Simultaneous', 'FAR'), ('Simultaneous', 'DR'),
                                        ('Sequential', 'HR'), ('Sequential', 'FAR'), ('Sequential', 'DR')], f[1:]):
                    got[key][a].append(float(v))
            if l.startswith('Note.'):
                break
        check('M0 the typed rates are the PDF text\'s, all 60 numbers of Experiment 2', got == TABLE3, got)
    sol = {}
    for proc in TABLE3:
        for kind, a in (('TP', 'HR'), ('TA', 'FAR')):
            sol[(proc, kind)] = [n for n in range(1, 557) if counts_for(TABLE3[proc][a], n) is not None]
    combos = [(a, b, c, d) for a in sol[('Simultaneous', 'TP')] for b in sol[('Simultaneous', 'TA')]
              for c in sol[('Sequential', 'TP')] for d in sol[('Sequential', 'TA')] if a + b + c + d == 556]
    check('M1 only one combination of numbers of line-ups from 1 to 556 fits all 40 rates and adds up to 556',
          combos == [(135, 141, 132, 148)], (combos, {k: v for k, v in sol.items()}))
    n = {'Simultaneous': {'TP': 135, 'TA': 141}, 'Sequential': {'TP': 132, 'TA': 148}}
    out = {'source': 'Mickes, L., Flowe, H. D., and Wixted, J. T. (2012). Receiver operating characteristic analysis '
                     'of eyewitness memory: Comparing the diagnostic accuracy of simultaneous versus sequential lineups. '
                     'Journal of Experimental Psychology: Applied 18(4), 361-376. doi:10.1037/a0030609. Table 3, p. 372, '
                     'Experiment 2 (rates only; the counts are the only whole numbers that give back those rates and '
                     'add up to the 556 participants).',
           'levels': sorted(LEVELS2), 'lineup_size': 8, 'designated_innocent_suspect': True,
           'n_lineups': n, 'table3': TABLE3, 'counts': {}}
    bad = []
    for proc in TABLE3:
        cumc = counts_for(TABLE3[proc]['HR'], n[proc]['TP'])
        cumi = counts_for(TABLE3[proc]['FAR'], n[proc]['TA'])
        # each level's own count, from the counts at each level and above (the table runs from 100 down)
        c = [cumc[0]] + [cumc[k] - cumc[k - 1] for k in range(1, 10)]
        i_ = [cumi[0]] + [cumi[k] - cumi[k - 1] for k in range(1, 10)]
        out['counts'][proc] = {'TP_suspect': c[::-1], 'TA_suspect': i_[::-1]}
        for k in range(10):
            dr = F(cumc[k], n[proc]['TP']) / F(cumi[k], n[proc]['TA'])
            if float(r(dr, 1)) != TABLE3[proc]['DR'][k]:
                bad.append((proc, LEVELS2[k], str(r(dr, 1)), TABLE3[proc]['DR'][k]))
        check('M2 %s: no level has a negative count' % proc, min(c) >= 0 and min(i_) >= 0, (c, i_))
    check('M3 the counts give back all 20 diagnosticity ratios of the table, to one decimal', not bad, bad)
    s = out['counts']
    check('M4 the text: "the FAR ... was 0.26" for simultaneous line-ups and "0.22" for sequential ones',
          str(r(F(sum(s['Simultaneous']['TA_suspect']), 141), 2)) == '0.26' and
          str(r(F(sum(s['Sequential']['TA_suspect']), 148), 2)) == '0.22')
    return out


if __name__ == '__main__':
    pdf = sys.argv[sys.argv.index('--pdftext') + 1] if '--pdftext' in sys.argv else None
    a = scm2016()
    b = mfw2012(pdf)
    json.dump(a, open(os.path.join(HERE, 'scm2016_table1.json'), 'w'), indent=1)
    json.dump(b, open(os.path.join(HERE, 'mfw2012_exp2.json'), 'w'), indent=1)
    print('wrote scm2016_table1.json and mfw2012_exp2.json')
    print('%d failed' % len(FAILS))
    sys.exit(1 if FAILS else 0)
