#!/usr/bin/env python3
"""update_tests.py [--dry]: the saved tests after round 141.  Four kinds of change:
  1. the file name of each of the 65 programs (built.json has the old and the new);
  2. the version that a page shows ("beta ver09" becomes "beta ver10"), in that program's own tests only;
  3. fourteen checks of a first screen looked for the warning in its old words; they look for the approved line (OPEN);
  4. SampleLab's check of "Off by" on the page of one sample (round 127: the difference of the two means shown) is the
     new rule: the difference of the two means, taken first and rounded after (SAMPLE).
No other check of a number is touched.  It prints every line it changes.  A second run changes nothing."""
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
W = 'Teaching aid only. Not validated for clinical, forensic or legal use.'
OPEN = [('AgreeLab', "any('Not validated for forensic' in t for t in T), T)", "'%s' in T, T)" % W),
        ('CoinLab', "'A teaching aid: not validated for forensic use.' in T, T)", "'%s' in T, T)" % W),
        ('CorrLab', "has(run([]), 'not validated for forensic or legal use')", "has(run([]), '%s')" % W),
        ('DesignChooser', "'a guide, and no rule for a real study', 'not validated for forensic or legal use'", "'A guide, and no rule for a real study.', '%s'" % W),
        ('FishLab', "has(run([]), 'not validated for research or legal use')", "has(run([]), '%s')" % W),
        ('GlassLab', "'A teaching aid: not validated for forensic use.', 'beta ver", "'%s', 'beta ver" % W),
        ('GraphLab', "'Can the same burglary counts look like different', 'not validated for forensic or legal use'", "'Can the same burglary counts look like different', '%s', 'Made-up numbers.'" % W),
        ('HotSpotLab', "'Which parts of this simulated city have the most', 'not validated for forensic or legal use'", "'Which parts of this simulated city have the most', '%s', 'Made-up dots.'" % W),
        ('LRLab', "'A teaching aid: not validated for forensic use.', 'beta ver", "'%s', 'beta ver" % W),
        ('LineupLab', "any('not validated for forensic use' in t for t in T), T)", "'%s' in T, T)" % W),
        ('MetaLab', "any('not validated for forensic use' in t for t in T)", "'%s' in T" % W),
        ('MontyLab', "'Stay with your door or switch?', 'not validated for forensic or legal use'", "'Stay with your door or switch?', '%s'" % W),
        ('ProfileLab', "any('not validated for forensic use' in t for t in T), T)", "'%s' in T, T)" % W),
        ('SampleLab', "any('not validated for forensic use' in t for t in T), T)", "'%s' in T, T)" % W)]
SAMPLE = [("        if abs(float(o[7:].replace('\\u2212', '-')) - (a - b)) > 1e-9: q.append((a, b, o))",
           "        d = L.f('smpTownMean', r.G['SMPHS']) - r.G['SMPHY']; v = float(o[7:].replace('\\u2212', '-'))          # round 141: the two means as the program holds them\n"
           "        if abs(v - d) > 0.005 + 1e-9 or abs(v - (a - b)) > 0.01 + 1e-9: q.append((a, b, o, d))"),
          ("""C.ok('%d pages: "Off by" is the difference of the two means shown' % n, not q and n > 5, (n, q[:3]))""",
           """C.ok('%d pages: "Off by" is the difference of the two means, taken first and rounded after (so at most 0.01 from the difference of the two shown)' % n, not q and n > 5, (n, q[:3]))""")]
done = 0
for name, old, new in OPEN + [('SampleLab', o, n) for o, n in SAMPLE]:
    f = os.path.join(REPO, 'verify', 'standard', 'tests', 'test_%s.py' % name); s = open(f, encoding='utf-8', newline='').read()
    if new in s and old not in s.replace(new, ''): continue
    assert s.count(old) == 1, (name, old, s.count(old))
    print('%s: %s' % (os.path.basename(f), new[:110])); done += 1
    if not DRY: open(f, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print(names, 'file names,', labels, 'version labels,', done, 'checks of a first screen or of "Off by"')
