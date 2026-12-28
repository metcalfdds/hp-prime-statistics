#!/usr/bin/env python3
"""message_check.py: round 141.  FinanceLab's message for a number of periods that cannot be found (the 12C's Error 5).

The round changed its words ("below the interest" was wrong when the payment equals the interest), and a message box
shows five lines and drops a sixth without a mark (tools/msgbox_fit_v1.py, round 28).  The first new wording, "no more
than the interest", took six lines with a rate written to six decimals; so this script
  1. reads the message from the program's text, as the line of code builds it;
  2. writes the rate as the program does (its own fyRate, called in the PC runner) for 26 rates from -99.999999 to
     1,000,000, short and long, and a tiny one that it writes with a power of ten;
  3. sets each message as the calculator's message box does (box_lines of msgbox_fit_v1) and counts the lines;
  4. does the same for the old wording and for the wording that was dropped, to show the difference.
Prints one line a rate; exit 1 if the new message takes more than five lines anywhere."""
import glob, importlib.util, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
sys.path[:0] = [R + 'verify/standard/tests', R + 'verify/round105/test', R + 'tools']
sp = importlib.util.spec_from_file_location('mf', R + 'tools/msgbox_fit_v1.py'); mf = importlib.util.module_from_spec(sp)
argv, sys.argv = sys.argv, ['msgbox_fit_v1.py']
try: sp.loader.exec_module(mf)
except SystemExit: pass
sys.argv = argv
from kit_lab import Lab
f = glob.glob(R + 'programs/FinanceLab_beta_ver*.txt')[0]; src = open(f, encoding='utf-8').read()
m = re.search(r'fyMsg\("(No number of periods works at )" \+ fyRate\(fyR\(2\)\) \+ "(% a period: [^"]*\(Error 5\)\.  Nothing was changed\.)"\);', src)
assert m, 'the message was not found in ' + os.path.basename(f)
NEW = 'the payment is not above the interest'
assert NEW in m[2], m[2]
L = Lab(f, None)
RATES = [1, 0.5, 8.5, 10, 100, 0.083333, 0.75, 12.345678, -99.999999, -0.000001, 0.00001234, 1.999999, 33.333333, 99.999999, 123.456789,
         999.999999, 1234.5, 9999.999999, 99999.999999, 999999.999999, 1000000, -50, -9.999999, 0.000001, 24.000001, 7]
bad = 0; most = {}
print(os.path.basename(f) + ': "' + m[1] + '<rate>' + m[2] + '"\n')
print('%-16s %-28s %-28s %s' % ('rate as written', 'new words: lines (pixels)', 'old words ("is below")', 'dropped ("is no more than")'))
for x in RATES:
    r = str(L.f('fyRate', x)); row = []
    for name, words in (('new', NEW), ('old', 'the payment is below the interest'), ('dropped', 'the payment is no more than the interest')):
        B = mf.box_lines(m[1] + r + m[2].replace(NEW, words)); most[name] = max(most.get(name, 0), len(B))
        row.append('%d (%s)' % (len(B), ' '.join('%d' % mf.px(b) for b in B)))
        if name == 'new' and (len(B) > 5 or max(mf.px(b) for b in B) > 225): bad += 1
    print('%-16s %-28s %-28s %s' % (r, *row))
print('\nmost lines: new words %d, old words %d, dropped words %d (a message box shows 5; a line of 225 pixels was seen whole)' % (most['new'], most['old'], most['dropped']))
print('%d rates; %d where the new message does not fit' % (len(RATES), bad))
sys.exit(1 if bad else 0)
