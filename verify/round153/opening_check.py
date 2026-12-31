#!/usr/bin/env python3
"""opening_check.py: round 153 (round 150's script, unchanged but for this line and the next call).  The check of round 144 (verify/round144/opening_check.py), which this script loads and
runs on the 71 programs of today: the approved line in full on the first screen of each program, and in a message box at
the two calls from Home with numbers.  Its own text says what is looked at.

    python3 verify/round153/opening_check.py        (writes opening_check.json beside it; exit 1 at any fault)
"""
import importlib.util, json, os, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'round144'))
spec = importlib.util.spec_from_file_location('opening_check_r144', os.path.join(HERE, '..', 'round144', 'opening_check.py'))
OC4 = importlib.util.module_from_spec(spec); sys.modules['opening_check_r144'] = OC4; spec.loader.exec_module(OC4)
OC4.OC.W = 'Teaching aid only. Not validated for clinical, forensic, or legal use.'      # the approved line, with the serial comma since round 150


def one(f): return OC4.one(f)


if __name__ == '__main__':
    files = sorted(OC4.OC.glob.glob(OC4.OC.R + 'programs/*_beta_ver??.txt'))
    with ProcessPoolExecutor(os.cpu_count()) as ex: res = list(ex.map(one, files))
    t = OC4.OC.typed(); W = OC4.OC.W
    json.dump(dict(line=W, programs=res, typed_with_numbers=t), open(os.path.join(HERE, 'opening_check.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    for o in res:
        w = o.get('lines') or []
        print('%-4s %-30s %-14s %s%s' % ('FAIL' if o['bad'] else 'PASS', o['file'], o.get('first_screen', ''), '; '.join('font %d at (%d, %d), %d dots, ends at %d' % (p['font'], p['x'], p['y'], p['pixels'], p['x'] + p['pixels']) for p in w),
                                      ('   ' + ' | '.join(o['bad'])) if o['bad'] else ''))
    for o in t: print('%s %s (%s): one message box with the line before anything else: %s.  After the box it shows: %s' % ('PASS' if o['box_has_the_line'] else 'FAIL', o['call'], o['file'], 'yes' if o['box_has_the_line'] else 'no, %r' % o['boxes'], o['first_texts']))
    nb = sum(bool(o['bad']) for o in res) + sum(not o['box_has_the_line'] for o in t)
    print('%d programs; the approved line in full on the first screen of %d, and in a message box at %d of %d calls with numbers; %d with a fault' % (len(res), sum(bool(o.get('lines')) for o in res), sum(o['box_has_the_line'] for o in t), len(t), nb)); sys.exit(nb > 0)
