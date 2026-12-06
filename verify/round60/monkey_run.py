#!/usr/bin/env python3
"""monkey_run.py -- the monkey test (tools/monkey_v1b.py) on MandelLab beta ver01, with its Python engine run in CPython
by py_engine.py (round 60, 6 Dec 2026).

The monkey runs a copy of the program made here by four exact replacements, each found once, so that a run of 120
random events ends in seconds and not in hours: the Python engine draws only its first pass (the 960 blocks of 8 by 8)
and the PPL engine likewise, and each point is followed for at most 8 steps.  Everything else, every page, key, menu,
limit and refusal, is the program's own.  The pictures themselves are checked pixel for pixel by
verify_MandelLab_beta_ver01.py.  Each PYTHON() picks, from the harness's random numbers, a whole drawing, a stop after
3 or 10 questions, or no answer (the PPL engine then draws), so the same seed gives the same run (--replay SEED).

    python3 verify/round60/monkey_run.py --runs 1000 [--seconds 60]    (the other options are monkey_v1b's)
"""
import io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
os.chdir(REPO)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path[:0] = [os.path.join(REPO, 'tools'), HERE]
SRC = io.open(os.path.join('extras', 'showcase', 'MandelLab_beta_ver01.txt'), encoding='utf-8').read()
REPL = [('    for b in (8, 4, 2, 1):\n', '    for b in (8,):\n'),
        ('                        while n < it:\n', '                        while n < min(it, 8):\n'),
        ('  FOR pdL FROM 1 TO 4 DO\n', '  FOR pdL FROM 1 TO 1 DO\n'),
        ('  WHILE esN < zkIt DO\n', '  WHILE esN < MIN(zkIt, 8) DO\n')]
COPY = SRC
for a, b in REPL:
    assert COPY.count(a) == 1, a
    COPY = COPY.replace(a, b)
OUT = os.path.join('/tmp', 'mandel_monkey', 'MandelLab_beta_ver01.txt')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
io.open(OUT, 'w', encoding='utf-8').write(COPY)
import ppl_run_v3e as R  # noqa: E402
import py_engine as PE  # noqa: E402
PE.install(R.Harness, COPY)
PE.STATE['monkey'] = True
import monkey_v1b  # noqa: E402
sys.argv = [sys.argv[0], OUT, 'MandelLab()'] + sys.argv[1:]
try:
    monkey_v1b.main()
finally:
    print('  PYTHON(zkPyDraw) was called %d times in these runs' % PE.STATE['runs'])
