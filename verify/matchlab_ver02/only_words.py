#!/usr/bin/env python3
"""only_words.py -- does MatchLab beta ver02 differ from beta ver01 in its words only?
Each text between quotes and each comment is taken out of both files, and the lines that are left must be the same.  Where a text was joined
to another one with "+", the join goes too.  Left out are the lines of the Help pages and of the quiz's quotes, because their number follows
the words.  One line of code is meant to differ: it writes "1 other match" where it would have written "1 other matches"."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OLD = os.path.join(REPO, 'verify', 'matchlab_ver01', 'MatchLab_beta_ver01.txt')
NEW = next(p for p in (os.path.join(REPO, d, 'MatchLab_beta_ver02.txt') for d in ('candidates', 'programs', 'verify/matchlab_ver02')) if os.path.exists(p))
MEANT = [('wdS := mkFx(1 + mkM) + mkFx(mkM) + mkF(mkN, 0);', 'wdS := mkFx(1 + mkM) + mkOth() + mkF(mkN, 0);')]


def bones(p):
    out = []
    for l in io.open(p, encoding='utf-8'):
        l = re.sub(r'"[^"]*"', '""', l.rstrip('\n')).split('//')[0].rstrip()
        l = re.sub(r'\b(mkMn|mkTi|mkDv|mkQu)\b', '""', l)              # the signs that the calculator's CHAR makes: minus, times, divided by, quotes
        while True:
            n = re.sub(r'""\s*\+\s*""', '""', l)
            n = re.sub(r'""\s*\+\s*', '', n) if '""' in n else n
            n = re.sub(r'\s*\+\s*""', '', n)
            if n == l: break
            l = n
        if l.strip() and not re.match(r'  mkQT := CONCAT\(', l): out.append(l)
    i = next(k for k, x in enumerate(out) if x.startswith('mkHlpPg(')); j = next(k for k, x in enumerate(out) if x.startswith('mkHelp('))
    return out[:i] + out[j:]


a, b = bones(OLD), bones(NEW)
bad = [(x, y) for x, y in zip(a, b) if x != y]; other = [q for q in bad if (q[0].strip(), q[1].strip()) not in MEANT]
print('%d lines of code in %s, %d in %s; %d differ, %d of them not meant to' % (len(a), os.path.basename(OLD), len(b), os.path.basename(NEW), len(bad), len(other)))
for x, y in bad: print(' ', x.strip()[:150], '\n ', y.strip()[:150])
sys.exit(bool(other) or len(a) != len(b) or len(bad) != len(MEANT))
