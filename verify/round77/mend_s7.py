#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mend_s7.py -- round 77 (9 Dec 2026): check S7 of the four showcase programs' verify scripts.

S7 said that none of a program's names "is spelled like any word of the other programs", and it read the other
programs' comments too.  SpatterLab's header credits FieldLab's helpers, so FieldLab's S7 has failed since round 74,
and ChaosLab's header names SpatterLab.  A credit in a comment is no clash of names: only code can clash.  This script
makes each S7 read the other programs' code, with their comments left out, and makes its sentence say so.

    python3 verify/round77/mend_s7.py
"""
import io, os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
OLD = "    for w_ in set(re.findall(r'\\b[A-Za-z_][A-Za-z0-9_]*\\b', io.open(p_, encoding='utf-8', errors='ignore').read())):\n"
NEW = ("    # the other program's code, without its comments: a credit that names this program is no clash (round 77)\n"
       "    oc_ = '\\n'.join(l_.split('//')[0] for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\\n'))\n"
       "    for w_ in set(re.findall(r'\\b[A-Za-z_][A-Za-z0-9_]*\\b', oc_)):\n")
for name in ('FieldLab_beta_ver01', 'TrussLab_beta_ver01', 'MandelLab_beta_ver01', 'SpatterLab_beta_ver02'):
    p = os.path.join('verify', 'verify_%s.py' % name)
    s = io.open(p, encoding='utf-8', newline='').read()
    for a, b in ((OLD, NEW), ("is spelled, ignoring case, like any word of the '\n", "is spelled, ignoring case, like any word of the code of the '\n")):
        if s.count(a) != 1: sys.exit('%s: the old text stands %d times: %r' % (p, s.count(a), a[:60]))
        s = s.replace(a, b)
    for a, b in (("'other %d programs and the extras' % (", "'other %d programs and the extras (their comments left out)' % ("),
                 ("'other %d programs' % (len(heads), len(fvars), len(others))", "'other %d programs (their comments left out)' % (len(heads), len(fvars), len(others))")):
        if s.count(a) == 1: s = s.replace(a, b); break
    else:
        sys.exit('%s: the end of the sentence was not found' % p)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
    print('mended', p)
