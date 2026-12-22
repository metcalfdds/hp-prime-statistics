#!/usr/bin/env python3
"""run_all.py -- every saved test, with one command, from anywhere:   python3 verify/standard/run_all.py [parts of names]

A saved test is a file verify/round*/test/test_*.py (since round 105) or verify/standard/tests/test_*.py. Each holds one
check for each fault that was found and mended, run with the entries that showed it, and prints PASS or FAIL.
They run in a PPL runner on this computer, which is a simulation and not the calculator. Exit 1 at any FAIL or stop."""
import glob, os, re, subprocess, sys, concurrent.futures as cf
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
T = sorted(glob.glob(R + '/verify/round*/test/test_*.py') + glob.glob(R + '/verify/standard/tests/test_*.py'))
if len(sys.argv) > 1: T = [t for t in T if any(a.lower() in os.path.basename(t).lower() for a in sys.argv[1:])]
def one(t):
    try: p = subprocess.run([sys.executable, t], cwd=R, capture_output=True, text=True, timeout=400)
    except subprocess.TimeoutExpired: return t, 0, ['stopped: over 400 seconds'], 1
    o = p.stdout; n = len(re.findall(r'(?m)^\s*(?:\S+\s+)?PASS\b', o)); f = [l.strip()[:160] for l in o.split('\n') if re.search(r'^\s*(?:\S+\s+)?FAIL\b(?!:? *0\b)', l)]
    if p.returncode and not f: f = ['ended with an error: ' + (p.stderr.strip().split('\n') or [''])[-1][:160]]
    return t, n, f, p.returncode
bad = tot = 0
with cf.ThreadPoolExecutor(os.cpu_count()) as ex:
    for t, n, f, rc in ex.map(one, T):
        tot += n; bad += len(f); print('%-32s %4d passed  %d failed' % (os.path.basename(t)[5:-3], n, len(f)))
        for l in f: print('      ' + l)
        if n == 0 and not f: bad += 1; print('      no check was counted')
print('%d tests, %d checks passed, %d failed' % (len(T), tot, bad)); sys.exit(bad > 0)
