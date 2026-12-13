#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mend_showcase.py -- round 81 (13 Dec 2026): three showcase programs' verify scripts read NetworkLab's file by its name.

FieldLab's helpers for numbers, waits and pages are NetworkLab's, with FieldLab's prefix, and the verify scripts of
FieldLab, TrussLab and MandelLab compare them with NetworkLab's routines, which they read from
programs/NetworkLab_beta_ver01.txt.  Round 81 made NetworkLab beta ver02 (words on its screens, and no code), so the
three scripts stopped with "No such file".  This script makes each of them read NetworkLab's file under whatever label
it has (the newest file of programs/ whose name begins "NetworkLab_beta_ver"), so that the next version of NetworkLab
does not stop them again.  Nothing else in the three scripts changes.

    python3 verify/round81/mend_showcase.py
"""
import io, os, sys
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
OLD = "nksrc = io.open(os.path.join('programs', 'NetworkLab_beta_ver01.txt'), encoding='utf-8').read()\n"
NEW = ("# NetworkLab under whatever label it has now (round 81 made it beta ver02, with new words and the same code)\n"
       "nksrc = io.open(sorted(glob.glob(os.path.join('programs', 'NetworkLab_beta_ver*.txt')))[-1], encoding='utf-8').read()\n")
for name in ('FieldLab_beta_ver01', 'TrussLab_beta_ver01', 'MandelLab_beta_ver01'):
    p = os.path.join('verify', 'verify_%s.py' % name)
    s = io.open(p, encoding='utf-8', newline='').read()
    if s.count(OLD) != 1:
        sys.exit('%s: the old line stands %d times' % (p, s.count(OLD)))
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace(OLD, NEW))
    print('mended', p)
