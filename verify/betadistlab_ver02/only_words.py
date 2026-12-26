#!/usr/bin/env python3
"""only_words.py -- does BetaDistLab beta ver02 differ from beta ver01 in its words only?

Every comment is taken out of both files, and so is the opening page, whose lines moved to make room for the project's warning.  What is left must
be the same number of lines, and each pair of lines must be the same once its texts are taken out.  Where the new sentence puts the program's own
numbers in another order, or names one twice, the two lines must still show the same numbers and carry the same colors and places."""
import io, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
OLD = os.path.join(REPO, 'verify', 'round140', 'BetaDistLab_beta_ver01.txt')
NEW = next(p for p in (os.path.join(REPO, d, 'BetaDistLab_beta_ver02.txt') for d in ('candidates', 'programs', 'verify/betadistlab_ver02')) if os.path.exists(p))


def lines(p):
    out, skip = [], False
    for l in io.open(p, encoding='utf-8'):
        l = re.sub(r'"[^"]*"', '""', l.rstrip('\n')).split('//')[0].rstrip()
        if l == 'bdWelcome()': skip = True
        if l.strip() and not skip: out.append(l)
        if skip and l == 'END;': skip = False
    return out


def parts(l):
    """what a line has besides its texts: every name, call and number, each once; the four signs that the calculator cannot take as text are part of the texts"""
    l = re.sub(r'\bbd(Le|Ge|Mn|Ti)\b', '""', l); l = re.sub(r'""(\s*\+\s*"")*', ' ', l)
    call = r'[A-Za-z_]\w*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)'
    if re.match(r'\s*(bdMsg|bdSay|bdLn|bdRt|bdPgEnd|RETURN bdPgEnd|bdPage|bdBusy)\(', l): l = re.sub(r'^\s*(RETURN )?(\w+)\((.*)\);$', r'\2 \3', l)
    return sorted(set(re.sub(r'\s', '', x) for x in re.findall(call + r'|[A-Za-z_]\w*|\d+(?:\.\d+)?|:=|==|<>|[<>]', l)))


a, b = lines(OLD), lines(NEW); same = sum(x == y for x, y in zip(a, b)); bad = [(x, y) for x, y in zip(a, b) if x != y and parts(x) != parts(y)]
print('%d lines of code in ver01, %d in ver02; %d the same with their texts out, %d with the same numbers in another order, %d different' % (len(a), len(b), same, len(a) - same - len(bad), len(bad) + abs(len(a) - len(b))))
for x, y in bad[:12]: print(' ', x.strip()[:200], '\n ', y.strip()[:200], '\n  ', set(parts(x)) ^ set(parts(y)))
sys.exit(bool(bad) or len(a) != len(b))
