#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_mlseed.py -- round 42 (1 Dec 2026): writes two diagnostics (not Statisticles) that put studies into the
Statistics lists, so that MetaLab's "My counts (D1 to D4)", "My means (D1 to D6)" and "My effects (D1, D2)" read lists
on the Virtual Calculator, where the PC harness's lists are only Python's:

  diagnostics/MlSeedC_beta1.txt puts four tables of counts into D1 to D4 (the first with no events in either group,
    the last with a 0, so that 0.5 is added) and empties D5 and D6, so that "My means" is refused;
  diagnostics/MlSeedM_beta1.txt puts three studies of means into D1 to D6.

Each value has few digits, so the Prime holds it exactly.  Run one from the Program Catalog, then MetaLab.

It also writes diagnostics/MlGlyph_beta1.txt, which returns TEXTOUT_P's own width of tau, CHAR(964), in fonts 1, 2 and 3
(MetaLab draws it in "tau-squared"; round 11's GlyphProbe did not draw it), beside chi, CHAR(967), which GlyphProbe
measured, as a control.

    python3 verify/round42/make_mlseed.py
"""
import io, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
COUNTS = {'D1': ['0', '3', '10', '0'], 'D2': ['20', '30', '40', '25'], 'D3': ['0', '7', '12', '5'], 'D4': ['22', '30', '41', '25']}
MEANS = {'D1': ['20', '35', '12'], 'D2': ['5.1', '4.8', '6'], 'D3': ['1.2', '1.5', '0.9'], 'D4': ['22', '30', '14'],
         'D5': ['4.6', '4.9', '5.1'], 'D6': ['1.1', '1.4', '1']}
HEAD = """#pragma mode( separator(.,;) integer(h32) )

// %s beta1 -- round 42 (1 Dec 2026): a diagnostic, not one of the
//   Statisticles.  It puts %s into the
//   Statistics lists for MetaLab's tour on the Virtual Calculator.
//   Written by verify/round42/make_mlseed.py; do not edit by hand.
//   Run it once from the Program Catalog, then MetaLab.

EXPORT %s()
BEGIN
%s
  RETURN "%s: %s";
END;
"""


def src(name, what, lists, extra, ret):
    body = '\n'.join('  %s := {%s};' % (k, ', '.join(v)) for k, v in lists.items()) + extra
    return HEAD % (name, what, name, body, name, ret)


GLYPH = """#pragma mode( separator(.,;) integer(h32) )

// MlGlyph beta1 -- round 42 (1 Dec 2026): a diagnostic, not one of the
//   Statisticles.  It measures TEXTOUT_P's own width of tau, CHAR(964),
//   which MetaLab draws and round 11's GlyphProbe did not, in fonts 1, 2
//   and 3, beside chi, CHAR(967), which GlyphProbe measured (5, 6, 7).
//   Written by verify/round42/make_mlseed.py; do not edit by hand.

EXPORT MlGlyph()
BEGIN
  LOCAL mgA, mgB, mgC, mgD, mgE, mgF;
  DIMGROB_P(G1, 320, 40, #FFFFFFh);
  mgA := TEXTOUT_P(CHAR(964), G1, 0, 0, 1, #000000h);
  mgB := TEXTOUT_P(CHAR(964), G1, 0, 0, 2, #000000h);
  mgC := TEXTOUT_P(CHAR(964), G1, 0, 0, 3, #000000h);
  mgD := TEXTOUT_P(CHAR(967), G1, 0, 0, 1, #000000h);
  mgE := TEXTOUT_P(CHAR(967), G1, 0, 0, 2, #000000h);
  mgF := TEXTOUT_P(CHAR(967), G1, 0, 0, 3, #000000h);
  RETURN "MlGlyph: tau " + STRING(mgA, 2, 0) + " " + STRING(mgB, 2, 0) + " " + STRING(mgC, 2, 0) + "; chi " + STRING(mgD, 2, 0) + " " + STRING(mgE, 2, 0) + " " + STRING(mgF, 2, 0);
END;
"""

SEEDS = {
    'MlSeedC': src('MlSeedC', 'four tables of counts (D1 to D4)', COUNTS, '\n  D5 := {};\n  D6 := {};', 'D1 to D4 hold 4 tables; D5, D6 are empty'),
    'MlSeedM': src('MlSeedM', 'three studies of means (D1 to D6)', MEANS, '', 'D1 to D6 hold 3 studies of means'),
}

if __name__ == '__main__':
    SEEDS['MlGlyph'] = GLYPH
    for name, text in SEEDS.items():
        p = os.path.join(ROOT, 'diagnostics', name + '_beta1.txt')
        io.open(p, 'w', encoding='utf-8', newline='\n').write(text)
        print('wrote %s' % os.path.relpath(p, ROOT))
