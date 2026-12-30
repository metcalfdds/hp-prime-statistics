"""test_DesignChooser.py -- the four-point standard (verify/standard/README.md) for DesignChooser. There are no numbers to work out: every answer of every question is followed to its page, and every path to a design is walked and compared with the table written here."""
from kit_number import *
L = Lab('programs/DesignChooser_beta_ver07.txt', 'DESIGNCHOOSER'); D = S; E_ = K(4); DR = [0]
for k in ('vqDrawQ', 'vqDrawD', 'vqDrawL'): L.wrap(k, lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a))
A = lambda i: TAP(100, 72 + 36 * (i - 1) + 15); R_ = lambda i: TAP(100, 22 + 21 * (i - 1) + 9); QUIT = [D(6), P(4)]
def run(ev, end=QUIT, **k): DR[0] = 0; return L.run([K(1)] + ev + list(end), tmax=30, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
NAME = ('A true experiment', 'A quasi-experiment', 'An interrupted time series', 'A panel study', 'A cross-sectional study', 'A survey', 'A study of existing records', 'Field research', 'An evaluation')
# the answers of each question, and the page each one leads to (11 to 19 = design 1 to 9)
TREE = {1: (2, 4, 18, 19), 2: (3, 5), 3: (11, 12), 4: (17, 16, 18), 5: (13, 12, 6), 6: (14, 15)}
WORD = {1: ('a cause', 'how common', 'an experience', 'a program'), 2: ('you decide', 'not yours to give'), 3: ('at random', 'the groups exist'), 4: ('in records', 'ask people', 'watch'), 5: ('a long record', 'a similar group', 'neither'), 6: ('the same people', 'measured once')}
print('1. Every path')
def walk(page=1, ev=(), path=(1,), words=()):
    for i, to in enumerate(TREE[page]):
        e, p, w = ev + (A(i + 1),), path + (to,), words + (WORD[page][i],)
        if to > 10: yield e, p, w
        else: yield from walk(to, e, p, w)
q = []; n = 0; seen = set()
for ev, path, w in walk():
    r = run(list(ev)); n += 1; seen.add(path[-1]); T = txt(r, pages(r)[-1])
    if bad(r) or [int(x) for x in r.G['DC_VALS']] != list(path) or T[0] != NAME[path[-1] - 11] or r.ret != 'DesignChooser: design %d of 9, %s; see DC_VALS' % (path[-1] - 10, NAME[path[-1] - 11]): q.append((path, bad(r), r.G['DC_VALS'], T[0], r.ret))
    for i in range(1, len(ev)):
        if 'So far: ' + ', '.join(w[:i]) not in ' | '.join(t for p in pages(r) for t in txt(r, p)): q.append((path, w[:i]))
C.ok('%d paths: each ends at its design, with the words so far and DC_VALS' % n, not q and n == 11, q[:3]); C.ok('all nine designs are reached by answers', seen == set(range(11, 20)), seen); C.ok('help 1: at most four questions', max(len(p) - 1 for _, p, _ in walk()) == 4)
r = run([A(1), A(2), A(2)]); C.ok('a law that one city has and a similar city has not: a quasi-experiment', has(r, 'What do you have from before the', 'A few counts, and a similar group that it did not happen to.') and txt(r, pages(r)[-1])[0] == NAME[1])
r = run([A(4), D(3), A(1), A(1)]); C.ok('Cause on the page of the evaluation leads to the questions for a cause', [int(x) for x in r.G['DC_VALS']] == [1, 19, 2, 3, 11], r.G['DC_VALS'])
print('2. The list, the keys and the way back')
q = [i for i in range(1, 10) if [int(x) for x in run([D(4), R_(i)]).G['DC_VALS']] != [1, 20, 10 + i]]; C.ok('the list opens each of the nine designs', not q, q); r = run([D(6), P(2)]); C.ok('and it stands in the menu', r.G['DC_VALS'] == [1, 20] and r.ret == 'DesignChooser: no design was on the page; see DC_VALS')
r = run([A(1), A(2), D(1), E_], end=(E_,)); C.ok('Back and Esc go one page back, and Esc on the first page ends', not bad(r) and r.ended and r.G['DC_VALS'] == [1]); r = run([A(1), A(2), D(2)]); C.ok('Start goes to the first question', r.G['DC_VALS'] == [1]); r = run([A(1), A(1), D(6), P(1)]); C.ok('and Start again in the menu', r.G['DC_VALS'] == [1])
def menu(r, i=-1): return next(x[1] for x in r.screens[pages(r)[i]][1] if x[0] == 'M')
r = run([]); C.ok('on the first question Back and Start are empty', list(menu(r))[:4] == ['', '', '', 'List'], menu(r)); r = run([A(1)]); C.ok('and there on the second', list(menu(r))[:2] == ['Back', 'Start'])
r = run([K(33), K(47), D(1), D(2), D(3), TAP(100, 40), TAP(100, 107), TAP(3, 90)]); C.ok('a key or a tap without a job draws nothing', not bad(r) and DR[0] == 1 and r.G['DC_VALS'] == [1], DR); r = run([D(4), D(4), TAP(100, 41)]); C.ok('nor does one on the list', DR[0] == 2 and r.G['DC_VALS'] == [1, 20], DR)
r = run([A(1), A(2), A(1), D(4), R_(3), D(4)] * 6); C.ok('the path never grows without end', not bad(r) and len(r.G['DC_VALS']) <= 6, r.G['DC_VALS'])
print('3. The words')
T = lambda d: ' '.join(txt(run([D(4), R_(d)]), -1 if 0 else pages(run([D(4), R_(d)]))[-1]))
C.ok('the time series is one kind of quasi-experiment', 'It is one kind of quasi-experiment.' in T(3)); C.ok('places at their worst tend to get better', 'at their worst tend to get better anyway.' in T(9)); q = [d for d in range(1, 10) if not ('Try: ' in T(d) and (d == 9 or 'Strong point' in T(d) and 'Weak point' in T(d)))]; C.ok('each design has a strong point, a weak point and programs to try', not q, q)
import glob
P_ = {os.path.basename(f).split('_')[0] for f in glob.glob(REPO + 'programs/*.txt')}; q = [w for d in range(1, 10) for w in re.findall(r'\b[A-Z]\w*(?:Lab|Viz|Load|Catcher)\b', T(d)) if w not in P_]; C.ok('every program named on a page exists', not q, q)
for ev, p in (([], 1), ([D(4), R_(2)], 2), ([D(4), R_(8)], 1)): r = run(ev + [D(5), E_]); C.ok('Help opens at page %d' % p, not bad(r) and has(r, 'help %d/3' % p))
r = run([D(5), K(8), K(8), K(7), E_]); C.ok('right goes on, left goes back', re.findall(r'help (\d)/3', ' '.join(txt(r, i)[0] for i in pages(r))) == list('1232')); C.ok('the opening page: what to do, and a guide', has(r, 'What kind of study could answer your research', 'A guide, and no rule for a real study.', 'Teaching aid only. Not validated for clinical, forensic, or legal use.'))
layout(L); C.end()
