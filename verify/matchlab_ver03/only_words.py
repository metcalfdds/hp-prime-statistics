#!/usr/bin/env python3
"""only_words.py -- does MatchLab beta ver03 differ from beta ver02 in its words only?
Each text between quotes and each comment is taken out of both files, and the lines that are left must be the same.  Where a text was joined
to another one with "+", the join goes too.  Left out are the lines of the Help pages, because their number follows the words.  Outside Help
the texts must be the same too, but for the version."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OLD = os.path.join(REPO, 'verify', 'matchlab_ver02', 'MatchLab_beta_ver02.txt')
NEW = next(p for p in (os.path.join(REPO, d, 'MatchLab_beta_ver03.txt') for d in ('candidates', 'programs', 'verify/matchlab_ver03')) if os.path.exists(p))



def bones(p, texts):
    """the lines of code without comments and Help, with every text kept or taken out"""
    out = []
    for l in io.open(p, encoding='utf-8'):
        l = re.sub(r'"[^"]*"', lambda m: m.group(0).replace('/', '\x01'), l.rstrip('\n')).split('//')[0].rstrip()
        if not texts: l = re.sub(r'"[^"]*"', '""', l)
        if l.strip(): out.append(l.replace('\x01', '/'))
    i = next(k for k, x in enumerate(out) if x.startswith('mkHlpPg(')); j = next(k for k, x in enumerate(out) if x.startswith('mkHelp('))
    return out[:i] + out[j:]


a, b = bones(OLD, 0), bones(NEW, 0); ta, tb = bones(OLD, 1), bones(NEW, 1)
bad = [(x, y) for x, y in zip(a, b) if x != y]; words = [(x, y) for x, y in zip(ta, tb) if x != y]
print('%d lines of code in %s, %d in %s; %d differ' % (len(a), os.path.basename(OLD), len(b), os.path.basename(NEW), len(bad)))
print('outside Help, %d of them have another text' % len(words))
for x, y in bad + words: print(' ', x.strip()[:150], '\n ', y.strip()[:150])
sys.exit(bool(bad) or len(a) != len(b) or [(x.replace('beta ver02', 'beta ver03'), y) for x, y in words] != [(y, y) for _, y in words] or len(words) != 1)
