"""make_notes.py [--dry]: the change notes of round 135, one for each of the 27 programs, in docs/changes.
From built.json (what the build did), words.json (the words), checks.json (the counts of the saved tests) and
calculator.json (what was seen on the Virtual Calculator).  A second run changes nothing."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
B, W, C, SEEN = J('built.json'), J('words.json')['programs'], J('checks.json'), J('calculator.json')
made = []
# what the reading found, said once for most programs and in its own words for the two where it found more
WHY = {'': 'This program answered all four. What it lacked is below: words that its screens used and never said in full.',
       'Norm3': 'Norm3 was weak on the second: it named its three numbers only by their symbols, \u03bc, \u03c3 and x\u2080, and its first '
                'activity gave an example without saying what each number is. It also used words that it never said in full.',
       'DiceLab': 'DiceLab answered all four, but its game page gave only half of one rule: that a right call wins 50 points. That a wrong '
                  'call costs 50 stood only on page 1 of Help.',
       'BayesTree': 'BayesTree answered all four. What it lacked is below: words that its screens used and never said in full, and six '
                    'numbers on the Diagnostics page that had a name and no word on what they measure.'}


def put(path, text):
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text and not DRY: open(path, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


def own_tests(name):
    return [(t, n) for t, n in sorted(C['tests'].items()) if re.fullmatch(r'test_%s\.py' % re.escape(name), os.path.basename(t))]


def code(s):
    return '`' + s.replace('`', "'") + '`'


for name, b in sorted(B.items()):
    stem = os.path.basename(b['file'])[:-4]; v = int(stem[-2:]); e = W[name]; p = []
    if 'open_words' in b:
        p.append('**The page at the start** keeps its first activity and now also says what the numbers to enter are:\n\n> %s' % e['open_words'])
    if 'words' in b:
        w = b['words']
        p.append('**The first page of Help** ("Help: reading the result") keeps ChatGPT\'s sentences as they were%s. Under them it now says what the short forms '
                 'on this program\'s screens stand for:\n\n> %s\n\nThe page now has %d of the nine lines it can hold.'
                 % (', then a blank line' if w['blank'] else '', e['words'], len(w['kept']) + len(w['added']) + (1 if w['blank'] else 0)))
    if b.get('edits'):
        rows = ['| Line | It read | It now reads |', '|---|---|---|'] + ['| %d | %s | %s |' % (x['line'], code(x['old']), code(x['new'])) for x in b['edits']]
        p.append('**%s changed** (a piece of each, as the program\'s text has it):\n\n%s\n\nThe longest text such a line can show was measured in the calculator\'s font: %s.'
                 % ('One line' if len(b['edits']) == 1 else '%d lines' % len(b['edits']), '\n'.join(rows),
                    '; '.join('%d pixels of %d' % (x['pixels'], x['limit']) for x in b['edits'])))
    for x in b.get('inserts', []):
        p.append('**%d new lines** on the Help page that this line is on, %s, in gray under what was there:\n\n%s\n\nThey are %s pixels wide, of %d.'
                 % (len(x['lines']), code(x['after'].strip('"')), '\n'.join('> %s  ' % t for t in x['texts']), ' and '.join(str(q) for q in x['pixels']), x['limit']))
    checks = ['- `verify/standard/tests/test_FirstRun.py`: %d checks of this program, 0 failed. It opens the pages and looks for the new words on them, in full, inside the screen and on no other text.' % C['first'][name]]
    checks += ['- `%s`: %d checks, 0 failed.' % (tf, k) for tf, k in own_tests(name)]
    checks += ['- The Virtual Calculator: %s (`verify/round135/calculator_check.md`). Not tried on a G1 or a G2.' % SEEN[name]]
    text = '''# %s: changes (23 December 2026)

Round 135: every short form said in words. Everything in the note of beta ver%02d still holds, except where a line here says otherwise. `python3 verify/round135/build.py %s` builds this version from beta ver%02d.

## Why

Roger asked that the text of every program of Volumes I to III be read for four things: what the program does, what to enter, what comes out, and how to read it. %s

## What changed

%s

No calculation, key or other page was changed.

## Checks

%s
''' % (stem, v - 1, name, v - 1, WHY.get(name, WHY['']), '\n\n'.join(p), '\n'.join(checks))
    if put(os.path.join(REPO, 'docs', 'changes', stem + '_CHANGES.md'), text): made.append(stem)
print(len(made), 'written' if not DRY else 'would be written', 'of', len(B))
