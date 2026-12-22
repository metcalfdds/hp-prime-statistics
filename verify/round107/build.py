#!/usr/bin/env python3
"""build.py -- round 107: builds the 26 new versions from the versions of round 105, and compares them with the files in the repository.

    python3 verify/round107/build.py          compares only; "same" or "DIFFERENT" for each, exit 1 at any difference

patch/<Name>.diff is the exact difference between the two versions. The old file is read from git at BASE."""
import glob, os, re, subprocess, sys, tempfile
BASE = 'e6c783d'; H = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(H, '..', '..')); bad = 0
for p in sorted(glob.glob(H + '/patch/*.diff')):
    t = open(p, 'rb').read(); a = re.search(rb'^--- a/(\S+)', t, re.M).group(1).decode(); b = re.search(rb'^\+\+\+ b/(\S+)', t, re.M).group(1).decode()
    with tempfile.TemporaryDirectory() as d:
        f = os.path.join(d, 'x.txt'); open(f, 'wb').write(subprocess.run(['git', 'show', BASE + ':' + a], cwd=R, capture_output=True, check=True).stdout)
        k = subprocess.run(['patch', '--binary', '-s', f, p], capture_output=True, text=True)
        ok = k.returncode == 0 and open(f, 'rb').read() == open(os.path.join(R, b), 'rb').read()
    bad += not ok; print('%-44s %s' % (b, 'same' if ok else 'DIFFERENT ' + k.stdout.strip()[:80]))
print('%d versions, %d different' % (len(glob.glob(H + '/patch/*.diff')), bad)); sys.exit(bad > 0)
