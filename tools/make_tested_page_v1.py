#!/usr/bin/env python3
"""make_tested_page_v1.py -- writes what-we-tested/index.html, the page "What we tested", from verify/standard/results.json,
so that the page and the table in the repo cannot differ.      python3 tools/make_tested_page_v1.py

Run it again after every change of results.json. The look comes from tools/make_site_pages_v1.py (its HEAD and FOOT), so the page has the colours, fonts and footer of the others.
PAGE holds what results.json has no short form of: the limits in a student's words, and which faults stand in the short list."""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/metcalfdds/hp-prime-statistics'
D = json.load(open(os.path.join(ROOT, 'verify/standard/results.json'), encoding='utf-8'))
src = open(os.path.join(ROOT, 'tools/make_site_pages_v1.py'), encoding='utf-8').read()
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1); FOOT = re.search(r"FOOT = '''(.*?)'''", src, re.S).group(1)
e = lambda s: html.escape(str(s), quote=True)
GROUPS = [('programs', 'The %d main programs'), ('math-theory-claude', 'The %d Math Labs'), ('cipherlab', 'The %d parts of CipherLab'), ('games', 'The %d games'),
          ('sudoku', 'Sudoku'), ('showcase', 'The %d showcase programs'), ('number-theory-chatgpt', "ChatGPT's %d Labs"), ('templates', 'The %d templates for programmers')]
NOT_OURS = ('number-theory-chatgpt', 'templates')
POINTS = (('1', 'Unusual entries'), ('2', 'Screen matches the math'), ('3', 'Choices explained'), ('4', 'Saved tests'))
SAY = {'pass': ('ok', 'Pass'), 'fail': ('open', 'Not passed'), 'not checked': ('none', 'Not checked yet')}
CAS = 'The exact fractions made by the calculator\'s algebra system were not run; the decimals were.'
DRAFT = 'The 1970 draft numbers were compared with themselves and with R\'s result for the same list, not with an outside source.'
# What the testing of one program leaves out, beyond what holds for all of them. A program that is not named here gets the sentences of its "limits" in results.json, without the ones that say the same of every program.
LIMITS = {
    'AnovaLab': 'The Tukey and Dunnett probabilities were compared with R at selected points only.',
    'BayesTree': CAS, 'CentralLimit': CAS, 'DNAMixLR': CAS, 'EpiStats': CAS, 'ScatterLab': CAS,
    'BenfordLab': 'Numbers larger than 1E299 or smaller than 1E-299 were not tried.',
    'BurrLab': 'The part written in Python was run on a PC, not by the calculator\'s own Python.',
    'DataLoad': 'A real file from the Data Loader page was not tried.',
    'FDAES': 'The numbers from the published papers were compared with a second typed copy, not with the papers again. The Bang and Ramm numbers have no second copy.',
    'FinanceLab': 'Typing a date in the calculator\'s own form was not tried.',
    'RankLab': DRAFT, 'TTestLabG': DRAFT,
    'RegressLab': 'Numbers of 10,000,000 or more are refused, so nothing was worked out with them.',
    'ResampLab': 'Random results were checked against exact counts, with the PC\'s random numbers and not the calculator\'s.',
    'StatDist': 'The Formula page uses the calculator\'s algebra system, so only its opening was tried.',
    'StudRange': 'The faster part, written in Python, was not run. Every number checked comes from the slower part that answers when Python does not.',
    'TestChooser': 'Whether the suggested test is the best one for a real study was judged by reading, not by a calculation.',
}
GENERIC = re.compile(r'^(Everything ran|Checked in a runner|Text widths and times|(The )?times? (are|were|was) (estimates|worked)|How long .* (measured|worked out)|The speed on|The true speed|True speed|.*(true (speed|text width)|Virtual Calculator, a G1)|Dragging a finger is not used|A drag was tried|Drags were tried|The way a finger drags|Dragging was tried|The touch was tested|`build/`|`|The CAS and the calculator.s MicroPython were replaced by Python on the PC\\.$|Times are)', re.I)
def rest(d):
    if d['name'] in LIMITS: return LIMITS[d['name']]
    s = [x for x in re.split(r'(?<=[.!?])\s+(?=[A-Z"`])', d['limits']) if x and not GENERIC.match(x)]
    s = ' '.join(s).replace(' in verify/round43/source_numbers.json', '').replace('MicroPython', 'Python').replace(' on a G1', ' on the older calculator').replace('the runner', 'the simulation')
    for x, y in ((' for this round', ''), ('the record of round 38', 'an earlier check'), ('with my own fit', 'with a second fit written for the test'), (' is from memory', ' was not looked up'), ('the new help page', 'its help page'), (', as the notes at the top of the program say', ''), ('beta ver01', 'its first version'), ('The CAS lines', "The lines from the calculator's algebra system"), (' They did not change, apart from the rounding of two numbers.', ''), ('In the the', 'In the')): s = s.replace(x, y)
    return s
# The short list: the faults that could have misled a student most (program, start of the text in results.json).
SHORT = [('StudRange', 'With about 36 means or more'), ('AnovaLab', '"Tukey p for this pair" worked out'), ('FDAES', 'A Liversidge age that its own page rejects'), ('DNAMixLR', 'The same allele could be entered twice'), ('DNAMixLR', 'With hypotheses of one'), ('DNAMixLR', 'A locus that is impossible under both'), ('DNAMixLR', 'When only the number of contributors did not fit'),
         ('BayesTree', 'The sentence "if prior < 36 %"'), ('AnovaLab', 'A one-sided test said'), ('StatDist', 'A count that cannot happen was moved'), ('TTestLab', 'Seven equal values such as 1/3'),
         ('Norm3', 'x was shown with two decimals'), ('BurrLab', 'How rare is this? used the shape'), ('BenfordLab', 'Small sets that follow'), ('StudRange', 'Without Python, the p-value'),
         ('EpiStats', '"Significant" stood on the tests page'), ('GlassLab', '"Extremely strong support for Hp"'), ('LRLab', 'A value far from both curves'), ('CipherLab1_Claude', 'Length gave 5 for the keyword A'), ('TwinPrimeLab_Claude', 'Number Grid expected 8.5'), ('Blackjack', 'Hint said to stand on two aces')]

ours = [d for d in D if d['group'] not in NOT_OURS]
done = [d for d in ours if all(v == 'pass' for v in d['points'].values())]
begun = [d for d in ours if any(v != 'not checked' for v in d['points'].values())]
names = {d['name'] for d in D}
for k in list(LIMITS) + [a for a, _ in SHORT]:
    if k not in names: sys.exit('STOP: no program called ' + k)
def nm(d): return re.sub(r'(?<=[a-z])(?=[1-5]$)', ' ', d['name'].replace('_Claude', '')) if d['group'] == 'cipherlab' else d['name'].replace('_Claude', '').replace('_ChatGPT', '').replace('_', ' ')
def brk(s): return e(s).replace('_', '_<wbr>')
def day(s): y, m, dd = s.split('-'); return '%s %d, %s' % ('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(m) - 1], int(dd), y)
def cell(v, label): c, t = SAY[v]; return '<td data-l="%s" class="%s">%s</td>' % (e(label), c, t)
def machine(v, label):
    m = re.match(r'not checked in this version(?: \((.*?): (.*), (\d+) (\w+) (\d+)\))?$', v)
    if not m: return '<td data-l="%s" class="ok">%s</td>' % (e(label), e(re.sub(r'(\d+) ([A-Z][a-z][a-z]) (\d{4})', r'\2 \1, \3', v[:1].upper() + v[1:])))
    t = 'Not checked yet' + ('; version %s: %s (%s %s, %s)' % (m.group(1), m.group(2), m.group(4), m.group(3), m.group(5)) if m.group(1) else '')
    return '<td data-l="%s" class="none">%s</td>' % (e(label), e(t))

CSS = '''main { max-width: 1120px; }
section.box { background: var(--surface); border: 1.5px solid var(--line); border-radius: 10px; padding: 14px 18px; }
section.box p, section.box li { max-width: 72ch; margin: 6px 0; }
section.box ol, section.box ul { margin: 6px 0 0; padding-left: 1.3em; }
h3 { font: 600 1.15rem/1.25 var(--display); margin: 10px 0 0; }
caption { text-align: left; color: var(--muted); font-size: 0.92rem; padding: 0 0 8px; }
tbody th { font: 500 1rem/1.4 var(--body); color: var(--ink); letter-spacing: 0; text-transform: none; border-top: 1px solid var(--line); }
td.ok { font-weight: 600; } td.open { font-weight: 600; color: var(--frame); } td.none { color: var(--muted); }
.big { font: 600 1.35rem/1.3 var(--display); margin: 0; }
ul.after { margin: 0; padding-left: 1.3em; max-width: 78ch; } ul.after li { margin: 6px 0; }
p.jump { margin: 0; max-width: 78ch; line-height: 1.9; }
details.not { max-width: 78ch; } details.not summary { cursor: pointer; color: var(--accent); font-weight: 500; }
dl { margin: 0; } dt { font-weight: 600; margin-top: 10px; } dd { margin: 0; max-width: 78ch; }
@media (max-width: 860px) {
  table, caption, tbody, tr, tbody th { display: block; } thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table { background: none; border: 0; border-radius: 0; } tr { background: var(--surface); border: 1.5px solid var(--line); border-radius: 10px; padding: 10px 14px; margin: 0 0 10px; }
  tbody th { border: 0; padding: 0 0 4px; font-weight: 600; } td { border: 0; padding: 0; display: inline; } td:not(:last-child)::after { content: ' \\00b7 '; color: var(--muted); }
  td::before { content: attr(data-l) ': '; color: var(--muted); font-weight: 400; }
}
'''
b = ['''  <h1>What we tested</h1>
  <p class="lead">We hold every program on this site to the same standard. This page shows what each one has passed, what is still open, what was not tried, and the date it was checked.</p>

  <h2>The standard</h2>
  <section class="box">
    <p>A program passes only when it passes all four points.</p>
    <ol>
      <li><b>Unusual entries.</b> We type in the numbers that cause trouble, such as zeros, ties, very small samples and numbers that make no sense. The program must give the right answer, or say in plain words what it can take.</li>
      <li><b>The screen matches the math.</b> The numbers you see are the numbers the program used. If you work the problem yourself with them, you get the same answer.</li>
      <li><b>Choices are explained.</b> Sometimes a program has to choose a limit or a rule. The screen says what it chose and why.</li>
      <li><b>Saved tests.</b> Each error we find gets its own test. We run all the tests again after every change, so we notice if an old error comes back.</li>
    </ol>
  </section>

  <h2>What this testing doesn't tell you</h2>
  <section class="box">
    <ul>
      <li><b>It doesn't prove that a program has no errors.</b> No testing can do that. It shows only what was tried.</li>
      <li><b>The four points were checked in a simulation.</b> The programs ran on a PC that imitates the calculator, not on an HP Prime. The table has separate columns for HP's Virtual Calculator and for a real HP Prime.</li>
      <li><b>An AI did the testing.</b> Claude, made by Anthropic, ran the tests, and compared many of the answers with R, a statistics program. No person has checked the results line by line.</li>
      <li><b>A result is for one version only.</b> A new version starts again at "Not checked yet". Your calculator's Program Catalog shows which version you have. If it isn't the version in the table, the result isn't about yours.</li>
    </ul>
  </section>

  <h2>Where we are now</h2>
  <section class="box">
''']
last = max(d['date'] for d in D if d['date'])
o, u = [d for d in begun if d not in done], len(ours) - len(begun); vc = sum(not d['virtual'].startswith('not checked') for d in ours); hp = sum(not d['prime'].startswith('not checked') for d in ours); few = lambda n: 'None' if n == 0 else str(n)
b.append('    <p class="big">%d of %d programs have passed all four points in the simulation.</p>\n%s    <p>%s of these versions %s passed the Virtual Calculator\'s own check for errors. In each of them we also read some of the pages there, usually the ones that changed last. %s of them %s been run on a real HP Prime.</p>\n    <p>Last change: %s.</p>\n  </section>\n'
         % (len(done), len(ours), '    <p>%s%s</p>\n' % ('%s %s a fault that is still open. ' % (' and '.join(map(nm, o)) if len(o) < 3 else '%d others' % len(o), 'has' if len(o) == 1 else 'have') if o else '', '%d %s been checked against this standard yet.' % (u, "hasn't" if u == 1 else "haven't") if u else '') if o or u else '', few(vc), 'has' if vc < 2 else 'have', few(hp), 'has' if hp < 2 else 'have', day(last)))
b.append('\n  <h2>Every program</h2>\n  <p class="note">"Pass" means that the version named in the row passed that point on the date shown. "Not checked yet" means just that: it says nothing good or bad about the program. "Check" in the Virtual Calculator column is the calculator\'s own search for mistakes in a program\'s code. The words after it name the pages we read.</p>\n')
have = [(g, w % sum(d['group'] == g for d in D) if '%d' in w else w) for g, w in GROUPS if any(d['group'] == g for d in D)]
b.append('  <p class="jump">Jump to: ' + ' <span aria-hidden="true">&middot;</span> '.join('<a href="#%s">%s</a>' % (g, e(w[:1].lower() + w[1:] if w.startswith('The ') else w)) for g, w in have) + '</p>\n')
for g, title in GROUPS:
    L = sorted((d for d in D if d['group'] == g), key=lambda d: d['name'].lower())
    if not L: continue
    t = title % len(L) if '%d' in title else title; p = sum(all(v == 'pass' for v in d['points'].values()) for d in L)
    cap = "Made by ChatGPT. We test and list them, but we don't change them." if g == 'number-theory-chatgpt' else "Starting points for writing your own program. They aren't counted above." if g == 'templates' else '%d of %d %s passed all four points.' % (p, len(L), 'has' if p == 1 else 'have')
    b.append('\n  <h3 id="%s">%s</h3>\n  <table>\n    <caption>%s</caption>\n    <thead><tr><th scope="col">Program</th><th scope="col">Version</th><th scope="col">Checked</th>%s<th scope="col">Virtual Calculator</th><th scope="col">Real HP Prime</th></tr></thead>\n    <tbody>\n'
             % (g, e(t), e(cap), ''.join('<th scope="col">%s</th>' % e(w) for _, w in POINTS)))
    for d in L:
        if all(d['points'][k] == 'not checked' for k in '1234') and d['virtual'] == d['prime'] == 'not checked in this version':
            b.append('      <tr><th scope="row">%s</th><td data-l="Version">%s</td><td data-l="Result" class="none" colspan="7">Not checked yet</td></tr>\n' % (brk(nm(d)), e(d['version'] or 'none given'))); continue
        b.append('      <tr><th scope="row">%s</th><td data-l="Version">%s</td><td data-l="Checked">%s</td>%s%s%s</tr>\n' % (brk(nm(d)), e(d['version'] or 'none given'), day(d['date']) if d['date'] else 'Not yet',
                 ''.join(cell(d['points'][k], w) for k, w in POINTS), machine(d['virtual'], 'Virtual Calculator'), machine(d['prime'], 'Real HP Prime')))
    b.append('    </tbody>\n  </table>\n')
    n = ['    <li><b>%s, still open.</b> %s</li>\n' % (e(nm(d)), e(x)) for d in L for x in d['open']] 
    if n: b.append('  <p class="note">Faults that are still open:</p>\n  <ul class="after">\n' + ''.join(n).replace(', still open.</b>', '.</b>') + '  </ul>\n')
    n = ['      <li><b>%s.</b> %s</li>\n' % (e(nm(d)), e(rest(d))) for d in L if d['date'] and rest(d)]
    if n: b.append('  <details class="not">\n    <summary>What was not tried, program by program (%d)</summary>\n    <ul class="after">\n' % len(n) + ''.join(n) + '    </ul>\n  </details>\n')
tot = sum(len(d['fixed']) for d in D)
b.append('\n  <h2>Faults we found and fixed</h2>\n  <p class="note">So far %d faults are fixed, most of them small. These are the ones that could have misled you most. <a href="%s/blob/main/verify/standard/RESULTS.md">The full list</a> is on GitHub.</p>\n  <section class="box">\n  <dl>\n' % (tot, REPO))
for a, s in SHORT:
    d = next(d for d in D if d['name'] == a); f = [x for x in d['fixed'] if x['what'].startswith(s)]
    if len(f) != 1: sys.exit('STOP: %s: %d faults start with "%s"' % (a, len(f), s))
    b.append('    <dt>%s</dt>\n    <dd>%s. Why: %s. Fixed %s.</dd>\n' % (e(nm(d)), e(f[0]['what'].rstrip('.')), e((f[0]['cause'][:1].lower() + f[0]['cause'][1:]).rstrip('.')), day(f[0]['date'])))
b.append('  </dl>\n  </section>\n')
b.append('\n  <h2>Did you find a mistake?</h2>\n  <section class="box">\n    <p><a href="%s/issues/new">Tell us on GitHub.</a> Name the program and its version, the numbers you typed, and what the screen said. You need a free GitHub account, and what you write there is public.</p>\n  </section>\n' % REPO)
css = CSS + '</style>'
head = HEAD % {'title': 'What we tested: HP Prime Statistics', 'loader': ''}
head = re.sub(r'<!-- Written by .*? -->', '<!-- Written by tools/make_tested_page_v1.py from verify/standard/results.json: edit those, not this file. -->', head).replace('</style>', css, 1)
os.makedirs(os.path.join(ROOT, 'what-we-tested'), exist_ok=True)
body = ''.join(b)
# On a phone each row becomes a card (display: block), which would take the table away from a screen reader; the roles keep it.
for a, r in (('<table>', 'table'), ('<thead>', 'rowgroup'), ('<tbody>', 'rowgroup'), ('<tr>', 'row')): body = body.replace(a, a[:-1] + ' role="%s">' % r)
body = body.replace('<th scope="col">', '<th role="columnheader" scope="col">').replace('<th scope="row">', '<th role="rowheader" scope="row">').replace('<td ', '<td role="cell" ')
open(os.path.join(ROOT, 'what-we-tested/index.html'), 'w', encoding='utf-8', newline='\n').write(head + body + FOOT.replace('%%', '%'))
print('%d rows; %d of %d passed; %d faults in all, %d in the short list' % (len(D), len(done), len(ours), tot, len(SHORT)))
