#!/usr/bin/env python3
"""monkey_merge.py -- round 79: the monkey test of FinanceLab beta ver11, run in two halves by tools/monkey_chunks_v1.py
(runs 0 to 499 and 500 to 999, base seed 1, 120 events each, 20 s at most a run, --lists), because the container was
restarted twice during a run of monkey_v1b.py in one piece.  The seeds are monkey_v1b's own (1 x 1000003 + k), so
`monkey_v1b.py ... --replay SEED` repeats any run.  This writes the tally in monkey_v1b's form.

    python3 verify/round79/monkey_merge.py
"""
import collections, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
runs = {}
for f in ('monkey_ver11_a.jsonl', 'monkey_ver11_b.jsonl'):
    for ln in open(os.path.join(HERE, f)):
        r = json.loads(ln)
        runs[r['k']] = r
assert sorted(runs) == list(range(1000)), 'runs missing: %d of 1000' % len(runs)
tally = collections.Counter(r['verdict'] for r in runs.values())
secs = sum(r['secs'] for r in runs.values())
lines = ['FinanceLab_beta_ver11.txt  FinanceLab(): 1000 runs, 120 events each, %d s (in two halves, by tools/monkey_chunks_v1.py)' % secs]
lines += ['  %-8s %d' % (v, n) for v, n in sorted(tally.items())]
lines += ['  k %d seed %d %s %s' % (r['k'], r['seed'], r['verdict'], r['detail'][:200]) for r in sorted(runs.values(), key=lambda r: r['k'])
          if r['verdict'] != 'OK']
open(os.path.join(HERE, 'monkey_FinanceLab_beta_ver11.txt'), 'w').write('\n'.join(lines) + '\n')
print('\n'.join(lines[:5]))
