#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""monkey_labels_BenfordLab.py -- round 40: BenfordLab beta ver01's labels under random use (round 38's script for NetLab beta ver01,
with the name changed; BenfordLab changes no Home variable but its own list BJ_VALS and the book's four Home settings, so nothing is named as meant to change; the monkey's random lists D1 and D2 are on).  tools/monkey_labels_v1.py does this for the
programs of programs/; a candidate is not there, so this is the same job for candidates/BenfordLab_beta_ver01.txt: the
monkey (tools/monkey_v1b.py: random keys, taps, drags, menu picks and typed values, 1E300 and 1E-300 among them) with
text_overlap_v1's recorder on, seeds 3000 and up, and then (1) the firm overlaps, straddles and overruns that
text_overlap_v1 finds, (2) the numbers that label_fit_v1 finds cut short, and (3) every recorded text measured at the
glyph widths of the Virtual Calculator against its own width argument and the screen's edge.

    python3 verify/round40/monkey_labels_BenfordLab.py [RUNS]        (300 by default)
"""
import json, os, sys, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS)
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
os.chdir(TOOLS)
import text_overlap_v1 as OV  # noqa: E402
OV.install()
import label_fit_v1 as LF  # noqa: E402
sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
GW = json.load(open(os.path.join(ROOT, 'verify', 'round11', 'glyph_widths_vc.json')))
P = os.path.join(ROOT, 'candidates', 'BenfordLab_beta_ver01.txt')


def px(text, font):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)


verdicts = {}
for k in range(RUNS):
    try:
        r = M.one_run(P, 'BenfordLab()', 3000 + k, 150, 30, True)
        verdicts[r['verdict']] = verdicts.get(r['verdict'], 0) + 1
    except Exception as e:
        verdicts['ERR'] = verdicts.get('ERR', 0) + 1
rep = OV.report()
firm = []
for t, f in rep.items():
    firm += [('overlap', c['a'][:30], c['b'][:30]) for c in f['collisions'] if c['firm']]
    firm += [('straddle', x['text'][:30], x.get('edge')) for x in f['straddles'] if x['firm']]
    firm += [('overrun', x['text'][:30], x.get('right')) for x in f['overruns'] if x['firm']]
cut = LF.clipped(OV.RECORDS)
items = [it for tag, it in LF._items(OV.RECORDS)]
dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
nscr = sum(f['screens_distinct'] for f in rep.values())
print('BenfordLab_beta_ver01: %d runs of 150 random events, seeds 3000 to %d: %s' % (RUNS, 2999 + RUNS, dict(sorted(verdicts.items()))))
print('  %d different screens, %d different texts' % (nscr, len(dist)))
print('  text_overlap_v1: %d firm overlaps, tight rows, straddles or overruns' % len(set(firm)))
for x in sorted(set(firm))[:40]: print('      %s %r %r' % x)
print('  label_fit_v1: %d numbers cut short at its estimate' % sum(len(v) for v in cut.values()))
print('  at the measured glyph widths: %d texts wider than their width argument, %d past the screen\'s edge' % (len(over), len(off)))
for x in (off + sorted(over, key=lambda o: o[2] - o[3]))[:40]: print('      %r' % (x,))
ok = not firm and not over and not off and set(verdicts) <= {'OK'}
print('RESULT: ' + ('PASS' if ok else 'LOOK AT THE LINES ABOVE'))
