"""test_RunnerPOS.py: POS in the PC runner against the Virtual Calculator (round 138, 23 Dec 2026).
verify/round138/probe/posprobe.txt is a program of 18 calls of POS; posprobe_result.txt holds the note it wrote on a
factory-clean Virtual Calculator ("E" where POS was an error there).  The runner must give the same 18 answers.
Until round 138 it gave 3 of them: it searched the text of the list, so POS({2,4,7,8,12,30,45,50},5) was 17."""
import os, re, sys
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); sys.path.insert(0, os.path.join(R, 'verify', 'round105', 'test'))
from fin5 import *
sys.path.insert(0, os.path.join(R, 'tools'))
from ppl_run_v3e import Harness
D = os.path.join(R, 'verify', 'round138', 'probe')
SRC = open(os.path.join(D, 'posprobe.txt'), encoding='utf-8').read()
CALLS = dict((int(k), c) for k, c in re.findall(r'IF k == (\d+) THEN r := STRING\((POS\(.*\))\); END;', SRC))
NOTE = next(l for l in open(os.path.join(D, 'posprobe_result.txt'), encoding='utf-8').read().split('\n') if re.match(r'^1=\S+;2=', l))
VC = dict((int(k), v) for k, v in re.findall(r'(\d+)=([^;]*);', NOTE))
T('the probe has 18 calls of POS, and the calculator\'s note an answer for each', sorted(CALLS) == sorted(VC) == list(range(1, 19)), (len(CALLS), len(VC)))
h = Harness(os.path.join(D, 'posprobe.txt'), strict=False)
for k in range(1, 19):
    got = str(h.call('ppOne', k))
    T('%2d. %-34s the calculator: %-2s the runner: %s' % (k, CALLS[k], 'an error;' if VC[k] == 'E' else VC[k] + ';', 'an error' if got == 'E' else got), got == VC[k])
end()
