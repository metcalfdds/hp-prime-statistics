"""test_LogicLab.py -- the four-point standard (verify/standard/README.md) for LogicLab_Claude. Reference: a parser and evaluator of its own that works on the text, the 15 + 9 valid syllogisms of the textbooks, and the circles themselves."""
from kit_number import *
from itertools import product
L = Lab('math-theory-claude/LogicLab_Claude.txt', 'LOGICLAB_CLAUDE'); GO = [K(30)]; END = [K(4), P(8)]; rng = random.Random(11)
run = lambda ev, **k: L.run(GO + ev, tmax=k.pop('tmax', 15), **k)
tile = lambda k: ('tap', ((k - 1) % 6) * 53 + 25, 100 + (k - 1) // 6 * 39 + 15)
# ---- the reference: text -> tree -> value
OPS = {'<->': (1, 'L', lambda a, b: a == b), '->': (2, 'R', lambda a, b: (not a) or b), '|': (3, 'L', lambda a, b: a or b), 'u': (3, 'L', lambda a, b: a or b), 'xor': (3, 'L', lambda a, b: a != b), '&': (4, 'L', lambda a, b: a and b), 'n': (4, 'L', lambda a, b: a and b), '-': (4, 'L', lambda a, b: a and not b)}
def toks(s): return re.findall(r'<->|->|xor|\{\}|[PQRSTABCU01nu&|~()-]', s)
def parse(s):
    t = toks(s); i = 0
    def prim():
        nonlocal i
        c = t[i]; i += 1
        if c == '~': return ('~', prim())
        if c == '(':
            e = expr(1); assert t[i] == ')'; i += 1; return e
        assert c not in OPS and c != ')'; return ('v', c)
    def expr(lo):
        nonlocal i
        a = prim()
        while i < len(t) and t[i] in OPS and OPS[t[i]][0] >= lo:
            o = t[i]; p, side, _ = OPS[o]; i += 1; a = (o, a, expr(p + (side == 'L')))
        return a
    e = expr(1); assert i == len(t); return e
def ev(e, v):
    if e[0] == 'v': return {'0': False, '1': True, 'U': True, '{}': False}.get(e[1], v.get(e[1]))
    return not ev(e[1], v) if e[0] == '~' else bool(OPS[e[0]][2](ev(e[1], v), ev(e[2], v)))
def rows(ls): return [dict(zip(ls, c)) for c in product((True, False), repeat=len(ls))]
def letters(*s): return sorted({c for x in s for c in toks(x) if c in 'PQRSTABC' and len(c) == 1})
def subs(e): return [] if e[0] == 'v' else [x for a in e[1:] for x in subs(a)] + [e]
def rand(d, ls, ops, cons):
    if d == 0 or rng.random() < .15: return rng.choice(ls) if rng.random() > .07 else rng.choice(cons)
    if rng.random() < .25: return '~' + (lambda x: x if len(toks(x)) == 1 or x[0] == '~' else '(' + x + ')')(rand(d - 1, ls, ops, cons))
    w = lambda x: x if len(toks(x)) == 1 else '(' + x + ')' if rng.random() < .75 else x
    return w(rand(d - 1, ls, ops, cons)) + ' ' + rng.choice(ops) + ' ' + w(rand(d - 1, ls, ops, cons))
LOG = lambda d, n: next(s for s in iter(lambda: rand(d, 'PQRST'[:n], ['&', '|', 'xor', '->', '<->'], '01'), 0) if len(toks(s)) <= 40)
SET = lambda d: next(s for s in iter(lambda: rand(d, 'ABC', ['n', 'u', '-', 'xor'], ['{}', 'U']), 0) if len(toks(s)) <= 40)
nums = lambda q: ', '.join(map(str, q)) or 'none'
typed = lambda s: [S(2), F(s), S(1)]
# 1. the engine on 500 statements: the final column and every part
L.fresh(); bad = []
for i in range(500):
    s = LOG(rng.choice((1, 2, 3, 4)), 5) if i % 3 else SET(rng.choice((2, 3))); m = int(not i % 3); t = L.f('LLParse', s, m); e = parse(s); ls = letters(s); co = {c: j + 1 for j, c in enumerate('ABC' if m else 'PQRST')}
    if [int(x) for x in L.f('LLColumn', t, [co[c] for c in ls])] != [int(ev(e, v)) for v in rows(ls)]: bad.append(s)
    if toks(L.f('LLShow', t, m)) != toks(s): bad.append(('show', s))
C.ok('500 random statements and set expressions: every row, and the text comes back the same', not bad, bad[:3])
# 2. the screens of the truth table
def table(s, name=None, enter=None):
    e = parse(s); ls = letters(s); R = rows(ls); v = [int(ev(e, x)) for x in R]; n = len(R); k = sum(v); np_ = len(subs(e)); g = max(1, (np_ + 3) // 4); pg = 2 if n == 32 else 1
    r = run([P(1)] + (enter or typed(s)) + [S(2)] + [S(2)] * (g * pg - 1) + [S(3), S(1)] + [S(1)] * (pg - 1) + END, tmax=40); q = []
    if r.err or r.left: return C.ok(name or s, False, (r.err, r.left, r.msgs))
    kind = 'Tautology' if k == n else 'Contradiction' if k == 0 else 'Contingent'; pr = '%d/%d = %s' % (k, n, fx(k / n, 5 if n == 32 else 4)); pp = pages(r); tab = [txt(r, i) for i in pp if any('Column = :' in x for x in txt(r, i))]; par = [txt(r, i) for i in pp if any(x.endswith(' (all):') or re.fullmatch(r'\d+:', x) for x in txt(r, i))]; fac = txt(r, next(i for i in pp if any('Letters: ' in x for x in txt(r, i))))
    if [int(x) for x in r.G['LL_COLUMN']] != v or r.G['LL_KIND'] != kind or r.G['LL_TRUEROWS'] != k: q.append('results')
    def body(t, h): c = [x for x in t if x in ('T', 'F')]; w = len(ls) + h; return [c[i:i + w] for i in range(0, len(c), w)]
    TF = lambda b: 'T' if b else 'F'; want = [[TF(x[c]) for c in ls] + [TF(y)] for x, y in zip(R, v)]
    got = {}
    for t in tab:
        if ls: b = body([x for x in t[t.index('=') + 1:]], 1); f = 16 if any('Rows 17 to 32' in x for x in t) else 0; [got.__setitem__(f + i, x) for i, x in enumerate(b)]
        if kind not in t or pr not in t or 'True in %d of %d rows' % (k, n) not in t: q.append(('side', t))
    if ls and [got.get(i) for i in range(n)] != want: q.append('table')
    if ' | '.join([kind]) not in fac or 'True rows: ' + nums([i + 1 for i in range(n) if v[i]]) not in ' '.join(fac) or 'False rows: ' + nums([i + 1 for i in range(n) if not v[i]]) not in ' '.join(fac) or not any(x.endswith(pr) for x in fac): q.append(('facts', fac))
    if any('OR of its true rows:' in x for x in fac):
        d = ' '.join(fac[next(i for i, x in enumerate(fac) if 'OR of its true rows:' in x) + 1:]); d = d.split(' ..')[0]
        if '..' not in ' '.join(fac) and [int(ev(parse(d), x)) for x in R] != v: q.append(('or', d))
    # every part of the statement: its text and its column
    seen = {}
    for t in par:
        i = t.index('#'); hd = [x for x in t[i + 1 + len(ls):i + 1 + len(ls) + 4] if x.isdigit()]
        f = 16 if any('Rows 17 to 32' in x for x in t) else 0; hd = []; j = i + 1 + len(ls)
        while j < len(t) and t[j].isdigit() and (not hd or int(t[j]) == int(hd[-1]) + 1) and len(hd) < 4 and not (hd and t[j + 1:j + 2] and False): hd.append(t[j]); j += 1
        z = [x for x in t[i:] if re.fullmatch(r'\d+( \(all\))?:', x)]; hd = [x.split(':')[0].split(' ')[0] for x in z]; b = body(t[i + 1 + len(ls) + len(hd):], len(hd))
        for a, row in enumerate(b):
            for c, h in enumerate(hd): seen.setdefault(int(h), {})[f + a] = row[len(ls) + c]
        for a, h in enumerate(hd):
            x0 = t.index(z[a]); x1 = t.index(z[a + 1]) if a + 1 < len(z) else len(t); tx = ' '.join(x for x in t[x0 + 1:x1] if not x.startswith(('Tap Parts', 'Part ', 'Parts ', 'Rows ')))
            seen.setdefault('t', {})[int(h)] = tx
    if ls:
        for h, tx in seen.get('t', {}).items():
            col = [seen[h].get(i) for i in range(n)]
            if '..' not in tx and col != [TF(ev(parse(tx), dict.fromkeys('PQRST', False) | x)) for x in R]: q.append(('part', h, tx, col[:8]))
        if np_ and (sorted(seen.get('t', {})) != list(range(1, np_ + 1)) or [seen[np_].get(i) for i in range(n)] != [TF(x) for x in v]): q.append(('parts', np_, sorted(seen.get('t', {}))))
    return C.ok(name or 'truth table of ' + s, not q, q[:2])
table('P -> Q', 'the first statement, untouched: P -> Q', [S(1)])
for s in ('1', '0', '~0', 'P', '~P', 'P | ~P', 'P & ~P', '(P -> Q) & (Q -> R) -> (P -> R)', 'P -> Q -> R', 'P | Q & R', 'P <-> Q -> R', 'P | Q xor R', 'T', 'P xor Q xor R xor S xor T', '(P & Q) | (R -> S) & (T | ~P) <-> ~(Q xor R) & (S | T) | (P & ~T)', '~~~~P', '(((((P)))))'): table(s)
for i in range(30): table(LOG(rng.choice((2, 3, 3, 4)), rng.choice((2, 3, 4, 5))), 'random statement %d: every row, part and fact' % (i + 1))
# 3. tiles and typing
r = run([P(1), tile(17), tile(7), tile(6), tile(1), tile(8), tile(2), tile(13), tile(12), tile(3), S(1)] + END); C.ok('tiles: ~(P & Q) <-> R', not r.err and not r.left and '~(P & Q) <-> R' in last(r), r.err or last(r))
WORDS = [('not p AND q imp r', '~P & Q -> R'), ('(P or Q) IFF r', '(P | Q) <-> R'), ('!P * Q + R => S', '~P & Q | R -> S'), ('P == Q', 'P <-> Q'), ('P <=> [Q ^ R]', 'P <-> (Q & R)'), ('P implies -Q', 'P -> ~Q'), ('p XOR 1', 'P xor 1')]
for a, b in WORDS: r = run([P(1)] + typed(a) + END); C.ok('typed %s is read as %s' % (a, b), not r.err and not r.left and b in last(r), r.err or last(r))
for a, b in ((" (A u B)' - c", '~(A u B) - C'), ("A' cap B cup {}", '~A n B u {}'), ('U diff A', 'U - A'), ('A U B', 'A u B')): r = run([P(5)] + typed(a) + END); C.ok('sets, typed %s is read as %s' % (a, b), not r.err and not r.left and b in last(r), r.err or last(r))
L40 = ' & '.join(['P'] * 20) + ' '; L41 = 'P & ' * 20 + 'Q'; L39 = ' & '.join(['P'] * 20)
for m, a, w in ((0, 'ABC', 'Cannot read character 3.  Letters: P, Q, R, S, T.'), (0, 'P # Q', 'Cannot read character 3.'), (0, 'P Q', 'Piece 2 needs an operator before it'), (0, '(& P', 'Piece 2 needs a letter, 0, 1, or ) before it'), (0, 'P & | Q', 'Piece 3 needs a letter, 0, 1, or ) before it'), (0, '()', 'Empty ( ) at piece 2'), (0, 'P)', 'Too many ) at piece 2'), (0, L41, 'Too long: 40 pieces at most'), (0, 'P2', 'Cannot read character 2.'), (0, "'", 'Cannot read character 1.'), (1, 'A n D', 'Letters: A, B, C.'), (1, "(A)) '", 'Cannot read character 6.'), (1, "A) '", 'Cannot read character 4')):
    r = run([P(5 if m else 1), S(2), F(a), K(4), P(8)]); C.ok('typed %s: explained, nothing stops' % (a if len(a) < 20 else '41 pieces'), not r.err and not r.left and any(w in x for x in last(r)), r.err or r.left or last(r)[:4])
for a, w in (('', 'The statement is empty'), ('P &', 'The statement ends too soon'), ('(P', 'Missing ) at the end')):
    r = run([P(1), S(2), F(a), S(1), K(4), P(8)]); C.ok('Done with %s: %s' % (a or 'nothing', w), not r.err and not r.left and w in last(r), r.err or last(r)[:4])
r = run([P(1), S(2), F('P'), tile(1), K(4), P(8)]); C.ok('a tile that cannot go there is explained', any('an operator comes next' in x for x in last(r)))
r = run([P(1), tile(18), ('tap', 300, 60), K(19), K(19), K(19), K(19), tile(3), tile(8), K(45), K(2), tile(3), K(30)] + END); C.ok('a blank tile, a tap on the statement, stray keys and too many Backspaces change nothing', not r.err and not r.left and 'R & R' in last(r), r.err or r.left or last(r)[:3])
table(L39, '39 pieces, one letter'); r = run([P(1), S(2), F(L39), tile(8), tile(1), S(1)] + [K(4), P(8)]); C.ok('the 41st piece is refused', any('Too long' in x for x in txt(r, pages(r)[-2])) or any('ends too soon' in x for x in last(r)), last(r)[:4])
# 4. Back keeps what was built
r = run([P(1)] + typed('P & Q') + [S(4), S(2), F('R'), S(6), K(4), P(8)]); C.ok('Truth Table: Back after Edit keeps the old statement', not r.err and not r.left and 'P & Q' in last(r), last(r)[:4])
r = run([P(2)] + typed('P') + [S(2), F('Q'), S(6), S(1), S(1), S(4)] + typed('R') + [S(6), S(6)] + END); C.ok('Equivalent: Back goes to the statement before; Back again keeps both', not r.err and not r.left and any('A: P     B: ' in x for x in last(r)), r.err or r.left or last(r)[:3])
r = run([P(3), P(2)] + typed('P | Q') + typed('~P') + [S(6), S(1), S(1)] + END); C.ok('Valid Argument: Back from the conclusion goes to premise 2 with everything kept', not r.err and not r.left and 'Valid' in last(r) and r.G['LL_VALID'] == 1, r.err or r.left or last(r)[:3])
# 5. equivalence and arguments
def equiv(a, b, name=None):
    ls = letters(a, b); R = rows(ls); x = [ev(parse(a), v) for v in R]; y = [ev(parse(b), v) for v in R]; d = [i + 1 for i in range(len(R)) if x[i] != y[i]]; r = run([P(2)] + typed(a) + typed(b) + [S(2)] + END); u = [txt(r, i) for i in pages(r)] if r.screens else []; q = []
    if r.err or r.left: return C.ok(name or a + ' and ' + b, False, (r.err, r.left))
    t, f = u[-2], u[-1]; ab = all(q_ or not p for p, q_ in zip(x, y)); ba = all(p or not q_ for p, q_ in zip(x, y))
    if (r.G['LL_VALID'] == 1) != (not d) or ('Equivalent' if not d else 'Not equivalent') not in t or 'A entails B: ' + ('yes' if ab else 'no') not in t or 'B entails A: ' + ('yes' if ba else 'no') not in t: q.append(('table', t[-8:]))
    s = ' '.join(f)
    if d and ('They differ in %d of %d rows: %s.' % (len(d), len(R), nums(d)) not in s or 'For example row %d: A is %s, B is %s.' % (d[0], 'FT'[x[d[0] - 1]], 'FT'[y[d[0] - 1]]) not in s): q.append(('facts', s))
    if not d and 'in all %d rows' % len(R) not in s: q.append(('facts', s))
    if ('A is stronger' in s) != (ab and not ba) or ('B is stronger' in s) != (ba and not ab) or ('Neither entails' in s) != (not ab and not ba): q.append(('stronger', s))
    return C.ok(name or '%s and %s: %s' % (a, b, 'not equivalent' if d else 'equivalent'), not q, q[:2])
for a, b in (('~(P & Q)', '~P | ~Q'), ('P -> Q', 'Q -> P'), ('P & Q -> R', 'P -> (Q -> R)'), ('1', '0'), ('1', 'P | ~P'), ('P', 'Q'), ('P xor Q', '~(P <-> Q)'), ('P -> Q -> R', '(P -> Q) -> R')): equiv(a, b)
for i in range(16): a = LOG(2, 3); equiv(a, a if i % 8 == 0 else LOG(2, 5 if i % 5 == 0 else 3), 'random pair %d: verdict, rows, who entails whom' % (i + 1))
def arg(pr, c, name=None, via=None):
    ls = letters(*pr, c); R = rows(ls); ok = [all(ev(parse(p), v) for p in pr) for v in R]; ct = [i + 1 for i, v in enumerate(R) if ok[i] and not ev(parse(c), v)]; r = run((via or [P(3), P(len(pr))] + sum(map(typed, pr), []) + typed(c)) + [S(2)] + [K(4)] + ([('pick', 0)] if via else []) + [P(8)]); q = []; name = name or ' ; '.join(pr) + ' / ' + c
    if r.err or r.left: return C.ok(name, False, (r.err, r.left))
    u = [txt(r, i) for i in pages(r)]; t, f = ' '.join(u[-2]), ' '.join(u[-1]); n = sum(ok)
    if (r.G['LL_VALID'] == 1) != (not ct) or ('Not valid' in t) != bool(ct) or 'Premises all true in %d of %d rows.' % (n, len(R)) not in t or (ct and 'Counterexample rows: ' + (nums(ct) if len(ct) < 9 else nums(ct[:8]) + ' and %d more (red rows)' % (len(ct) - 8)) not in t): q.append(('table', t[-200:]))
    if ct and 'Counterexample, row %d: %s.' % (ct[0], ', '.join('%s = %s' % (k, 'FT'[v]) for k, v in R[ct[0] - 1].items())) not in f: q.append(('facts', f))
    if not ct and ('never all be true at once' in f) != (n == 0) or 'only because' in f or (not ct and n == 1) != ('In the one row where' in f) or (not ct and n > 1 and 'In all %d rows where' % n not in f): q.append(('facts', f))
    return C.ok(name + (': not valid' if ct else ': valid'), not q, q[:2])
FORMS = [(['P -> Q', 'P'], 'Q'), (['P -> Q', '~Q'], '~P'), (['P -> Q', 'Q -> R'], 'P -> R'), (['P | Q', '~P'], 'Q'), (['P -> Q', 'R -> S', 'P | R'], 'Q | S'), (['P -> Q', 'Q'], 'P'), (['P -> Q', '~P'], '~Q'), (['P | Q', 'P'], '~Q')]
for i, (p, c) in enumerate(FORMS): arg(p, c, 'form %d of the list, %s / %s' % (i + 1, ' ; '.join(p), c), [P(4), P(i + 1)])
for i, w in enumerate((1, 1, 1, 0, 1, 1)): r = run([P(4), P(9 + i), K(4), ('pick', 0), P(8)]); C.ok('form %d of the list: %s' % (i + 9, 'equivalent' if w else 'not equivalent'), not r.err and not r.left and r.G['LL_VALID'] == w, r.err or r.left)
for p, c in ((['P & ~P'], 'Q'), (['P', '~P'], 'P'), (['P'], 'P | ~P'), (['P', '~P'], 'Q | ~Q'), (['1'], '0'), (['P -> Q', 'Q -> R', 'R -> S', 'S -> T'], 'P -> T'), (['P'], 'Q')): arg(p, c)
for i in range(14): arg([LOG(1, 4) for _ in range(rng.choice((1, 2, 3, 4)))], LOG(1, 4), 'random argument %d' % (i + 1))
# 6. syllogisms
MF = {'AAA1', 'EAE1', 'AII1', 'EIO1', 'EAE2', 'AEE2', 'EIO2', 'AOO2', 'IAI3', 'AII3', 'OAO3', 'EIO3', 'AEE4', 'IAI4', 'EIO4'}; WK = {'AAI1', 'EAO1', 'EAO2', 'AEO2', 'AAI3', 'EAO3', 'AAI4', 'AEO4', 'EAO4'}
FIG = {1: ((3, 2), (1, 3)), 2: ((2, 3), (1, 3)), 3: ((3, 2), (3, 1)), 4: ((2, 3), (3, 1))}; TY = 'AEIO'; REG = [dict(zip((1, 2, 3), c)) for c in product((True, False), repeat=3)]
def holds(s, full): f, x, y = s; a = [k for k in full if REG[k][x] and REG[k][y]]; b = [k for k in full if REG[k][x] and not REG[k][y]]; return [not b, not a, bool(a), bool(b)][f - 1]
SUB = [[k for k in range(8) if m >> k & 1] for m in range(256)]
def syl(st, imp): o = [f for f in SUB if holds(st[0], f) and holds(st[1], f) and (not imp or all(any(REG[k][t] for k in f) for t in (1, 2, 3)))]; c = [f for f in o if not holds(st[2], f)]; return len(o), min((len(f) for f in c), default=None)
bad = []; val = [set(), set()]; L.fresh()
for a, b, c, g in product(range(4), range(4), range(4), (1, 2, 3, 4)):
    st = [[a + 1, *FIG[g][0]], [b + 1, *FIG[g][1]], [c + 1, 1, 2]]; nm = TY[a] + TY[b] + TY[c] + str(g)
    for imp in (0, 1):
        z = [int(x) for x in L.f('LLSyCheck', st, imp)]; n, m = syl(st, imp)
        if z[0]: val[imp].add(nm)
        f = SUB[z[1]] if not z[0] else None
        if z[2] != n or z[0] != int(m is None) or (f is not None and (len(f) != m or not holds(st[0], f) or not holds(st[1], f) or holds(st[2], f))): bad.append((nm, imp, z, n, m))
C.ok('all 256 syllogisms: the 15 of the textbooks are valid; with Import the 24', val[0] == MF and val[1] == MF | WK, (val[0] ^ MF, val[1] ^ (MF | WK))); C.ok('all 256, Import off and on: the number of ways, and a smallest counterexample that is one', not bad, bad[:3])
W4 = lambda s: ['All %s are %s', 'No %s are %s', 'Some %s are %s', 'Some %s are not %s'][s[0] - 1] % tuple('SPM'[i - 1] for i in s[1:])
PRE = ['AAA1', 'EAE1', 'AII1', 'EIO1', 'AAA2', 'AEE1', 'EEE1', 'AAI3']; LX = [100, 100, 74, 56, 126, 144, 100, 14]
def show(ev_, st, name):
    e = []
    for imp in (0, 1):
        r = run([P(6)] + ev_ + [S(3)] * imp + [S(2)] + END); n, m = syl(st, imp); u = [i for i in pages(r)]
        if r.err or r.left: e.append((r.err, r.left)); continue
        t, f = txt(r, u[-2]), ' '.join(txt(r, u[-1])); w = 'Valid' if m is None else 'Not valid'
        if w not in t or w not in txt(r, u[-1]) or ['1. ' + W4(st[0]), '2. ' + W4(st[1]), 'So ' + W4(st[2])] != [x for x in t if x[:3] in ('1. ', '2. ', 'So ')] or r.G['LL_VALID'] != int(m is None): e.append(t[:12])
        if m is None and n > 1 and 'All %d ways of filling' % n not in f or (n == 0) != ('cannot both be true' in f): e.append(f[-200:])
        # the picture: gray where a premise says empty; X in the one region left for a Some premise, or by Import
        gray = {k for s in st[:2] if s[0] <= 2 for k in range(8) if REG[k][s[1]] and REG[k][s[2]] == (s[0] == 2)}; bx = set(); q = set()
        for s in st[:2]:
            if s[0] > 2: c = {k for k in range(8) if REG[k][s[1]] and REG[k][s[2]] == (s[0] == 3)} - gray; (bx if len(c) == 1 else q).update(c)
        ix = {next(iter(c)) for c in ({k for k in range(8) if REG[k][t_]} - gray for t_ in (1, 2, 3)) if len(c) == 1} - bx if imp else set()
        X = [(z[1], z[2], z[3], z[5]) for z in r.screens[u[-2]][1] if z[0] == 'T' and z[1] in ('X', 'x?', 'y?')]; LY = [112, 82, 127, 87, 127, 87, 163, 198]; at = lambda x, y: min(range(8), key=lambda k: abs(LX[k] - x) + abs(LY[k] - y))
        gx = {at(x + 4, y - 5) for a, x, y, c in X if a == 'X' and c == 0}; gi = {at(x + 4, y - 5) for a, x, y, c in X if a == 'X' and c}; gq = {at(x + 6, y - 5) for a, x, y, c in X if a in ('x?', 'y?')}
        if (gx, gi, gq) != (bx, ix, q): e.append(('marks', imp, gx, gi, gq, bx, ix, q))
        for _ in range(60):
            x, y = rng.uniform(9, 191), rng.randint(34, 212); d = [math.hypot(x - a, y - b) for a, b in ((72, 96), (128, 96), (100, 145))]
            if min(abs(v - 48) for v in d) < 2: continue
            k = [tuple(i.values()) for i in REG].index(tuple(v < 48 for v in d)); s = any(z[0] == 'L' and z[2] == z[4] == y and min(z[1], z[3]) <= x <= max(z[1], z[3]) and z[5] == 0xAAAAAA for z in r.screens[u[-2]][1])
            if s != (k in gray): e.append(('gray', x, y, k)); break
    return C.ok(name, not e, e[:2])
def st_of(nm): a, b, c, g = nm; return [[TY.index(a) + 1, *FIG[int(g)][0]], [TY.index(b) + 1, *FIG[int(g)][1]], [TY.index(c) + 1, 1, 2]]
for i, nm in enumerate(PRE): show([P(i + 1)], [[1, 3, 2], [2, 1, 3], [2, 1, 2]] if i == 5 else st_of(nm), 'syllogism %d of the list, %s: words, verdict, gray and X, with Import off and on' % (i + 1, nm))
for i in range(10):
    p = [rng.randint(1, 8) for _ in range(3)]; tr = ((3, 2), (1, 3), (1, 2)); st = [[(k + 1) // 2, *(t if k % 2 else t[::-1])] for k, t in zip(p, tr)]; show([P(9)] + [P(k) for k in p], st, 'built: %s ; %s / %s' % tuple(map(W4, st)))
r = run([P(6), P(9), P(1), NOPICK, P(9), P(1), P(1), NOPICK, NOPICK, P(8)]); C.ok('Esc while building a syllogism goes back to the list', not r.err and not r.left, r.err or r.left)
r = run([P(6), P(1)] + END); a = L.p.nst; r = run([P(6), P(1), K(45), K(2), ('tap', 100, 100), K(45)] + END); C.ok('a syllogism is ready in under 5 s on a G1 (about 18,000 steps with its picture; 92,000 before); stray keys and taps draw nothing', not r.err and a < 25000 and L.p.nst < a + 400, (a, L.p.nst))
# 7. Venn sets: verdict, regions, shading by the circles
for i, s in enumerate(['A n B', '(A u B) - C', '{}', 'U', 'C', '~(A n B)', 'A xor B xor C'] + [SET(2) for _ in range(12)]):
    e = parse(s); c3 = 'C' in toks(s); R = rows('ABC' if c3 else 'AB'); v = [int(ev(e, x)) for x in R]; r = run([P(5)] + typed(s) + [S(2)] + END); q = []
    if r.err or r.left: C.ok('sets: ' + s, False, (r.err, r.left)); continue
    u = pages(r); scr = r.screens[u[-2]][1]; t = txt(r, u[-2]); CX = ((72, 96, 48), (128, 96, 48), (100, 145, 48)) if c3 else ((72, 121, 58), (128, 121, 58))
    if [int(x) for x in r.G['LL_COLUMN']] != v or '%d of %d regions' % (sum(v), len(v)) not in t or nums([i + 1 for i, x in enumerate(v) if x]) not in ' '.join(t) or ('The empty set' in t) != (sum(v) == 0) or ('Everything (U)' in t) != all(v): q.append(t)
    for _ in range(150):
        x, y = rng.uniform(9, 191), rng.randint(34, 212); d = [math.hypot(x - a, y - b) - m for a, b, m in CX]
        if min(map(abs, d)) < 2: continue
        k = [tuple(z.values()) for z in R].index(tuple(w < 0 for w in d))
        if any(z[0] == 'L' and z[2] == z[4] == y and min(z[1], z[3]) <= x <= max(z[1], z[3]) and z[5] == 0x96BEF0 for z in scr) != bool(v[k]): q.append((x, y, k)); break
    C.ok('sets, %s: regions and shading' % s, not q, q[:2])
r = run([P(5)] + typed('A - B') + [S(4), S(2), F('C'), S(6), K(4), P(8)]); C.ok('Venn: Sets: Back after Edit keeps the old expression', not r.err and not r.left and 'A - B' in last(r), last(r)[:3])
# 8. words, help, the rest
r = run([P(1), S(5), K(4), S(1), S(5), K(4), K(4), P(2), S(1), S(1), S(5), K(4), K(4), P(3), P(2), S(1), S(1), S(1), S(5), K(4), K(4), P(5), S(5), K(4), S(1), S(5), K(4), K(4), P(6), P(8), S(5), K(4), K(4), P(8)])
C.ok('Help on every screen; Contingent, AAA-1, Import and the limits are explained', not r.err and not r.left and has(r, 'row. Contingent: true in some rows and false in others.', 'AAA-1: A all, E no, I some, O some-not', 'Import: do All and No say that such things exist?', 'Limits: 5 letters (32 rows) and 40 pieces.', 'Limits: 3 sets and 40 pieces.', 'so any conclusion follows from them.'), r.err or r.left)
r = run([P(7)] + [S(2)] * 9 + [S(1), K(4), P(8)]); C.ok('About: eight pages', not r.err and not r.left and has(r, 'About Logic (8 of 8)'))
r = run([P(3), NOPICK, P(2), S(6), P(4), ('pick', 0), P(6), NOPICK, P(8)]); C.ok('Esc and Back in every first question go to the menu', not r.err and not r.left, r.err or r.left)
print('Round 127: the small faults of the Virtual Calculator check')
def lap(V):
    "pairs of texts of one screen that stand on each other"
    V = [t for t in V if t[1].strip()]; return [(a[1], b[1]) for i, a in enumerate(V) for b in V[i + 1:] if a[1] != b[1] and abs(a[3] - b[3]) < 9 and a[2] < b[2] + tw(b[1], b[4]) - 1 and b[2] < a[2] + tw(a[1], a[4]) - 1]
def flat(r, i): return ' '.join(txt(r, i))
A5, B5 = 'P & Q & R & S & T', '~(P & Q & R & S & T)'; equiv(A5, B5, '32 rows that differ: the numbers and the verdicts are all there'); r = run([P(2)] + typed(A5) + typed(B5) + [S(2)] + END); q = [lap(visible(r.screens[i][1])) for i in pages(r)]; i = pages(r)[-2]
C.ok('32 rows that differ: the list says how many more there are, and nothing stands on anything', not r.err and '14 and 18 more (see Facts)' in flat(r, i) and not any(q), q)
arg(['P | Q | R | S | T'], 'P & Q & R & S & T', '30 counterexample rows'); r = run([P(3), P(1)] + typed('P | Q | R | S | T') + typed('P & Q & R & S & T') + [S(2), K(4), P(8)]); i = pages(r)[-2]; V = visible(r.screens[i][1])
C.ok('30 counterexample rows: "Page 1 of 2" stands above the touch keys', not r.err and any(t[1] == 'Page 1 of 2' and t[3] + 10 <= 220 for t in V) and not lap(V), [t[1:4] for t in V if t[1].startswith('Page')])
r = run([P(1)] + typed('P Q')[:-1] + [S(5), K(4)] + [K(4)] * 3 + END); s = [flat(r, i) for i in pages(r)]; C.ok('a refused line is still refused after Help and Back', sum('Piece 2 needs an operator before it' in x for x in s) >= 2 and not any('Complete.' in x and 'PQ' in x for x in s), (r.err, r.left, s[-4:]))
layout(L); C.end()
