#!/usr/bin/env python3
"""opening_check.py: round 144.  Round 143's check of the same name, unchanged but for this paragraph and its
folder, for the 71 programs of today (DisparityLab is back in candidates/, so it is not among them; its entry below
stays and is not used).  What round 143 wrote:

Round 142's check of the same name, for the 72 programs of today: the first screen of
each program, read in the PC runner (a simulation, not the calculator), and the two calls from Home with numbers.

Round 142's script reads, for each program, what round 141 changed on its first screen (verify/round141/edits.json).
The seven programs that round 143 took into programs/ were written after round 141 or outside it, with the approved
line on their first screens from the start, so they are not in that file.  This script gives each of them an entry
that says so: nothing stood there before, and two of them keep one more caution of their own after the line:
DamagesLab "Not financial or legal advice." and BloodLab "Do not use for casework."  Everything else is round 142's
code, which this script loads and runs: the line in full, every piece of it inside the screen and inside its room, no
text on another text, and a key that leads on.

Round 142's code also calls it a fault when the first screen holds one of three words of the disclaimers that round
141 took away ("DISCLAIMER", "casework", "TEACHING & DEMONSTRATION").  BloodLab's own caution says "casework", and
BloodLab never had one of those disclaimers.  So for BloodLab this script reads the first screen again, takes the
caution "Do not use for casework." out of its words, and drops that fault only when none of the three words is left.

    python3 verify/round144/opening_check.py        (writes opening_check.json beside it; exit 1 at any fault)
"""
import importlib.util, json, os, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('opening_check_r142', os.path.join(HERE, '..', 'round142', 'opening_check.py'))
OC = importlib.util.module_from_spec(spec); spec.loader.exec_module(OC)
NEW = {'BetaDistLab': [], 'BloodLab': ['Do not use for casework.'], 'DamagesLab': ['Not financial or legal advice.'], 'DisparityLab': [], 'EyewitnessLab': [], 'JuryLab': [],
       'MatchLab': []}
for _n, _kept in NEW.items():
    assert _n not in OC.E['programs'], _n
    OC.E['programs'][_n] = dict(first_screen='from the start', was=[], kept=_kept)


OLD_WORD = 'an old word is still on the screen'
OWN = 'Do not use for casework.'


def one(f):
    o = OC.one(f)
    if o['name'] == 'BloodLab' and OLD_WORD in o['bad']:
        r = OC.Lab(f, None, quiet=OC.tf.QUIET.get('BloodLab', ())).run([])
        v = sorted((t for t in OC.visible(r.screens[0][1]) if OC.norm(t[1])), key=lambda t: (t[3], t[2])); said = ' '.join(OC.norm(t[1]) for t in v)
        if said.count(OWN) == 1 and not OC.re.search(r'DISCLAIMER|casework|TEACHING & DEMONSTRATION', said.replace(OWN, '')):
            o['bad'].remove(OLD_WORD); o['own_caution_with_the_word_casework'] = OWN
    return o


if __name__ == '__main__':
    files = sorted(OC.glob.glob(OC.R + 'programs/*_beta_ver??.txt'))
    with ProcessPoolExecutor(2) as ex: res = list(ex.map(one, files))
    t = OC.typed(); W = OC.W
    json.dump(dict(line=W, programs=res, typed_with_numbers=t), open(os.path.join(HERE, 'opening_check.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    for o in res:
        w = o.get('lines') or []
        print('%-4s %-30s %-14s %s%s' % ('FAIL' if o['bad'] else 'PASS', o['file'], o.get('first_screen', ''), '; '.join('font %d at (%d, %d), %d dots, ends at %d' % (p['font'], p['x'], p['y'], p['pixels'], p['x'] + p['pixels']) for p in w),
                                      ('   ' + ' | '.join(o['bad'])) if o['bad'] else ''))
    for o in t: print('%s %s (%s): one message box with the line before anything else: %s.  After the box it shows: %s' % ('PASS' if o['box_has_the_line'] else 'FAIL', o['call'], o['file'], 'yes' if o['box_has_the_line'] else 'no, %r' % o['boxes'], o['first_texts']))
    nb = sum(bool(o['bad']) for o in res) + sum(not o['box_has_the_line'] for o in t)
    print('%d programs; the approved line in full on the first screen of %d, and in a message box at %d of %d calls with numbers; %d with a fault' % (len(res), sum(bool(o.get('lines')) for o in res), sum(o['box_has_the_line'] for o in t), len(t), nb)); sys.exit(nb > 0)
