"""test_Sudoku.py -- the four-point standard (verify/standard/README.md) for Sudoku. References: an own solver (bit masks, all answers up to two), and the hints, the pencil marks, the plot's line and r worked out again from the board."""
import random, statistics as st
from kit_number import *
from ppl2 import Mat
FILE = 'extras/sudoku/Sudoku_beta_ver05.txt'
L = Lab(FILE, 'SUDOKU', quiet=('suBurst',)); E_ = K(4); D = S; f = L.p; DR = {}
def wt(n=0):
    "WAIT(-1): a key, or {3, x, y} for the strip and {0, x, y} for a tap above it"
    f.polled = 0; f.ticks += 500; e = f.nextev()
    if e is None: f.snap('end'); raise Done()
    f.snap('before ' + str(e)); return e[1] if e[0] == 'key' else [3 if e[2] >= 218 else 0, e[1], e[2]]
f.b_WAIT = wt
for k in ('suESolve', 'suNew'): L.wrap(k, lambda g, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or g(*a))
W1 = K(1)                                                          # the first page
def run(ev, end=(E_, NOPICK), **k): DR.clear(); return L.run([W1] + ev + list(end), tmax=50, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left else None
IL = lambda v: [int(x) for x in v]
ROW = [range(9 * i, 9 * i + 9) for i in range(9)]; COL = [range(i, 81, 9) for i in range(9)]; BOX = [[27 * a + 3 * b + 9 * c + d for c in range(3) for d in range(3)] for a in range(3) for b in range(3)]
UNITS = [list(u) for u in ROW + COL + BOX]; PEER = [sorted({j for u in UNITS if k in u for j in u} - {k}) for k in range(81)]
def solve(b, lim=2):
    "all answers of a board, at most lim"
    b = list(b); out = []
    if any(b[k] and any(b[j] == b[k] for j in PEER[k]) for k in range(81)): return out
    def go():
        best = None
        for k in range(81):
            if not b[k]:
                c = {1, 2, 3, 4, 5, 6, 7, 8, 9} - {b[j] for j in PEER[k]}
                if best is None or len(c) < len(best[1]): best = (k, c)
                if len(c) < 2: break
        if best is None: out.append(list(b)); return
        for d in sorted(best[1]):
            b[best[0]] = d; go(); b[best[0]] = 0
            if len(out) >= lim: return
    go(); return out
fits = lambda b, k: {1, 2, 3, 4, 5, 6, 7, 8, 9} - {b[j] for j in PEER[k]} if not b[k] else set()
G = lambda k: f.G[k.upper()]
def board(): return [a + b for a, b in zip(IL(G('suClue')), IL(G('suUsr')))]
def msg(): return ' '.join(str(x) for x in G('suMsg'))
print('1. The puzzles')
run([P(1), E_], end=(NOPICK,)); BP, BS = G('suBP'), G('suBS'); q = [i + 1 for i in range(24) if solve(IL(BP[i])) != [IL(BS[i])]]
C.ok('each of the 24 stored puzzles has one answer, the stored one', len(BP) == 24 and not q, q)
n = [81 - p.count('0') for p in BP]; C.ok('the clues fall from level to level', [min(n[i:i + 6]) for i in (0, 6, 12, 18)] > [0] and min(n[:6]) > max(n[6:12]) and min(n[6:12]) > max(n[12:18]) and min(n[12:18]) >= max(n[18:]) - 1, n)
for lv in (1, 2, 3, 4):
    q = []; seen = set()
    for s in range(12):
        f.rng.seed(100 * lv + s); L.f('suNew', lv); c = IL(G('suClue')); a = solve(c)
        if a != [IL(G('suSol'))] or sum(x > 0 for x in c) not in n[6 * lv - 6:6 * lv]: q.append(s)
        seen.add(str(c))
    C.ok('level %d: twelve shuffled puzzles, each with one answer, the one kept' % lv, not q and len(seen) == 12, q)
print('2. Hints, played through to the end')
def reason(b, m):
    k = int(G('suHintK')) - 1; d = int(G('suHintD')); kind = 'an %d' % d if d == 8 else 'a %d' % d; w = re.search(r'in row (\d)|in column (\d)|in this box', m)
    if 'only %s fits' % kind in m: return fits(b, k) == {d}
    if w and '%s fits in only one square' % kind in m:
        u = ROW[int(w[1]) - 1] if w[1] else COL[int(w[2]) - 1] if w[2] else next(x for x in BOX if k in x)
        return k in u and [j for j in u if d in fits(b, j)] == [k] and m.count(kind) == 2
    if 'No square can be worked out' in m: c = min(len(fits(b, j)) for j in range(81) if not b[j]); return c > 1 and len(fits(b, k)) == c and 'has just %d choices' % c in m and not any(len([j for j in u if v in fits(b, j)]) == 1 for u in UNITS for v in range(1, 10))
    return False
kinds = {1: 0, 2: 0, 3: 0}; eights = 0
for lv, s in ((1, 1), (2, 2), (3, 3), (4, 4), (4, 5), (4, 6), (3, 7)):
    run([P(lv), E_], seed=s, end=(NOPICK,)); L.p.busy = 0; q = []; n = 0
    while 0 in board() and n < 70:
        b = board(); L.f('suHint'); m = msg(); n += 1; eights += 'an 8' in m
        if not reason(b, m) or ' a 8' in m: q.append((n, m))
        kinds[3 if 'No square' in m else int(G('suHintKind'))] += 1; k = int(G('suHintK')) - 1; L.f('suHint')
        if board()[k] != IL(G('suSol'))[k]: q.append((n, 'filled in'))
    C.ok('level %d: %d hints, each with a true reason, and the last one ends the puzzle' % (lv, n), not q and board() == IL(G('suSol')), q[:3])
C.ok('  all three kinds of hint came, and "an 8"', min(kinds.values()) > 0 and eights > 0, (kinds, eights))
run([P(1), E_], seed=1, end=(NOPICK,)); b = board(); k = b.index(0); wr = next(d for d in range(1, 10) if d != IL(G('suSol'))[k]); f.G['SUSEL'] = k + 1; L.f('suPlace', wr); L.f('suHint'); C.ok('a wrong digit is shown first', 'Hint: the red %d in this square is wrong.' % wr in msg() and int(G('suSel')) == k + 1, msg())
L.f('suCheck'); C.ok('Check: 1 wrong digit', 'Check: 1 of your digits is wrong' in msg(), msg()); L.f('suUndo'); L.f('suCheck'); C.ok('Check after Undo: none yet', 'not placed any digits yet' in msg() and board() == b, msg())
print('3. Pencil marks and Undo')
for s in (1, 2, 3):
    run([P(s + 1), E_], seed=s, end=(NOPICK,)); L.f('suFillNotes', 1); b = board(); N = IL(G('suNote')); C.ok('level %d: the marks are the digits that fit' % (s + 1), all({d for d in range(1, 10) if N[k] >> d - 1 & 1} == fits(b, k) for k in range(81)))
    R = random.Random(s); H = []
    for i in range(60):
        H.append((IL(G('suClue')), IL(G('suUsr')), IL(G('suNote')))); f.G['SUSEL'] = R.choice([k + 1 for k in range(81) if not IL(G('suClue'))[k]]); c = R.random(); f.G['SUNOTEON'] = int(c < .4); u = int(G('suUL'))
        if c < .85: L.f('suPlace', R.randint(1, 9))
        elif c < .95: L.f('suErase')
        else: L.f('suFillNotes', R.randint(0, 1))
        if int(G('suUL')) == u: H.pop()
    good = True
    while H: L.f('suUndo'); good &= (IL(G('suClue')), IL(G('suUsr')), IL(G('suNote'))) == H.pop()
    C.ok('  Undo takes back random moves one by one, marks too', good and N == IL(G('suNote')))
L.f('suUndo'); L.f('suUndo'); C.ok('Undo with nothing left says so', 'nothing left to undo' in msg(), msg())
print('4. Watch, Solve, and what is said after a finished game')
def keys(r, i=-1): return r.screens[i]
for lv in (1, 3, 4):
    r = run([P(lv), D(6), D(1), P(1)], seed=lv + 20, end=(K(33), E_, NOPICK)); T = [t for i in pages(r) for t in txt(r, i)]
    C.ok('level %d: Watch ends with the answer, and New is on the screen that says "Tap New to play."' % lv, not bad(r) and [a + b for a, b in zip(IL(r.G['SUCLUE']), IL(r.G['SUUSR']))] == IL(r.G['SUSOL']) and 'Tap New to play.' in T and int(r.G['SUPAGE']) == 1 and r.G['SUGNEW'] == 0, bad(r))
r = run([P(1), D(6), D(2), P(1), D(3)]); C.ok('Solve, then Hint: the puzzle is finished', not bad(r) and int(r.G['SUPAGE']) == 1 and 'This puzzle is' in ' '.join(r.G['SUMSG']), (bad(r), r.G['SUMSG']))
A = r.G.get('SU_SOLVED') or r.H.get('SU_SOLVED'); C.ok('SU_SOLVED holds the answer', [int(x) for v in A for x in v] == IL(r.G['SUSOL']))
for w, ev in (('Hint', [K(30), P(1)]), ('Check', [D(5)]), ('fill the marks', [K(30), P(5)]), ('clear the marks', [K(30), P(6)]), ('Undo', [D(4)]), ('a digit', [TAP(20, 20), K(42)])):
    r = run([P(1), D(6), D(2), P(1)] + ev); C.ok('  %s after a finished game: said in words, and the board stays' % w, not bad(r) and 'finished. Tap New' in ' '.join(r.G['SUMSG']) and [a + b for a, b in zip(IL(r.G['SUCLUE']), IL(r.G['SUUSR']))] == IL(r.G['SUSOL']), (bad(r), r.G['SUMSG']))
def play(lv, seed, extra=()):
    "the taps and keys that finish a puzzle by hand"
    run([P(lv), E_], seed=seed, end=(NOPICK,)); c, a = IL(G('suClue')), IL(G('suSol')); ev = [P(lv)]; KEY = [0, 42, 43, 44, 37, 38, 39, 32, 33, 34]
    for k in range(81):
        if not c[k]: ev += [TAP(2 + 24 * (k % 9) + 12, 2 + 24 * (k // 9) + 12), K(KEY[a[k]]) if k % 2 else TAP(222 + 33 * ((a[k] - 1) % 3) + 14, 18 + 23 * ((a[k] - 1) // 3) + 10)]
    return ev + [K(1)] + list(extra)
r = run(play(1, 9), seed=9); C.ok('a puzzle finished by hand goes into My games', not bad(r) and len(r.G['SUGLV']) == 1 and r.ret.startswith('Sudoku: solved in ') and 'game 1 of My games' in r.ret, (bad(r), r.ret)); a = int(r.G['SUGCL'][0]); C.ok('  with its clues and minutes', a == sum(x > 0 for x in IL(r.G['SUCLUE'])) and abs(float(r.G['SUGMN'][0]) - round(float(r.G['SUTEL']) / 60000, 2)) < 1e-9)
r = run(play(1, 9, [D(4), D(4)]), seed=9); C.ok('  Undo after that leaves the board whole', not bad(r) and [x + y for x, y in zip(IL(r.G['SUCLUE']), IL(r.G['SUUSR']))] == IL(r.G['SUSOL']), bad(r))
r = L.run([W1, P(3), TAP(20, 20), E_, NOPICK], seed=5, tmax=50); C.ok('Esc keeps the game', 'your game is kept' in r.ret and int(r.G['SUGAME']) == 1, r.ret)
print('5. My games: the plot, its line and its r')
def games(g):
    run([P(1), E_], end=(NOPICK,)); f.G.update(SUGLV=[a for a, _, _ in g], SUGCL=[b for _, b, _ in g], SUGMN=[c for _, _, c in g], SUGHN=[0] * len(g), SUGCK=[0] * len(g)); L.f('suGamesDraw'); return [t[1] for t in visible(f.cur['G1'])]
R = random.Random(3); g = [(l, c, round(R.uniform(2, 40), 2)) for l, c in ((1, 38), (1, 37), (2, 30), (2, 29), (3, 27), (4, 25), (5, 22), (1, 38))]; T = games(g); x, y = [a[1] for a in g], [a[2] for a in g]
C.ok('r against the own r', any(mi(t).endswith('r = ' + fx(st.correlation(x, y), 2)) and 'n = 8' in t for t in T), T[:12]); C.ok('the median of each level', all('%s %s' % (w, fx(st.median(c for l, _, c in g if l == i), 1)) in T for i, w in enumerate(('Easy', 'Medium', 'Hard', 'Expert'), 1)), T[-12:])
C.ok('2 games: no line yet', any('need 3 games' in t for t in games(g[:2]))); C.ok('one number of clues: no line', any('all with 38 clues: no line' in t for t in games([(1, 38, 3), (1, 38, 4), (1, 38, 9)]))); C.ok('one time: no r', any('every time is the same' in t for t in games([(1, 38, 3), (1, 37, 3), (2, 30, 3)]))); C.ok('no games: said in words', any('Finish a puzzle yourself' in t for t in games([]) + [t for r in [run([P(8), D(6)], end=(NOPICK,))] for i in pages(r) for t in txt(r, i)]))
q = []; L.wrap('suAsk', lambda h, *a: q.append(a) or 0); games(g[:1]); L.f('suClearGames'); games(g[:2]); L.f('suClearGames'); L = Lab(FILE, 'SUDOKU', quiet=('suBurst',)); f = L.p; f.b_WAIT = wt
C.ok('"Yes, clear the 1 game", and "all 2 games"', [a[1] for a in q] == ['Yes, clear the 1 game', 'Yes, clear all 2 games'], q)
for k in ('suESolve', 'suNew'): L.wrap(k, lambda h, *a, k=k: DR.__setitem__(k, DR.get(k, 0) + 1) or h(*a))
print('6. Typed puzzles and M9: unusual entries')
def typed():
    t = f.b_TYPE; f.b_TYPE = lambda a: 3 if isinstance(a, complex) else t(a)      # the Prime's TYPE of a complex number is 3
typed()
def m9(M, ev=(), end=(E_, NOPICK)): return L.run([W1, P(6)] + list(ev) + list(end), H={'M9': Mat(M)}, tmax=50)
def mat(s): return [[int(c) for c in s[9 * i:9 * i + 9]] for i in range(9)]
good = BP[7]; r = m9(mat(good)); C.ok('a puzzle in M9 with one answer is taken, and solved right', not bad(r) and not r.msgs and int(r.G['SULEVEL']) == 5 and IL(r.G['SUSOL']) == IL(BS[7]), (bad(r), r.msgs))
def one(i, j, v): M = mat(good); M[i][j] = v; return M
for name, M, w in (('10', one(0, 0, 10), 'Row 1, column 1 of M9 holds a number that is not a whole number from 0 to 9'), ('\u22121', one(4, 4, -1), 'Row 5, column 5'), ('2.5', one(8, 8, 2.5), 'Row 9, column 9'), ('a complex number', one(0, 1, complex(1, 2)), 'Row 1, column 2')): r = m9(M, end=(NOPICK,)); C.ok('M9 with %s: refused in words' % name, not r.err and len(r.msgs) == 1 and w in r.msgs[0], (r.err, r.msgs))
r = m9([[1, 2], [3, 4]], end=(NOPICK,)); C.ok('M9 of another size: refused in words', not r.err and 'M9 must hold 9 rows and 9 columns' in r.msgs[0], r.msgs)
rep = mat(good); j = next(j for j in range(1, 9) if rep[0][j]); rep[0][0 if not rep[0][0] else next(i for i in range(9) if not rep[0][i])] = rep[0][j]
r = m9(rep, [E_, NOPICK], end=()); C.ok('a clue twice in a row: said with its row and column', not r.err and 'repeats a clue in its row, column, or box' in r.msgs[0], (r.err, r.msgs))
r = m9(mat('0' * 81)); C.ok('an empty M9: at least 17 clues', not r.err and 'You have typed 0 clues so far.' in r.msgs[0], (r.err, r.msgs))
i = [k for k in range(81) if good[k] != '0']; few = None
for k in i:
    t = good[:k] + '0' + good[k + 1:]
    if len(solve(IL(t))) == 2: few = t; break
r = m9(mat(few)); C.ok('one clue missing, two answers: refused in words', not r.err and 'more than one answer' in r.msgs[0], (r.err, r.msgs))
no = None
for k in range(81):
    if good[k] == '0':
        for d in fits(IL(good), k):
            t = good[:k] + str(d) + good[k + 1:]
            if d != int(BS[7][k]) and not solve(IL(t)): no = t; break
    if no: break
r = m9(mat(no)); C.ok('clues with no answer: refused in words', not r.err and 'have no answer' in r.msgs[0], (r.err, r.msgs))
KEY = [47, 42, 43, 44, 37, 38, 39, 32, 33, 34]
r = L.run([W1, P(5)] + [K(KEY[int(c)]) for c in good] + [D(1), E_, NOPICK], tmax=50); C.ok('a puzzle typed with the keys (0 for a blank): taken, solved right, and kept in M9', not bad(r) and not r.msgs and IL(r.G['SUSOL']) == IL(BS[7]) and [[int(x) for x in v] for v in r.H.get('M9', r.G.get('M9'))] == mat(good), (bad(r), r.msgs))
r = run([P(5), K(42), D(1)]); C.ok('1 clue: "You have typed 1 clue so far"', not bad(r) and 'You have typed 1 clue so far. A Sudoku needs at least 17 clues' in r.msgs[0], r.msgs)
r = run([P(5), K(42), D(2), P(2)]); C.ok('Clear asks first; "Keep the clues" keeps them', sum(IL(r.G['SUCLUE'])) == 1); r = run([P(5), K(42), D(2), P(1)]); C.ok('  "Clear the board" clears', sum(IL(r.G['SUCLUE'])) == 0)
r = run([P(1), TAP(20, 20), D(1), NOPICK]); C.ok('Esc in the list of new puzzles keeps the game', not bad(r) and DR['suNew'] == 1)
r = run([P(1), K(33), K(5), TAP(300, 150)]); C.ok('keys and taps without a job change nothing', not bad(r) and sum(IL(r.G['SUUSR'])) in (0, 8), (bad(r), sum(IL(r.G['SUUSR']))))
print('7. Help and the first page')
def hp(r): return [t for i in pages(r) for t in txt(r, i) if re.fullmatch(r'\d+/12', t)]
C.ok('Help on the board opens at page 1, while typing at page 6, from My games at page 8', hp(run([P(1), D(6), D(5), E_]))[:1] == ['1/12'] and hp(run([P(5), D(5), E_]))[:1] == ['6/12'] and hp(run([P(8), D(5), E_, D(6)], end=(NOPICK,)))[:1] == ['8/12'])
r = run([P(7)] + [K(8)] * 3 + [K(7), K(7), K(7), K(7)] + [K(8)] * 12, end=(NOPICK,)); t = [int(x.split('/')[0]) for x in hp(r)]; C.ok('the pages turn both ways and end after the last', not bad(r) and t == [1, 2, 3, 4, 3, 2, 1, 1] + list(range(2, 13)), (bad(r), t))
H = ' '.join(x for i in pages(r) for x in txt(r, i))
for w in ('This is Sudoku beta ver05', 'A game that Solve or Watch finished is not kept', 'four levels are its own', 'should be drawn at random'): C.ok('help says: ' + w, w in H)
T = txt(r, pages(r)[0]); C.ok('the first page says what to do first, and the version', any('Tap an empty square, and then tap a digit on the pad at' in t for t in T) and 'beta ver05' in T); s = open(REPO + FILE, encoding='utf-8').read(); C.ok('  it shows once', 'IF suReady <> 1 THEN suSetup(); suWelcome(); END;' in s)
W = [w for w in ('chance', 'share') if re.search(r'\b%s' % w, H)]; C.ok('"probability" and "proportion", never "chance" or "share"', not W, W)
layout(L); C.end()
