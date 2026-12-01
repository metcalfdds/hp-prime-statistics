#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_idseed.py -- round 43 (1 Dec 2026): writes two diagnostics for IDLab's tour on the Virtual Calculator, which put LRs
into D1 of the Statistics 1Var app: diagnostics/IdSeedA_beta1.txt (four LRs, one of them below 1) and
diagnostics/IdSeedZ_beta1.txt (ten LRs of 1E20, the top of IDLab's range, whose product is 1E200).
Run from the repository's root:   python3 verify/round43/make_idseed.py
"""
import io
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SEEDS = [('IdSeedA', '{2, 15, 0.5, 1000}', 'four LRs, one of them below 1', 'IdSeedA: D1 holds 4 LRs: 2, 15, 0.5 and 1,000'),
         ('IdSeedZ', '{' + ', '.join(['1E20'] * 10) + '}', 'ten LRs of 1E20, the top of IDLab\'s range',
          'IdSeedZ: D1 holds 10 LRs of 1E20')]
for name, lst, what, ret in SEEDS:
    src = '\n'.join([
        '#pragma mode( separator(.,;) integer(h32) )',
        '',
        '// %s beta1 -- round 43 (1 Dec 2026): a diagnostic, not one of the' % name,
        '//   Statisticles.  It puts %s' % what,
        '//   into D1 of the Statistics 1Var app for IDLab\'s tour on the Virtual',
        '//   Calculator.  Written by verify/round43/make_idseed.py; do not edit',
        '//   by hand.  Run it once from the Program Catalog, then IDLab.',
        '',
        'EXPORT %s()' % name,
        'BEGIN',
        '  D1 := %s;' % lst,
        '  RETURN "%s";' % ret,
        'END;',
        ''])
    io.open(os.path.join(ROOT, 'diagnostics', '%s_beta1.txt' % name), 'w', encoding='utf-8', newline='\n').write(src)
    print('diagnostics/%s_beta1.txt' % name)
