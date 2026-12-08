#!/usr/bin/env python3
"""action_cost_v1.py -- how much work each action of a student costs a program, in PPL statements (round 68, 7 Dec 2026).

Roger, 7 Dec 2026, 18:14: the programs are demos for students, so the values they accept may be capped where caps "will make
calculations run faster".  This finds where they would.

The caps probe (tools/caps_probe_v1.py) drives a program at random and types into each form a value from a ladder (0, -1,
0.5, 1,000 ... 1E100); here, besides, the PC harness counts every PPL statement it executes, and the statements between one
action (a key, a tap, a menu pick, a form's answer, a message box) and the next are charged to that action.  SpeedProbe
measured about 0.17 ms a simple statement on a G1 and 0.05 ms on a G2 (Lessons Learned v7t), so 30,000 statements are about
5 s on a G1.  A built-in call (MAKELIST, a CDF, a drawing command) counts as one statement here and costs more on the
calculator, so these counts are a floor.

    python3 verify/round68/action_cost_v1.py OUT.json PROGRAM.txt CALL [--runs 40] [--events 120] [--seconds 60] [--lists]

OUT.json gets, for the program, the 15 costliest actions with what came before them (the form and the value typed, the key,
or the menu pick) and where the program was ("top"), and the 15 longest stretches in which the screen was not drawn again
("still"): an animation that redraws as it goes is long as an action but short as a stretch, and it is the stretch that a
student waits through.
"""
import os, sys, json, random, signal, collections
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'tools')
sys.path.insert(0, TOOLS)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
argv0 = sys.argv
sys.argv = ['caps_probe_v1.py']
import caps_probe_v1 as CP  # noqa: E402
sys.argv = argv0
M, R = CP.M, CP.R


class Costed(CP.Probe):
    def __init__(self, *a, **k):
        CP.Probe.__init__(self, *a, **k)
        self.nst, self.mark, self.label, self.costs = 0, 0, ('start', '', ''), []
        self.smark, self.still = 0, []          # statements between two drawings of the screen: how long it stands still
        self.seg = collections.Counter()        # the routines that the statements of the current stretch ran in

    def _endseg(self):
        busy = ', '.join('%s %d' % rc for rc in self.seg.most_common(3))
        self.still.append((self.nst - self.smark, self.label + (busy,)))
        self.smark, self.seg = self.nst, collections.Counter()

    def _capture(self, reason):
        self._endseg()
        return CP.Probe._capture(self, reason)

    def _stmt(self, s, frame):
        self.nst += 1
        self.seg[self._fstack[-1][0] if self._fstack else '<top>'] += 1
        return CP.Probe._stmt(self, s, frame)

    def _close(self, label):
        self.costs.append((self.nst - self.mark, self.label))
        self.mark, self.label = self.nst, label

    def _deliver(self, ev, loop):
        self._close(('event', repr(ev)[:40], self._where()))
        return CP.Probe._deliver(self, ev, loop)

    def _choose(self, nodes, frame):
        self._close(('choose', '', self._where()))
        r = CP.Probe._choose(self, nodes, frame)
        self.label = ('picked', str(frame.get(nodes[0][1]) if hasattr(frame, 'get') else ''), self._where())
        return r

    def _input(self, nodes, frame):
        self._close(('form', '', self._where()))
        n0 = len(self.probes)
        r = CP.Probe._input(self, nodes, frame)
        typed = self.probes[-1][2:] if len(self.probes) > n0 else ('accept or cancel',)
        self.label = ('typed', '%s = %s' % typed if len(typed) == 2 else typed[0], self._where())
        return r

    def _msgbox(self, a):
        self._close(('msgbox', str(a[0])[:40] if a else '', self._where()))
        return CP.Probe._msgbox(self, a)


def main():
    out, path, call = sys.argv[1:4]
    opt = dict(zip(sys.argv[4::2], sys.argv[5::2]))
    runs, events, seconds = int(opt.get('--runs', 40)), int(opt.get('--events', 120)), int(opt.get('--seconds', 60))
    lists = '--lists' in sys.argv
    plan = collections.Counter()
    top, still, verdicts, total = [], [], collections.Counter(), 0
    for k in range(runs):
        rng = random.Random(6800000 + k)
        app, _ = M.random_lists(rng) if lists else (None, 'none')
        h = Costed(path, rng, app, events, plan)
        for j in range(10):
            h.globals_.setdefault('M%d' % j, R.interp.Matrix([[0.0]]))
        signal.signal(signal.SIGALRM, M._alarm)
        signal.alarm(seconds)
        v = 'OK'
        try:
            h.execute(call)
        except M.TimeUp:
            v = 'FREEZE'
        except Exception as e:
            v = type(e).__name__
        finally:
            signal.alarm(0)
        h._close(('end', '', ''))
        h._endseg()
        verdicts[v] += 1
        total += h.nst
        top += [(c, l, k) for c, l in h.costs]
        top = sorted(top, key=lambda t: -t[0])[:15]
        still += [(c, l, k) for c, l in h.still]
        still = sorted(still, key=lambda t: -t[0])[:15]
    fmt = lambda L: [dict({'statements': c, 'g1_s': round(c * 0.00017, 1), 'after': l[0], 'what': l[1], 'where': l[2], 'run': k},
                          **({'busy': l[3]} if len(l) > 3 else {})) for c, l, k in L]
    res = {'program': os.path.basename(path), 'runs': runs, 'verdicts': dict(verdicts), 'statements': total,
           'top': fmt(top), 'still': fmt(still)}
    json.dump(res, open(out, 'w'), indent=1)
    t = res['still'][0] if res['still'] else {'statements': 0, 'g1_s': 0, 'after': '', 'what': '', 'where': ''}
    a = res['top'][0]['statements'] if res['top'] else 0
    print('%-34s %s  screen still for %8d statements (G1 about %5.1f s) after %s %s in %s [%s]; an action at most %d' % (
          res['program'], dict(verdicts), t['statements'], t['g1_s'], t['after'], t['what'], t['where'], t.get('busy', ''), a),
          flush=True)


if __name__ == '__main__':
    main()
