#!/usr/bin/env python3
"""make_tested_page_v1.py -- writes what-we-tested/index.html, the page "What we tested", from verify/standard/results.json,
so that the page and the table in the repo cannot differ.      python3 tools/make_tested_page_v1.py

Run it again after every change of results.json. The look comes from tools/make_site_pages_v3.py (its HEAD and FOOT), so the page has the colours, fonts and footer of the others.
The words of the lists come from tools/tested_page_copy.json (ChatGPT's copyedit of 25 December 2026). Each stands beside the text of results.json that it was written for;
when that text has changed, or when a program no longer passes, this script stops: the words on the page would no longer be true."""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/metcalfdds/hp-prime-statistics'
D = json.load(open(os.path.join(ROOT, 'verify/standard/results.json'), encoding='utf-8'))
src = open(os.path.join(ROOT, 'tools/make_site_pages_v3.py'), encoding='utf-8').read()
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1); FOOT = re.search(r"FOOT = '''(.*?)'''", src, re.S).group(1)
COPY = json.load(open(os.path.join(ROOT, 'tools/tested_page_copy.json'), encoding='utf-8'))
e = lambda s: html.escape(str(s), quote=True)
GROUPS = [('programs', 'The Main Programs'), ('math-theory-claude', 'The Math Labs'), ('cipherlab', 'The Parts Of CipherLab'), ('games', 'The Games'),
          ('sudoku', 'Sudoku'), ('showcase', 'The Showcase Programs'), ('number-theory-chatgpt', "ChatGPT's Labs"), ('templates', 'The Templates For Programmers')]
# Roger, 29 December 2026: no page says exactly how many programs we have; a dated record keeps its number. So the one count on this page stands beside its date.
NOT_OURS = ('number-theory-chatgpt', 'templates')
POINTS = (('1', 'Unusual entries'), ('2', 'Screen matches the math'), ('3', 'Choices explained'), ('4', 'Saved tests'))
SAY = {'pass': ('ok', 'Pass'), 'fail': ('open', 'Not passed'), 'not checked': ('none', 'Not checked yet')}
# What the testing of one program leaves out, beyond what holds for all of them. GENERIC: the sentences that say the same of every program.
GENERIC = re.compile(r'^(Everything ran|Checked in a runner|Text widths and times|(The )?times? (are|were|was) (estimates|worked)|How long .* (measured|worked out)|The speed on|The true speed|True speed|.*(true (speed|text width)|Virtual Calculator, a G1)|Dragging a finger is not used|A drag was tried|Drags were tried|The way a finger drags|Dragging was tried|The touch was tested|`build/`|`|The CAS and the calculator.s MicroPython were replaced by Python on the PC\\.$|Times are)', re.I)
def rest(d):
    c = COPY['limits'].get(d['name'])
    if c is None:
        left = [x for x in re.split(r'(?<=[.!?])\s+(?=[A-Z"`])', d['limits']) if x and not GENERIC.match(x)]
        if left and d['date']: NEW.append('%s has a limit without words for the page: %s' % (d['name'], ' '.join(left)))
        return ''
    if c['source'] != d['limits']: NEW.append('%s: its limits have changed: %s' % (d['name'], d['limits']))
    return c['text']
def still(d):
    c = COPY['open'].get(d['name'], [])
    if [x['source'] for x in c] != d['open']: NEW.append('%s: its open problems have changed' % d['name'])
    return [x['text'] for x in c]
NEW = []

ours = [d for d in D if d['group'] not in NOT_OURS]
done = [d for d in ours if all(v == 'pass' for v in d['points'].values())]
begun = [d for d in ours if any(v != 'not checked' for v in d['points'].values())]
names = {d['name'] for d in D}
for k in list(COPY['limits']) + list(COPY['open']) + [f['program'] for f in COPY['fixed']]:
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

CSS = '''main { max-width: 1240px; }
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
p.tech { color: var(--muted); font-size: 0.88rem; }
h1, h2, h3 { text-wrap: balance; } p, li, dd, caption, summary, td { text-wrap: pretty; }
dl { margin: 0; } dt { font-weight: 600; margin-top: 10px; } dd { margin: 0; max-width: 78ch; }
@media (max-width: 1199px) {
  table, caption, tbody, tr, tbody th { display: block; } thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  table { background: none; border: 0; border-radius: 0; } tr { background: var(--surface); border: 1.5px solid var(--line); border-radius: 10px; padding: 10px 14px; margin: 0 0 10px; }
  tbody th { border: 0; padding: 0 0 4px; font-weight: 600; } td { border: 0; padding: 0; display: inline; } td:not(:last-child)::after { content: ' \\00b7 '; color: var(--muted); }
  td::before { content: attr(data-l) ': '; color: var(--muted); font-weight: 400; }
}
'''
last = max(d['date'] for d in D if d['date'])
vc = sum(not d['virtual'].startswith('not checked') for d in ours); hp = sum(not d['prime'].startswith('not checked') for d in ours)
if not len(done) == vc == len(ours) or hp: sys.exit('STOP: the page says that every program passed, that all passed Check on the Virtual Calculator, and that none was run on an HP Prime. Now %d of %d passed, %d passed Check, %d were run on an HP Prime: ask ChatGPT for new words.' % (len(done), len(ours), vc, hp))
b = ['''  <h1>What We Tested</h1>
  <p class="lead">Start with the Program Catalog on your calculator. Find your program’s name and version, then look for that same version in the tables below. The row tells you what we checked, where we ran the tests and when. Read the notes below each table for the limits of those tests.</p>

  <h2>What Counts As A Pass?</h2>
  <section class="box">
    <p>We use the same four checks for every program. To pass, a version has to meet all four.</p>
    <ol>
      <li><b>Unusual entries.</b> We try zeros, tied values, very small samples and entries that don’t make sense for the problem. The program must give the right answer or explain what you can enter.</li>
      <li><b>The screen matches the math.</b> You should be able to check the calculation using the values on the screen. Your answer should match the program’s, to the number of digits it shows.</li>
      <li><b>Choices are explained.</b> When a program chooses a rule or sets a limit, the screen should tell you what it chose and why.</li>
      <li><b>Saved tests.</b> Each time we find an error, we save a test that catches it. We rerun the tests after each change so we can tell if an old error comes back.</li>
    </ol>
  </section>

  <h2>What The Tests Can’t Tell You</h2>
  <section class="box">
    <ul>
      <li><b>A program can pass and still have errors.</b> A pass covers only the cases we tried. Your example may uncover a problem we missed.</li>
      <li><b>We ran the four checks in a PC simulation.</b> The PC imitated an HP Prime. Look in the separate columns for HP’s Virtual Calculator and for a physical HP Prime to see what we tried on each.</li>
      <li><b>An AI did the testing.</b> Claude, an AI made by Anthropic, ran the tests and compared many of the answers with R, a statistics program. No person has checked the results line by line.</li>
      <li><b>Check your version.</b> Each new version starts at “Not checked yet.” If the version in your Program Catalog differs from the one in the table, the result doesn’t tell you how your copy performed.</li>
    </ul>
  </section>

  <h2>Where Things Stand</h2>
  <section class="box">
''']
b.append('    <p class="big">On %s, %d of %d programs passed all four checks in the PC simulation.</p>\n    <p>That count covers the main programs, Math Labs, the parts of CipherLab, the games, Sudoku and the showcase programs. We list ChatGPT’s Labs and the programming templates separately.</p>\n    <p>All of those programs are in <b>Beta Bundle 5</b>, our current download, in the same versions you see in the tables. Six of the main programs joined on Dec 28: BetaDistLab, BloodLab, DamagesLab, EyewitnessLab, JuryLab and MatchLab.</p>\n    <p>The bundle also has RetroRPN and programs for the HP 50g and NumWorks calculators. We haven’t put those through these four checks, so they aren’t in the tables.</p>\n    <p>Every version in that count also passed the code check built into HP’s Virtual Calculator, and Claude looked at its first three screens there. For this table, none of these versions was run on a physical HP Prime.</p>\n    <p class="tech">Beta Bundle 5 has Starter Pack v59 and Prime Loader v4e.</p>\n  </section>\n' % (day(last), len(done), len(ours)))
b.append('\n  <h2>How To Read The Tables</h2>\n  <p class="note">“Pass” applies to that check, version and date. “Not checked yet” means there’s no result to report. In the Virtual Calculator column, “Check” means the calculator checked the code for errors. The words that follow tell you which screens Claude examined. Where we mention the calculator’s computer algebra system, we call it the CAS.</p>\n')
have = [(g, w % sum(d['group'] == g for d in D) if '%d' in w else w) for g, w in GROUPS if any(d['group'] == g for d in D)]
b.append('  <p class="jump">Jump to: ' + ' <span aria-hidden="true">&middot;</span> '.join('<a href="#%s">%s</a>' % (g, e(w[:1].lower() + w[1:] if w.startswith('The ') else w)) for g, w in have) + '</p>\n')
for g, title in GROUPS:
    L = sorted((d for d in D if d['group'] == g), key=lambda d: d['name'].lower())
    if not L: continue
    t = title % len(L) if '%d' in title else title; p = sum(all(v == 'pass' for v in d['points'].values()) for d in L)
    cap = "Made by ChatGPT. We test and list them, but we don't change them." if g == 'number-theory-chatgpt' else "Starting points for writing your own program. They aren't counted above." if g == 'templates' else ('Passed all four checks.' if len(L) == 1 else 'All of them passed all four checks.') if p == len(L) else '%d of %d passed all four checks.' % (p, len(L))
    b.append('\n  <h3 id="%s">%s</h3>\n  <table>\n    <caption>%s</caption>\n    <thead><tr><th scope="col">Program</th><th scope="col">Version</th><th scope="col">Checked</th>%s<th scope="col">Virtual Calculator</th><th scope="col">Real HP Prime</th></tr></thead>\n    <tbody>\n'
             % (g, e(t), e(cap), ''.join('<th scope="col">%s</th>' % e(w) for _, w in POINTS)))
    for d in L:
        if all(d['points'][k] == 'not checked' for k in '1234') and d['virtual'] == d['prime'] == 'not checked in this version':
            b.append('      <tr><th scope="row">%s</th><td data-l="Version">%s</td><td data-l="Result" class="none" colspan="7">Not checked yet</td></tr>\n' % (brk(nm(d)), e(d['version'] or 'none given'))); continue
        b.append('      <tr><th scope="row">%s</th><td data-l="Version">%s</td><td data-l="Checked">%s</td>%s%s%s</tr>\n' % (brk(nm(d)), e(d['version'] or 'none given'), day(d['date']) if d['date'] else 'Not yet',
                 ''.join(cell(d['points'][k], w) for k, w in POINTS), machine(d['virtual'], 'Virtual Calculator'), machine(d['prime'], 'Real HP Prime')))
    b.append('    </tbody>\n  </table>\n')
    n = ['    <li><b>%s, still open.</b> %s</li>\n' % (e(nm(d)), e(x)) for d in L for x in still(d)] 
    if n: b.append('  <p class="note">Problems Still Open</p>\n  <ul class="after">\n' + ''.join(n).replace(', still open.</b>', '.</b>') + '  </ul>\n')
    n = ['      <li><b>%s.</b> %s</li>\n' % (e(nm(d)), e(rest(d))) for d in L if d['date'] and rest(d)]
    if n: b.append('  <details class="not">\n    <summary>%s</summary>\n    <ul class="after">\n' % ('What We Checked' if g == 'sudoku' else 'Test Limits By Program') + ''.join(n) + '    </ul>\n  </details>\n')
tot = sum(len(d['fixed']) for d in D)
b.append('\n  <h2>Problems We Found And Fixed</h2>\n  <p class="note">We’ve fixed %d problems so far. Most were small. Here are the ones most likely to have misled you. <a href="%s/blob/main/verify/standard/RESULTS.md">The full list</a> is on GitHub.</p>\n  <section class="box">\n  <dl>\n' % (tot, REPO))
for c in COPY['fixed']:
    d = next(d for d in D if d['name'] == c['program']); f = [x for x in d['fixed'] if x['what'] == c['source']]
    if len(f) != 1: NEW.append('%s: the fault "%s" has changed' % (c['program'], c['source'][:60])); continue
    b.append('    <dt>%s</dt>\n    <dd>%s Fixed %s.</dd>\n' % (e(nm(d)), e(c['text']), day(f[0]['date'])))
b.append('  </dl>\n  </section>\n')
b.append('\n  <h2>Did You Find A Mistake?</h2>\n  <section class="box">\n    <p><a href="%s/issues/new">Tell us on GitHub.</a> Include the program name and version, what you entered, what you expected and what you saw. You’ll need a free GitHub account. Reports are public, so leave out personal details and class information. For an extra-credit report, follow your instructor’s directions in Canvas.</p>\n  </section>\n' % REPO)
if NEW: sys.exit('STOP: these need new words in tools/tested_page_copy.json:\n  ' + '\n  '.join(NEW))
OLD = 'Teaching and demonstration aids, provided as-is: not validated for forensic, clinical or legal use.'
if FOOT.count(OLD) != 1: sys.exit('STOP: the footer of the site has changed')
FOOT = FOOT.replace(OLD, 'Teaching aid only. Not validated for clinical, forensic or legal use. These programs are provided as-is.')
# The non-affiliation words, as the shared log of 30 December 2026 has them for the website's footers.
FOOT = FOOT.replace('</footer>', '<br><i>Statisticles</i>™ is an independent open-access educational project and is not affiliated with, endorsed by, or sponsored by HP Inc. (formerly Hewlett-Packard Company), Royal Consumer Information Products, Inc., or Moravia Consulting spol. s r.o. HP, Hewlett-Packard, and HP Prime are trademarks of HP Development Company, L.P., used here solely to identify compatible and historical hardware and&nbsp;software.</footer>', 1)
css = CSS + '</style>'
head = HEAD % {'title': 'What We Tested: HP Prime Statistics', 'loader': ''}
head = re.sub(r'<!-- Written by .*? -->', '<!-- Written by tools/make_tested_page_v1.py from verify/standard/results.json: edit those, not this file. -->', head).replace('</style>', css, 1)
os.makedirs(os.path.join(ROOT, 'what-we-tested'), exist_ok=True)
body = ''.join(b)
# House style: no single word stands alone on a line. The last two words of every heading, paragraph, list item, caption, link in the jump list and cell stay together.
def tie(m):
    t = m.group(3); k = re.search(r' (?=[^ <>]*(?:<(?!wbr)[^<>]*>[^ <>]*)*$)', t)
    return m.group(1) + (t[:k.start()] + '&nbsp;' + t[k.end():] if k and len(re.sub(r'<[^>]+>', '', t).split()) > (1 if m.group(2) in ('td', 'th') else 2) else t) + '</' + m.group(2) + '>'
body = re.sub(r'(<(h[123]|p|li|dd|dt|caption|summary|td|th)\b[^>]*>)(.*?)</\2>', tie, body, flags=re.S)
# On a phone each row becomes a card (display: block), which would take the table away from a screen reader; the roles keep it.
for a, r in (('<table>', 'table'), ('<thead>', 'rowgroup'), ('<tbody>', 'rowgroup'), ('<tr>', 'row')): body = body.replace(a, a[:-1] + ' role="%s">' % r)
body = body.replace('<th scope="col">', '<th role="columnheader" scope="col">').replace('<th scope="row">', '<th role="rowheader" scope="row">').replace('<td ', '<td role="cell" ')
open(os.path.join(ROOT, 'what-we-tested/index.html'), 'w', encoding='utf-8', newline='\n').write(head + body + FOOT.replace('%%', '%'))
print('%d rows; %d of %d passed; %d faults in all, %d in the short list' % (len(D), len(done), len(ours), tot, len(COPY['fixed'])))
