#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""monkey_labels_FDAES.py -- round 45: FDAES beta ver01's labels under random use, beside v3.9d's (round 43's script for
IDLab beta ver01, run on two files).  tools/monkey_labels_v1.py does this for the programs of programs/; a candidate is
not there, so this is the same job for candidates/FDAES_beta_ver01.txt and, with the same seeds, for FDAES v3.9d
(extras/fdaes/): the monkey (tools/monkey_v1b.py: random keys, taps, drags, menu picks and typed values, 1E300 and
1E-300 among them) with text_overlap_v1's recorder on, seeds 3000 and up, and then (1) the firm overlaps, straddles and
overruns that text_overlap_v1 finds, and its tight rows (rows closer than the 2 px clearance, with no ink overlapping),
which FDAES has had since before the tool, (2) the numbers that label_fit_v1 finds cut short, and (3) every recorded text
measured at the glyph widths of the Virtual Calculator against its own width argument and the screen's edge.  The
candidate passes when it has no firm overlap, straddle or overrun, no text too wide, and no tight row that v3.9d does
not also have.

    python3 verify/round45/monkey_labels_FDAES.py [RUNS]        (300 by default)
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
FILES = [('FDAES_beta_ver01', os.path.join(ROOT, 'candidates', 'FDAES_beta_ver01.txt')),
         ('FDAES v3.9d', os.path.join(ROOT, 'extras', 'fdaes', 'FDAES_v3.9d.txt'))]


def px(text, font):
    return sum(GW.get(str(ord(c)), [6.0, 7.0, 8.0])[int(font) - 1] for c in text)




def one(P):
    OV.RECORDS.clear() if hasattr(OV.RECORDS, 'clear') else None
    verdicts = {}
    for k in range(RUNS):
        try:
            r = M.one_run(P, 'FDAES()', 3000 + k, 150, 30, True)
            verdicts[r['verdict']] = verdicts.get(r['verdict'], 0) + 1
        except Exception:
            verdicts['ERR'] = verdicts.get('ERR', 0) + 1
    rep = OV.report()
    firm, tight = [], set()
    for t, f in rep.items():
        firm += [('overlap', c['a'][:30], c['b'][:30]) for c in f['collisions'] if c['firm'] and c['severity'] == 'overlap']
        tight |= {(c['a'], c['b']) for c in f['collisions'] if c['severity'] != 'overlap'}
        firm += [('straddle', x['text'][:30], x.get('edge')) for x in f['straddles'] if x['firm']]
        firm += [('overrun', x['text'][:30], x.get('right')) for x in f['overruns'] if x['firm']]
    cut = LF.clipped(OV.RECORDS)
    items = [it for tag, it in LF._items(OV.RECORDS)]
    dist = sorted(set((it['text'], int(it.get('font') or 2), it.get('width'), it['x']) for it in items))
    over = [(t, f, w, px(t, f)) for t, f, w, x in dist if w is not None and px(t, f) > w]
    off = [(t, f, x, px(t, f)) for t, f, w, x in dist if x + px(t, f) > 320 or x < 0]
    nscr = sum(f['screens_distinct'] for f in rep.values())
    return verdicts, nscr, dist, firm, tight, cut, over, off


res = {}
for name, P in FILES:
    verdicts, nscr, dist, firm, tight, cut, over, off = res[name] = one(P)
    print('%s: %d runs of 150 random events, seeds 3000 to %d: %s' % (name, RUNS, 2999 + RUNS, dict(sorted(verdicts.items()))))
    print('  %d different screens, %d different texts' % (nscr, len(dist)))
    print('  text_overlap_v1: %d firm overlaps, straddles or overruns; %d tight rows' % (len(set(firm)), len(tight)))
    for x in sorted(set(firm))[:40]: print('      %s %r %r' % x)
    print('  label_fit_v1: %d numbers cut short at its estimate' % sum(len(v) for v in cut.values()))
    print('  at the measured glyph widths: %d texts wider than their width argument, %d past the screen\'s edge' % (len(over), len(off)))
    for x in (off + sorted(over, key=lambda o: o[2] - o[3]))[:40]: print('      %r' % (x,))
new, old = res['FDAES_beta_ver01'], res['FDAES v3.9d']


def rd(s):
    for a, b in (('FDAES beta ver01 has run on a test', 'FDAES v3.9d has run on a PC test'), ('ABOUT FDAES beta ver01', 'ABOUT FDAES v3.9d'),
                 ('FDAES beta ver01', 'FDAES v3.9d'), ('harness and the Virtual Calculator', 'harness only; it has not been'),
                 ('only; not validated on casework.', 'validated on casework.')):
        s = s.replace(a, b)
    for c in ('2,523', '1,265', '1,258', '2,116', '1,029', '1,087', '9,002', '4,480', '4,522'):
        s = s.replace(c, c.replace(',', ''))
    return s


newtight = {(rd(a), rd(b)) for a, b in new[4]} - old[4]
print('tight rows of the candidate that v3.9d does not have (read back as v3.9d\'s words): %d' % len(newtight))
for x in sorted(newtight)[:20]: print('      %r' % (x,))
ok = not new[3] and not new[6] and not new[7] and not newtight and set(new[0]) <= {'OK'}
print('RESULT: ' + ('PASS' if ok else 'LOOK AT THE LINES ABOVE'))
