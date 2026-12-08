#!/usr/bin/env python3
"""run_cost_v1.py -- the work of one long job of a program at chosen settings, in PPL statements (round 68, 7 Dec 2026).

    python3 verify/round68/run_cost_v1.py PROGRAM.txt "SETUP" "RUN()" [name=value ...]

SETUP is executed first (the program's own start-up, such as "gqInit()", or "" for none); then each name=value is assigned
(a global of the file, as the program's form would leave it); then RUN() is executed, with no key pressed (GETKEY gives -1,
so nothing stops the job early), and the PPL statements it executed are counted.  SpeedProbe measured about 0.17 ms a
simple statement on a G1 and 0.05 ms on a G2 (Lessons Learned v7t), so the line printed gives both estimates; a built-in
call counts as one statement and costs more on the calculator, so they are floors.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools')
sys.path.insert(0, TOOLS)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
from ppl_run_v3e import Harness  # noqa: E402
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()


class Counted(Harness):
    nst = 0

    def _stmt(self, s, frame):
        self.nst += 1
        return Harness._stmt(self, s, frame)


def cost(path, setup, run, sets, seed=1):
    h = Counted(path, idle_key=None, seed=seed, home_minus=True)
    if setup:
        h.execute(setup)
    for k, v in sets:
        h.globals_[k] = float(v)
    h.nst = 0
    h.execute(run)
    return h.nst


if __name__ == '__main__':
    path, setup, run = sys.argv[1:4]
    sets = [a.split('=', 1) for a in sys.argv[4:]]
    n = cost(path, setup, run, sets)
    print('%s %s %s: %d statements, G1 about %.1f s, G2 about %.1f s' % (
        os.path.basename(path), run, ' '.join(sys.argv[4:]), n, n * 0.00017, n * 0.00005))
