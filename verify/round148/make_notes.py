#!/usr/bin/env python3
"""make_notes.py [--dry]: the notes of round 148 for the 100 programs: docs/changes/<name>_CHANGES.md for the main set, the candidate and the
showcase programs, the bonuses' own folders for theirs, and a new section at the head of each lab's _notes.txt.
From built.json and lines.json (every changed line: what the screen said and what it says), checks.json (the counts of the saved tests) and
calculator.json (what Check said on the Virtual Calculator). A second run changes nothing."""
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv; sys.path.insert(0, HERE)
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
B, T, C, V = J('built.json'), J('lines.json'), J('checks.json'), J('calculator.json')['programs']
import extra_a, extra_b, extra_c, first
X = {}; X.update(extra_a.X); X.update(extra_b.X); X.update(extra_c.X)
ST = open(os.path.join(HERE, 'static_checks_output.txt'), encoding='utf-8').read(); RU = open(os.path.join(HERE, 'random_use_output.txt'), encoding='utf-8').read()
WHY = ('Roger, on 29 December 2026, of TippettLab\'s chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--\'Press Left '
       'or Right\' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".')
WHAT = ('Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it '
        '(the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type.')


def put(path, text):
    p = os.path.join(REPO, path); old = open(p, encoding='utf-8').read() if os.path.exists(p) else None
    if old != text and not DRY: open(p, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


def cell(s): return ('`' + s.strip().replace('`', "'").replace('|', '…') + '`') if s.strip() else '(new)'


def checks(name, stem, was):
    m = re.search(r'^%s .*\n.*\n    the same findings in both: (\w+)' % re.escape(stem), ST, re.M); assert m and m[1] == 'yes', (name, 'static checks')
    o = ['- `%s`: %d checks, 0 failed.' % (t, n) for t, n in sorted(C['tests'].items()) if re.fullmatch(r'test_%s\.py' % re.escape(name.replace('_Claude', '')), os.path.basename(t)) or os.path.basename(t) == 'test_%s.py' % name]
    o += ['- Every saved test: %d tests, %s checks, 0 failed (`verify/round148/all_tests_output.txt`).' % (C['suite_tests'], format(C['suite_checks'], ',')),
          '- `verify/round148/build.py` measured every new line in the calculator\'s letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.',
          '- `tools/clear_words_v1.py` finds no instruction in the old short form.',
          '- The gate, the case scan and the screen-text check give this file what they gave %s (`verify/round148/static_checks_output.txt`).' % was]
    r = re.search(r'^%s\.txt  \(new\)\n(?:.*\n)*?\s*-> (the same, line for line|DIFFERENT)' % re.escape(stem), RU, re.M); assert r, (name, 'random use')
    if r[1].startswith('the same'): o.append('- Random use, 20 sessions of 120 keys and taps: this file and %s end every session the same way (`verify/round148/random_use_output.txt`).' % was)
    else: o.append('- Random use, 20 sessions of 120 keys and taps: `verify/round148/random_use_output.txt` has both ends and `verify/round148/README.md` the reason why they differ.')
    assert V[name]['check'] == 'No errors in the program', name
    o.append('- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and %s were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.' % V[name]['seen'])
    return o


made = []
for name, b in sorted(B.items()):
    stem = os.path.basename(b['file'])[:-4]; lines = T[name]; note = X.get(name + ':note', '').strip()
    if name in first.F or name in ('BurrLab', 'ResampLab', 'GaltonBoard', 'Sudoku', 'CentralLimit'): note = (note + ' The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag.').strip()
    if name.endswith('_Claude'):
        v = b['version']; was = 'version %s.%02d' % (v[0], int(v[2:]) - 1); p = b['file'][:-4] + '_notes.txt'; t = open(os.path.join(REPO, p), encoding='utf-8').read()
        head = '%s notes (version %s, December 29, 2026)' % (name, v); L = t.split('\n'); assert re.match(re.escape(name) + r' notes \(version ', L[0]), (name, L[0])
        if L[0] == head: continue
        o = ['', 'New in version %s (round 148)' % v] + textwrap.wrap('Clear instructions on every screen. ' + WHAT + ' No calculation and no key was changed.' + (' ' + note if note else ''), 78)
        for a, c in lines[:6]:
            if a.strip() and ' | ' not in a and ' | ' not in c: o += textwrap.wrap('"%s" is now "%s"' % (a.strip(), c.strip()), 76, initial_indent='- ', subsequent_indent='  ')
        o += textwrap.wrap('verify/round148/lines.json in the repository lists every changed line. Checked on the Virtual Calculator on December 29, 2026 ("No errors in the program"). Not tried on a G1 or a G2.', 78)
        if put(p, '\n'.join([head] + o + L[1:])): made.append(p)
        continue
    was = os.path.basename(b['old'])[:-4]; k = int(was[-2:])
    rows = ['| What the screen said | What it says now |', '|---|---|'] + ['| %s | %s |' % (cell(a), cell(c)) for a, c in lines]
    text = '''# %s: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver%02d still holds, except where a line here says otherwise.

## Why

%s

## What changed

%s The %d texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts).%s No calculation and no key was changed.

%s

## Checks

%s
''' % (stem, k, WHY, WHAT, len(lines), (' ' + note) if note else '', '\n'.join(rows), '\n'.join(checks(name, stem, 'beta ver%02d' % k)))
    d = os.path.dirname(b['file']); folder = {'extras/games': 'extras/games', 'extras/sudoku': 'extras/sudoku', 'extras/retro': 'extras/retro'}.get(d, 'docs/changes')
    if put('%s/%s_CHANGES.md' % (folder, stem), text): made.append(stem)
print(len(made), 'would be written' if DRY else 'written', 'of', len(B))
