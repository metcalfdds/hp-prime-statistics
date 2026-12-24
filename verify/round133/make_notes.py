"""make_notes.py [--dry]: the change notes of round 133, from the note at the top of each program, the wording file and
checks.json (the counts of the saved tests).  One note for each program whose file name carries a version: docs/changes
(the games: extras/games; Sudoku: extras/sudoku).  For the eleven Claude Math Labs it puts the new version at the top of
<Lab>_notes.txt.  A second run changes nothing."""
import json, os, re, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
B, W, C, R = J('built.json'), J('wording.json')['programs'], J('checks.json'), J('renamed.json')
BACK = {v: k for k, v in R.items()}; made = []; table = []


def put(path, text):
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text and not DRY: open(path, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


def own_tests(name):
    """the saved tests that carry the program's name, with their counts"""
    base = re.sub(r'(_v\d+|_template_v\d+)$', '', name); out = []
    for t, n in sorted(C['tests'].items()):
        if re.fullmatch(r'test_%s\.py' % re.escape(base), os.path.basename(t)): out.append((t, n))
    return out


def said(e):
    """the words on the two new pages, as (label, text)"""
    out = []
    if e.get('first') or e.get('opening'): out.append(('The first activity', e.get('first') or e['opening']))
    if e.get('help'): out.append(('The new first page of Help', e['help']))
    if e.get('result'): out.append(('The page after the first result', e['result']))
    return out


for name, b in sorted(B.items()):
    f = b['file']; stem = os.path.basename(f)[:-4]; d = os.path.dirname(f); e = W[name]
    src = open(os.path.join(REPO, f), encoding='utf-8').read()
    m = re.match(r'(.+)_beta_ver(\d+)$', stem)
    if m:
        n, v = m[1], int(m[2])
        h = re.search(r'^// beta ver%02d \(23 Dec 2026\): Round 133: ((?:.*\n)(?://   .*\n)*)' % v, src, re.M)
        if not h: sys.exit('no note of round 133 in ' + f)
        t = ' '.join(re.sub(r'^//', '', l).strip() for l in h[1].split('\n')).strip()
        t = re.sub(r"^THE FIRST SCREEN AND HELP IN CHATGPT'S WORDS\.\s*", '', re.sub(r'\s+', ' ', t))
        words = ''.join('\n%s: "%s"\n' % (k, x) for k, x in said(e)) if name not in ('FinanceLab', 'CentralLimit') else \
            '\nThe new lines are in `verify/round133/wording.json`, under %s.\n' % name
        checks = ['- `verify/standard/tests/test_FirstRun.py`: %d checks of this program, 0 failed. It runs the program with the new pages on.' % C['first'][name]]
        checks += ['- `%s`: %d checks, 0 failed.' % (tf, k) for tf, k in own_tests(n)]
        checks += ['- `verify/standard/tests/test_AllPrograms.py`: used at random with the new pages on; no stop, no form line past an edge, no two texts on each other.',
                   '- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.']
        q = os.path.join(REPO, {'extras/games': 'extras/games', 'extras/sudoku': 'extras/sudoku'}.get(d, 'docs/changes'), '%s_CHANGES.md' % stem)
        text = '''# %s: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. Everything in the note of beta ver%02d still holds, except where a line here says otherwise. `python3 verify/round133/build.py %s` builds this version from beta ver%02d.

## What changed

%s
%s
## Checks

%s
''' % (stem, v - 1, name, v - 1, t, words, '\n'.join(checks))
        if put(q, text): made.append(stem)
        table.append('| %s beta ver%02d | %s |' % (n, v, ', '.join(b['did'])))
    elif name.endswith('_Claude'):
        new = b['version']; q = os.path.join(REPO, d, name + '_notes.txt'); old = open(q, encoding='utf-8').read()
        if 'New in version %s (round 133)' % new in old: continue
        k = re.match(r'%s notes \(version ([\d.]+), [^)]*\)\n\n' % re.escape(name), old)
        if not k or '%.2f' % (float(k[1]) + 0.01) != new: sys.exit('the notes of %s begin otherwise: %r' % (name, old[:80]))
        wrap = lambda s, first='- ', rest='  ': textwrap.fill(s, 79, initial_indent=first, subsequent_indent=rest)
        sec = ['New in version %s (round 133)' % new, textwrap.fill("The first screen and Help in ChatGPT's words. No calculation was changed.", 79),
               wrap('The opening page gives a first activity where its explanation stood: "%s"' % (e.get('first') or e['opening'])),
               wrap('Help opens with a new page on how to read the result: "%s"' % e['help']),
               textwrap.fill('verify/round133/calculator_check.md in the repository says what was seen of this version on the Virtual Calculator. '
                             'Not tried on a G1 or a G2.', 79)]
        text = '%s notes (version %s, December 23, 2026)\n\n%s\n\n%s' % (name, new, '\n'.join(sec), old[k.end():])
        if put(q, text): made.append(name + '_notes')
print(len(made), 'written' if not DRY else 'would be written', '(%d programs with a version in the file name)' % len(table))
