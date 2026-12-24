#!/usr/bin/env python3
"""make_wording.py -- writes screen_wording.md: every text that BetaDistLab beta ver01 puts on the screen, routine by routine, in the
order of the source, for copyediting (round 140).  A text that the program joins from pieces is given with its pieces, and <number>
stands where a number goes.      python3 verify/round140/make_wording.py"""
import io, os, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
PROG = (glob.glob(os.path.join(REPO, 'candidates', 'BetaDistLab_beta_ver01.txt')) + glob.glob(os.path.join(REPO, 'programs', 'BetaDistLab_beta_ver01.txt')))[0]
SRC = io.open(PROG, encoding='utf-8').read()
WHAT = [('bdWelcome', 'The opening page'), ('bdLayD', 'The main page, the curves: title and the line under it'), ('bdLayC', 'The main page, the running totals (CDF)'),
        ('bdFit', 'The main page: the lines that change with the fit'), ('bdDraw', 'The main page: the lines at the cutoff, the last two lines, and the soft keys'),
        ('bdSetPre', 'The titles of the presets'), ('bdPreset', 'Preset: the menu and its note'), ('bdEdit', 'Edit: the form, its notes'),
        ('bdRule', 'Edit: the refusals (each follows "Nothing was changed, because " and ends with a full stop)'),
        ('bdLayI', 'Number-correct scores: title and the line under it'), ('bdIDraw', 'Number-correct scores: the lines and the soft keys'),
        ('bdIEdit', 'Number-correct scores: the form'), ('bdIRule', 'Number-correct scores: the refusals (each follows "Nothing was changed, because ")'),
        ('bdLayF', 'Floor and ceiling: title and the line under it'), ('bdFDraw', 'Floor and ceiling: the lines and the soft keys'), ('bdFEdit', 'Floor and ceiling: the form and its refusals'),
        ('bdOwn', 'Your own scores (list D1): the refusals and the note'), ('bdMenu', 'The menu'), ('bdLayer', 'A box while a job runs'),
        ('bdFrHelp', 'Help: the first page'), ('bdHlpPg', 'Help: pages 1 to 6'), ('BetaDistLab', 'A box at the start, and the line that the program returns')]
out = ['# BetaDistLab beta ver01: every text on its screens (round 140, 24 December 2026)', '',
       'Written by `verify/round140/make_wording.py` from the program\'s text, routine by routine. `<number>` stands where the program puts a number, '
       'and `<text>` where it puts another of these texts. The wording is Claude\'s first draft to the first-run standard of 23 December 2026, for ChatGPT to copyedit. '
       'A changed line must still fit its place: the lines under a plot have 308 pixels of the small font, a help line 296, and a message box five lines.', '']
n = 0
for name, what in WHAT:
    m = re.search(r'\n(?:EXPORT )?' + name + r'\(.*?\nEND;', SRC, re.S)
    body = '\n'.join(l.split('//')[0] for l in m.group(0).split('\n'))
    out += ['## ' + what, '']
    for st in re.split(r';\s*\n', body):
        parts = re.findall(r'"([^"]*)"', st)
        parts = [p for p in parts if p.strip() and p not in ('0123456789',)]
        if not parts: continue
        if 'CHOOSE(' in st or 'DRAWMENU(' in st or 'INPUT(' in st or 'bdFrNote(' in st or ':= {"' in st:
            for p in parts: out.append('- ' + p); n += 1
        elif len(parts) == 1 and '+' not in st.split('"', 1)[1].rsplit('"', 1)[-1] and st.count('" +') + st.count('+ "') == 0:
            out.append('- ' + parts[0]); n += 1
        else:
            joined = re.sub(r'"\s*\+\s*[^"]*?\+\s*"', '<number>', '"' + '"'.join(st.split('"')[1:-1]) + '"') if st.count('"') >= 2 else ''
            pieces = re.findall(r'"([^"]*)"', joined) or parts
            tail = st.rsplit('"', 1)[-1]
            head = st.split('"', 1)[0]
            out.append('- ' + ('<number>' if re.search(r'bd(Pct|Fx|Num)\([^"]*\)\s*\+\s*$', head) else '') + ' <text> '.join(pieces)
                       + ('<number>' if re.match(r'\s*\+\s*bd(Pct|Fx|Num)', tail) else '')); n += 1
    out.append('')
io.open(os.path.join(HERE, 'screen_wording.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('%d texts written' % n)
