"""test_CipherLab1.py -- the four-point standard (verify/standard/README.md) for CipherLab1_Claude. References: the four codes, the Enigma machine, chi-square, the index of coincidence and the bans written again here in Python; the length of a keyword tried on English text."""
from collections import Counter
from kit_number import *
L = Lab('cipherlab/CipherLab1_Claude.txt', 'CIPHERLAB1_CLAUDE'); D = S; E_ = K(4); DR = [0]
L.wrap('C1Title', lambda f, *a: DR.__setitem__(0, DR[0] + 1) or f(*a)); L.wrap('C1Pause', lambda f, ms: 0)
def run(ev, end=(E_, P(8)), **k): DR[0] = 0; return L.run([K(30)] + ev + list(end), tmax=100, **k)
def bad(r): return (r.err, r.left, r.msgs) if r.err or r.left or r.msgs else None
ENG = [8167, 1492, 2782, 4253, 12702, 2228, 2015, 6094, 6966, 153, 772, 4025, 2406, 6749, 7507, 1929, 95, 5987, 6327, 9056, 2758, 978, 2360, 150, 1974, 74]; PR = [x / sum(ENG) for x in ENG]; AB = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
let = lambda t: [ord(c) - 65 for c in t if c in AB]; cm = lambda v, n=0: '{:,.{}f}'.format(math.floor(abs(v) * 10 ** n + .5) / 10 ** n, n)
def vig(t, key, d=1):
    o = ''; j = 0
    for c in t:
        if c in AB: o += AB[(ord(c) - 65 + d * key[j % len(key)]) % 26]; j += 1
        else: o += c
    return o
def cnt(t): c = Counter(let(t)); return [c[i] for i in range(26)]
def chi(c, s): n = sum(c); return sum((c[(j + s) % 26] - n * PR[j]) ** 2 / (n * PR[j]) for j in range(26))
def ic(c): n = sum(c); return sum(x * (x - 1) for x in c) / (n * (n - 1)) if n > 1 else 0
L.fresh(init='C1Init'); MSG = [L.f('C1Sample', i) for i in (1, 2, 3)]; LINK = lambda i: [P(1), P(i), K(30)]
print('1. The shift code')
q = []
for i, m in enumerate(MSG):
    for s in (0, 3, 13, 25):
        t = vig(m, [s]); c = cnt(t); x = [chi(c, k) for k in range(26)]; o = sorted(range(26), key=lambda k: x[k]); r = run(LINK(i + 1) + [P(2)] + ([D(1), P(2), F(s)] if s != 3 else []) + [D(4)]); T = last(r); clear = x[o[1]] >= 3 * x[o[0]]
        w = ['Lowest bar: shift %d, chi-square %s' % (o[0], cm(x[o[0]], 1)), 'Next lowest: shift %d at %s. %s' % (o[1], cm(x[o[1]], 1), 'A clear winner.' if clear else 'Too close: read it and judge.')]
        if bad(r) or r.H.get('C1_LOCKED', r.G.get('C1_LOCKED')) != t or any(y not in T for y in w) or max(abs(float(a) - b) for a, b in zip(r.G['C1_CHI'], x)) > 1e-6 or o[0] != s: q.append((i, s, bad(r), w, T))
C.ok('3 messages, 4 shifts: the locked text, 26 chi-squares and the answer', not q, q[:1])
r = run([P(2), D(3)] + [K(8)] * 4); c = cnt(vig(MSG[1], [3])); C.ok('Slide: chi-square at each place, and the lowest so far stays in sight', not bad(r) and all(has(r, 'Moved back %d:  chi-square = %s' % (k, cm(chi(c, k), 1))) for k in range(5)) and 'Smaller = closer to English. Lowest so far: %s, moved back 3.' % cm(chi(c, 3), 1) in last(r), last(r)[-6:])
r = run([P(1), P(4), F('Fuzzy jazz quiz'), K(30), P(2), D(4)]); C.ok('a message with few letters: "Too close"', not bad(r) and any('Too close' in x for x in last(r)))
C.ok('no page judges by the 5% line; About still explains it', '37.7' not in open(REPO + 'cipherlab/CipherLab1_Claude.txt', encoding='utf-8').read().split('EXPORT C1_Text')[1] and 'its 5% line is 37.65' in open(REPO + 'cipherlab/CipherLab1_Claude.txt', encoding='utf-8').read())
print('2. The keyword code')
def bars(t): l = let(t); return [sum(ic([l[c::n].count(j) for j in range(26)]) for c in range(n)) / n for n in range(1, 13)]
def pick(v): need = min(.0655, max(v) - .006); return next(i for i, x in enumerate(v) if x >= need) + 1
def find(t, n): l = let(t); o = [[l[c::n].count(j) for j in range(26)] for c in range(n)]; return ''.join(AB[min(range(26), key=lambda s: chi(k, s))] for k in o)
q = []; good = 0
for i, m in enumerate(MSG[1:]):
    for key in ('A', 'AB', 'KEY', 'CRIME', 'STATISTICS', 'EVIDENCE', 'TOOTH'):
        t = vig(m, let(key)); v = bars(t); n = pick(v); f = find(t, n); r = run(LINK(i + 2) + [P(3), D(1), P(2), F(key), D(3), D(4)]); T = last(r); ok = vig(t, let(f), -1) == m; good += ok
        if bad(r) or r.G['C1_LOCKED'] != t or 'Keyword found: ' + f not in T or ('It unlocks' in ' '.join(T)) != ok or not has(r, 'Keyword length: %d   (bar %s)' % (n, cm(v[n - 1], 3))): q.append((i, key, n, f, bad(r), T))
C.ok('14 locks: the lengths, the keyword found, and whether it unlocks', not q, q[:1]); C.ok('the keyword A on the message at the start is found with length 1 (it said 5)', pick(bars(vig(MSG[1], [0]))) == 1 and good >= 12, good)
old = lambda v: next(i for i, x in enumerate(v) if x >= max(v) - .006) + 1; TX = ''.join(c for c in ' '.join(re.findall('"([^"]*)"', open(REPO + 'cipherlab/CipherLab1_Claude.txt', encoding='utf-8').read().split('C1About()\nBEGIN')[1])).upper() if c in AB); g = random.Random(3); a = b = 0
for _ in range(250):
    s = g.randrange(len(TX) - 130); key = [g.randrange(26) for _ in range(g.randrange(1, 9))]; t = vig(TX[s:s + 130], key); v = bars(t); a += vig(t, let(find(t, pick(v))), -1) == TX[s:s + 130]; b += vig(t, let(find(t, old(v))), -1) == TX[s:s + 130]
C.ok('250 pieces of 130 letters: the new rule finds the keyword more often than the old one', a > b, (a, b))
r = run([P(3), D(3), K(2), D(4)]); C.ok('a length of your own: 6 columns, and "Wrong"', any('Each of the 6 columns' in x for x in last(r)) and any('Wrong' in x for x in last(r)))
print('3. Enigma')
W = dict(zip((1, 2, 3, 4, 5), ('EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'AJDKSIRUXBLHWTMCQGZNPYFVOE', 'BDFHJLCPRTXVZNYEIWGAKMUSQO', 'ESOVPZJAYQUIRHXLNFTGKDCMWB', 'VZBRGITYUPSDNHLXAWMJQOFECK'))); TURN = {1: 'Q', 2: 'E', 3: 'V', 4: 'J', 5: 'Z'}; UKW = 'YRUHQSLDPXNGOKMIEBFZCWVJAT'
def enigma(t, rot, start, plugs=''):
    p = [ord(c) - 65 for c in start]; sw = {}; o = ''
    for x in plugs.split(): sw[x[0]] = x[1]; sw[x[1]] = x[0]
    for c in t:
        if c not in AB: o += c; continue
        if AB[p[1]] == TURN[rot[1]]: p[0] = (p[0] + 1) % 26; p[1] = (p[1] + 1) % 26
        elif AB[p[2]] == TURN[rot[2]]: p[1] = (p[1] + 1) % 26
        p[2] = (p[2] + 1) % 26; x = ord(sw.get(c, c)) - 65
        for k in (2, 1, 0): x = (ord(W[rot[k]][(x + p[k]) % 26]) - 65 - p[k]) % 26
        x = ord(UKW[x]) - 65
        for k in (0, 1, 2): x = (W[rot[k]].index(AB[(x + p[k]) % 26]) - p[k]) % 26
        o += sw.get(AB[x], AB[x])
    return o
C.ok('my own Enigma: AAAAA gives BDZGO, the known answer', enigma('AAAAA', (1, 2, 3), 'AAA') == 'BDZGO'); q = []
for rot, st, pl in (((1, 2, 3), 'AAA', ''), ((3, 1, 2), 'KEY', 'AB CD EF'), ((5, 4, 1), 'ADQ', 'QZ'), ((2, 5, 4), 'ZEI', 'AZ BY CX DW EV FU GT HS IR JQ KP LO MN')):
    r = run([P(1), P(3), K(30), P(4), D(2), P(1), F(100 * rot[0] + 10 * rot[1] + rot[2]), D(2), P(2), F(st), D(2), P(3), F(pl), D(1), D(2)], end=(E_, E_, P(8))); t = enigma(MSG[2], rot, st, pl); c = cnt(t); T = last(r)
    w = ['331 letters. Letters left as themselves: 0.', 'Index of coincidence %s  (English 0.066, random 0.038)' % cm(ic(c), 3), 'Lowest chi-square of the 26 shifts: %s  (as a shift code: %s)' % (cm(min(chi(c, k) for k in range(26)), 1), cm(chi(cnt(MSG[2]), 0), 1))]
    q += [(rot, bad(r))] if bad(r) or r.G['C1_LOCKED'] != t else [(rot, x) for x in w if not has(r, x)]
C.ok('4 settings, the paragraph: the locked text (rotors I to V, the double step, 13 plugs) and its numbers', not q, q[:2])
KEY = {c: k for c, k in zip(AB, list(range(14, 19)) + list(range(20, 30)) + list(range(31, 36)) + list(range(37, 41)) + [42, 43])}; r = run([P(4)] + [K(KEY[c]) for c in 'STATS'] + [D(4)]); t = enigma('STATS', (1, 2, 3), 'AAA'); C.ok('letter keys: the lamps, and Unlock gives the letters back', not bad(r) and ''.join(AB[int(x)] for x in r.G.get('OUTL', [])) in ('', 'STATS') and has(r, 'S lit %s. The rotors now show A A F.' % t[4], 'The lit letters went back in from the same start.'), t)
r = run([P(4), TAP(30, 85), TAP(112, 40), TAP(112, 65), TAP(208, 40)]); C.ok('a tap on a letter, and on the two halves of a rotor window', not bad(r) and has(r, 'Q lit %s.' % enigma('Q', (1, 2, 3), 'AAA'), 'Start: B A B', 'Start: A A B', 'Start: A A C'), bad(r))
print('4. The evidence')
def bans(t): h = [[0.] * 26]; [h.append([a + math.log10(26 * PR[(c - s) % 26]) for s, a in enumerate(h[-1])]) for c in let(t)[:60]]; return h
q = []
for i, m in enumerate(MSG):
    t = vig(m, [3]); h = bans(t); N = len(h) - 1; r = run(LINK(i + 1) + [P(5), D(3)]); T = last(r); o = sorted(range(26), key=lambda s: -h[N][s]); a, b = h[N][o[0]], h[N][o[1]]; p = 100 / sum(10 ** (x - a) for x in h[N]); at = next((k for k in range(N + 1) if max(h[k]) >= 2), 0)
    sg = lambda v: ('+' if v > 0 else '') + ('-' if v < 0 else '') + cm(v, 1); w = ['Shift %d leads: %s decibans (%s bans)' % (o[0], sg(10 * a), cm(a, 2)), 'Probability, with the 26 shifts equal at the start: ' + ('over 99.9%' if p > 99.9 else cm(p, 1) + '%'), 'Reached 20 decibans (100 to 1) at letter %d. Next: shift %d, %s' % (at, o[1], sg(10 * b))]
    q += [(i, x, T) for x in w if x not in T] + ([(i, bad(r))] if bad(r) else [])
C.ok('Run on the 3 messages: the leader, its bans, the probability, the letter at 20 decibans', not q, q[:1])
r = run([P(5)] + [D(2)] * 5 + [K(7)] * 2 + [K(8)]); h = bans(vig(MSG[1], [3])); C.ok('Step and Left: 4 letters read at the end', 'Read 4 of 60 letters. Last one: M' in last(r) and r.G['C1BANN'] == 4, last(r)[-6:])
n0 = []; f0 = L.wrap('C1BanSeg', lambda f, *a: n0.append(a[5]) or f(*a)); r = run([P(5), D(3)]); C.ok('Run draws each letter once: 60 times 26 gray lines', n0.count(0) == 1560, n0.count(0)); r = run([P(5), D(3), D(2)]); C.ok('Again starts from the first letter', any('Nothing read yet.' in x for x in last(r)))
print('5. The homophonic code')
def table(key):
    n = [max(1, 100 * x // sum(ENG)) for x in ENG]; rem = [100 * x - (100 * x // sum(ENG)) * sum(ENG) if 100 * x // sum(ENG) >= 1 else -1 for x in ENG]
    for _ in range(100 - sum(n)): b = max(range(26), key=lambda k: (rem[k], -k)); n[b] += 1; rem[b] = -1
    d = list(range(100)); x = key
    for i in range(100, 1, -1): x = (75 * x + 74) % 65537; j = x % i; d[i - 1], d[j] = d[j], d[i - 1]
    o = []; p = 0
    for k in n: o.append(sorted(d[p:p + k])); p += k
    return o, x
def homo(t, key):
    pool, x = table(key); o = []; gap = 0
    for c in t:
        if c in AB: o += ['/'] if gap and o else []; gap = 0; x = (75 * x + 74) % 65537; k = pool[ord(c) - 65]; o.append('%02d' % k[x % len(k)])
        else: gap = 1
    return ' '.join(o)
q = []
for i, m in enumerate(MSG):
    for key in (1401, 1, 9999): t = homo(m, key); r = run(LINK(i + 1) + [P(6), D(1), P(2), F(key), D(4), D(3), D(3)]); c = Counter(t.replace('/ ', '').split()); q += [(i, key, bad(r))] if bad(r) or r.G['C1_HOMO'] != t or [int(x) for x in r.G['C1_HCOUNTS']] != [c['%02d' % k] for k in range(100)] or 'Same as the message, letter for letter.' not in last(r) else []
C.ok('3 messages, 3 keys: the codes, the counts, and the message read back', not q, q[:2])
r = run([P(6), D(3), K(30), F('08 . 5 / 100 xx 99')]); C.ok('typed codes: a letter, a break, one digit, and ? for what is no code', any(re.fullmatch(r'[A-Z] [A-Z] \?\?[A-Z]', x) for x in last(r)), last(r))
r = run([P(6), K(7), D(2)] + [K(12)] * 20); C.ok('Left changes the key; the table scrolls to Z', not bad(r) and has(r, 'Key 1400') and 'Z' in last(r)); r = run([P(6), D(1), P(2), F(1), K(7)]); C.ok('before key 1 comes 9999', r.G['C1HKEY'] == 9999)
print('6. The forms and the keys')
for nm, ev, vals, f, w, st in (('shift', [P(2), D(1), P(2)], (-1, 26, 2.5, 1E99), 7, 'from 0 to 25', 'C1LOCKS'), ('key', [P(6), D(1), P(2)], (0, 10000, 1.5, -3), 7, 'from 1 to 9999', 'C1HKEY'), ('rotor order', [P(4), D(2), P(1)], (112, 126, 99, 1234, 123.5), 321, 'three different digits from 1 to 5', None)):
    for v in vals: r = run(ev + [F(v), F(f)]); C.ok('a %s of %s is refused in words, and the form comes back' % (nm, v), r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0] and (r.G[st] == f if st else [int(x) for x in r.G['C1ROTL']] == [3, 2, 1]), r.msgs or r.err)
for nm, ev, v, f, w in (('keyword', [P(3), D(1), P(2)], '123', 'KEY', '1 to 12 letters'), ('keyword', [P(3), D(1), P(2)], 'ABCDEFGHIJKLM', 'KEY', '1 to 12 letters'), ('start', [P(4), D(2), P(2)], 'AB', 'ABC', 'exactly three letters'), ('plug', [P(4), D(2), P(3)], 'AB AC', 'AB CD', 'one pair only'), ('plug', [P(4), D(2), P(3)], 'ABC', '', 'one pair only'), ('message', [P(2), D(1), P(1), P(4)], '12 34', 'HELLO', 'at least one letter')): r = run(ev + [F(v), F(f)]); C.ok('a %s of "%s" is refused in words' % (nm, v), r.err is None and not r.left and len(r.msgs) == 1 and w in r.msgs[0], r.msgs or r.err)
r = run([P(2), D(1), P(2), F([1, 2])] + [CANCEL] * 0); C.ok('a list is not taken by a number field', r.msgs[:1] == ['(field refused a list)'], r.msgs); r = run([P(1), P(4), F('Ab c' * 150), K(30), P(2)]); C.ok('a message of 600 characters: cut at 450, and the program says so', len(r.msgs) == 1 and '450' in r.msgs[0] and len(r.G['C1_TEXT']) == 450, r.msgs)
for p, ev in ((2, [D(3)]), (3, [D(3)]), (4, []), (5, []), (6, [])):
    n = run([P(p)] + ev); a = DR[0]; r = run([P(p)] + ev + [K(19), K(47), K(45)]); C.ok('screen %d: a key without a job draws nothing' % p, not bad(r) and DR[0] == a, (a, DR[0]))
r = run([P(2), D(1), NOPICK, D(1), P(1), NOPICK]); C.ok('Esc in the menus of New changes nothing', not bad(r) and r.G['C1LOCKS'] == 3)
print('7. Help and the words')
HP = {(2,): ('Shift Code, Lock',), (2, 3): ('Shift Code, Slide',), (2, 4): ('Shift Code, Break',), (3,): ('Keyword Code, Lock',), (3, 3): ('Keyword Code, Length',), (3, 4): ('Keyword Code, Break',), (4,): ('Enigma',), (4, 3): ('Enigma, Wiring',), (4, 1): ('Enigma, Whole Message',), (5,): ('Weigh the Evidence',), (5, 4): ('What a Letter Is Worth',), (6,): ('Homophonic Code, Lock',), (6, 2): ('Homophonic Code, Pools',), (6, 3): ('Homophonic Code, Unlock',), (6, 4): ('Homophonic Code, Counts',)}; q = []
for k, (w,) in HP.items(): r = run([P(k[0])] + [D(x) for x in k[1:]] + [D(5), E_], end=(E_,) * (1 + (k in ((4, 1), (5, 4)))) + (P(8),)); q += [(k, bad(r))] if bad(r) or not any(txt(r, p)[0] == 'Help: ' + w for p in pages(r)) else []
C.ok('Help on each of the 15 pages opens the page about it, and goes back', not q, q[:3])
r = run([P(7)] + [K(8)] * 12 + [K(7)], end=(E_, P(8))); C.ok('About: 12 pages, there and back', not bad(r) and has(r, 'About Old Codes (12 of 12)', 'About Old Codes (11 of 12)', 'The techniques demonstrated here are')); r = run([], end=(P(8),)); C.ok('the opening page: what to do, and the version', has(r, 'What to do: pick Shift code in the menu, and tap Break.', 'version 1.07')); C.ok('Quit gives words', r.ended and r.ret == 'CipherLab 1: see C1_Text, C1_Locked, and C1_Counts', r.ret)
# round 127: the small faults that the Virtual Calculator check found
L.fresh(init='C1Init'); h = lambda s: [int(x) for x in L.f('C1HCodes', s)]; q = [(s, h(s)) for s, w in (('15 03 / 24', [15, 3, -1, 24]), ('15 (03/24)', [15, 3, -1, 24]), ('02.21', [2, -1, 21]), ('15 03 . 24', [15, 3, -1, 24]), ('((15/3)/24) 7', [15, -1, 3, -1, 24, 7]), ('100 x 9', [-2, -2, 9]), ('8', [8]), ('', [])) if h(s) != w]
C.ok('codes of my own: a dot or a / ends a word wherever it stands, and the fraction the form makes loses nothing', not q, q)
f1 = [r.G['C1_HOMO'] for r in [run([P(6)])]][0]; g1 = ' '.join(f1.replace('/', ' / ').split()); i = g1.index(' / '); a, b = g1[:i].split(' '), g1[i + 3:].split(' '); fr = ' '.join(a[:-1] + ['(%s/%s)' % (a[-1], b[0])] + b[1:]); r = run([P(6), D(3), K(30), F(fr)]); r2 = run([P(6), D(3)]); C.ok('the locked text typed with the divide key opens as the message does', L.f('C1HUnlock', fr) == L.f('C1HUnlock', f1), (fr[:60], L.f('C1HUnlock', fr)[:40]))
q = []
for n in range(0, 12): r = run(LINK(3) + [P(5)] + [D(2)] * 12 + [K(7)] * (12 - n)); q += [(n, last(r)[:12])] if bad(r) or int(r.G['C1BANN']) != n or 'decibans' not in last(r) else []
r = run(LINK(3) + [P(5), D(3)] + [K(7)] * 106); q += [last(r)] if 'decibans' not in last(r) else []; C.ok('Weigh the Evidence: "decibans" stays whole at every step back', not q, q[:2])
r = run([P(2), D(3)]); src = open(REPO + 'cipherlab/CipherLab1_Claude.txt', encoding='utf-8').read(); q = []
for n in (0, 1, 2, 25): r = run([P(2), D(3)] + [K(8)] * n); q += [(n, [x for x in last(r) if 'moved back' in x])] if 'this message, moved back %d place%s' % (n, '' if n == 1 else 's') not in last(r) else []
C.ok('Slide: moved back 1 place, 2 places', not q, q); C.ok('Enigma: touch keys that fit', 'C1Bar({"Text","Set",IFTE(viewNo==1,"Wiring","Lamps")' in src)
L.lay = {k: v for k, v in L.lay.items() if 'cut by its width limit' not in k}     # the trial text of the sweep is cut at the edge on purpose
layout(L); C.end()
