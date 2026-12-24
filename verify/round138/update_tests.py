#!/usr/bin/env python3
"""update_tests.py [--dry]: the saved tests after round 138.  Two kinds of change, and no check of a number is touched:
  1. the file name of each of the five programs (built.json has the old and the new);
  2. the version that a page shows ("beta ver09" becomes "beta ver10"), in that program's own tests only.
It prints every line it changes.  A second run changes nothing."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..')); DRY = '--dry' in sys.argv
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
files = sorted(glob.glob(os.path.join(REPO, 'verify', 'standard', 'tests', '*.py')) + glob.glob(os.path.join(REPO, 'verify', 'round105', 'test', '*.py')))
names = labels = 0
for f in files:
    s = open(f, encoding='utf-8', newline='').read(); L = s.split('\n'); base = os.path.basename(f)
    for i, l in enumerate(L):
        n = l
        for name, b in B.items():
            o = os.path.basename(b['old'])[:-4]; w = os.path.basename(b['file'])[:-4]
            if o in n: n = n.replace(o, w); names += 1
            if base == 'test_%s.py' % name:
                ol = 'beta ver' + o[-2:]; nl = b['version']
                k = len(re.findall(r'(?<![_\w])' + ol + r'(?!\d)', n))
                if k and not n.lstrip().startswith('#'): n = re.sub(r'(?<![_\w])' + ol + r'(?!\d)', nl, n); labels += k
        if n != l:
            j = next(k for k in range(min(len(l), len(n))) if l[k] != n[k]) if l[:min(len(l), len(n))] != n[:min(len(l), len(n))] else min(len(l), len(n))
            print('%s:%d  ...%s' % (os.path.relpath(f, REPO).replace(os.sep, '/'), i + 1, n[max(0, j - 40):j + 30])); L[i] = n
    if '\n'.join(L) != s and not DRY: open(f, 'w', encoding='utf-8', newline='').write('\n'.join(L))
print(names, 'file names,', labels, 'version labels')
