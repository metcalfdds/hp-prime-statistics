#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fact11_sweep.py -- round 28 (29 Nov 2026): the new device fact 11 of tools/prime_facts_v1.py (TEXTOUT_P's width
argument must be a whole number of 0 or more; diagnostics/TextOutProbe_beta1.txt on the Virtual Calculator) against
every program a student can have: the 31 Statisticles in programs/, the bonus, and the five candidates.  DescribeLab's
first file stopped on the calculator with "Invalid input" because a width ended in .5, where the PC harness drew it; 125
TEXTOUT_P calls in 21 files take a width that is worked out, so each program is driven by the monkey (tools/monkey_v1b.py,
which applies prime_facts_v1, 150 random events a run, seeds 3000 and up, lists on) and every run that stops on the new
fact is listed with its seed, so that --replay finds it.

    python3 verify/round28/fact11_sweep.py [RUNS]        (200 a program by default; GaltonBoard gets RUNS/10)
"""
import glob, os, re, sys, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS)
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 200
os.chdir(TOOLS)
sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402

CALL = {'Norm3': 'Norm3(0,1,1.96)', 'DataLoad': 'DATALOAD()', 'NormExplorer': 'NormExp()', 'PowerViz': 'POWERVIZ()',
        'TTestLab': 'TTESTLAB()', 'TTestLabG': 'TTESTLABG()'}
files = sorted(glob.glob(os.path.join(ROOT, 'programs', '*.txt'))) + sorted(glob.glob(os.path.join(ROOT, 'extras', 'sudoku', 'Sudoku_beta_ver*.txt'))) \
    + sorted(glob.glob(os.path.join(ROOT, 'candidates', '*.txt')))
found, t0 = [], time.time()
for p in files:
    name = re.match(r'([A-Za-z0-9]+?)_', os.path.basename(p)).group(1)
    call = CALL.get(name, name + '()')
    runs = RUNS if name != 'GaltonBoard' else max(5, RUNS // 10)
    verdicts, hits = {}, []
    for k in range(runs):
        try:
            r = M.one_run(p, call, 3000 + k, 150, 30, True)
        except Exception as e:
            r = {'verdict': 'ERR', 'detail': str(e)[:200]}
        verdicts[r['verdict']] = verdicts.get(r['verdict'], 0) + 1
        if 'width argument' in str(r.get('detail', '')):
            hits.append((3000 + k, str(r.get('detail'))[:160]))
    found += [(os.path.basename(p),) + x for x in hits]
    print('%-34s %4d runs %s%s' % (os.path.basename(p), runs, dict(sorted(verdicts.items())),
                                   ('   %d stopped on fact 11, first seed %d' % (len(hits), hits[0][0])) if hits else ''), flush=True)
print('\n%d programs, %d runs that stopped on fact 11 (%.0f s)' % (len(files), len(found), time.time() - t0))
for x in found[:40]: print('   %s seed %d: %s' % x)
