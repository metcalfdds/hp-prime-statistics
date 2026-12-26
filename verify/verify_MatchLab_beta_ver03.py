#!/usr/bin/env python3
"""verify_MatchLab_beta_ver03.py -- checks MatchLab beta ver03 (26 Dec 2026), a candidate for the third volume, beside
verify/standard/tests/test_MatchLab.py, which has the numbers, the forms and the keys.

  S  static: the build, the first line, the Home settings, ASCII, LOCAL lines, number fields, names, the helpers that are
     PhotoGramLab's, colours.
  D  layout, at the glyph widths measured on the Virtual Calculator (verify/round11): every text inside its page and its box, no
     text on another, the soft keys, the menu, the forms, the message boxes, the returned line, commas, the words, and the count of
     statements of the slowest page.
  C  against beta ver02, with the same entries and the same random numbers: the same numbers, answers, pages and figures.
  W  a random student: 60 runs of 400 events in the second runner (verify/round105/test/ppl2.py).

It runs in the second runner, a simulation on a PC, and needs nothing but Python: the harness ppl_run_v3e and the gate
ppl_gate_v1e need hp-prime-kit, which was not on the computer that wrote this.  Nothing here is device evidence.

    python3 verify/verify_MatchLab_beta_ver03.py"""
import glob, io, itertools, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); os.chdir(REPO)
for d in ('verify/standard/tests', 'verify/round105/test', 'verify/matchlab_ver03', 'tools'): sys.path.insert(0, os.path.join(REPO, d))
from kit_lab import Lab, K, S, P, F, TAP, CANCEL, pages, txt, visible  # noqa: E402
from ppl2 import Walker  # noqa: E402
from msgbox_fit_v1 import box_lines, returned_lines  # noqa: E402
import make_matchlab as MB  # noqa: E402
NAME = 'MatchLab_beta_ver03'
PROG = next(p for p in ('candidates/%s.txt' % NAME, 'programs/%s.txt' % NAME) if os.path.exists(p))
SRC = io.open(PROG, encoding='utf-8').read(); lines = SRC.split('\n'); code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
GW = json.load(open('verify/round11/glyph_widths_vc.json')); FAIL, N = [], [0]
def px(t, f=1): return sum(GW.get(str(ord(c)), [6, 7, 8])[min(3, int(f)) - 1] for c in t)
def check(name, ok, detail=''):
    N[0] += 1; print(('PASS ' if ok else 'FAIL ') + name + ('   ' + str(detail)[:900] if detail != '' and not ok else ''), flush=True)
    if not ok: FAIL.append(name)

print('=== S. static')
check('S0 the file is what verify/matchlab_ver03/make_matchlab.py writes', MB.build() == SRC)
check('S1 the first line is the pragma; the header, the opening page and Help say beta ver03', lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// MATCHLAB - beta ver03' in SRC and 'TEXTOUT_P("beta ver03"' in SRC and 'MatchLab beta ver03, December' in ' '.join(re.findall(r'mkLn\("([^"]*)"', SRC)))
m = re.search(r'EXPORT MatchLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement sets the four Home settings', bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=", no STEP -1, no FREEZE, all ASCII', '!=' not in code and 'STEP -' not in code and 'FREEZE' not in code and all(ord(c) < 127 for c in SRC))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every one of the %d LOCAL lines names at most 6 variables, at the top of its routine' % len(loc), all(len(l.split('//')[0].split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc) and not re.search(r'(?m)^  (?!LOCAL)\S[^\n]*\n(?:  [^\n]*\n)*  LOCAL ', code))
forms = re.findall(r'INPUT\(\{(.*?)\}, ', SRC); check('S5 every field of the %d forms takes numbers only' % len(forms), len(forms) == code.count('INPUT(') and all(f.count('{') == f.count(',[0]}') for f in forms))
heads = re.findall(r'^(?:EXPORT )?([A-Za-z]\w*)\(', SRC, re.M); own = [h for h in heads if h != 'MatchLab']
run = lambda *a: subprocess.run([sys.executable] + list(a), capture_output=True, text=True)
others = [p for p in sorted(sum((glob.glob(g) for g in ('programs/*.txt', 'candidates/*.txt', 'extras/showcase/*.txt', 'extras/games/*.txt', 'extras/sudoku/*.txt', 'math-theory-claude/*.txt', 'math-labs/**/*.txt')), [])) if 'MatchLab_beta' not in p]
cs, fn = run('tools/case_scan_v3.py', '--strict', PROG), run('tools/fleet_names_v2.py', *others, PROG)
check('S6 only MatchLab() and MK_VALS are EXPORTed; the other %d routines begin with mk; case_scan_v3 --strict finds nothing; no clash with %d other files names MatchLab' % (len(own), len(others)), re.findall(r'^EXPORT (\w+)', SRC, re.M) == ['MK_VALS', 'MatchLab'] and all(h.startswith('mk') for h in own) and cs.returncode == 0 and NAME not in fn.stdout.split('RESULT')[0].replace(PROG, ''), (cs.stdout[-300:], [l for l in fn.stdout.split('\n') if 'MatchLab' in l][:4]))
used = [os.path.basename(p) for p in others if re.search(r'(?m)^(?:EXPORT )?mk\w*\(|\bMK_VALS\b', io.open(p, encoding='utf-8', errors='ignore').read())]
check('S7 no other program has a routine that begins with mk or uses MK_VALS', not used, used)
check('S8 every routine is called, and stands above its first call', all(re.search(r'\b%s\(' % h, code).start() == re.search(r'(?m)^%s\(' % h, code).start() and len(re.findall(r'\b%s\(' % h, code)) > 1 for h in own), [h for h in own if len(re.findall(r'\b%s\(' % h, code)) < 2 or re.search(r'\b%s\(' % h, code).start() != re.search(r'(?m)^%s\(' % h, code).start()])
check('S9 one MSGBOX, in mkMsg; mkAfter follows every form and menu', code.count('MSGBOX(') == 1 and all('mkAfter();' in SRC[i.start():i.start() + 500] for i in re.finditer(r'(?:INPUT|CHOOSE)\(', SRC)))
pg_ = io.open(sorted(glob.glob('programs/PhotoGramLab_beta_ver*.txt'))[-1], encoding='utf-8').read()
def body(src, n): q = re.search(r'\n' + n + r'\(.*?\nEND;', src, re.S); return q.group(0) if q else None
hs = 'Cm F TW Drain After WaitAny Get Msg Page Ln Say Rt PgEnd'.split(); check('S10 %d helpers are PhotoGramLab\'s, letter for letter but for the prefix' % len(hs), all(body(SRC, 'mk' + n) and body(SRC, 'mk' + n) == body(pg_, 'hj' + n).replace('hj', 'mk') for n in hs))
def lum(h): v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; v = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
col = dict(re.findall(r'(mk[A-Z]+) := #([0-9A-F]{6})h', SRC)); con = lambda a, b: (max(lum(col[a]), lum(col[b])) + .05) / (min(lum(col[a]), lum(col[b])) + .05)
boxes = [('mkDGRN', 'mkLGRN'), ('mkDMAG', 'mkLMAG'), ('mkDORN', 'mkLORN'), ('mkBLK', 'mkLORN'), ('mkBLUE', 'mkLBLU'), ('mkDGRN', 'mkLORN'), ('mkDMAG', 'mkLORN')]
check('S11 small text on the tinted boxes has a contrast of 4.5 to 1 or more (WCAG AA): ' + ', '.join('%s %.1f' % (a[2:], con(a, b)) for a, b in boxes), all(con(a, b) >= 4.5 for a, b in boxes))

print('=== D. layout')
L = Lab(PROG, 'MATCHLAB'); E1 = [K(30)]; OUT = [K(4), K(4)]; CITY = lambda n, x: [S(2), F(n, x)]
TOUR = [S(1), S(1), K(4), S(2), K(4), S(3), K(4), K(4), S(3)] + [K(12)] * 5
runs = [L.run(E1 + CITY(n, x) + TOUR + [S(1), F(o)] + OUT) for n, x, o in ((9999999, 999999, .0001234), (9999999, 100, 999900), (10000, 999999, .0001234), (8888888, 777777, 888888), (10 ** 7, 10 ** 6, 1), (9999999, 123457, 77.77), (10000, 10000, 1), (9999888, 888, .001234), (4848484, 8484, 484.8))]
runs.append(L.run(E1 + [S(5)] + [K(8)] * 9 + [K(4)])); runs += [L.run(E1 + [S(4)] + sum(([S(a), S(4)] for _ in range(6)), []) + OUT) for a in (1, 2, 3)]; runs.append(L.run(E1 + [K(2)] * 4 + [K(8)] * 4 + [K(4)]))
bad, n = [], 0
for r in runs:
    for i in pages(r):
        scr = r.screens[i][1]; T = visible(scr); n += 1
        frame = [q for q in scr if q[0] == 'R' and q[1] == 4 and q[2] == 4 and q[3] == 315]
        for _, t, x, y, f, c, wd, ln in T:
            w = px(t.rstrip(), f)
            if x + w > (313 if frame else 319) or (wd and w > wd) or y < 0 or y + (11 if f == 1 else 14) > (234 if frame else 219): bad.append(('edge', t, x, y, w, wd))
            for q in scr:
                if q[0] == 'R' and q[3] - q[1] > 60 and q[4] - q[2] > 15 and q[1] < x < q[3] and q[2] <= y < q[4] and (x + w > q[3] or y + (10 if f == 1 else 13) > q[4]): bad.append(('box', t, q[:5], x + w))
        for a, b in itertools.combinations(T, 2):
            ha, hb = (11 if z[4] == 1 else 14 for z in (a, b))
            if a[1].strip() and b[1].strip() and a[3] < b[3] + hb and b[3] < a[3] + ha and a[2] < b[2] + px(b[1].rstrip(), b[4]) and b[2] < a[2] + px(a[1].rstrip(), a[4]) and abs(a[3] - b[3]) != 11: bad.append(('over', a[1], b[1]))
check('D1 %d pages at their widest numbers: every text is inside its page, its width and its box, and none lies on another' % n, not bad and not any(r.err for r in runs), (list(dict.fromkeys(map(str, bad)))[:6], [r.err for r in runs if r.err]))
soft = set(re.findall(r'"([^"]+)"', ' '.join(re.findall(r'DRAWMENU\(\{([^}]*)\}', SRC)))); check('D2 the %d soft-key labels are at most 1 pixel wider than "Chance", which fits its key: %s' % (len(soft), ', '.join(sorted(soft))), all(px(s_, 3) <= px('Chance', 3) + 1 for s_ in soft), {s_: px(s_, 3) for s_ in soft})
menu = re.findall(r'CHOOSE\(muI, "([^"]*)", \{([^}]*)\}', SRC)[0]; it = re.findall(r'"([^"]*)"', menu[1]); check('D3 the menu has %d lines (8 at most) of at most 30 characters' % len(it), len(it) <= 8 and max(map(len, it)) <= 30)
fm = re.findall(r'INPUT\(\{.*?\}, "([^"]*)", \{([^}]*)\},\s*\{([^}]*)\}', SRC, re.S); q = lambda s_: re.findall(r'"([^"]*)"', s_)
check('D4 the forms: titles within 31 characters, labels within 14, help lines within 47', len(fm) == 2 and all(len(a) <= 31 and max(map(len, q(b))) <= 14 and max(map(len, q(c))) <= 47 for a, b, c in fm), fm)
msgs = [m_ for r in (L.run(E1 + CITY(1, 100) + [K(4)]), L.run(E1 + CITY(10000, 1) + [K(4)]), L.run(E1 + [S(3), S(1), F(0)] + OUT), L.run(E1 + [S(3), S(1), F(888888.8)] + OUT), L.run(E1 + [S(3), S(1), F(.000888888)] + OUT)) for m_ in r.msgs]
check('D5 the %d message boxes take at most 5 lines' % len(msgs), len(msgs) == 5 and max(len(box_lines(m_)) if not isinstance(box_lines(m_), int) else box_lines(m_) for m_ in msgs) <= 5, msgs)
rets = [L.run(E1 + CITY(n_, x_) + [S(4)] + sum(([S(1), S(4)] for _ in range(5)), []) + [S(1)] + OUT).ret for n_, x_ in ((9999999, 100), (10000, 999999), (8888888, 1234))]
rl = [returned_lines(NAME, t) for t in rets]; check('D6 the returned line takes at most 5 lines, and none ends with a sign', all(len(z) <= 5 and not any(l.rstrip()[-1:] in '=<>~' for l in z) for z in rl), rl)
every = [t for r in runs for i in pages(r) for t in txt(r, i)] + msgs + rets + it
bad = [t for t in every if re.search(r'(?<![\d,.])\d{4,}(?![\d,])', t) and not re.search(r'\((?:1987|2010|2015)\)|\b2015\)|December 2026|0\.\d+', t)]; check('D7 commas in every number of four digits or more', not bad, bad[:4])
bad = [t for t in every if re.search(r'\bchances?\b|\bshares?\b|\bodds are (?!1 to 10\.|10 to 1\.)', t, re.I)]; check('D8 the screens say "probability" and not "chance", and never "share"', not bad, bad[:4])
bad = [t for t in every if 'guilt' in t.lower() and not re.search(r'cannot tell us who is guilty|probability of guilt|Is the defendant guilty|^guilt\.\s*$', t)]; check('D9 guilt is named only where the page says that a match does not show it', not bad, bad[:4])
worst = max((sc[2], w_) for r in runs for w_, sc in enumerate(r.screens)); check('D10 the slowest page takes %d statements, about %.1f s on a G1 at 0.17 ms each' % (worst[0], worst[0] * .00017), worst[0] < 6000)

print('=== C. against beta ver02')
only = run('verify/matchlab_ver03/only_words.py'); check('C1 the code is that of beta ver02, line for line, and outside Help so is every text but the version', only.returncode == 0, only.stdout[-900:])
W = json.load(open('verify/matchlab_ver03/corrections_chatgpt.json'))['corrections']; T = io.open('verify/matchlab_ver03/words.py', encoding='utf-8').read(); T0 = io.open('verify/matchlab_ver02/words.py', encoding='utf-8').read()
new_ = T0
for w_ in W: new_ = new_.replace('"%s"' % w_['old'], '"%s"' % w_['put_in'])
strip = lambda s_: s_.replace('beta ver02', 'beta ver03').split('HELP = [', 1)[1]
check('C2 the words of Help and the quiz are those of beta ver02 with the %d corrections of the audit, and nothing else' % len(W), len(W) == 5 and strip(new_) == strip(T))
L1 = Lab('verify/matchlab_ver02/MatchLab_beta_ver02.txt', 'MATCHLAB'); diff = []
SE = [CITY(n_, x_) + TOUR + [S(1), F(o)] for n_, x_, o in ((9999999, 100, 999900), (10000, 999999, .0001234), (59000, 1000, 59), (59499, 1000, .02), (10 ** 6, 10 ** 6, 7.7), (14999, 10000, 1), (12345, 6789, .5), (4848484, 8484, 484.8))] + [[S(4)] + sum(([S((a_ >> i_ & 1) + 1), S(4)] for i_ in range(6)), []) for a_ in (0, 21, 42, 63)] + [[K(2)] * 5 + [K(8)] * 5 + [K(12)] * 11 + [K(7)] * 14] + [[S(5)] + [K(8)] * 9] + [CITY(9999, 100) + [S(2), CANCEL]] + [[S(3), S(1), F(0), S(1), F(12.34567), K(4)] + [S(6), P(5)]]
for k_, e_ in enumerate(SE):
    two = []
    for l_ in (L1, L): l_.p.ticks = 7 + k_; r_ = l_.run(E1 + e_ + OUT, seed=k_); two.append((r_.G['MK_VALS'], r_.ret, r_.G['MKQO'], len(r_.screens), len(r_.msgs), r_.err, r_.left, [[q_ for q_ in r_.screens[i_][1] if q_[0] == 'R'] for i_ in pages(r_)]))
    if two[0] != two[1]: diff.append((k_, [i_ for i_ in range(8) if two[0][i_] != two[1][i_]]))
L.p.ticks = 0; check('C3 %d sessions in both versions, with the same keys, entries and random numbers: the same MK_VALS, returned line, order of the quiz, pages, refusals, figures and bars' % len(SE), not diff, diff)

print('=== W. a random student')
seen, errs, over, ev, ends = set(), {}, {}, 0, 0
for sd in range(1, 61):
    w = Walker(PROG, seed=sd).go(); seen |= w.seen; ev += w.cnt; ends += w.ends; over.update(w.overs)
    if w.err: errs.setdefault(w.err, (sd, str(w.trace[-6:])[:400]))
miss = [v[0] for v in w.p.funcs.values() if v[0] not in seen]
check('W1 60 random students, %d taps, keys and typed numbers, %d finished sessions: no error, no text outside its place, all %d routines reached' % (ev, ends, len(w.p.funcs)), not errs and not over and not miss, (errs, list(over.items())[:3], miss))
print('\n%d checks, %d failed' % (N[0], len(FAIL))); sys.exit(1 if FAIL else 0)
