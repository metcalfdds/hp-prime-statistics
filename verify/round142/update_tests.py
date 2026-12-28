#!/usr/bin/env python3
"""update_tests.py [--dry]: the saved tests after round 142.  Four kinds of change:
  1. the file name of each of the three programs (built.json has the old and the new);
  2. the version that a page shows ("beta ver10" becomes "beta ver11"), in that program's own test only;
  3. new checks for what the round changed (ADD): the box with the approved line on a call from Home with numbers, and
     none where the first page already carries the line or the call is refused; the nine lines of the first page of
     Norm3's Help; the two lines of AnovaLab's third sentence, the preset that opens at the table, and the tap on Dots.
  4. test_FirstRun.py reads words.json of this round over the words of round 133: ChatGPT's nine lines for the first
     page of Norm3's Help and the new third sentence of AnovaLab's first activity; and it checks that the key which
     that sentence names (Dots) is a key of the program.
No check of a number is touched.  It prints every line it changes.  A second run changes nothing."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
files = sorted(glob.glob(os.path.join(REPO, 'verify', 'standard', 'tests', '*.py')) + glob.glob(os.path.join(REPO, 'verify', 'round105', 'test', '*.py')))
names = labels = 0
for f in files:
    s = open(f, encoding='utf-8', newline='').read(); L = s.split('\n'); base = os.path.basename(f)
    for i, l in enumerate(L):
        n = l
        for name, b in B.items():
            o = os.path.basename(b['old'])[:-4]; w = os.path.basename(b['file'])[:-4]
            if o in n: n = n.replace(o, w); names += 1
            if base == 'test_%s.py' % name:
                ol = 'beta ver' + o[-2:]; nl = b['version']
                k = len(re.findall(r'(?<![_\w])' + ol + r'(?!\d)', n))
                if k and not n.lstrip().startswith('#'): n = re.sub(r'(?<![_\w])' + ol + r'(?!\d)', nl, n); labels += k
        if n != l:
            j = next((k for k in range(min(len(l), len(n))) if l[k] != n[k]), min(len(l), len(n)))
            print('%s:%d  ...%s' % (os.path.relpath(f, REPO).replace(os.sep, '/'), i + 1, n[max(0, j - 40):j + 30])); L[i] = n
    if '\n'.join(L) != s and not DRY: open(f, 'w', encoding='utf-8', newline='').write('\n'.join(L))

W = 'Teaching aid only. Not validated for clinical, forensic or legal use.'
NORM3 = r'''print('ROUND 142. the approved line on a call from Home, and the first page of Help')
W142 = '%s'
class S142(S):
    "notes how many screens had been shown when each message box came"
    def b_MSGBOX(s, t, *a): s.at = getattr(s, 'at', []) + [len(s.pages)]; return S.b_MSGBOX(s, t, *a)
p = S142(N, [K(4)], args=(100, 15, 115), prec=True).go(); E[0] += 1
T('Norm3(100,15,115) from Home: one box with the approved line, and it comes before the picture', p.said == [W142] and p.at == [0] and p.err is None and len(p.pages) >= 1 and 'P(X ≤ 115.00) = 0.8413' in str(p.ret), (p.said, getattr(p, 'at', None), p.ret))
b = [r[:3] for r in R if run(r[:3]).said != [W142]]; T('each of the %%d calls of point 1: the same one box' %% len(R), not b, b[:3])
p = run((0, 1, 1), [K(8)] * 5 + [K(45)] * 3 + [XY(100, 100), K(30), P(1), K(30), XY(100, 100), K(30), P(2)]); T('keys, a touch, Help and a view after it: the box is not shown again', p.said == [W142] and not every(p), every(p) or p.said)
b = [(a, p.said) for a in ((5, 0, 1), (0, 1, 1000001), (0, 1.0001e10, 0), (0, 1, 1e49), (0, 9.99e-10, 0)) for p in [run(a)] if p.said or p.pages]; T('a call that is refused: its sentence comes back, with no box and no picture', not b, b[:2])
import ppl as ppl142
ppl142.FIRST_RUN = True          # the pages of the first run are shown from here on (the checks above run without them, as before round 133)
p = run((0, 0, 0), [K(30)]); T('three zeros (Run in the Program Catalog): the first page carries the line, and no box comes', p.said == [] and len(p.pages) > 1 and W142 in p.pages[0][1] and 'Norm3: try this first' in p.pages[0][1] and 'N(0.000, 1.000), P(X ≤ 1.00) = 0.8413' in str(p.ret), (p.said, p.pages[0][1][:2] if p.pages else '', p.ret))
p = run(('a', 1, 1), [K(30)]); T('a text where a number belongs: the first page with the line, then the sentence, and no box', p.said == [] and p.pages and W142 in p.pages[0][1] and 'three numbers' in str(p.ret), (p.said, p.ret))
H9 = ['Red shows the share of scores above x₀.', 'Blue shows the share at or below x₀.', 'In the opening example, x₀ is 115.', 'Change x₀ and the two shares change, too.', 'They describe the group, not your test grade.',
      'μ is the mean. σ is the standard deviation.', 'x₀ is the score that divides the two areas.', 'The probability density function (pdf) gives', 'curve height. The S-curve shows the share ≤ x.']
p = run((100, 15, 115), [K(30), P(1), K(30), K(30), XY(100, 100)]); h1 = next((t for _, t, _ in p.pages if 'Help: reading the result' in t), [])
T('the first page of Help: its title, the nine approved lines in their order, and the way on', h1[:1] == ['Help: reading the result'] and h1[1:10] == H9 and 'Any key or tap = Help pages' in h1 and p.err is None and p.said == [W142], h1 or [t[:2] for _, t, _ in p.pages])
p = run((100, 15, 115), [K(50)] * 3 + [K(30), P(1), K(30), K(30), XY(100, 100)]); h2 = next((t for _, t, _ in p.pages if 'Help: reading the result' in t), [])
T('the dividing value changed (three steps up, 115 to 124), Help opened again: the same page', h2 == h1 and abs(p.G['EP_NORM_X0'] - 124) < 1e-9 and p.err is None, (h2[:3], p.G['EP_NORM_X0']))
ppl142.FIRST_RUN = False
''' % W
EPI = r'''# round 142: a call from Home that is accepted shows the approved line in a box, once, before any page; its value is R's
W142 = '%s'; bad = []; at = []; keep = play_beta.Play.b_MSGBOX
play_beta.Play.b_MSGBOX = lambda s, t, *a: (at.append(len(s.shots)), keep(s, t, *a))[1]
for args, fp in [(tb, R['F'][0]) for tb, R in TAB.items() if 0 < sum(tb) <= 2000][:8] + [((20, 80, 10, 90), 0.0734275897)]:          # fisher.test(matrix(c(20, 10, 80, 90), 2))$p.value
    z = M.p; z.G.update({a: z.cp(v) for a, v in M.G0.items()}); z.H = dict(M.H0); z.nst = z.ticks = z.pol = z.last = 0; z.pend = None; z.down = False; z.overs = {}; z.hush = 0   # as Many.run starts a session
    z.setup([K(4)]); z.cur = {}; del at[:]          # Esc leaves the results
    try: r = z.ns['f_EPISTATS2X2'](*args)
    except (PPLError, Done) as e: r = type(e).__name__ + ' ' + str(e)
    if z.boxes != [W142] or at != [0] or not z.shots or isinstance(r, str) or not same(r, fp, 1e-6): bad.append((args, r, fp, z.boxes, at, len(z.shots)))
play_beta.Play.b_MSGBOX = keep
t.ok('1 EpiStats2x2 from Home, nine tables: one box with the approved line before the first page, and the value that comes back is R\'s Fisher p', not bad, bad[:3], 9)
bad = []
for args in ((-1, 2, 3, 4), (1.5, 2, 3, 4), (0, 0, 0, 0), ([1, 2], 2, 3, 4), (1, 2, 3, 100001)):
    z = M.p; z.G.update({a: z.cp(v) for a, v in M.G0.items()}); z.setup([]); z.cur = {}
    try: r = z.ns['f_EPISTATS2X2'](*args)
    except PPLError as e: r = str(e)
    if r != -1 or len(z.boxes) != 1 or W142 in z.boxes or z.shots: bad.append((args, r, z.boxes))
t.ok('1 EpiStats2x2 from Home, refused: the one box is the refusal, and no page is shown', not bad, bad, 5)
p = M.run([P(1), K(4)]); t.ok('1 EpiStats from the Program Catalog (its first page carries the line): no box comes', fine(p) and W142 not in p.boxes, p.boxes)
''' % W
ANOVA = r'''# round 142: the third sentence of the first activity (ChatGPT, 25 Dec 2026), and what it tells the reader to do
W142 = '%s'
p = M.run([]); s0 = p.shots[0] if p.shots else []
t.ok('1 the first screen: the three sentences in their order, the third in two lines, then the approved line', s0[1:6] == ['Which spray left the fewest insects per plot?', 'Choose Load a preset, then Insect sprays (6).', 'When the table opens, tap Dots to compare', 'the insect counts for the six sprays.', W142] and fine(p), s0[:7])
p = M.run([OK, P(5), P(4)]); q = M.run([OK, P(5), P(4), SOFT(4)]); mn = [m[:1] + [m[k]] for m, k in zip(p.menusq, (5, 4))]
t.ok('1 Load a preset, Insect sprays (6): the table opens, and a tap on Dots shows the counts of the six sprays', fine(p) and fine(q) and mn == [['AnovaLab: analysis of variance', 'Load a preset'], ['Load a preset', 'Insect sprays (6)']] and p.scr[:2] == ['One-way ANOVA: N = 72, k = 6', 'Insect counts by spray'] and all(x in p.scr for x in ('Source', 'SS', 'df')) and q.scr[0] == 'Dots: Insect counts by spray' and all(x in q.scr for x in 'ABCDEF'), (mn, p.scr[:3], q.scr))
''' % W
ADD = [('Norm3', "print('entries tried: %d' % E[0]); end()", NORM3, 'before'),
       ('EpiStats', "t.ok('1 EpiStats2x2 from Home: a negative, a decimal, zeros, a list, a text, 100,001: refused in words', not bad, bad, 6)\n", EPI, 'after'),
       ('AnovaLab', "t.end()", ANOVA, 'before')]
done = 0
for name, mark, text, where in ADD:
    f = os.path.join(REPO, 'verify', 'standard', 'tests', 'test_%s.py' % name); s = open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'
    text = text.replace('\n', nl); mark = mark.replace('\n', nl)
    if text in s: continue
    assert s.count(mark) == 1, (name, mark, s.count(mark))
    s = s.replace(mark, text + mark if where == 'before' else mark + text); done += 1; print('%s: %d lines of new checks' % (os.path.basename(f), text.count('\n')))
    if not DRY: open(f, 'w', encoding='utf-8', newline='').write(s)
print(names, 'file names,', labels, 'version labels,', done, 'tests with new checks')

# 4. the test of the first-run pages reads ChatGPT's later words for two pages (words.json of this round)
FR = [("W138 = json.load(open(R + 'verify/round138/words.json', encoding='utf-8'))['programs']     # round 138: a Help paragraph that says a short form in words\n",
       "W142 = json.load(open(R + 'verify/round142/words.json', encoding='utf-8'))['programs']     # round 142: ChatGPT's later words for two pages\n"
       "for n142, d142 in W142.items():\n"
       "    W[n142].update({k: d142[k] for k in ('opening', 'help') if k in d142})\n"
       "    if 'words' in d142: W135[n142]['words'] = d142['words']          # that page now says the short forms in ChatGPT's sentences\n", 'after'),
      ("    ok('every key and menu item that the first activity names is in the program', all(x in code for x in LABELS.get(n, [])), [x for x in LABELS.get(n, []) if x not in code])\n",
       "    for x in W142.get(n, {}).get('labels', []): ok('round 142: the first activity names the key %s, and the program has a key of that name' % x, '\"%s\"' % x in code and x in norm(e['opening']))\n", 'after')]
f = os.path.join(REPO, 'verify', 'standard', 'tests', 'test_FirstRun.py'); s = open(f, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; fr_done = 0
for mark, text, where in FR:
    mark = mark.replace('\n', nl); text = text.replace('\n', nl)
    if text in s: continue
    assert s.count(mark) == 1, (mark[:60], s.count(mark)); s = s.replace(mark, mark + text); fr_done += 1
if fr_done and not DRY: open(f, 'w', encoding='utf-8', newline='').write(s)
print('test_FirstRun.py: %d places' % fr_done)
