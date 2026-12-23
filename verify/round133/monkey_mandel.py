#!/usr/bin/env python3
"""monkey_mandel.py -- the random-key test of MandelLab, the way round 60 ran it (verify/round60/monkey_run.py), on the
version of round 133 or on a file named first.

The plain test would take hours on this program, because every picture is 61,440 blocks.  As in round 60 the test runs
a copy made by four exact replacements, each found once: both engines draw only their first pass and follow a point for
at most 8 steps.  Every page, key, menu and limit is the program's own.  The Python engine is run by round 60's
py_engine.py.  Works on Windows too (the timer of verify/round95/monkey_win.py).

    python verify/round133/monkey_mandel.py [extras/showcase/MandelLab_beta_verNN.txt] --runs 300 --seed 133
"""
import _thread, io, os, signal, sys, tempfile, threading
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); os.chdir(REPO)
if not hasattr(signal, 'SIGALRM'):
    signal.SIGALRM = signal.SIGINT; _timer = [None]

    def alarm(seconds):
        if _timer[0] is not None: _timer[0].cancel(); _timer[0] = None
        if seconds:
            _timer[0] = threading.Timer(seconds, _thread.interrupt_main, args=(signal.SIGINT,)); _timer[0].daemon = True; _timer[0].start()
        return 0
    signal.alarm = alarm
sys.path[:0] = [os.path.join(REPO, 'tools'), os.path.join(REPO, 'verify', 'round60')]
args = sys.argv[1:]
FILE = args.pop(0) if args and not args[0].startswith('--') else os.path.join('extras', 'showcase', 'MandelLab_beta_ver03.txt')
SRC = io.open(FILE, encoding='utf-8').read()
REPL = [('    for b in (8, 4, 2, 1):\n', '    for b in (8,):\n'),
        ('                        while n < it:\n', '                        while n < min(it, 8):\n'),
        ('  FOR pdL FROM 1 TO 4 DO\n', '  FOR pdL FROM 1 TO 1 DO\n'),
        ('  WHILE esN < zkIt DO\n', '  WHILE esN < MIN(zkIt, 8) DO\n')]
COPY = SRC
for a, b in REPL:
    assert COPY.count(a) == 1, a
    COPY = COPY.replace(a, b)
OUT = os.path.join(tempfile.mkdtemp(prefix='mandel_monkey_'), os.path.basename(FILE))
io.open(OUT, 'w', encoding='utf-8').write(COPY)
import ppl_run_v3e as R  # noqa: E402
import py_engine as PE  # noqa: E402
PE.install(R.Harness, COPY)
PE.STATE['monkey'] = True
import monkey_v1b  # noqa: E402
sys.argv = [sys.argv[0], OUT, 'MandelLab()'] + args
try:
    monkey_v1b.main()
finally:
    print('  PYTHON(zkPyDraw) was called %d times in these runs' % PE.STATE['runs'])
