# BetaDistLab beta ver02: every text on its screens (round 140's script, on the new words).
# Runs the program on a PC (the runner in tools/) through each of its pages and writes screen_wording.md beside
# this file: each page as it was drawn, line by line from the top, with the numbers of its examples; then every
# menu and form that came up; then every message box and note in the program's text, where <...> stands for a
# number or a name that the program fills in.  These are pages of the PC runner, not pictures of a calculator.
#     python3 verify/betadistlab_ver02/make_wording.py        from the repository's root (a few seconds)
import io, os, re, sys
REPO = sys.argv[1] if len(sys.argv) > 1 else '.'; os.chdir(REPO); sys.path.insert(0, os.path.join(os.getcwd(), 'tools')); sys.setrecursionlimit(20000)
from ppl_run_v3e import Harness, CANCEL
import prime_facts_v1; prime_facts_v1.apply()
PROG = os.path.join('candidates', 'BetaDistLab_beta_ver02.txt')
if not os.path.exists(PROG): PROG = os.path.join('programs', 'BetaDistLab_beta_ver02.txt')
SRC = io.open(PROG, encoding='utf-8').read()
def K(i): return ('tap', 26 + 53 * (i - 1), 228)          # soft key i of 6
def M(i): return [K(6), ('pick', i)]                      # item i of the menu
ENTER, RIGHT, UP = 30, 8, 2
def run(ev):
    h = Harness(PROG, idle_key=4, home_minus=True, seed=3); h.max_screens = 6000
    for e in ev:
        if isinstance(e, int): h.press(e)
        elif e[0] == 'tap': h.tap(e[1], e[2])
        elif e[0] == 'pick': h.choose(e[1])
        elif e[0] == 'form': h.answer(e[1])
    h.res = h.execute('BetaDistLab()'); return h
TOURS = [
    [ENTER, K(3), K(3), K(4), ENTER] + M(1) + [ENTER] + M(5) + [ENTER],                       # main, CDF, Math, Percentiles
    [ENTER, K(1), ('pick', 2), K(1), ('pick', 3), K(1), ('pick', 4), K(1), ('pick', 5), K(4), ENTER, UP, RIGHT],   # the examples; the end of the scale
    [ENTER, K(2), ('form', CANCEL), K(2), ('form', [0, 100, 50, 35, 50]), K(4), ENTER, K(2), ('form', [0, 100, 2, 3, 5])],   # Set; two shapes of curve
    [ENTER, K(2), ('form', [0, 0, 0, 1, 0]), K(2), ('form', [0, 100, 50, 60, 50]), K(2), ('form', [0, 100, 0.5, 5, 50])],    # three refusals
    [ENTER] + M(2) + [K(1), ('form', CANCEL), K(1), ('form', [10, 5, 1, 3]), K(2), K(5), ENTER],   # number-correct scores
    [ENTER] + M(3) + [K(1), K(1), K(1), K(3)] + [K(4)] * 12 + [K(2), ('form', CANCEL), K(2), ('form', [100, 15, 99, 100]), K(5), ENTER],   # floor and ceiling
    [ENTER] + M(4) + [K(1), ('pick', 2), K(1), ('pick', 1), K(5), ENTER],                           # your own scores
    [ENTER] + M(6) + [ENTER] * 11,                                                                  # help, 11 pages
    [ENTER] + M(7),                                                                                 # Quit
]
PAGE = ['The opening page', 'The main page', 'Math: fitting the beta curve', 'Percentiles', 'Number-correct scores', 'Floor and ceiling', 'Your own scores', 'Help, pages 1 to 11']
def home(r):                                              # which page a screen is, by its first line
    a = r[0]
    if a.startswith('BetaDistLab help'): return 7
    if a.startswith('Fitting the Beta Curve'): return 2
    if a.startswith('Estimated Scores by Percentile'): return 3
    if a.startswith('Number right'): return 4
    if a.startswith('Normal model with mean'): return 5
    if a.startswith('Scores:'): return 6
    return 0 if a.startswith('BetaDistLab') else 1
keys = []; kept = []; menus = []; forms = []; boxes = []; res = ''
def rows(s):
    by = {}
    for t in s.texts: by.setdefault(round(t.y), []).append(t)
    return ['   '.join(t.text for t in sorted(v, key=lambda t: t.x)) for y, v in sorted(by.items())] + (['[' + ' | '.join(x for x in s.menu if x) + ']'] if s.menu else [])
for ev in TOURS:
    h = run(ev); res = h.res or res
    for s in h.screens:
        r = rows(s); soft = bool(s.menu)
        key = [re.sub(r'[0-9][0-9,.]*', '#', x) for x in (r[:-1] if soft else r)]     # pages that differ only in their numbers are listed once
        if not r: continue
        if key not in keys: keys.append(key); kept.append([home(r), r, soft])
        elif soft and not kept[keys.index(key)][2]: kept[keys.index(key)][1:] = [kept[keys.index(key)][1] + r[-1:], True]   # the same page, now with its soft keys
    for d in h.dialogs:
        if hasattr(d, 'items'):
            x = (d.title, list(d.items))
            if x not in menus: menus.append(x)
        elif hasattr(d, 'labels'):
            x = (d.title, list(d.labels), list(d.helps))
            if x not in forms: forms.append(x)
    for m in h.msgboxes:
        if m.text not in boxes: boxes.append(m.text)
out = ['# BetaDistLab beta ver02: every text on its screens (25 December 2026)', '',
       'Written by `verify/betadistlab_ver02/make_wording.py`. The program is run on a PC, and each page is listed as it was drawn there, '
       'line by line from the top, with the numbers of its examples. Pages that differ only in their numbers are listed once. The soft keys are in square brackets. These are pages of the PC runner, not pictures of a calculator; '
       'the pictures are in `vc/`. The words are the ones that ChatGPT approved on 24 December 2026.', '',
       'A changed line must still fit its place. A line under a picture has 310 pixels of the small font, and a message box holds five lines. '
       '`verify/betadistlab_ver02/widest_lines.py` measures every line again after a change.', '']
n = 0
seen = [[r for h_, r, soft in kept if h_ == i] for i in range(len(PAGE))]
seen[7].sort(key=lambda r: int(r[0].split('help ')[1].split('/')[0]))
for i, title in enumerate(PAGE):
    out += ['## ' + title, '']
    for r in seen[i]: out += ['```'] + r + ['```', '']; n += len(r)
out += ['## The menus', '']
for t, items in menus: out += ['**' + t + '**', ''] + ['- ' + i for i in items] + ['']; n += 1 + len(items)
out += ['## The forms', '', 'Each field with the line that the calculator shows at the bottom while the field is being filled in.', '']
for t, labels, helps in forms: out += ['**' + t + '**', ''] + ['- ' + a + ' ' + b for a, b in zip(labels, helps)] + ['']; n += 1 + 2 * len(labels)
out += ['## The line that comes back to Home', '', '- ' + str(res), '']; n += 1
out += ['## Message boxes that came up on this tour', ''] + ['- ' + b.replace('\n', ' ') for b in boxes] + ['']
out += ['## Every message box and note in the program\'s text', '', '`<...>` stands for a number or a name that the program fills in.', '']
body = '\n'.join(l.split('//')[0] for l in SRC.split('\n'))
k = 0
for st in re.split(r';\s*\n', body):
    if 'bdMsg(' in st: arg = st.split('bdMsg(', 1)[1]
    elif re.search(r'\bbd(Note|NX|ZR)\s*:=\s*"', st): arg = st.split(':=', 1)[1]
    else: continue
    lit = re.findall(r'"([^"]*)"', arg)
    if lit and sum(len(x) for x in lit) > 12:
        out.append('- ' + ('' if arg.lstrip().startswith('"') else '<...>') + '<...>'.join(lit) + ('<...>' if '+' in arg.rsplit('"', 1)[-1] else '')); k += 1
out.append('')
io.open(os.path.join('verify', 'betadistlab_ver02', 'screen_wording.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('%d lines of %d pages, %d menus, %d forms, %d message boxes on the tour, %d message boxes and notes in the text'
      % (n, sum(len(v) for v in seen), len(menus), len(forms), len(boxes), k))
