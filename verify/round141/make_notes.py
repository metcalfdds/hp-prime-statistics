#!/usr/bin/env python3
"""make_notes.py [--dry]: the 65 change notes of round 141 in docs/changes, one for each program.
From edits.json (what the first screen said and says), built.json (every drawn text that is new or changed, measured
in the calculator's letter widths), opening_check.json (where the line stands on the first screen, by the PC runner),
checks.json (the counts of the saved tests) and pictures.json (what the photographs of the Virtual Calculator show).
A second run changes nothing."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
B, E, C, PIC = J('built.json'), J('edits.json'), J('checks.json'), J('pictures.json')['programs']
O = {p['name']: p for p in J('opening_check.json')['programs']}
W = E['line']; E = E['programs']; made = []
SAID = sum(1 for e in E.values() if e['was']); WAYS = len({w for e in E.values() for w in e['was']})          # how the first screens said it before
ST = open(os.path.join(HERE, 'static_checks_output.txt'), encoding='utf-8').read()


def gate_line(stem, v):
    """What the static checks' output says of this file, in a sentence."""
    m = re.search(r'^%s .*\n.*\n    the same findings in both: (\w+)(.*)$' % re.escape(stem), ST, re.M)
    assert m and m[1] == 'yes', stem
    s = '- The gate, the case scan and the screen-text check give this file what they gave beta ver%02d' % (v - 1)
    if 'W3 on the approved line' in m[2]:
        s += ', but for the gate\'s rough guess of a line\'s width (the same number of pixels for every character), which names the approved line; measured in the calculator\'s letter widths the line is 300 pixels'
    return s + ' (`verify/round141/static_checks_output.txt`).'


HOW = {'replaced': 'A line of the first screen was replaced by the approved line.',
       'added': 'The first screen had no such line; it has one now.',
       'page': 'The page at the start ("try this first") shows the line in small red letters above its last line. The same page opened from Help does not show it.'}
CLOSE = {'SampleLab': 'Nothing else was changed.', 'FinanceLab': 'No calculation or key was changed.'}
HELP = {'FDAES': ' The page "About" in Help still has the older, longer notice.'}


def put(path, text):
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text and not DRY: open(path, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


def code(s):
    return '`' + s.strip().replace('`', "'").replace('|', '\\|') + '`'


for name, b in sorted(B.items()):
    stem = os.path.basename(b['file'])[:-4]; v = int(stem[-2:]); e = E[name]; o = O[name]; pic = PIC[name]
    assert not o['bad'] and not pic['faults'], name
    rows = ['| Text | Font | Starts at x | Pixels | Ends at | Its line of code allows |', '|---|---|---|---|---|---|']
    for t in b['texts']:
        rows.append('| %s | %d | %d | %d | %d | %s |' % (code(t['text']), t['font'], t['x'], t['pixels'], t['ends_at'], ('up to %d' % (t['x'] + t['room'])) if t['room'] else 'up to the edge, 320'))
    where = '; '.join('"%s" at (%d, %d) in font %d' % (l['text'], l['x'], l['y'], l['font']) for l in o['lines'])
    tests = [(t, n) for t, n in sorted(C['tests'].items()) if re.fullmatch(r'test_%s\.py' % re.escape(name), os.path.basename(t))]
    checks = ['- `verify/round141/opening_check.py` (the PC runner): the line is on the first screen in full, %s; nothing on the screen lies on another text or runs past the edge; a key leads on (`opening_check_output.txt`).' % where]
    checks += ['- `%s`: %d checks, 0 failed.' % t for t in tests]
    checks += ['- Every saved test: %d tests, %s checks, 0 failed (`verify/round141/all_tests_output.txt`).' % (C['suite_tests'], format(C['suite_checks'], ','))]
    checks += [gate_line(stem, v)]
    checks += ['- Random use, 60 sessions of 120 keys and taps: the new file and beta ver%02d end every session the same way (`verify/round141/random_use_output.txt`).' % (v - 1)]
    checks += ['- The Virtual Calculator, the program alone on a factory-clean calculator: Check says "%s"; the first screen was photographed, and the line on it is %s (`verify/round141/calculator_check.md`, `pictures.json`). Not tried on a G1 or a G2.' % (pic['check'], pic['seen'])]
    text = '''# %s: changes (25 December 2026)

Round 141: the same warning on every first screen. Everything in the note of beta ver%02d still holds, except where a line here says otherwise. `python3 verify/round141/build.py` builds this version from beta ver%02d; `verify/round141/edits.json` holds every changed line.

## Why

%d of the %d programs said on their first screens that they are teaching aids, in %d different wordings, and %d did not say it there (`verify/round141/first_screens_before.json`, `edits.json`). On 24 December 2026 ChatGPT, who writes the project's prose, posted in the project's work log that Roger approved one opening wording for all programs: "%s" Every program now shows these words on its first screen, and a caution that belongs to one program alone stays beside them.

## What changed

%s %s%s

Every text that is new or was changed, measured in the calculator's letter widths (the screen is 320 pixels wide):

%s

%s Help's pages were not changed.

## Checks

%s
''' % (stem, v - 1, v - 1, SAID, len(E), WAYS, len(E) - SAID, W, HOW[e['first_screen']], e['note'], HELP.get(name, ''), '\n'.join(rows), CLOSE.get(name, 'No calculation, key or other page was changed.'), '\n'.join(checks))
    if put(os.path.join(REPO, 'docs', 'changes', stem + '_CHANGES.md'), text): made.append(stem)
print(len(made), 'written' if not DRY else 'would be written', 'of', len(B))
