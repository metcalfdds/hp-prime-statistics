#!/usr/bin/env python3
"""make_notes.py [--dry]: the notes of round 150 for the 97 programs: docs/changes/<name>_CHANGES.md for the main set, the candidate, and the showcase
programs, the bonuses' own folders for theirs, and a new section at the head of each lab's _notes.txt.
From built.json and lines.json (every changed line: what the screen said and what it says), checks.json (the counts of the saved tests), and
calculator.json (what Check said on the Virtual Calculator). A second run changes nothing."""
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
B, T, C, V = J('built.json'), J('lines.json'), J('checks.json'), J('calculator.json')['programs']
ST = open(os.path.join(HERE, 'static_checks_output.txt'), encoding='utf-8').read(); RU = open(os.path.join(HERE, 'random_use_output.txt'), encoding='utf-8').read()
WHY = 'Roger, on 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".'
WHAT = 'In a list of three or more things, a comma now stands before the last "and" or "or" (the serial comma, which is also called the Oxford comma), as the *Publication Manual of the American Psychological Association* asks.'
X = {'EpiStats': 'One line of a Help page also has the word "and" in it now ("..., and Yule\'s Q and Y"), because the list had none before its last part.',
     'RankLab': 'One line of a Help page was broken one word earlier, so that it still fits.', 'CipherLab4_Claude': 'One line has one space in the place of two, so that it still fits.',
     'GaltonBoard': 'The warning on the first screen starts two pixels farther to the left, so that it still fits.', 'DisparityLab': 'The page Method, Limits, and Sources names the version, and it names this one.'}


def put(path, text):
    p = os.path.join(REPO, path); old = open(p, encoding='utf-8').read() if os.path.exists(p) else None
    if old != text and not DRY: open(p, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


def cell(s): return ('`' + s.strip().replace('`', "'").replace('|', '…') + '`') if s.strip() else '(new)'


def checks(name, stem, was):
    m = re.search(r'^%s .*\n.*\n    the same findings in both: (\w+)' % re.escape(stem), ST, re.M); assert m and m[1] == 'yes', (name, 'static checks')
    o = ['- `%s`: %d checks, 0 failed.' % (t, n) for t, n in sorted(C['tests'].items()) if os.path.basename(t) in ('test_%s.py' % name.replace('_Claude', ''), 'test_%s.py' % name)]
    o += ['- Every saved test: %d tests, %s checks, 0 failed (`verify/round150/all_tests_output.txt`).' % (C['suite_tests'], format(C['suite_checks'], ',')),
          '- `verify/round150/build.py` measured every changed line in the calculator\'s letter widths: each fits its place.',
          '- The gate, the case scan, and the screen-text check give this file what they gave %s (`verify/round150/static_checks_output.txt`).' % was]
    r = re.search(r'^%s\.txt  \(new\)\n(?:.*\n)*?\s*-> (the same, line for line|DIFFERENT)' % re.escape(stem), RU, re.M); assert r, (name, 'random use')
    if r[1].startswith('the same'): o.append('- Random use, 20 sessions of 120 keys and taps: this file and %s end every session the same way (`verify/round150/random_use_output.txt`).' % was)
    else: o.append('- Random use, 20 sessions of 120 keys and taps: `verify/round150/random_use_output.txt` has both ends, and `verify/round150/README.md` the reason why they differ.')
    assert V[name]['check'] == 'No errors in the program', name
    o.append('- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and %s was looked at (`verify/round150/calculator_check.md`). Not tried on a G1 or a G2.' % V[name]['seen'])
    return o


made = []
for name, b in sorted(B.items()):
    stem = os.path.basename(b['file'])[:-4]; lines = T[name]; note = X.get(name, '')
    if name.endswith('_Claude'):
        v = b['version']; p = b['file'][:-4] + '_notes.txt'; t = open(os.path.join(REPO, p), encoding='utf-8').read()
        head = '%s notes (version %s, December 30, 2026)' % (name, v); L = t.split('\n'); assert re.match(re.escape(name) + r' notes \(version ', L[0]), (name, L[0])
        if L[0] == head: continue
        o = ['', 'New in version %s (round 150)' % v] + textwrap.wrap(WHAT.replace('*', '') + ' No calculation and no key was changed.' + (' ' + note if note else ''), 78)
        for a, z in lines[:6]: o += textwrap.wrap('"%s" is now "%s"' % (a.strip(), z.strip()), 76, initial_indent='- ', subsequent_indent='  ')
        o += textwrap.wrap('verify/round150/lines.json in the repository lists every changed line. Checked on the Virtual Calculator on December 30, 2026 ("No errors in the program"). Not tried on a G1 or a G2.', 78)
        if put(p, '\n'.join([head] + o + L[1:])): made.append(p)
        continue
    k = int(stem[-2:]) - 1; s = '' if len(lines) == 1 else 's'
    text = '''# %s: changes (30 December 2026)

Round 150: the serial comma. Everything in the note of beta ver%02d still holds, except where a line here says otherwise.

## Why

%s

## What changed

%s The %d text%s below changed.%s No calculation and no key was changed.

%s

## Checks

%s
''' % (stem, k, WHY, WHAT, len(lines), s, (' ' + note) if note else '', '\n'.join(['| What the screen said | What it says now |', '|---|---|'] + ['| %s | %s |' % (cell(a), cell(z)) for a, z in lines]), '\n'.join(checks(name, stem, 'beta ver%02d' % k)))
    d = os.path.dirname(b['file']); folder = {'extras/games': 'extras/games', 'extras/sudoku': 'extras/sudoku', 'extras/retro': 'extras/retro'}.get(d, 'docs/changes')
    if put('%s/%s_CHANGES.md' % (folder, stem), text): made.append(stem)
print(len(made), 'would be written' if DRY else 'written', 'of', len(B))
