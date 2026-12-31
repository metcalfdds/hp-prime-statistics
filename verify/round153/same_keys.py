#!/usr/bin/env python3
"""same_keys.py: round 153, in the PC runner (a simulation, not the calculator).  CICatcher beta ver10 is run beside
beta ver09 (read from git at BASE) with the same keys, the same taps, and the same random numbers:

  1. 308 sessions: each kind of interval (z, t, Wald, Wilson, Exact, and a tolerance interval that holds 90, 95, or
     99 %), with +1, +10, and +50, a picked line and a tapped one, the level by the keys, by Conf, and by the right
     edge, a new n, Reset, all eight pages of Help, and Quit by the menu and by Esc.  In every session every line,
     rectangle, and dot of every screen is the same in both versions, every text stands at the same place in the same
     font and color, and each text is the same or is one that this round changed, with exactly its new words.
  2. The numbers are the same: the samples, each interval's estimate and SD, which lines are hits, the counts, and what
     goes back to Home in CQ_TOTAL, CQ_HITS, and CQ_COVER.  The sentence that comes back is the same but for "lines
     were hits" where it said "caught the truth".
  3. Help: the eight pages of both versions, line for line.  The lines that changed are the ones in SPANS below, each
     new line in the color of the line it replaces, and nothing on a page lies on another text or runs past an edge.
  4. None of the old words is left on any screen of the 308 sessions: "Promise", "caught", "catch", "truth".
  5. Roger's rule for the screens (round 81): no text that a program of programs/ puts on the screen says "chance", and
     "share" is there only as a verb.  Four references to the magazine Chance stay.  One line of BayesTree and two of
     GaltonBoard are leftovers that round 146 found and left as they are (the programs are held; the check names them).
Prints one line a check; exit 1 at any FAIL."""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
sys.path[:0] = [R + 'verify/standard/tests', R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
BASE = '299cedd'
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))['CICatcher']
MU = '\u03bc'; OLDV, NEWV = 'beta ver09', B['version']
# (ty, truth, sigma, n, level, tolerance)
KINDS = [(1, 100, 15, 10, .95, 0), (2, 100, 15, 10, .95, 0), (3, .1, 0, 20, .95, 0), (4, .1, 0, 20, .95, 0), (5, .1, 0, 20, .95, 0), (2, 100, 15, 10, .95, .9), (2, 100, 15, 10, .95, .95),
         (2, 100, 15, 10, .95, .99), (4, .38, 0, 100, .95, 0), (2, -9999.12, 999.123, 7, .999, .99), (1, 0, 1000, 3, .75, 0)]
SEEDS = (1, 7)
# the lines of Help that changed: (page, old lines, new lines); "%s" is the proportion of a tolerance run (90 %, 95 %, 99 %)
SPANS = [
    (1, ['The green line is the truth (' + MU + ' or p): the method never sees it. A', 'blue line caught it (the interval contains it); a red line missed it.'],
        ['The green line is the true value (' + MU + ' or p). The method never', 'sees it. A blue line captured it. A red line missed it.']),
    (1, ['The 95 % is the proportion of intervals the METHOD catches in', 'the long run, not a property of any one interval. Keep adding', "samples: the 'all' rate at the top of the screen settles near the", 'confidence level.'],
        ["The 95 % is the METHOD's batting average: the proportion of its", 'intervals that capture the true value in the long run. It is not a', "property of any one interval. Keep adding samples: the 'all' rate",
         'at the top of the screen is the batting average so far. It settles', 'near the confidence level.']),
    (1, ['Any one interval either caught ' + MU + ' or missed it.'], ['Any one interval is a hit or a miss: it captured ' + MU + ', or it missed it.']),
    (1, ["So say 'we are 95 % confident' -- meaning the method catches", "the truth 95 % of the time -- not 'a 95 % probability that " + MU + ' is', "in THIS interval'."],
        ["So say 'we are 95 % confident' -- meaning the method captures", "the true value 95 % of the time -- not 'a 95 % probability that " + MU, "is in THIS interval'."]),
    (2, ['value, so EVERY line grows, red lines turn blue, and the', 'proportion caught rises. 99 % catches more, but its longer lines'],
        ['value, so EVERY line grows, red lines turn blue, and the batting', 'average rises. 99 % captures more, but its longer lines']),
    (2, ['z with s at n = 10 would catch only 91.8 %.'], ['z with s at n = 10 would capture only 91.8 %.']),
    (3, ['at p = 0.10, n = 20 Wald catches only 87.6 % (exact binomial; it', 'claims 95 %).'], ['at p = 0.10, n = 20 Wald captures only 87.6 % (exact binomial;', 'it claims 95 %).']),
    (4, ['A count has only n + 1 possible values, so no interval can catch', 'exactly 95 % at every p.'], ['A count has only n + 1 possible values, so no interval can', 'capture exactly 95 % at every p.']),
    (4, ['At p = 0.10, n = 20 it catches 98.9 % (Wilson 95.7 %, and'], ['At p = 0.10, n = 20 it captures 98.9 % (Wilson 95.7 %, and']),
    (4, ['Wald 87.6 %); at 80 % or 90 % it still catches 95.7 %.'], ['Wald 87.6 %); at 80 % or 90 % it still captures 95.7 %.']),
    (5, ['The level is the proportion of samples whose line holds its', "%s: the 'all' rate at the top settles near it."], ['The level is the batting average: the proportion of samples', "whose line holds its %s. The 'all' rate at the top settles near it."]),
    (6, ['catches the truth 95 % of the time.'], ['captures the true value 95 % of the time.']),
    (6, ['this interval caught it or it did not.'], ['this interval captured it or it did not.']),
]
STATE = ['CQ_TOTAL', 'CQ_HITS', 'CQ_COVER', 'CQTOT', 'CQHIT', 'CQRAW', 'CQEST', 'CQSD', 'CQCAT', 'CQHIST', 'CQL', 'CQVIS', 'CQN', 'CQSEL', 'CQTYPE', 'CQTOL', 'CQTP']
OLDWORDS = re.compile(r'Promise|promise|caught|catch|truth')
u = lambda s: s.replace('\u2212', '-')


def new_line(t):
    "the new text of an old text outside Help, or the text itself"
    if t == OLDV: return NEWV                                                                  # the label on the first screen
    m = re.fullmatch(r'caught (.*\),)', t)
    if m: return 'hits: ' + m[1]
    if t.endswith(', caught'): return t[:-len(', caught')] + ', a hit'
    m = re.fullmatch(r'Promise: in the long run about ([\d,]+) of (100|1,000) lines hold (\d+) % \(blue\)\.', t)
    if m: return 'Batting average: about %s hits in %s. A hit holds %s %% or more.' % m.groups()
    m = re.fullmatch(r'Promise: in the long run about ([\d,]+) of (100|1,000) lines catch (?:%s|p) \(blue\)\.' % MU, t)
    if m: return 'Batting average: in the long run, about %s hits (blue) in %s.' % m.groups()
    m = re.fullmatch(r'Promise: about ([\d,]+) of (100|1,000) lines catch p; Wald often catches fewer\.', t)
    if m: return 'Target batting average: %s hits in %s, but Wald often falls short.' % m.groups()
    m = re.fullmatch(r'Promise: about ([\d,]+) of (100|1,000) lines catch p, on average over p\.', t)
    if m: return 'Batting average: about %s hits in %s, averaged over every p.' % m.groups()
    m = re.fullmatch(r'Promise: ([\d,]+) of (100|1,000) lines catch p, or more \(Exact\)\.', t)
    if m: return 'Batting average: at least %s hits (blue) in %s, whatever p is.' % m.groups()
    return t


def help_page(old, tol):
    "the lines of a page of Help as beta ver10 should show them, from beta ver09's: [(text, color)], and the spans used"
    n = next((int(m[1]) for t, _ in old for m in [re.match(r'CICatcher help (\d)/8', t)] if m), 0); out = list(old); used = []
    for k, (pg, a, b) in enumerate(SPANS):
        if pg != n: continue
        a = [x % tol if '%s' in x else x for x in a]; b = [x % tol if '%s' in x else x for x in b]; T = [t for t, _ in out]
        at = [i for i in range(len(T) - len(a) + 1) if T[i:i + len(a)] == a]
        if len(at) != 1: return None, ('span %d found %d times on page %d' % (k, len(at), n))
        i = at[0]; cols = {c for _, c in out[i:i + len(a)]}
        if len(cols) != 1: return None, ('span %d has more than one color' % k)
        c = cols.pop(); out[i:i + len(a)] = [(x, c) for x in b]; used.append(k)
    return out, used


def sessions(kind):
    from kit_lab import K, P, S, F, TAP
    ty, tr, sg, n, lv, tol = kind
    A = ([P(6), P({.9: 1, .95: 2, .99: 3}[tol]), F(tr, sg, n, lv)] if tol else [P(ty), F(tr, sg, n, lv) if ty <= 2 else F(tr, n, lv)])
    n2 = 20 if n != 20 else 30
    return [('nothing drawn', A, None), ('+50', A + [S(3)], None), ('+50, +10, and +1', A + [S(3), S(2), S(1)], None), ('the minus and plus keys', A + [K(45), K(50), K(45)], None),
            ('picked lines', A + [S(3)] + [K(8)] * 3 + [K(7)], None), ('a tapped line, then the panel', A + [S(3), TAP(150, 60), TAP(150, 205)], None), ('tapped lines down the stack', A + [S(3), TAP(150, 40), TAP(150, 90), TAP(150, 140), TAP(150, 170)], None),
            ('Up six times, Down three', A + [S(3)] + [K(2)] * 6 + [K(12)] * 3, None), ('Conf: 80 %, then 99 %', A + [S(3), S(4), P(1), S(4), P(4)], None), ('the right edge', A + [S(3), TAP(315, 40), TAP(315, 150)], None),
            ('a new n', A + [S(3), S(5), F(n2), S(2)], None), ('Reset', A + [S(3), S(6), P(2), S(2)], None), ('Help, eight pages', A + [S(3), S(6), P(3)] + [K(1)] * 9, None),
            ('Quit by the menu', A + [S(3), S(6), P(4)], ())]


def one(job):
    "one kind of interval and one seed: both versions through every session; returns what was counted and every fault"
    ki, seed, old = job
    import ppl
    from kit_lab import Lab, K
    import test_FirstRun as tf
    kind = KINDS[ki]; tol = '%d %%' % round(100 * kind[5]) if kind[5] else '90 %'
    Lo, Ln = Lab(old, 'CICATCHER'), Lab(R + B['file'], 'CICATCHER'); bad = []; cnt = dict(sessions=0, screens=0, texts=0, changed=0, help=0, spans=set(), rets=[], hits=0)
    for name, ev, end in sessions(kind):
        ev = [K(1)] + ev + list((K(4),) if end is None else end); o = Lo.run(ev, seed=seed, tmax=60); w = Ln.run(ev, seed=seed, tmax=60); cnt['sessions'] += 1; f = lambda *a: bad.append((ki, seed, name) + a)
        if o.err or w.err or o.left or w.left or o.msgs != w.msgs: f('err', o.err, w.err, o.left, w.left, o.msgs, w.msgs)
        if len(o.screens) != len(w.screens): f('screens', len(o.screens), len(w.screens)); continue
        for (ko, so, *_), (kw, sw, *_) in zip(o.screens, w.screens):
            cnt['screens'] += 1
            if ko != kw: f('kind', ko, kw)
            if [p for p in so if p[0] != 'T'] != [p for p in sw if p[0] != 'T']: f('drawing', ko)
            to = [p for p in so if p[0] == 'T' and str(p[1]).strip()]; tn = [p for p in sw if p[0] == 'T' and str(p[1]).strip()]; cnt['texts'] += len(tn)
            for p in tn:
                if OLDWORDS.search(str(p[1])): f('old word', p[1])
            if any(str(p[1]).startswith('CICatcher help') for p in to):
                cnt['help'] += 1; want, used = help_page([(u(str(p[1])), p[5]) for p in to], tol)
                if want is None: f('help', used); continue
                cnt['spans'] |= set(used); got = [(u(str(p[1])), p[5]) for p in tn]
                if got != want: f('help page', [x for x in got if x not in want][:3], [x for x in want if x not in got][:3])
                if {(p[2], p[4], p[6]) for p in to[1:-1]} != {(p[2], p[4], p[6]) for p in tn[1:-1]} or to[0][2:7] != tn[0][2:7] or to[-1][2:7] != tn[-1][2:7]: f('help: place or font', ko)
                yo, yn = [p[3] for p in so if p[0] == 'T'][1:-1], [p[3] for p in sw if p[0] == 'T'][1:-1]              # the blank lines too
                if yn[:len(yo)] != yo[:len(yn)] or len(set(b - a for a, b in zip(yn, yn[1:]))) > 1 or yn[-1] > 205: f('help: rows', yo, yn)
                if tf.fit(sw): f('help: fit', tf.fit(sw)[:2])
                continue
            if len(to) != len(tn): f('texts', ko, len(to), len(tn)); continue
            for a, b in zip(to, tn):
                if a[2:7] != b[2:7]: f('place', a[1:7], b[1:7])
                x, y = u(str(a[1])), u(str(b[1]))
                if x != y:
                    cnt['changed'] += 1
                    if new_line(x) != y: f('text', x, y)
                elif new_line(x) != x: f('unchanged', x)
        go, gn = {k: o.G.get(k) for k in STATE}, {k: w.G.get(k) for k in STATE}
        if go != gn: f('state', [k for k in STATE if go[k] != gn[k]])
        if not isinstance(w.ret, str) or str(o.ret).replace(' caught the truth (', ' lines were hits (') != w.ret: f('returned', o.ret, w.ret)
        cnt['rets'].append(w.ret); cnt['hits'] += ' lines were hits (' in str(w.ret)
    cnt['spans'] = sorted(cnt['spans']); return cnt, bad


N = [0, 0]


def ok(name, good, detail=''):
    N[0] += 1; N[1] += not good; print('%s  %s%s' % ('PASS' if good else 'FAIL', name, ('  [%s]' % str(detail)[:700]) if detail not in ('', [], ()) else '')); return good


if __name__ == '__main__':
    tmp = tempfile.mkdtemp(prefix='r153_'); old = os.path.join(tmp, os.path.basename(B['old'])).replace('\\', '/')
    open(old, 'wb').write(subprocess.run(['git', '-C', R, 'show', BASE + ':' + B['old']], capture_output=True, check=True).stdout)
    jobs = [(ki, s, old) for ki in range(len(KINDS)) for s in SEEDS]
    with ProcessPoolExecutor(min(len(jobs), os.cpu_count())) as ex: res = list(ex.map(one, jobs))
    bad = [b for _, bb in res for b in bb]; tot = lambda k: sum(c[k] for c, _ in res); kinds = lambda *w: [b for b in bad if b[3] in w]
    print('1. the same keys, taps, and random numbers in both versions')
    ok('%d sessions (%d kinds of interval, %d seeds, 14 runs of keys and taps), %d screens: no error, no key left over, and the same message boxes' % (tot('sessions'), len(KINDS), len(SEEDS), tot('screens')), tot('sessions') == 308 and not kinds('err', 'screens', 'kind'), kinds('err', 'screens', 'kind')[:2])
    ok('every line, rectangle, and dot of every screen is the same', not kinds('drawing'), kinds('drawing')[:2])
    ok('%d texts: each at the same place, in the same font, color, and width' % tot('texts'), not kinds('place', 'texts', 'help: place or font', 'help: rows'), kinds('place', 'texts', 'help: place or font', 'help: rows')[:2])
    ok('outside Help %d texts differ, and each is the new header ("hits:"), the new end of a picked line (", a hit"), or the batting average line of its kind of interval, with the same numbers' % tot('changed'), tot('changed') > 600 and not kinds('text', 'unchanged'), kinds('text', 'unchanged')[:3])
    print('2. the numbers')
    ok('the samples, the estimates, the SDs, the hits, the counts, the level, and CQ_TOTAL, CQ_HITS, and CQ_COVER are the same after every session', not kinds('state'), kinds('state')[:2])
    rets = sorted({str(r) for c, _ in res for r in c['rets']})
    ok('the sentence that comes back is the same but for "lines were hits" (%d of the %d sessions end with it, the others with a tolerance run\'s sentence or with no interval drawn)' % (tot('hits'), tot('sessions')), not kinds('returned') and tot('hits') > 150, kinds('returned')[:2])
    print('3. Help')
    sp = sorted({k for c, _ in res for k in c['spans']})
    ok('%d pages of Help were shown; the %d changed places are on pages 1 to 6, each new line is in the color of the line it replaces, and every other line is the same' % (tot('help'), len(SPANS)), tot('help') == 8 * len(jobs) and sp == list(range(len(SPANS))) and not kinds('help', 'help page'), kinds('help', 'help page')[:2] or ([] if sp == list(range(len(SPANS))) else sp))
    ok('nothing on a page of Help lies on another text or runs past an edge, and the last line stands above the line at the foot', not kinds('help: fit', 'help: rows'), kinds('help: fit', 'help: rows')[:2])
    print('4. the old words')
    ok('no text of the %d screens says "Promise", "caught", "catch", or "truth"' % tot('screens'), not kinds('old word'), kinds('old word')[:3])
    print('5. the two words of round 81')
    code = lambda t: [l for l in t.replace('\r', '').split('\n') if not l.lstrip().startswith('//')]
    VERBS = ['if both groups share one curve', 'the two groups share one survival curve', 'Tied values share the average of the ranks', 'group, share ancestors', 'Many people share', '10,000 people share the', 'red squares share the highest count', 'in the same subpopulation share', 'Both panels share ONE x-axis']
    NAMES = ['Chance 12(3)', 'faking data.  Chance', 'Chance 22(4)', 'automated.  Chance']                # the magazine
    KNOWN = [('BayesTree_beta_ver13.txt', '   (agreement beyond chance)'), ('GaltonBoard_beta_ver10.txt', 'smaller: many chances to bounce right, each one unlikely.'),
             ('GaltonBoard_beta_ver10.txt', 'So counts of rare events with many chances, such as wrong')]         # found on 29 Dec 2026 (round 146), for the next versions of the two
    QT = re.compile(r'"((?:[^"\\\n]|\\.)*)"'); left = []; verbs = files = 0
    for fn in sorted(os.listdir(R + 'programs')):
        if not fn.endswith('.txt'): continue
        files += 1
        for l in code(open(R + 'programs/' + fn, encoding='utf-8').read()):
            for t in QT.findall(l):
                if re.search(r'\b(shares?|chances?)\b', t, re.I):
                    if any(v in t for v in VERBS + NAMES): verbs += 1
                    else: left.append((fn, t))
    mine = [t for fn, t in left if fn.startswith('CICatcher')]
    ok('the quoted texts of CICatcher beta ver10: no "share" and no "chance"', not mine and not any(re.search(r'\b(shares?|chances?)\b', t, re.I) for l in code(open(R + B['file'], encoding='utf-8').read()) for t in QT.findall(l)), mine)
    ok('the quoted texts of the %d programs: "share" only as a verb and "Chance" only as the magazine\'s name (%d places), but for %d known leftovers' % (files, verbs, len(KNOWN)), left == KNOWN and files == 71 and verbs == len(VERBS) + 4, left[:4])
    for b in bad[:12]: print('    ', str(b)[:600])
    print('%d checks, %d failed' % (N[0], N[1])); sys.exit(1 if N[1] else 0)
