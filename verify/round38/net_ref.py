#!/usr/bin/env python3
"""net_ref.py -- NetLab's arithmetic worked again in Python with exact fractions (round 38, 30 Nov 2026).

A network of n boxes, each with two states and at most one arrow into it.  A row is one combination of states, one
for each box; the first box changes slowest, as in a tree of chances, so row r (from 1) has box b in state
((r - 1) // 2^(n - b)) % 2 + 1.  A row's chance is the product, box by box, of the box's table: its chance of its
first state (a box with no arrow into it), or its chance of its first state when the box above is in its first state
(a) or in its second state (b); the chance of a second state is 1 minus that.  What is known is a list of 0 (nothing),
1 or 2 for each box.  Each state's chance now is the sum of the rows that agree with what is known and have that
state, divided by the sum of all the rows that agree (the chance of what is known).

Run as a script, it checks every number that the two sources print from their tables (networks.json) and prints
one line for each; it ends with the count of failures.
"""
import json, os, sys
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
REC = json.load(open(os.path.join(HERE, 'networks.json'), encoding='utf-8'))


def net(name, row=None, tables=None):
    """the network as a dict: names, states, up (0 for none), a, b (Fractions), question box and state; for the DNA
    network, row is a row of Table 13.8 (1 to 8), which sets its tables; tables={box: (a, b)} overrides"""
    r = REC[name]
    N = {'name': name, 'n': len(r['boxes']), 'names': [b['name'] for b in r['boxes']],
         'sa': [b['states'][0] for b in r['boxes']], 'sb': [b['states'][1] for b in r['boxes']],
         'up': [b['up'] for b in r['boxes']], 'a': [Fr(b['a']) for b in r['boxes']],
         'b': [Fr(b['b']) if b['b'] is not None else Fr(0) for b in r['boxes']],
         'qb': r['question']['box'], 'qs': r['question']['state']}
    if name == 'dna':
        t = r['table13_8_p426'][(row or r['start_row']) - 1]
        o1, o2 = t['odds']
        N['a'][0] = Fr(o1, o1 + o2); N['b'][1] = Fr(t['rmp']); N['b'][2] = Fr(t['fpp'])
    for k, (a, b) in (tables or {}).items():
        N['a'][k - 1] = Fr(a); N['b'][k - 1] = Fr(b)
    return N


def state(N, r, b):
    return ((r - 1) // 2 ** (N['n'] - b)) % 2 + 1


def row_factors(N, r):
    """the numbers of the tables that row r multiplies, box by box"""
    out = []
    for b in range(1, N['n'] + 1):
        s = state(N, r, b)
        c = N['a'][b - 1]
        if N['up'][b - 1] > 0 and state(N, r, N['up'][b - 1]) == 2:
            c = N['b'][b - 1]
        out.append(c if s == 1 else 1 - c)
    return out


def row_p(N, r):
    p = Fr(1)
    for f in row_factors(N, r):
        p *= f
    return p


def agrees(N, r, kn):
    return all(k == 0 or state(N, r, b) == k for b, k in enumerate(kn, 1))


def sums(N, kn):
    """(the chance of what is known, [sum with each box in state 1], [sum in state 2])"""
    e = Fr(0); s1 = [Fr(0)] * N['n']; s2 = [Fr(0)] * N['n']
    for r in range(1, 2 ** N['n'] + 1):
        if agrees(N, r, kn):
            p = row_p(N, r); e += p
            for b in range(1, N['n'] + 1):
                if state(N, r, b) == 1: s1[b - 1] += p
                else: s2[b - 1] += p
    return e, s1, s2


def chances(N, kn):
    """each box's chances of its two states, given what is known (None when it cannot happen)"""
    e, s1, s2 = sums(N, kn)
    if e == 0: return None
    out = []
    for b in range(N['n']):
        if kn[b] == 1: out.append((Fr(1), Fr(0)))
        elif kn[b] == 2: out.append((Fr(0), Fr(1)))
        else: out.append((s1[b] / e, s2[b] / e))
    return out


def question(N, kn):
    """{'before', 'now', 'odds', 'lr', 'for', 'against', 'fb', 'ab', 'pe'} for the question's state; odds and lr are
    None when they do not exist (the question known, nothing against it or for it, a chance before of 0)"""
    q, qs = N['qb'], N['qs']
    e0, a0, z0 = sums(N, [0] * N['n'])
    fb, ab = (a0, z0) if qs == 1 else (z0, a0)
    fb, ab = fb[q - 1], ab[q - 1]
    e, a, z = sums(N, kn)
    f, g = (a, z) if qs == 1 else (z, a)
    f, g = f[q - 1], g[q - 1]
    out = {'before': fb / e0, 'now': (f / e) if e else None, 'for': f, 'against': g, 'fb': fb, 'ab': ab, 'pe': e,
           'odds': None, 'lr': None}
    if kn[q - 1] == 0 and f > 0 and g > 0:
        out['odds'] = f / g
        if fb > 0 and ab > 0:
            out['lr'] = (f / fb) / (g / ab)
    return out


def steps(N, order, kn):
    """the question's chance before anything is known and after each box of order (with its state in kn), and the
    factor by which each step multiplies the odds (None when the odds before or after do not exist)"""
    out = []
    k = [0] * N['n']
    prev = None
    for i in [None] + list(order):
        if i is not None: k[i - 1] = kn[i - 1]
        e, a, z = sums(N, k)
        f, g = (a, z) if N['qs'] == 1 else (z, a)
        f, g = f[N['qb'] - 1], g[N['qb'] - 1]
        o = (f / g) if (g > 0 and f > 0) else None
        fac = (o / prev) if (o is not None and prev is not None) else None
        out.append({'box': i, 'p': f / e, 'odds': o, 'factor': fac, 'f': f, 'g': g})
        prev = o
    return out


def pct(v, d=2):
    return '%.*f' % (d, round(float(v) * 100, d))


def main():
    fails = []

    def ok(name, cond, detail=''):
        print(('PASS ' if cond else 'FAIL ') + name + ('' if cond else '   ' + str(detail)))
        if not cond: fails.append(name)

    cab = net('cab'); pr = REC['cab']['printed']
    none = [0, 0, 0, 0]
    ch0 = chances(cab, none)
    fig87 = {cab['names'][i]: [pct(ch0[i][0]), pct(ch0[i][1])] for i in range(4)}
    ok('Figure 8.7 (p. 174): the chances before anything is known, with two decimals, %s' % fig87, fig87 == pr['fig87_p174_before'])
    ok('p. 168: 62%% of the cabs white and 38%% blue: 0.8 x 0.7 + 0.2 x 0.3 = %s' % ch0[1][0], ch0[1] == (Fr(62, 100), Fr(38, 100)))
    w = chances(cab, [0, 0, 2, 0])
    ok('p. 170: the witness says blue with a chance of 0.39 (%s)' % ch0[2][1], ch0[2][1] == Fr(39, 100) and pr['p170_witness_blue_before'] == '0.39')
    ok('Figure 8.3 (p. 170): after the witness says blue, the cab is white %s%% and blue %s%%' % (pct(w[1][0]), pct(w[1][1])),
       [pct(w[1][0]), pct(w[1][1])] == pr['fig83_p170_after_witness_blue']['Cab color'] and '%.2f' % float(w[1][1]) == pr['eq85_p171_after_witness_blue'])
    eq = net('cab', tables={1: ('1/2', 0)})
    ce = chances(eq, none); we = chances(eq, [0, 0, 2, 0])
    ok('Table 8.3 (p. 171): with each color at 0.5 (the fleets equal), the witness says blue with 0.45 and the cab is blue after it with 0.78 (%s, %s)'
       % (ce[2][1], '%.4f' % float(we[1][1])), ce[1] == (Fr(1, 2), Fr(1, 2)) and '%.2f' % float(ce[2][1]) == pr['table83_p171_equal']['witness_blue']
       and '%.2f' % float(we[1][1]) == pr['table83_p171_equal']['blue_after'])
    qw = question(cab, [0, 0, 2, 0])
    ok('(8.7), p. 171: the LR of the witness who says blue is 0.7 / 0.2 = 3.5 (%s)' % qw['lr'], qw['lr'] == Fr(7, 2) and pr['eq87_p171_lr'] == '3.5')
    b2 = chances(cab, [0, 0, 2, 2])
    ok('p. 172 and Figure 8.8 (p. 175): with the witness and the flake, the cab is blue %s%% (the text: 95%%), the fleet WHITE %s%% (the text, p. 174: 65%%)'
       % (pct(b2[1][1]), pct(b2[0][0])), [pct(b2[0][0]), pct(b2[0][1])] == pr['fig88_p175_after_both']['Fleet']
       and [pct(b2[1][0]), pct(b2[1][1])] == pr['fig88_p175_after_both']['Cab color'] and round(float(b2[1][1]) * 100) == 95
       and float(b2[0][0]) > 0.645 - 0.0001 and pr['p174_fleet_white_after_both'] == '65%')
    q2 = question(cab, [0, 0, 2, 2])
    ok('the two LRs multiply, 3.5 x 9 = 31.5 (%s), because given the cab the witness and the flake do not depend on each other' % q2['lr'], q2['lr'] == Fr(63, 2))
    # every factor of the cab network is the same in every order
    import itertools
    same = True
    for kn in itertools.product([0, 1, 2], repeat=4):
        if kn[1] != 0: continue
        known = [i + 1 for i in range(4) if kn[i]]
        facs = {}
        for order in itertools.permutations(known):
            for st in steps(cab, order, list(kn))[1:]:
                facs.setdefault(st['box'], set()).add(st['factor'])
        same = same and all(len(v) == 1 for v in facs.values())
    ok('in the cab network every piece of evidence has the same LR in every order in which it is made known (all 27 sets of what is known, every order)', same)
    # the DNA network: the eight rows of Table 13.8
    rows = REC['dna']['table13_8_p426']
    for i, t in enumerate(rows, 1):
        N = net('dna', row=i)
        q = question(N, [0, 0, 1])
        g, e_ = Fr(t['rmp']), Fr(t['fpp'])
        lr_formula = 1 / (g + e_ * (1 - g))
        printed = Fr(t['printed'].replace(' ', ''))
        rel = abs(q['odds'] - printed) / printed
        ok('Table 13.8 (p. 426), row %d: odds %d:%d, RMP %s, FPP %s: NetLab\'s odds after a reported match %.6g (printed %s, %.2g apart), LR %.8g = 1 / (RMP + FPP x (1 - RMP))'
           % (i, t['odds'][0], t['odds'][1], t['rmp'], t['fpp'], float(q['odds']), t['printed'], float(rel), float(q['lr'])),
           q['lr'] == lr_formula and q['odds'] == Fr(t['odds'][0], t['odds'][1]) * lr_formula and rel < Fr(1, 100))
    N = net('dna', row=2)
    ok('the DNA network: once the profiles are known to match, the report adds nothing (its factor is 1)',
       steps(N, [2, 3], [0, 1, 1])[2]['factor'] == 1)
    ok('the DNA network: a reported match with profiles that differ cannot happen when the FPP is 0 (row 1), and can when it is 1E-4 (row 2)',
       chances(net('dna', row=1), [0, 2, 1]) is None and chances(net('dna', row=2), [0, 2, 1]) is not None)
    print('%d failed' % len(fails))
    return fails


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
