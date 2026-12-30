#!/usr/bin/env python3
"""update_tests.py [--dry]: the saved tests after round 148. Three kinds of change, and no check of a number is touched:
  1. the file name of each program (built.json has the old and the new);
  2. the version that a page shows, in that program's own test only;
  3. the words of a screen that a test looks for (lines.json: the old text and the new one), in that program's own test, and the lines that
     many programs share (rules.py) in the tests that run many programs.
What a script cannot change (a test that looks for part of a sentence) was changed by hand; README.md lists it. It prints every line it changes."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv; sys.path.insert(0, HERE)
import rules
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8')); T = json.load(open(os.path.join(HERE, 'lines.json'), encoding='utf-8'))
files = sorted(glob.glob(os.path.join(REPO, 'verify', 'standard', 'tests', '*.py')) + glob.glob(os.path.join(REPO, 'verify', 'round105', 'test', '*.py'))); n1 = n2 = n3 = 0
for f in files:
    s = o = open(f, encoding='utf-8', newline='').read(); base = os.path.basename(f)
    for n, b in B.items():
        x, y = os.path.basename(b['old'])[:-4], os.path.basename(b['file'])[:-4]
        if x != y and x in s: n1 += s.count(x); s = s.replace(x, y)
    m = re.match(r'test_(\w+?)\.py$', base); own = [n for n in B if m and n in (m[1], m[1] + '_Claude')]
    for n in own:
        if B[n]['version'].startswith('beta'): ol = 'beta ver%s' % re.search(r'_beta_ver(\d\d)', B[n]['old'])[1]; pat = r'(?<![_\w])' + ol + r'(?!\d)'
        else: v = B[n]['version']; ol = '%s.%02d' % (v[0], int(v[2:]) - 1); pat = r'(?<=version )' + re.escape(ol) + r'(?!\d)'
        s, k = re.subn(pat, B[n]['version'], s); n2 += k
        for a, c in sorted(T[n], key=lambda p: -len(p[0])):
            if len(a) < 12 or ' | ' in a or ' | ' in c or c == 'From ' + a: continue          # a range stands in refusals too, in the middle of a sentence
            for q in {a: lambda z: z, a.replace("'", "\\'"): lambda z: z.replace("'", "\\'")}.values():      # once when the text has no '
                L = s.split('\n'); w = c.replace("'", "\\'")                              # \' is a ' in either kind of quotation marks
                for i, l in enumerate(L):
                    if q(a) in l and w not in l and not re.match(r'\s*(print\(|#)', l): n3 += l.count(q(a)); L[i] = l.replace(q(a), w)
                s = '\n'.join(L)
    if s != o:
        for i, (p, q) in enumerate(zip(o.split('\n'), s.split('\n'))):
            if p != q:
                j = next((k for k in range(min(len(p), len(q))) if p[k] != q[k]), 0); print('%s:%d ...%s' % (base, i + 1, q[max(0, j - 30):j + 60]))
        if not DRY: open(f, 'w', encoding='utf-8', newline='').write(s)
print(n1, 'file names,', n2, 'versions,', n3, 'texts')
