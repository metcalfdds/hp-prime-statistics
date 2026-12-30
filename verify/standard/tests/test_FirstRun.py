"""test_FirstRun.py -- round 133 (23 Dec 2026): the first screen and the first page of Help of every program, in ChatGPT's words
(verify/round133/wording.json).  The other saved tests run with these new pages switched off (ppl.FIRST_RUN, so that their keys
still land where they did); this one runs all 100 programs with the pages on and looks at them:

  the first activity    stands in full on a screen at the start (or in the message box, for HelloDice), inside the screen, on no
                        other text; a key and a tap lead on from it
  the page of Help      opens first when Help opens at its first page, shows ChatGPT's sentences in full, and a key or a tap leads
                        to the page that was the first before; Esc leaves where Esc leaves that program's Help
  what a page names     the keys and the menu items that a first activity names stand in the program (verify/round133/labels.json)
  the page after a      ChatGPT's seven labs and TouchKit have no Help: their second text follows the first result
  result
  round 135             the short forms that the screens use are said in words under ChatGPT's sentences on the first page of
                        Help (verify/round135/words.json), and the lines that round 135 changed are in the program
  CentralLimit and      their lines were replaced one for one or paragraph by paragraph: every new line is on its page, and no
  FinanceLab            page of FinanceLab's Help has two lines on each other

The runner is a simulation on a PC: it measures text by estimates of the letter widths and does not draw pixels."""
import glob, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..', '..')) + '/'
sys.path[:0] = [HERE, R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
import ppl
ppl.FIRST_RUN = True
from ppl import tw, PPLError
from ppl2 import Done, visible, overs
from kit_lab import Lab, C, K, S, P
from kit_touch import touching
import msgbox_fit_v1 as mb
import fr

W = fr.words(); BUILT = json.load(open(R + 'verify/round133/built.json', encoding='utf-8')); LABELS = json.load(open(R + 'verify/round133/labels.json', encoding='utf-8'))
W135 = json.load(open(R + 'verify/round135/words.json', encoding='utf-8'))['programs']     # round 135: the short forms said in words
W138 = json.load(open(R + 'verify/round138/words.json', encoding='utf-8'))['programs']     # round 138: a Help paragraph that says a short form in words
W142 = json.load(open(R + 'verify/round142/words.json', encoding='utf-8'))['programs']     # round 142: ChatGPT's later words for two pages
for n142, d142 in W142.items():
    W[n142].update({k: d142[k] for k in ('opening', 'help') if k in d142})
    if 'words' in d142: W135[n142]['words'] = d142['words']          # that page now says the short forms in ChatGPT's sentences
for n146, d146 in json.load(open(R + 'verify/round146/words.json', encoding='utf-8'))['programs'].items(): W[n146]['help'], W135[n146]['words'] = d146['help'], d146['words']     # round 146: "Light red" and "proportion" on the first page of Norm3's Help
W148 = json.load(open(R + 'verify/round148/lines.json', encoding='utf-8'))     # round 148: every instruction is a whole sentence, also in the lines that ChatGPT wrote
def r148(n, x):
    if isinstance(x, dict): return {k: r148(n, v) for k, v in x.items()}
    if isinstance(x, list): return [r148(n, v) for v in x]
    if not isinstance(x, str): return x
    for a, b in W148.get(n, []):
        if len(a) >= 20 and ' | ' not in a + b and a in x and b not in x: x = x.replace(a, b)
    return x
for n148 in W: W[n148] = {k: v if k in ('src', 'kind') else r148(n148, v) for k, v in W[n148].items()}
for n148, d148 in json.load(open(R + 'verify/round148/words.json', encoding='utf-8'))['programs'].items():     # and the first activity now says how to do it
    W[n148]['opening'] = d148['opening']
    if 'labels' in d148: LABELS[n148] = d148['labels']
for n148 in W135:                                               # the lines of round 135 as round 148 has them
    for x148 in W135[n148].get('edits', []): x148[1] = r148(n148, x148[1])
import new_words                                                # round 150: the serial comma, in ChatGPT's sentences too
for n150 in W: W[n150] = {k: v if k in ('src', 'kind') else new_words.commas(n150, v) for k, v in W[n150].items()}
for n150 in W135: W135[n150] = new_words.commas(n150, W135[n150])
for n150, x150, y150 in (('PerfectNumberLab_Combined', '1, 2 and 3', '1, 2, and 3'), ('TwinPrimeLab_Combined', '(11,13) and (17,19)', '(11,13), and (17,19)')):
    W[n150] = {k: v.replace(x150, y150) if isinstance(v, str) and k not in ('src', 'kind') else v for k, v in W[n150].items()}   # the combined labs' own two sentences
# routines that the other tests of these programs also keep quiet: they look at the keys while they work
QUIET = {'Blackjack': ('bqManyRun',), 'CentralLimit': ('cltSample',), 'CollatzLab_Claude': ('CLCount',), 'DiceLab': ('dzManyRun',), 'DrugSampLab': ('sz_EscHit',),
         'FieldLab': ('vxRender',), 'GaltonBoard': ('gbDropAnim',), 'Keno': ('keManyRun',), 'LorenzLab': ('zxJump',), 'PiDigitsLab_Claude': ('PDTable',),
         'PowerViz': ('pv_LvSim',), 'RiskLab': ('rl_Pass',), 'Roulette': ('rwManyRun',), 'BurrLab': ('bu_Fit',), 'TankLab': ('kqManyRun',)}
norm = lambda s: ' '.join(str(s).split())
def said(scr):
    "the texts in sight on a screen, as one line, read from the top"
    return ' '.join(norm(t[1]) for t in sorted(visible(scr), key=lambda i: (i[3], i[2])) if norm(t[1]))
def fit(scr):
    "what is wrong with the look of a screen: text past an edge or past its width, or on another text"
    v = [t for t in visible(scr) if norm(t[1])]
    return overs(scr) + ['past the right edge: ' + str(t[1])[:40] for t in v if t[2] + tw(str(t[1]), t[4]) > 319] + [str(p) for p in touching(scr)]
def cur(n):
    "the file of a program as it is now: the newest version"
    src = W[n]['src']; d = os.path.dirname(src)
    if '_beta_ver' in src: f = sorted(glob.glob(R + d + '/' + n + '_beta_ver??.txt'))
    elif n.startswith('HelloDice'): f = sorted(glob.glob(R + 'templates/HelloDice_v?.txt'))
    elif n.startswith('TouchKit'): f = sorted(glob.glob(R + 'templates/TouchKit_template_v?.txt'))
    else: f = [R + src]
    return f[-1]
def call(L, name, args, ev):
    "one routine with these keys and taps: ('ret', value) when it ends, ('wait', None) when it waits for more"
    p = L.p; p.q = list(ev); p.screens = []; p.polled = 0; p.stale = []; p.down = False; p.err = None
    try: return 'ret', L.f(name, *args)
    except Done: return 'wait', None
    except PPLError as x: return 'err', str(x)[:200]
def walk(L, want, picks, first=(), n=14, on=False):
    """runs the program from its start and answers what it asks until a screen says `want` (or, with on, for n answers): a menu gets
    the first of `picks` that it offers (or its first item), a form keeps what it shows, a page gets Enter.  Gives the run, the
    number of the first screen that says it, and the answers."""
    ev = list(first)
    for _ in range(n):
        r = L.run(ev); k = [i for i, s in enumerate(r.screens) if norm(want) in said(s[1])]
        if (k and not on) or r.err or r.ended: return r, (k[0] if k else -1), ev
        why = r.screens[-1][0] if r.screens else ''
        if why.startswith('CHOOSE'):
            items = why.split(': ', 1)[1].split(' | '); hit = [i for i, t in enumerate(items) if any(p.strip('"') == t.strip() for p in picks)]
            ev.append(P(hit[0] + 1 if hit else 1))
        elif why.startswith('INPUT'): ev.append(('form', []))
        else: ev.append(K(30))
    return r, -1, ev

def one(n):
    out = []
    def ok(name, good, detail=''):
        out.append((n + ': ' + name, bool(good), '' if good else detail)); return bool(good)
    e = W[n]; f = cur(n); b = BUILT[n]; src = open(f, encoding='utf-8').read(); lines = src.split('\n'); code = '\n'.join(l.split('//')[0] for l in lines)
    L = Lab(f, 'EPISTATS' if n == 'EpiStats' else None, quiet=QUIET.get(n, ()))
    if n == 'Norm3': L.wrap('Norm3', lambda g, *a: g(0, 0, 0))          # as the catalog's form sends it when nothing was typed
    marks = [l for l in lines if fr.MARK in l]
    for x in W135.get(n, {}).get('edits', []): ok('round 135: the line that now reads %s' % x[1][:60], code.count(x[1]) == 1 and x[0] not in code.replace(x[1], ''), (code.count(x[1]), x[0] in code.replace(x[1], '')))
    for x in W135.get(n, {}).get('inserts', []): ok('round 135: %d new lines of a Help page' % len(x[1]), all(code.count(l.strip()) == 1 for l in x[1]), x[4])
    own = norm(e.get('opening') or e.get('first') or '-')[:20]     # the names are looked for in the program's other texts, not in the first activity itself
    quo = '\n'.join(re.sub(r'CHAR\((\d+)\)', lambda m: chr(int(m[1])), ' '.join(re.findall(r'"([^"]*)"', re.sub(r'"?\s*\+\s*CHAR\((\d+)\)\s*\+\s*"?', lambda m: chr(int(m[1])), l)))) for l in code.split('\n') if own not in l)
    lab = [x.strip('"') for x in LABELS.get(n, [])]
    ok('every key and menu item that the first activity names is in the program', all(x in quo for x in lab), [x for x in lab if x not in quo])
    for x in W142.get(n, {}).get('labels', []): ok('round 142: the first activity names the key %s, and the program has a key of that name' % x, '"%s"' % x in code and x in norm(e['opening']))
    # ---- the first activity
    first = e.get('opening') or e.get('first')
    if n.startswith('HelloDice'):
        r = L.run([K(30)]); want = [first] + [s.strip() + '.' for s in e['result'].split('.') if s.strip()]
        ok('the message before the rolls and the two after the picture are ChatGPT\'s, and the program ends', r.ended and not r.err and r.msgs == want, (r.err, r.msgs))
        ok('each of the three boxes shows all its lines (five at most)', all(len(mb.box_lines(m)) <= mb.LINES for m in r.msgs), [len(mb.box_lines(m)) for m in r.msgs])
        return out
    if first:
        r, k, ev = walk(L, first, [], n=4)
        if ok('the first activity stands on a screen at the start, in ChatGPT\'s words', k >= 0 and not r.err and len(ev) <= 2, (r.err, len(ev), [said(s[1])[:90] for s in r.screens[:3]])):
            ok('that screen: nothing past an edge, no text on another', not fit(r.screens[k][1]), fit(r.screens[k][1])[:3])
            if 'open_words' in W135.get(n, {}): ok('round 135: that screen also says what the numbers to enter are', norm(W135[n]['open_words']) in said(r.screens[k][1]), said(r.screens[k][1])[:300])
            a = L.run(ev + [S(6)]); c = L.run(ev + [K(30)])
            on = lambda x: not x.err and len(x.screens) > k + 1 and (x.ended or x.screens[-1][0] != 'end' or norm(first) not in said(x.screens[-1][1]))
            ok('a tap and a key lead on from it', on(a) and on(c), (a.err, c.err, len(a.screens), len(c.screens), a.screens[-1][0][:40]))
    else:
        ev = []; blocks = [x for x in e['blocks'] if x['kind'].startswith('Opening')]; r = L.run([]); t = [norm(i[1]) for i in visible(r.screens[-1][1])]
        ok('the lines of the opening page are ChatGPT\'s', blocks and all(norm(x) in t for x in blocks[0]['text']) and not fit(r.screens[-1][1]), (t[:8], fit(r.screens[-1][1])[:3]))
    # ---- the first page of Help
    if 'help' in e:
        h = b['help']; a0, b0, par, pre = fr.routines(lines)[h]; par = [z for z in re.split(r'\s*,\s*', par.strip()) if z] if isinstance(par, str) else list(par)
        args = [1] * len(par); mk = [l for l in lines[a0:b0 + 1] if fr.MARK in l]
        ok('Help calls the new page at one place', len(mk) == 1, mk)
        leaves = bool(mk) and (bool(re.search(r'==\s*(4|104)\b', mk[0])) or 'hpK := ' in mk[0])
        L.run(ev + [S(6)])                                                # the program's own start, so that its colors, lists and pictures are set
        st, v = call(L, h, args, [K(4)]); s1 = list(L.p.screens)
        if ok('Help opens with ChatGPT\'s page on how to read the result', s1 and norm(e['help']) in said(s1[0][1]) and 'reading the result' in said(s1[0][1]), (st, v, [said(s[1])[:120] for s in s1[:2]])):
            ok('that page: nothing past an edge, no text on another', not fit(s1[0][1]), fit(s1[0][1])[:3])
            if 'words' in W135.get(n, {}): ok('round 135: under them the page says the short forms in words, in full', norm(W135[n]['words']) in said(s1[0][1]), said(s1[0][1])[:400])
            if leaves: ok('Esc on it leaves Help, as on the other pages', st == 'ret' and len(s1) == 1, (st, len(s1)))
            else: ok('this program\'s Help has no Esc, so Esc leads on like any key', st != 'err' and len(s1) >= 2, (st, v, len(s1)))
            keep = {k: g for k, g in L.p.ns.items() if k.startswith('f_') and k.endswith('FRNOTE')}
            for k in keep: L.p.ns[k] = lambda *a: -1
            call(L, h, args, []); old = said(L.p.screens[0][1]) if L.p.screens else None
            L.p.ns.update(keep)
            t1 = call(L, h, args, [S(6)]); sa = [said(s[1]) for s in L.p.screens]; t2 = call(L, h, args, [K(30)]); sb = [said(s[1]) for s in L.p.screens]
            ok('a tap and a key lead from it to the page that was the first before', old and len(sa) > 1 and len(sb) > 1 and sa[1] == old and sb[1] == old and 'err' not in (t1[0], t2[0]),
               (t1, t2, (old or '')[:60], [x[:60] for x in sa[:2]]))
    # ---- the page after the first result (the programs without Help)
    if 'result' in e:
        if n.startswith('TouchKit'):
            r = L.run([S(6), K(4), S(6)]); k = [i for i, s in enumerate(r.screens) if norm(e['result']) in said(s[1])]
            ok('after Esc a page says how to read the result, and the program then returns its bars', len(k) == 1 and r.ended and not r.err and str(r.ret).startswith('TouchKit: bars') and not fit(r.screens[k[0]][1]),
               (r.err, r.ended, str(r.ret)[:40], [said(s[1])[:60] for s in r.screens]))
        else:
            r, k, ev = walk(L, e['result'], LABELS.get(n, []))
            if ok('after the first result a page says how to read it', k >= 0 and not r.err, (r.err, ev, [s[0][:50] for s in r.screens[-4:]])):
                ok('that page: nothing past an edge, no text on another', not fit(r.screens[k][1]), fit(r.screens[k][1])[:3])
                shown = []; L.wrap(re.search(r'^(nt\w+FrRead)\(\)', src, re.M)[1], lambda g, *a: (shown.append(1), g(*a))[1])
                r2, k2, ev2 = walk(L, e['result'], LABELS.get(n, []), n=len(ev) * 2 + 4, on=True); forms = sum(x[0] == 'form' for x in ev2)
                del shown[:]; r2 = L.run(ev2)                             # the whole session once more, counted from its start
                ok('the page shows once in a run, also when a second result follows', not r2.err and len(shown) == 1 and (forms >= 2 or r2.ended), (r2.err, len(shown), forms, ev2))
    # ---- lines replaced one for one or paragraph by paragraph
    if n == 'CentralLimit':
        L.run([]); txt = set(); st = 'wait'; i = 0
        while st == 'wait' and i < 12: st, v = call(L, 'cltHelp', [], [S(6)] * i); txt |= {norm(t[1]) for s in L.p.screens for t in visible(s[1])}; i += 1
        new = [norm(x) for bl in e['blocks'] if not bl['kind'].startswith('Opening') for x in bl['text']]
        ok('the %d new lines of Help are on its pages' % len(new), st == 'ret' and all(x in txt for x in new), (st, [x for x in new if x not in txt][:3]))
    if n == 'FinanceLab':
        r = L.run([]); ok('the opening page has the new line on cash flows', norm(e['blocks'][1]['text'][0]) in said(r.screens[-1][1]), said(r.screens[-1][1])[:200])
        tops = [x['text'][0] for x in e['blocks'] if x['kind'] == 'Working screen']; got = []
        for i, t in enumerate(tops):
            r = L.run([S(6), S(6)] + ([P(i + 1)] if i < 6 else [P(7), P(i - 5)])); top = [norm(x[1]) for x in visible(r.screens[-1][1]) if x[2] == 1 and x[3] == 1]
            got.append(top == [norm(t)] and not r.err and not fit(r.screens[-1][1]) or (i, top, r.err, fit(r.screens[-1][1])[:2]))
        ok('each of the ten working pages has its new top line, on no other text', len(tops) == 10 and all(g is True for g in got), [g for g in got if g is not True][:3])
        r = L.run([S(6), S(6), P(4)]); amo = said(r.screens[-1][1])
        ok('the amortization page names the register that still shows ?', 'Classic 12C still shows ? for PMT. Press Enter, then Examples, to use a complete loan.' in amo, amo[:200])
        L.run([]); pages = []
        for h in sorted(x for x, (a0, b0, par, pre) in fr.routines(lines).items() if 'fyPage(' in '\n'.join(lines[a0 + 1:b0])):
            st = 'wait'; i = 0
            while st == 'wait' and i < 12: st, v = call(L, h, [], [S(6)] * i); i += 1
            pages += [s[1] for s in L.p.screens]
        txt = [[norm(t[1]) for t in sorted(visible(s), key=lambda q: q[3]) if norm(t[1])] for s in pages]
        def para(new): return any(any(t[j:j + len(new)] == new for j in range(len(t))) for t in txt)
        w8 = W138.get(n, {}).get('blocks', {})
        hb = [x for x in e['blocks'] if ' help ' in x['kind']]; miss = [x['kind'] for x in hb if not para([norm(t) for t in w8.get(x['kind'], x['text'])])]
        ok('round 138: the paragraph on CORR is the one that says "the correlation coefficient"', list(w8) == ['Forecasting help 1/2: Curve fits'] and para([norm(t) for t in w8['Forecasting help 1/2: Curve fits']]) and not para([norm(t) for t in next(x['text'] for x in hb if x['kind'] == 'Forecasting help 1/2: Curve fits')]), list(w8))
        ok('the 27 new paragraphs of Help are on their pages, line under line', len(hb) == 27 and not miss, miss[:3])
        ok('no page of Help has a line past an edge or on another line (%d pages)' % len(pages), len(pages) >= 27 and not any(fit(s) for s in pages), [fit(s)[:2] for s in pages if fit(s)][:2])
        allp = ' '.join(' '.join(t) for t in txt); cr = [c for c in b.get('credits', [])]
        ok('the seven HP credits that left the top lines stand in Help', len(cr) == 7 and all(('Adapted from the HP ' + k) in allp for k in
           ('12C and the HP 17BII and 19BII BOND menu.', '17BII and 19BII CFLO menu and NPV plot.', '17BII and 19BII ICNV menu.', '12C and the HP 17BII and 19BII DEPRC menu.',
            '17BII and 19BII curve fit (FRCST menu).', '19BII Solver: economic order quantity.', '10bII+ break-even keys.')), cr)
    ok('the marked lines and the block of new routines are where the build put them', src.count(fr.BEG) == src.count(fr.END) and len(marks) == len(b.get('marks', marks)), len(marks))
    return out

if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(W)
    with ProcessPoolExecutor(4) as ex:
        for res in ex.map(one, names):
            for name, good, detail in res: C.ok(name, good, detail)
    if len(names) == len(W):
        # the switch itself: with the pages off, a program that got a page at its start begins as it did before
        ppl.FIRST_RUN = False
        for n in ('StatDist', 'TTestLab', 'CollatzLab_Combined'):
            r = Lab(cur(n), None).run([]); C.ok(n + ': with the switch off (as the other tests run) the page at the start does not show', 'try this first' not in said(r.screens[-1][1]), said(r.screens[-1][1])[:80])
    C.end()
