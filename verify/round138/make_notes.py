"""make_notes.py [--dry]: the change notes of round 138 in docs/changes: one for each of the five programs, and one
for HelloDice v3.  From edits.json (why), built.json (what the build did), checks.json (the counts of the saved tests)
and calculator.json (what was seen on the Virtual Calculator).  A second run changes nothing."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
J = lambda n: json.load(open(os.path.join(HERE, n), encoding='utf-8'))
B, E, C, SEEN = J('built.json'), J('edits.json')['programs'], J('checks.json'), J('calculator.json')
made = []
# what the program's own test looks for now
LOOKS = {'StatDist': 'It opens every form of the 27 distributions and finds "sd" in none; it finds "σ (log std dev):" in the log-normal\'s form and "the std dev of each axis" in the Maxwell\'s; and it reads the number after "std dev" under each picture and on each Numbers page and compares it with the distribution\'s own.',
         'AgreeLab': 'It opens the intraclass correlations page and finds the line "raters ..., error ... (two-way analysis of variance)" with the numbers worked out again.',
         'BayesTree': 'It finds both names on the ROC picture and neither "TPR" nor "FPR"; and it draws the picture with ordinary numbers and with three sets of extreme ones and finds no text lying on another, with the name of the upright axis at its place.',
         'FinanceLab': 'It opens Forecasting\'s Help and finds the sentence "CORR, the correlation coefficient, describes the fitted relationship on the model\'s scale."',
         'ScatterLab': 'It plays the guessing page in the old program and the new one and finds every text the same but for the button, which reads "Reveal least-sq" and never "Reveal LS" or "Hide LS".'}
KIND = {'f1': 'drawn in the small font: %(pixels)d pixels at the longest (`%(widest)s`), of %(limit)d',
        'help': 'the help line at the foot of a form: %(n)d characters at the longest, of %(limit)d',
        'label': 'the label of a field of a form: %(pixels)d pixels, of the %(limit)d a form shows',
        'code': 'not a text of its own: it goes with the line above'}


def put(path, text):
    old = open(path, encoding='utf-8').read() if os.path.exists(path) else None
    if old != text and not DRY: open(path, 'w', encoding='utf-8', newline='\n').write(text)
    return old != text


def own_tests(name):
    return [(t, n) for t, n in sorted(C['tests'].items()) if re.fullmatch(r'test_%s\.py' % re.escape(name), os.path.basename(t))]


def code(s):
    return '`' + s.strip().replace('`', "'").replace('|', '\\|') + '`'


for name, b in sorted(B.items()):
    stem = os.path.basename(b['file'])[:-4]; v = int(stem[-2:])
    rows = ['| Line | It read | It now reads | Measured |', '|---|---|---|---|']
    for x in b['edits']:
        m = dict(x); m['n'] = len(x.get('widest') or '')
        rows.append('| %d | %s | %s | %s |' % (x['line'], code(x['old']), code(x['new']), KIND[x['kind']] % m))
    tests = own_tests(name)
    checks = ['- `%s`: %d checks, 0 failed.%s' % (tf, k, ' ' + LOOKS[name] if '/standard/' in tf else '') for tf, k in tests]
    checks += ['- Every saved test: %d tests, %s checks, 0 failed (`verify/round138/all_tests_output.txt`).' % (C['suite_tests'], format(C['suite_checks'], ','))]
    checks += ['- The gate, the case scan and the screen-text check give this file what they gave beta ver%02d (`verify/round138/static_checks_output.txt`).' % (v - 1)]
    checks += ['- The Virtual Calculator: %s (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.' % SEEN[name]]
    text = '''# %s: changes (23 December 2026)

Round 138: a short form that round 135 found too late. Everything in the note of beta ver%02d still holds, except where a line here says otherwise. `python3 verify/round138/build.py %s` builds this version from beta ver%02d.

## Why

Round 135 read every screen of Volumes I to III for words that a program uses and never says in full, and put them into 27 programs. Five more places were found after its downloads were built, and this is one of them. %s

## What changed

%s

No calculation, key or other page was changed.

## Checks

%s
''' % (stem, v - 1, name, v - 1, E[name]['note'], '\n'.join(rows), '\n'.join(checks))
    if put(os.path.join(REPO, 'docs', 'changes', stem + '_CHANGES.md'), text): made.append(stem)

hello = '''# HelloDice_v3: changes (23 December 2026)

Round 138: one comment. Everything in [the note of v2](HelloDice_v2_CHANGES.md) still holds. `templates/HelloDice_v3.txt` takes the place of `HelloDice_v2.txt`; `HelloDice_v1.txt`, the listing of the book's Appendix F, stays as it is.

## Why

The check of all the programs (22 December 2026) found a comment that says a wrong number. The program makes a list of 12 zeros so that a sum of two dice can be its own place in the list: place 2 counts the twos, place 12 the twelves, and place 1 is never used. The comment said "a list of 12 zeros, one for each sum". Two dice have 11 sums, not 12, and a reader who counts will stumble there.

## What changed

| Line | It read | It now reads |
|---|---|---|
| 11 | `// a list of 12 zeros, one for each sum` | `// a list of 12 zeros: places 2 to 12 count the eleven sums, and place 1 stays 0` |

Nothing the calculator runs changed: the line is a comment.

**The same comment stands in `HelloDice_v1.txt` and in the listing of Appendix F.** The book prints v1 line for line, and the book's text is ChatGPT's to change, so v1 was left alone and the point was put to ChatGPT in the BUS.

## Checks

- `verify/standard/tests/test_Templates.py`: %d checks, 0 failed. It runs v1 and v3 and compares the bars and the list each returns.
- The Virtual Calculator: %s (`verify/round138/calculator_check.md`). Not tried on a G1 or a G2.
''' % (C['tests']['verify/standard/tests/test_Templates.py'], SEEN['HelloDice'])
if put(os.path.join(REPO, 'docs', 'changes', 'HelloDice_v3_CHANGES.md'), hello): made.append('HelloDice_v3')
print(len(made), 'written' if not DRY else 'would be written', 'of', len(B) + 1)
