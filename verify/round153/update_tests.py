#!/usr/bin/env python3
"""update_tests.py: the saved test of CICatcher after round 153.  Each change is an exact replacement that must stand once:
  1. the file name and the version on the first screen (built.json has the old and the new);
  2. the words that the test expects on the screens: the first line ("hits: 47 of 50"), the line under the chart
     ("Batting average: ..."), the line of a sample that was tapped ("a hit"), four lines of Help, and the line that
     comes back to Home ("lines were hits").
No check of a number is touched, and no check is taken out.  A second run changes nothing."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
b = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))['CICatcher']
F = 'verify/standard/tests/test_CICatcher.py'
E = [(b['old'], b['file']),
     ("'beta ver09' in T and", "'beta ver10' in T and"),
     ("w = [('' if tol else 'caught ') + '%d of %d' % (hit, vis)", "w = [('' if tol else 'hits: ') + '%d of %d' % (hit, vis)"),
     ("w = ('Promise: about %s lines %s; Wald often catches fewer.' if ty == 3 else 'Promise: about %s lines %s, on average over p.' if ty == 4 else 'Promise: %s lines %s, or more (Exact).' if ty == 5 else 'Promise: in the long run about %s lines %s (blue).') % ('%d of 100' % (G['CQL'] // 10) if G['CQL'] % 10 == 0 else '%d of 1,000' % G['CQL'], 'hold %d %%' % round(100 * tol) if tol else 'catch ' + ('\\u03bc' if ty <= 2 else 'p')); e += [] if w in T else [w]",
      "nd = ('%d' % (G['CQL'] // 10), ' in 100') if G['CQL'] % 10 == 0 else ('%d' % G['CQL'], ' in 1,000'); w = 'Batting average: about %s hits%s. A hit holds %d %% or more.' % (nd + (round(100 * tol),)) if tol else ('Target batting average: %s hits%s, but Wald often falls short.' if ty == 3 else 'Batting average: about %s hits%s, averaged over every p.' if ty == 4 else 'Batting average: at least %s hits (blue)%s, whatever p is.' if ty == 5 else 'Batting average: in the long run, about %s hits (blue)%s.') % nd; e += [] if w in T else [w]"),
     ("elif ok != (q[8] == 'caught') or", "elif ok != (q[8] == 'a hit') or"),
     ("C.ok('z with s at n = 10 catches 91.8 %', 'would catch only 91.8 %' in H[1]", "C.ok('z with s at n = 10 captures 91.8 %', 'would capture only 91.8 %' in H[1]"),
     ("'80 % or 90 % it still catches 95.7 %'", "'80 % or 90 % it still captures 95.7 %'"),
     ("'%d %%: the \\'all\\' rate' % round(100 * t)", "'whose line holds its %d %%. The \\'all\\' rate' % round(100 * t)"),
     ("r'CICatcher: \\d+ of 50 caught the truth \\([\\d.]+ %\\) at 95 %,", "r'CICatcher: \\d+ of 50 lines were hits \\([\\d.]+ %\\) at 95 %,"),
     ("for ty, w in ((3, 'Promise: about 95 of 100 lines catch p; Wald often catches fewer.'), (4, 'Promise: about 95 of 100 lines catch p, on average over p.'), (5, 'Promise: 95 of 100 lines catch p, or more (Exact).')):",
      "for ty, w in ((3, 'Target batting average: 95 hits in 100, but Wald often falls short.'), (4, 'Batting average: about 95 hits in 100, averaged over every p.'), (5, 'Batting average: at least 95 hits (blue) in 100, whatever p is.')):"),
     ("C.ok(TY[ty] + ': its own promise',", "C.ok(TY[ty] + ': its own batting average',")]
p = os.path.join(REPO, F); s = open(p, encoding='utf-8', newline='').read(); done = 0
for old, new in E:
    if new in s and old not in s: continue
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new); done += 1
open(p, 'w', encoding='utf-8', newline='').write(s); print('%s: %d of %d places changed' % (F, done, len(E)))
