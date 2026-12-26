#!/usr/bin/env python3
"""verify_JuryLab_beta_ver04.py -- checks JuryLab beta ver04 (26 Dec 2026), a candidate for the third volume, beside
verify/standard/tests/test_JuryLab.py, which has the numbers, the forms and the keys.

  C  the 15 source corrections: each stands on its page, and what it replaced stands nowhere.
  R  beta ver03's repairs: where beta ver02 stopped, and that ROUND never gets more than 12 decimals.
  S  static: the build, the first line, the Home settings, ASCII, LOCAL lines, number fields, names, the helpers that are
     PhotoGramLab's, colours.
  D  layout, at the glyph widths measured on the Virtual Calculator (verify/round11): every text inside its page and its box, no
     text on another, the soft keys, the menu, the forms, the message boxes, the returned line, commas, the words, and the count of
     statements of the slowest page.
  W  a random student: 60 runs of 400 events in the second runner (verify/round105/test/ppl2.py).

It runs in the second runner, a simulation on a PC, and needs nothing but Python: the harness ppl_run_v3e and the gate
ppl_gate_v1e need hp-prime-kit, which was not on the computer that wrote this.  Nothing here is device evidence.

    python3 verify/verify_JuryLab_beta_ver04.py"""
import glob, importlib.util, io, itertools, json, multiprocessing, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); os.chdir(REPO)
for d in ('verify/standard/tests', 'verify/round105/test', 'verify/jurylab_ver04', 'tools'): sys.path.insert(0, os.path.join(REPO, d))
from kit_lab import Lab, K, S, P, F, TAP, CANCEL, pages, txt, visible  # noqa: E402
from ppl2 import Walker, PPLError  # noqa: E402
from msgbox_fit_v1 import box_lines, returned_lines  # noqa: E402
import make_jurylab as MB  # noqa: E402
NAME = 'JuryLab_beta_ver04'
PROG = next(p for p in ('candidates/%s.txt' % NAME, 'programs/%s.txt' % NAME, 'verify/jurylab_ver04/%s.txt' % NAME) if os.path.exists(p))
SRC = io.open(PROG, encoding='utf-8').read(); lines = SRC.split('\n'); code = '\n'.join(re.sub(r'"[^"\n]*"', '""', l.split('//')[0]) for l in lines)
GW = json.load(open('verify/round11/glyph_widths_vc.json')); FAIL, N = [], [0]
def px(t, f=1): return sum(GW.get(str(ord(c)), [6, 7, 8])[min(3, int(f)) - 1] for c in t)
def check(name, ok, detail=''):
    N[0] += 1; print(('PASS ' if ok else 'FAIL ') + name + ('   ' + str(detail)[:900] if detail != '' and not ok else ''), flush=True)
    if not ok: FAIL.append(name)

print('=== S. static')
check('S0 the file is what verify/jurylab_ver04/make_jurylab.py writes', MB.build() == SRC)
check('S1 the first line is the pragma; the header, the opening page and Help say beta ver04', lines[0] == '#pragma mode( separator(.,;) integer(h32) )' and '// JURYLAB - beta ver04' in SRC and 'TEXTOUT_P("beta ver04"' in SRC and 'JuryLab beta ver04, December' in ' '.join(re.findall(r'jbLn\("([^"]*)"', SRC)))
m = re.search(r'EXPORT JuryLab\(\)\s*BEGIN\s*((?:\s*LOCAL [^\n]*\n)+)\s*([^\n]*)', SRC)
check('S2 the first statement sets the four Home settings', bool(m) and m.group(2).startswith('HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;'))
check('S3 no "!=", no STEP -1, no FREEZE, all ASCII', '!=' not in code and 'STEP -' not in code and 'FREEZE' not in code and all(ord(c) < 127 for c in SRC))
loc = [l for l in lines if re.match(r'\s*LOCAL\s', l)]
check('S4 every one of the %d LOCAL lines names at most 6 variables, at the top of its routine' % len(loc), all(len(l.split('//')[0].split(',')) <= 6 for l in loc) and all(re.match(r'(  )?LOCAL ', l) for l in loc) and not re.search(r'(?m)^  (?!LOCAL)\S[^\n]*\n(?:  [^\n]*\n)*  LOCAL ', code))
forms = re.findall(r'INPUT\(\{(.*?)\}, ', SRC); check('S5 every field of the %d forms takes numbers only' % len(forms), len(forms) == code.count('INPUT(') and all(f.count('{') == f.count(',[0]}') for f in forms))
heads = re.findall(r'^(?:EXPORT )?([A-Za-z]\w*)\(', SRC, re.M); own = [h for h in heads if h != 'JuryLab']
run = lambda *a: subprocess.run([sys.executable] + list(a), capture_output=True, text=True)
others = [p for p in sorted(sum((glob.glob(g) for g in ('programs/*.txt', 'candidates/*.txt', 'extras/showcase/*.txt', 'extras/games/*.txt', 'extras/sudoku/*.txt', 'math-theory-claude/*.txt', 'math-labs/**/*.txt')), [])) if 'JuryLab' not in p]
cs, fn = run('tools/case_scan_v3.py', '--strict', PROG), run('tools/fleet_names_v2.py', *others, PROG)
check('S6 only JuryLab() and JB_VALS are EXPORTed; the other %d routines begin with jb; case_scan_v3 --strict finds nothing; no clash with %d other files names JuryLab' % (len(own), len(others)), re.findall(r'^EXPORT (\w+)', SRC, re.M) == ['JB_VALS', 'JuryLab'] and all(h.startswith('jb') for h in own) and cs.returncode == 0 and NAME not in fn.stdout.split('RESULT')[0].replace(PROG, ''), (cs.stdout[-300:], [l for l in fn.stdout.split('\n') if 'JuryLab' in l][:4]))
used = [os.path.basename(p) for p in others if re.search(r'(?m)^(?:EXPORT )?jb\w*\(|\bJB_VALS\b', io.open(p, encoding='utf-8', errors='ignore').read())]
check('S7 no other program has a routine that begins with jb or uses JB_VALS', not used, used)
check('S8 every routine is called, and stands above its first call', all(re.search(r'\b%s\(' % h, code).start() == re.search(r'(?m)^%s\(' % h, code).start() and len(re.findall(r'\b%s\(' % h, code)) > 1 for h in own), [h for h in own if len(re.findall(r'\b%s\(' % h, code)) < 2 or re.search(r'\b%s\(' % h, code).start() != re.search(r'(?m)^%s\(' % h, code).start()])
check('S9 one MSGBOX, in jbMsg; jbAfter follows every form and menu', code.count('MSGBOX(') == 1 and all('jbAfter();' in SRC[i.start():i.start() + 1000] for i in re.finditer(r'(?:INPUT|CHOOSE)\(', SRC)))
pg_ = io.open(sorted(glob.glob('programs/PhotoGramLab_beta_ver*.txt'))[-1], encoding='utf-8').read()
def body(src, n): q = re.search(r'\n' + n + r'\(.*?\nEND;', src, re.S); return q.group(0) if q else None
hs = 'Cm F TW Drain After WaitAny Get Msg Page Ln Say Rt PgEnd'.split(); check('S10 %d helpers are PhotoGramLab\'s, letter for letter but for the prefix' % len(hs), all(body(SRC, 'jb' + n) and body(SRC, 'jb' + n) == body(pg_, 'hj' + n).replace('hj', 'jb') for n in hs))
def lum(h): v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; v = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in v]; return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
col = dict(re.findall(r'(jb[A-Z]+) := #([0-9A-F]{6})h', SRC)); con = lambda a, b: (max(lum(col[a]), lum(col[b])) + .05) / (min(lum(col[a]), lum(col[b])) + .05)
boxes = [('jbDGRN', 'jbLGRN'), ('jbDMAG', 'jbLMAG'), ('jbDORN', 'jbLORN'), ('jbBLK', 'jbLORN'), ('jbBLUE', 'jbLBLU'), ('jbDGRN', 'jbLORN'), ('jbDMAG', 'jbLORN')]
check('S11 small text on the tinted boxes has a contrast of 4.5 to 1 or more (WCAG AA): ' + ', '.join('%s %.1f' % (a[2:], con(a, b)) for a, b in boxes), all(con(a, b) >= 4.5 for a, b in boxes))

print('=== D. layout')
L = Lab(PROG, 'JURYLAB', quiet=('jbMany',)); E1 = [K(30)]; M = lambda n: [S(6), P(n)]; END = [K(4)]; TYPE = lambda *a: M(3) + [F(*a)]
ALL = [TAP(100, 165), K(30), S(4), S(1), S(3), K(4)]
HAS = {1: (1, 2, 3), 2: (1,), 3: (2,), 4: (2, 3), 5: (1,), 6: (2, 3)}
evs = [TYPE(33.33, 299, 188), TYPE(88.88, 300, 0), TYPE(99.99 - .09, 300, 300), TYPE(.1, 300, 299), TYPE(7.28, 288, 88), TYPE(50, 100, 88), TYPE(66.66, 10, 0), TYPE(47.77, 299, 101), TYPE(50, 100, 50)]
evs += [[S(s_)] + TYPE(*t) for s_ in (2, 3) for t in ((49, 50, 88, 40), (88, 12, 48, 36), (44, 44, 44, 44), (44, 44, 44, 0), (48, 48, 38, 28), (1, 99, 88, 0), (99, 1, 88, 88), (3, 88, 48, 3), (46, 53, 88, 45), (50, 50, 50, 25))]
evs += [M(1) + [P(c_), K(30)] + [S(s_)] + k_ + ([] if s_ in HAS[c_] else [None]) for c_ in range(1, 7) for s_ in (1, 2, 3) for k_ in ([], [K(2)] * 3, [K(12)] * 12)]
runs = [L.run(E1 + (e + ALL if e[-1:] != [None] else e[:-1]) + END) for e in evs]
runs.append(L.run(E1 + [S(5)] + [K(8)] * 10 + END)); runs += [L.run(E1 + M(5) + sum(([S(a), S(4)] for _ in range(6)), []) + [K(4)] + END) for a in (1, 2)]
runs += [L.run(E1 + [S(4)] + [S(3)] * 11 + [K(4)] + END), L.run(E1 + [S(4), S(3), K(4)] + END, esc=2)] + [L.run(E1 + M(1) + [P(4), K(30), S(1)] + [S(4)] + END), L.run(E1 + M(6) + END), L.run(E1 + M(1) + [P(2), K(30)] + [S(2)] + M(4) + END)]
bad, n = [], 0
for r in runs:
    for i in pages(r):
        scr = r.screens[i][1]; T = visible(scr); n += 1
        frame = [q for q in scr if q[0] == 'R' and q[1] == 4 and q[2] == 4 and q[3] == 315]
        for _, t, x, y, f, c, wd, ln in T:
            w = px(t.rstrip(), f)
            if x + w > (313 if frame else 319) or x < 4 or (wd and w > wd) or y < 0 or y + (11 if f == 1 else 14) > (234 if frame else 219): bad.append(('edge', t, x, y, w, wd))
            for q in scr:
                if q[0] == 'R' and q[3] - q[1] > 60 and q[4] - q[2] > 15 and q[1] < x < q[3] and q[2] <= y < q[4] and (x + w > q[3] or y + (10 if f == 1 else 13) > q[4]): bad.append(('box', t, q[:5], x + w))
        for a, b in itertools.combinations(T, 2):
            ha, hb = (11 if z[4] == 1 else 14 for z in (a, b))
            if a[1].strip() and b[1].strip() and a[3] < b[3] + hb and b[3] < a[3] + ha and a[2] < b[2] + px(b[1].rstrip(), b[4]) and b[2] < a[2] + px(a[1].rstrip(), a[4]): bad.append(('over', a[1], b[1]))
check('D1 %d pages, among them the widest numbers: every text is inside its page, its width and its box, and none lies on another' % n, not bad and not any(r.err for r in runs), (list(dict.fromkeys(map(str, bad)))[:9], [r.err for r in runs if r.err]))
soft = set(re.findall(r'"([^"]+)"', ' '.join(re.findall(r'DRAWMENU\(\{([^}]*)\}', SRC)))); check('D2 the %d soft-key labels are at most 1 pixel wider than "Chance", which fits its key: %s' % (len(soft), ', '.join(sorted(soft))), all(px(s_, 3) <= px('Chance', 3) + 1 for s_ in soft), {s_: px(s_, 3) for s_ in soft})
menus = [(a, re.findall(r'"([^"]*)"', b)) for a, b in re.findall(r'CHOOSE\(\w+, "([^"]*)", \{([^}]*)\}', SRC)]; it = sum((b for _, b in menus), []); check('D3 the %d menus have at most 8 lines of at most 30 characters' % len(menus), len(menus) == 2 and all(len(b) <= 8 for _, b in menus) and max(map(len, it)) <= 30)
q_ = [L.run(E1 + [S(s_)] + M(3) + [CANCEL] + END) for s_ in (1, 2, 3)]; src_ = re.findall(r'"([^"]*)"', ' '.join(re.findall(r'(?s)INPUT\(.*?\);|fm[LH] := [^\n]*', SRC))); lab = [z for z in src_ if z.endswith(':')]; tit = [z for z in src_ if z.startswith('My Own')]; hlp = [z for z in src_ if z and z not in lab and z not in tit]
check('D4 the forms: titles within 31 characters, labels within 14, help lines within 47', len(tit) == 3 and all(len(z) <= 31 for z in tit) and max(map(len, lab)) <= 14 and max(map(len, hlp)) <= 47 and all(px(z, 3) <= 100 for z in lab), (tit, lab, hlp))
msgs = [m_ for r in [L.run(E1 + e + END) for e in (TYPE(0, 60, 21), TYPE(50, 5, 1), TYPE(50, 300, 301), [S(2)] + TYPE(0, 5, 2, 1), [S(2)] + TYPE(99, 99, 10, 1), [S(2)] + TYPE(50, 50, 100, 1), [S(3)] + TYPE(50, 50, 100, 1), [S(3)] + TYPE(50, 50, 88, 1), TYPE(50, 60, 20) + M(2))] for m_ in r.msgs]
check('D5 the %d message boxes take at most 5 lines' % len(msgs), len(msgs) == 9 and max(len(box_lines(m_)) if not isinstance(box_lines(m_), int) else box_lines(m_) for m_ in msgs) <= 5, msgs)
rets = [r.ret for r in runs] + [L.run(E1 + e + M(5) + sum(([S(1), S(4)] for _ in range(5)), []) + [S(1), K(4)] + END).ret for e in (TYPE(33.33, 300, 100), [S(3)] + M(1) + [P(4), K(30), S(3)], M(1) + [P(4), K(30)])]
rl = [returned_lines(NAME, t) for t in rets]; check('D6 the returned line takes at most 5 lines, and none ends with a sign', all(len(z) <= 5 and not any(l.rstrip()[-1:] in '=<>~' for l in z) for z in rl), [z for z in rl if len(z) > 5][:2])
every = [t for r in runs for i in pages(r) for t in txt(r, i)] + msgs + rets + it
bad = [t for t in every if re.search(r'(?<![\d,.])\d{4,}(?![\d,])', t) and not re.search(r'\((?:19|20)\d\d\)|, (?:19|20)\d\d[;)]|^2010\)|In a 1986 |December|^2026\.|\d\.\d+', t)]; check('D7 commas in every number of four digits or more', not bad, bad[:4])
bad = [t for t in every if re.search(r'\bchances?\b|\bshares?\b|\bsignifican', t, re.I)]; check('D8 the screens say "probability" and not "chance", never "share", and never "significant"', not bad, bad[:4])
bad = [t for t in every if re.search(r'\bproves?\b|\bbias|\bracis|\bsexis|\bguilt', t, re.I) and 'cannot prove the process was fair' not in t]; check('D9 no page says that a number proves anything, or calls anyone biased', not bad, bad[:4])
worst = max((sc[2], w_) for r in runs for w_, sc in enumerate(r.screens) if sc[2] < 200000 and w_ and not any('of 500 deals' in t[1] or 'deals' in t[1] for t in visible(sc[1]))); check('D10 the slowest page without deals takes %d statements, about %.1f s on a G1 at 0.17 ms each' % (worst[0], worst[0] * .00017), worst[0] < 9000)
tm = []
for e in ([], [S(2)], [S(3)], M(1) + [P(2), K(30)], TYPE(50, 300, 150), [S(2)] + TYPE(50, 50, 99, 50)):
    r = L.run(E1 + e + [S(4), S(3), K(4)] + END); tm.append(max(sc[2] for sc in r.screens) * .00017)
check('D11 500 deals take about %s seconds on a G1 by count: the first pool, strikes and jury, Whitus, and the two largest that can be typed' % ', '.join('%.0f' % z for z in tm), max(tm[:4]) <= 15 and max(tm) <= 60, tm)

bad = []; n = 0
for a_, n_, x_ in [(.1, 300, 300), (99.9, 300, 0), (50, 300, 0), (50, 300, 300)] + [(a_, n_, n_) for a_ in (.1, 7.28) for n_ in range(10, 301, 10)] + [(.1, n_, n_) for n_ in range(284, 300)]:
    r = L.run(E1 + TYPE(a_, n_, x_) + [S(4), S(3), K(4)] + END); scr = r.screens[pages(r)[-2]][1]; g = r.G; n += 1
    bar = [q for q in scr if q[0] == 'R' and q[4] == 160 and q[6] in (0xC800C8, 0x96A0AF)]; tick = [q for q in scr if q[0] == 'R' and q[2] == 163 and q[4] == 168]
    xs = [q[1] for q in bar]; lefts = xs + [q[1] for q in scr if q[0] == 'R' and q[2] == q[4] < 161 and q[6] == 0x00691E]
    if r.err or len(tick) != 1 or len(set(xs)) != len(xs) or min(lefts) < 6 or max(q[3] for q in bar) > 313 or not 6 <= tick[0][1] <= 313 or (x_ == n_ and a_ < 50 and tick[0][1] - max(xs) < 20): bad.append((a_, n_, x_, len(xs), len(set(xs)), tick))
check('D12 the plot of the deals in %d pools, with up to 301 numbers from end to end: every bar has a place of its own on the page, and the observed count stands where it belongs' % n, not bad, bad[:3])

print('=== C. the source corrections')
COR = json.load(io.open('verify/jurylab_ver04/source_corrections.json', encoding='utf-8'))['corrections']; flat = lambda t: re.sub(r'\s+', ' ', t.replace('\u201c', '"').replace('\u201d', '"').replace('\xa0', ' ')).strip()
shown = flat(' '.join(' '.join(txt(r, i)) for r in runs + [L.run(E1 + M(1) + [P(c_)] + [K(30)] + END) for c_ in range(1, 7)] + [L.run(E1 + [S(2), TAP(100, 165), K(30)] + END)] for i in pages(r)))
step = lambda c_: c_['place'] == 'A step without numbers'; no = [c_['place'] for c_ in COR if not step(c_) and (flat(c_['used']) not in shown or (flat(c_['before']) in shown and flat(c_['before']) not in flat(c_['used'])))]
check('C1 %d of the %d corrections: the new words stand on their page, and the old ones nowhere' % (sum(not step(c_) for c_ in COR), len(COR)), len(COR) == 15 and not no, no)
check('C2 the last one: a step without numbers says "This example skips the pool.", the strikes or the jury, and nothing says "has no data"', all('This example skips the %s.' % z in shown for z in ('pool', 'strikes', 'jury')) and 'has no data' not in shown)

print('=== R. the repairs of beta ver03')
import tempfile  # noqa: E402
for m_ in ('words', 'make_jurylab'): sys.modules.pop(m_, None)
sys.path.remove(os.path.join(REPO, 'verify/jurylab_ver04')); sys.path.insert(0, os.path.join(REPO, 'verify/jurylab_ver02')); import make_jurylab as TWO; OLD = TWO.build()  # noqa: E401,E402,E702
old = os.path.join(tempfile.mkdtemp(), 'JuryLab_beta_ver02.txt'); io.open(old, 'w', encoding='utf-8').write(OLD)
L1 = Lab(old, 'JURYLAB', quiet=('jbMany',)); TEN = [E1 + [K(12)] * 16 + END, E1 + [K(12)] * 21 + END, E1 + [K(2)] * 39 + END, E1 + TYPE(33.33, 299, 188) + END, E1 + TYPE(.1, 300, 300) + END]
r1, r2 = ([l_.run(e) for e in TEN] for l_ in (L1, L))
check('R1 beta ver02 stops at 5, 0 and 60 of 60, at 188 of 299 and at 300 of 300; on the calculator it was tried at the first, "Invalid input"', all(r.err and 'ROUND to' in r.err for r in r1), [r.err for r in r1])
check('R2 beta ver04 shows all five, each with "under 0.00000001%, under 1 in 10 billion" and "Very unusual if random: below 1%"', all(not r.err and 'under 0.00000001%, under 1 in 10 billion.' in re.sub(' +', ' ', ' '.join(txt(r, pages(r)[-1]))) and 'Very unusual if random: below 1%' in ' '.join(txt(r, pages(r)[-1])) for r in r2), [r.err for r in r2])
most, rnd = [0], L.p.b_ROUND
def counted(a, n): most[0] = max(most[0], abs(n)); return rnd(a, n)
L.p.b_ROUND = counted
for x_ in range(0, 61): L.f('jbInit'); L.f('jbPut', 1, 50, 0, 60, x_, 0); L.f('jbCalc'); L.f('jbDraw')
for x_ in range(0, 301, 7): L.f('jbInit'); L.f('jbPut', 1, 33.33, 0, 300, x_, 0); L.f('jbCalc'); L.f('jbDraw')
del L.p.b_ROUND
check('R3 over every number of the first pool and 43 of a pool of 300, ROUND gets %d decimals at most' % most[0], most[0] == 12, most)
typed = [' '.join(' '.join(txt(r, i)) for i in pages(r)) for r in (L.run(E1 + e + [TAP(160, 166), K(30), S(4), K(4)] + END) for e in (TYPE(33.33, 299, 99), [S(2)] + TYPE(50, 50, 99, 50), [S(3)] + TYPE(30, 70, 12, 3)))]
check('R4 typed numbers: "33.33% in the group", "30% in the group" and "in the group, or", and nowhere "% the group" or "50 the group"', '33.33% in the group.' in typed[0] and '30% in the group.' in typed[2] and 'of 50 in the group, or' in typed[1] and not any(re.search(r'(%|\d) the group|the the', t) for t in typed), typed)

print('=== W. a random student')
def walk_(sd): w = Walker(PROG, seed=sd).go(); return sd, w.seen, w.cnt, w.ends, w.overs, w.err, str(w.trace[-6:])[:400]
seen, errs, over, ev, ends = set(), {}, {}, 0, 0
with multiprocessing.get_context('fork').Pool(min(4, os.cpu_count() or 1)) as pool_: res_ = pool_.map(walk_, range(1, 61))
for sd, sn, cnt, en, ov, er, tr in res_:
    seen |= sn; ev += cnt; ends += en; over.update(ov)
    if er: errs.setdefault(er, (sd, tr))
w = Walker(PROG, seed=1)
miss = [v[0] for v in w.p.funcs.values() if v[0] not in seen]
check('W1 60 random students, %d taps, keys and typed numbers, %d finished sessions: no error, no text outside its place, all %d routines reached' % (ev, ends, len(w.p.funcs)), not errs and not over and not miss, (errs, list(over.items())[:3], miss))
print('\n%d checks, %d failed' % (N[0], len(FAIL))); sys.exit(1 if FAIL else 0)
