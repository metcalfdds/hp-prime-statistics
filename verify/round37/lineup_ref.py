#!/usr/bin/env python3
"""LineupLab's arithmetic worked again in Python, from the sources and the formulas, not from the program (round 37).

Exact fractions throughout.  For each kind of lineup of a study:
  - the counts at each level of confidence: culprit choices in lineups with the culprit (c), and choices that count
    against an innocent suspect in lineups without the culprit (f): the choices of a named innocent suspect, or the
    choices of anyone, which are divided by the number of people in a lineup, m (Seale-Carlisle and Mickes 2016,
    "now standard": filler IDs divided by the number of line-up members);
  - at each level and above: the correct ID rate HR = (culprit choices) / (lineups with the culprit), the false ID
    rate FAR = (f / m) / (lineups without the culprit), and the diagnosticity ratio DR = HR / FAR (Handbook of
    Forensic Statistics, 2020, equation 21.1, p. 507);
  - the ROC curve: (0, 0), then (FAR, HR) from the highest level down to the lowest;
  - the partial area under it, by trapezoids, up to q, the smaller of the two curves' last false ID rates (the
    article's rightmost point of the UK line-up), with the curve's height at q on the straight line between the two
    points on either side of it;
  - the share of the suspect choices that were right, in a group of levels: c / (c + f/m) as the study gave them, or,
    when a share p of the lineups hold the culprit, p h / (p h + (1 - p) r), where h and r are the group's correct
    and false ID rates (Bayes' theorem).
"""
import json, os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))


def studies():
    a = json.load(open(os.path.join(HERE, 'scm2016_table1.json')))
    b = json.load(open(os.path.join(HERE, 'mfw2012_exp2.json')))
    s1 = {'levels': a['levels'], 'procs': []}
    for lu in ('US', 'UK'):
        P = a['pooled'][lu]
        s1['procs'].append({'name': lu + ' lineups', 'c': P['TP']['SID'], 'f': P['TA']['FID'], 'ntp': a['n_lineups'][lu]['TP'],
                            'nta': a['n_lineups'][lu]['TA'], 'm': a['lineup_size'][lu]})
    s2 = {'levels': b['levels'], 'procs': []}
    for pr in ('Simultaneous', 'Sequential'):
        C = b['counts'][pr]
        s2['procs'].append({'name': pr, 'c': C['TP_suspect'], 'f': C['TA_suspect'], 'ntp': b['n_lineups'][pr]['TP'],
                            'nta': b['n_lineups'][pr]['TA'], 'm': 1})
    return {1: s1, 2: s2}


def cum(proc, j):
    """culprit choices and innocent-suspect choices (f/m) at level index j and above (j from 0, levels low to high)"""
    return sum(proc['c'][j:]), F(sum(proc['f'][j:]), proc['m'])


def rates(proc, j):
    c, i = cum(proc, j)
    hr, far = F(c, proc['ntp']), i / proc['nta']
    return hr, far, (hr / far if far > 0 else None)


def roc(proc):
    """the ROC points from (0, 0) through the highest level to the lowest"""
    K = len(proc['c'])
    pts = [(F(0), F(0))]
    for j in range(K - 1, -1, -1):
        hr, far, _ = rates(proc, j)
        pts.append((far, hr))
    return pts


def area(pts, q):
    a = F(0)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 >= q:
            break
        if x1 > q:
            y1 = y0 + (y1 - y0) * (q - x0) / (x1 - x0)
            x1 = q
        a += (x1 - x0) * (y0 + y1) / 2
    return a


def y_at(pts, x):
    """the curve's height at x: on the first segment that reaches x and is not vertical"""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x1 > x0 and x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return pts[-1][1]


def q_of(procs):
    return min(roc(p)[-1][0] for p in procs)


def groups(levels, each):
    """lists of level indices: each level alone, or the article's three groups (below 70, 70 to below 90, 90 and up)"""
    K = len(levels)
    if each:
        return [[j] for j in range(K)]
    g = [[j for j in range(K) if levels[j] < 70], [j for j in range(K) if 70 <= levels[j] < 90],
         [j for j in range(K) if levels[j] >= 90]]
    return [x for x in g if x]


def group_counts(proc, g):
    return sum(proc['c'][j] for j in g), F(sum(proc['f'][j] for j in g), proc['m'])


def share_right(proc, g, p=None):
    c, i = group_counts(proc, g)
    if p is None:
        return F(c) / (c + i) if c + i > 0 else None
    h, r = F(c, proc['ntp']), i / proc['nta']
    den = p * h + (1 - p) * r
    return p * h / den if den > 0 else None


def nice(v):
    """the smallest of 1, 2 and 5 times a power of ten that is at least v (v > 0, a Fraction)"""
    e = F(1)
    while e > v:
        e /= 10
    while e * 10 <= v:
        e *= 10
    for m in (1, 2, 5, 10):
        if m * e >= v:
            return m * e


def chart_top(mx):
    """a chart's step and top: the step is nice(mx / 5), the top the first multiple of the step at or above mx; mx is
    taken as at least 1/100, so that the tick labels stay short"""
    mx = max(F(mx), F(1, 100))
    s = nice(mx / 5)
    k = -(-mx // s)
    return s, k * s


if __name__ == '__main__':
    S = studies()
    for n, s in S.items():
        print('study', n, 'levels', s['levels'])
        q = q_of(s['procs'])
        for p in s['procs']:
            pts = roc(p)
            print(' ', p['name'], 'N', p['ntp'], p['nta'], 'm', p['m'], 'area to %.5f: %.6f' % (q, area(pts, q)))
            for j in range(len(s['levels']) - 1, -1, -1):
                hr, far, dr = rates(p, j)
                print('    %3d  HR %.4f  FAR %.4f  DR %s' % (s['levels'][j], hr, far, '%.3f' % dr if dr else '-'))
            for g in groups(s['levels'], False):
                c, i = group_counts(p, g)
                print('    group %s: c %d, i %.3f, right %.4f, at p = 1/2 %.4f, 1/4 %.4f' % (
                    [s['levels'][j] for j in g], c, i, share_right(p, g), share_right(p, g, F(1, 2)), share_right(p, g, F(1, 4))))
        xs, xt = chart_top(max(roc(p)[-1][0] for p in s['procs']))
        ys, yt = chart_top(max(roc(p)[-1][1] for p in s['procs']))
        print('  chart: across step %s top %s, up step %s top %s' % (xs, xt, ys, yt))
