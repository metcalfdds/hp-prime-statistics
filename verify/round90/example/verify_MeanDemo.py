#!/usr/bin/env python3
"""verify_MeanDemo.py -- the smallest verify script: it checks MeanDemo's one routine, mdMean, against Python's own
mean, through the PC harness.  Round 90, 16 Dec 2026; the example of Lessons Learned section 17, step 3.

Run it from this folder, with HPKIT set to a copy of hp-prime-kit:
    HPKIT=/tmp/kit/hp-prime-kit-HEAD python3 verify_MeanDemo.py
It finds the repository's tools/ folder three folders up, or the folder that TOOLS names.

Two things to notice in its output.  The harness counts in 16 digits, so the mean of 100, 100 and 100.3 comes out as
100.10000000000001 in the program and in Python alike, where the Prime, which keeps 12 digits, would give 100.1.
And the check calls the routine directly, which is the quick way to test a formula: no menus, no forms.
"""
import os
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.environ.get('TOOLS', os.path.join(HERE, '..', '..', '..', 'tools'))
sys.path.insert(0, TOOLS)
import prime_facts_v1                  # what the Prime does that the harness does not model on its own
prime_facts_v1.apply()
from ppl_run_v3e import Harness

h = Harness(os.path.join(HERE, 'MeanDemo.txt'), strict=True)
cases = [[2, 4, 9], [1.5, 2.5], [100, 100, 100.3], [-3, 3], [7]]
failures = 0
for data in cases:
    got = h.execute('mdMean({%s})' % ', '.join(str(x) for x in data))
    want = statistics.fmean(data)
    ok = abs(got - want) <= 1e-9 * max(1.0, abs(want))
    print('PASS' if ok else 'FAIL', data, 'program:', got, 'Python:', want)
    failures += not ok

# the whole program, as a student runs it: the string it returns
h2 = Harness(os.path.join(HERE, 'MeanDemo.txt'), strict=True)
shown = h2.execute('MeanDemo()')
ok = shown == 'Mean = 5.0000'
print('PASS' if ok else 'FAIL', 'MeanDemo() returns', repr(shown))
failures += not ok

print('%d checks, %d failures' % (len(cases) + 1, failures))
sys.exit(1 if failures else 0)
