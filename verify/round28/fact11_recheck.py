#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""fact11_recheck.py -- round 28: the programs whose runs in fact11_sweep.py did not all end OK, run again one by one
with the same seeds (3000 to 3099, 150 events, lists on), each run that is not OK shown with why.  StudRange's FREEZE (a
run that did not end within the sweep's 30 seconds, while the Virtual Calculator and a verify script shared the
machine's two processors) gets 240 seconds; a STATE (a Home variable changed) is shown with what changed: DataLoad
fills C and D, ScatterLab saves to C and SampleLab stores into D, which is their job (the sweep named no variable as
meant to change), and NormExplorer's one is looked at.  Each is run with today's device facts and again with the facts
as they stood before round 28 (tools/prime_facts_v1.py without facts 11 and 12, read from main as round 27 left it,
ac460cc), to tell whether fact 11 has anything to do with them.

    python3 verify/round28/fact11_recheck.py            (the facts of today)
    python3 verify/round28/fact11_recheck.py before     (round 27's facts)
"""
import os, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS)
os.chdir(TOOLS)
mode = sys.argv[1] if len(sys.argv) > 1 else 'now'
if mode == 'before':
    # the facts as round 27 left them: import that file under the name the monkey imports
    import subprocess, types
    code = subprocess.run(['git', 'show', 'ac460cc:tools/prime_facts_v1.py'], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    mod = types.ModuleType('prime_facts_v1'); mod.__file__ = os.path.join(TOOLS, 'prime_facts_v1.py')
    exec(compile(code, 'prime_facts_v1.py (ac460cc)', 'exec'), mod.__dict__); sys.modules['prime_facts_v1'] = mod
sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
print('facts: %s (%d)' % ('round 27\'s' if mode == 'before' else 'round 28\'s', len(sys.modules['prime_facts_v1'].FACTS)))
for name, call, secs in (('StudRange', 'StudRange()', 240), ('NormExplorer', 'NormExp()', 30), ('ScatterLab', 'ScatterLab()', 30),
                         ('DataLoad', 'DATALOAD()', 30), ('SampleLab', 'SampleLab()', 30)):
    p = os.path.join(ROOT, 'programs', name + '_beta_ver01.txt')
    if not os.path.exists(p): p = os.path.join(ROOT, 'candidates', name + '_beta_ver01.txt')
    odd, tally = [], {}
    for k in range(100):
        r = M.one_run(p, call, 3000 + k, 150, secs, True)
        tally[r['verdict']] = tally.get(r['verdict'], 0) + 1
        if r['verdict'] != 'OK': odd.append((3000 + k, r['verdict'], r['detail'][:160], r['secs']))
    print('%-14s 100 runs (%d s a run at most): %s%s' % (name, secs, dict(sorted(tally.items())),
                                                       ''.join('\n    seed %d %s %s (%.0f s)' % o for o in odd)), flush=True)
