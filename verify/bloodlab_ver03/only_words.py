#!/usr/bin/env python3
"""only_words.py -- does BloodLab beta ver03 differ from beta ver02, and from beta ver01, in its words only?
Each text between quotes and each comment is taken out of all three files, and the lines that are left must be the same.  Where a text was joined
to another one with "+", the join goes too.  The Help pages are left out, because their number of lines follows the words; the routine that
turns them stays in."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OLD = [os.path.join(REPO, 'verify', 'bloodlab_ver0%d' % n, 'BloodLab_beta_ver0%d.txt' % n) for n in (1, 2)]
NEW = next(p for p in (os.path.join(REPO, d, 'BloodLab_beta_ver03.txt') for d in ('candidates', 'programs', 'verify/bloodlab_ver03')) if os.path.exists(p))


def bones(p):
    out = []
    for l in io.open(p, encoding='utf-8'):
        l = re.sub(r'"[^"]*"', '""', l.rstrip('\n')).split('//')[0].rstrip()
        l = re.sub(r'\b(wbDg|wbMn|wbPm|wbTi)\b', '""', l)              # the signs that the calculator's CHAR makes: degree, minus, plus-minus, times
        while True:
            n = re.sub(r'""\s*\+\s*""', '""', l)
            n = re.sub(r'""\s*\+\s*', '', n) if '""' in n else n
            n = re.sub(r'\s*\+\s*""', '', n)
            if n == l: break
            l = n
        if l.strip(): out.append(l)
    i = next(k for k, x in enumerate(out) if x.startswith('wbHlpPg(') and k > 200); j = next(k for k, x in enumerate(out) if x.startswith('wbHelp(') and k > i)
    return out[:i] + out[j:]


b, wrong = bones(NEW), 0
for old in OLD:
    a = bones(old); bad = [(x, y) for x, y in zip(a, b) if x != y]; n = len(bad) + abs(len(a) - len(b)); wrong += n
    print('%d lines of code in %s, %d in %s; %d differ' % (len(a), os.path.basename(old), len(b), os.path.basename(NEW), n))
    for x, y in bad[:10]: print(' ', x.strip()[:150], '\n ', y.strip()[:150])
sys.exit(wrong > 0)
