# -*- coding: utf-8 -*-
"""make_bjseed.py -- round 40 (30 Nov 2026): writes diagnostics/BjSeed_beta1.txt, a diagnostic (not one of the
Statisticles) that puts into D1 the values whose digits are hardest to read, so that BenfordLab's "My values in D1"
reads them on the Virtual Calculator: values next to a boundary of the first digit (200, 199.999999999, 999.999999999,
9.99999999999, 8.99999999999), the ends of the Prime's range (1E499, 9.99999999999E499, 1E-499), small and large
values, two zeros and a negative (which BenfordLab leaves out).  Every value has 12 significant digits or fewer, so the
Prime holds it exactly, and benford_ref.digits_dec reads its exact digits.  Run it once from the Program Catalog, then
BenfordLab, Menu, My values in D1.
    python3 verify/round40/make_bjseed.py
"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
VALUES = ['200', '0.3', '999.999999999', '9.99999999999', '0.00001', '0.0523', '7', '1E499', '9.99999999999E499', '1E-499',
          '123456789012', '199.999999999', '8.99999999999', '0.1', '1000', '30', '2.00000000001', '19.9999999999', '45000',
          '1927.48', '0', '-2.5', '0']
SRC = """#pragma mode( separator(.,;) integer(h32) )

// BjSeed beta1 -- round 40 (30 Nov 2026): a diagnostic, not one of the
//   Statisticles.  It puts into D1 the %d values of BenfordLab's tour on
//   the Virtual Calculator: values next to a boundary of a digit, the ends
//   of the Prime's range, two zeros and a negative.
//   Written by verify/round40/make_bjseed.py; do not edit by hand.
//   Run it once from the Program Catalog, then BenfordLab.

EXPORT BjSeed()
BEGIN
  D1 := {%s};
  RETURN "BjSeed: D1 holds %d values";
END;
""" % (len(VALUES), ', '.join(VALUES), len(VALUES))
if __name__ == '__main__':
    p = os.path.join(ROOT, 'diagnostics', 'BjSeed_beta1.txt')
    io.open(p, 'w', encoding='utf-8', newline='\n').write(SRC)
    print('wrote %s (%d values)' % (p, len(VALUES)))
