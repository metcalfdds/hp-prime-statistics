#!/usr/bin/env python3
"""count_checks.py: round 146 (round 142's script, unchanged but for this line).  Reads all_tests_output.txt (what verify/standard/run_all.py printed) and writes
checks.json: how many checks each saved test passed, and the totals.  run_all.py prints the tests in the sorted order
of their paths, so the lines are matched to the files in that order, and each line must name its file."""
import glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..'))
T = sorted(glob.glob(R + '/verify/round*/test/test_*.py') + glob.glob(R + '/verify/standard/tests/test_*.py'))
L = open(os.path.join(HERE, 'all_tests_output.txt'), encoding='utf-8').read().strip().split('\n')
rows = [re.fullmatch(r'(\S+)\s+(\d+) passed  (\d+) failed', l.rstrip()) for l in L[:-1]]
assert all(rows) and len(rows) == len(T), 'the output has %d lines of tests and the repository %d tests' % (len(rows), len(T))
end = re.fullmatch(r'(\d+) tests, (\d+) checks passed, (\d+) failed', L[-1].strip()); assert end, L[-1]
tests = {}
for t, m in zip(T, rows):
    assert os.path.basename(t)[5:-3] == m[1], (t, m[1])
    tests[os.path.relpath(t, R).replace('\\', '/')] = int(m[2])
assert sum(tests.values()) == int(end[2]) and len(tests) == int(end[1])
C = dict(suite_tests=int(end[1]), suite_checks=int(end[2]), suite_failed=int(end[3]), tests=tests)
json.dump(C, open(os.path.join(HERE, 'checks.json'), 'w', encoding='utf-8', newline='\n'), indent=1)
print('%d tests, %d checks, %d failed' % (C['suite_tests'], C['suite_checks'], C['suite_failed'])); sys.exit(1 if C['suite_failed'] else 0)
