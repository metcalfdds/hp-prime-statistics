#!/usr/bin/env python3
"""only_words.py -- does EyewitnessLab beta ver02 differ from beta ver01 in its words only?
1. Each text between quotes and each comment is taken out of both files, and the lines that are left must be the same.  Where a text
   was joined to another one with "+", the join goes too.  The Help pages are left out, because their number of lines follows the words.
   One line may differ: "Up, Down" on the first page stands 6 pixels lower, clear of a longer question.
2. The same 30 random students (same keys, taps, typed numbers and clock) use both versions in the second runner.  Before each key and
   tap, every number that the program holds must be the same in both, EY_VALS too, and so must everything drawn that is not text (the
   Help pages apart).
    python3 verify/eyewitnesslab_ver02/only_words.py"""
import io, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE)); os.chdir(REPO)
sys.path.insert(0, os.path.join(REPO, 'verify/round105/test'))
from ppl2 import Walker  # noqa: E402
OLD = 'verify/eyewitnesslab_ver01/EyewitnessLab_beta_ver01.txt'
NEW = next(p for p in (d + '/EyewitnessLab_beta_ver02.txt' for d in ('candidates', 'programs', 'verify/eyewitnesslab_ver02')) if os.path.exists(p))


def bones(p):
    out = []
    for l in io.open(p, encoding='utf-8'):
        l = re.sub(r'"[^"]*"', '""', l.rstrip('\n')).split('//')[0].rstrip()
        l = re.sub(r'\b(eyQu|eyTi|eyDv|eyMn)\b(?! :=)', '""', l)
        while True:
            n = re.sub(r'""\s*\+\s*""', '""', l)
            if n == l: break
            l = n
        if l.strip(): out.append(l)
    i = next(k for k, x in enumerate(out) if x.startswith('eyHlpPg(')); j = next(k for k, x in enumerate(out) if x.startswith('eyHelp('))
    return out[:i] + out[j:]


a, b = bones(OLD), bones(NEW); bad = [(x, y) for x, y in zip(a, b) if x != y]
print('%d lines of code in beta ver01, %d in beta ver02; %d differ' % (len(a), len(b), len(bad)))
for x, y in bad: print('  before', x.strip()[:150], '\n  after ', y.strip()[:150])
wrong = len(a) != len(b) or [y.strip() for _, y in bad] != ['eyRt("", 246, 31, eyGRAY);']



class Record(Walker):
    """a random student; before each key, tap or number it notes what is drawn, text apart, and every number that the program holds"""
    # the runner's clock counts statements, and longer words take more of them: here it counts events only, so that both see the same time
    @property
    def ticks(s): return s._t - s.nst * 0.17 // 1
    @ticks.setter
    def ticks(s, v): s._t = v + s.nst * 0.17 // 1
    def snapw(s, ev):
        scr = s.cur.get('G0', []); T = [str(q[1]) for q in scr if q[0] == 'T']
        help_ = any('help ' in x for x in T)
        s.log.append((ev[0] if ev[0] in ('msg', 'pick') else str(ev), None if help_ else [tuple(map(str, q)) for q in scr if q[0] in 'RL'], {k: repr(v) for k, v in s.G.items() if not re.search('[A-Za-z]{4}', repr(v))}))
        super().snapw(ev)
def student(p, sd): w = Record(p, seed=sd, events=250); w.log = []; w.ticks = 977 * sd; w.go(); return w


differ, events, ends = [], 0, 0
for sd in range(1, 31):
    x, y = student(OLD, sd), student(NEW, sd); events += len(x.log); ends += x.ends
    k = next((i for i, (u, v) in enumerate(zip(x.log, y.log)) if u != v), None)
    if x.err or y.err or k is not None or len(x.log) != len(y.log): differ.append((sd, x.err, y.err, k, len(x.log), len(y.log), str(x.log[k or 0])[:300], str(y.log[k or 0])[:300]))
print('30 random students, %d keys, taps and numbers in each version, %d finished sessions: %d students met a different number or drawing' % (events, ends, len(differ)), differ[:1] or '')
sys.exit(bool(wrong or differ))
