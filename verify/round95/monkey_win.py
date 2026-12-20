#!/usr/bin/env python3
"""verify/round95/monkey_win.py -- runs tools/monkey_v1b.py, unchanged, on Windows.

The monkey stops a run that has not ended after --seconds with signal.alarm and SIGALRM, which Windows does not have.
Here, where SIGALRM is missing, alarm(n) starts a timer thread that sends the main thread SIGINT after n seconds, and
SIGALRM is SIGINT, so the monkey's own handler (it raises TimeUp) is the one that runs.  Where SIGALRM exists this file
changes nothing.  The arguments are the monkey's:
    python verify/round95/monkey_win.py programs/NAME.txt 'NAME()' --runs 300 --lists --seconds 120
"""
import _thread, os, runpy, signal, sys, threading

if not hasattr(signal, 'SIGALRM'):
    signal.SIGALRM = signal.SIGINT
    _timer = [None]

    def alarm(seconds):
        if _timer[0] is not None:
            _timer[0].cancel()
            _timer[0] = None
        if seconds:
            _timer[0] = threading.Timer(seconds, _thread.interrupt_main, args=(signal.SIGINT,))
            _timer[0].daemon = True
            _timer[0].start()
        return 0

    signal.alarm = alarm

MONKEY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'tools', 'monkey_v1b.py')
sys.argv = [MONKEY] + sys.argv[1:]
sys.path.insert(0, os.path.dirname(MONKEY))
runpy.run_path(MONKEY, run_name='__main__')
