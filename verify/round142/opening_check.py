#!/usr/bin/env python3
"""opening_check.py: round 142.  Round 141's check of the same name, for today's files: the first screen of each of the
65 programs, read in the PC runner (a simulation, not the calculator).  What each program keeps beside the line, and
what stood there before, is read from round 141's edits.json.  For each program it checks that
  1. the approved line stands on the first screen in full, in the same words (as one text, or as the lines of a text
     that the program wraps);
  2. every piece of it ends before the right edge of the screen and inside the width its line of code gives it, and
     nothing on the screen lies on another text (the fit() of test_FirstRun);
  3. the cautions of that program which edits.json lists as kept are on the screen too;
  4. the words that stood there before are gone;
  5. a key leads on from the screen.
It also runs Norm3 and EpiStats2x2 as a student types them in Home with numbers.  No first screen is shown there; since
round 142 the line comes in a message box before the first picture or page, and a call without that box is a fault.  Writes opening_check.json; prints one line a program.  Exit 1 at any fault."""
import glob, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(HERE, '..', '..')).replace('\\', '/') + '/'
T = R + 'verify/standard/tests'
sys.path[:0] = [T, R + 'verify/round105/test', R + 'verify/round133', R + 'tools']
import ppl
ppl.FIRST_RUN = True
from ppl import tw
from ppl2 import visible
from kit_lab import Lab, K
import test_FirstRun as tf
E = json.load(open(os.path.join(HERE, '..', 'round141', 'edits.json'), encoding='utf-8')); W = E['line']
norm = lambda s: ' '.join(str(s).split())


def one(f):
    n = re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(f)); e = E['programs'][n]; bad = []
    L = Lab(f, 'EPISTATS' if n == 'EpiStats' else None, quiet=tf.QUIET.get(n, ()))
    if n == 'Norm3': L.wrap('Norm3', lambda g, *a: g(0, 0, 0))          # as the catalog's form sends it when nothing was typed
    r = L.run([])
    if r.err or not r.screens: return dict(name=n, file=os.path.basename(f), bad=['no first screen: %s' % r.err])
    scr = r.screens[0][1]; v = sorted((t for t in visible(scr) if norm(t[1])), key=lambda t: (t[3], t[2])); said = ' '.join(norm(t[1]) for t in v)
    # 1. the line in full: the texts that hold it, in the order they are read
    k = said.find(W); pieces = []
    if k < 0: bad.append('the line is not on the first screen in full')
    else:
        pos = 0
        for t in v:
            a, b = pos, pos + len(norm(t[1])); pos = b + 1
            if a < k + len(W) and b > k: pieces.append(t)
        if said.count(W) != 1: bad.append('the line stands %d times' % said.count(W))
    where = [dict(text=norm(t[1]), x=t[2], y=t[3], font=t[4], pixels=int(tw(str(t[1]), t[4]) + 0.999), room=t[6] or None, code_line=t[7]) for t in pieces]
    for p in where:
        if p['x'] + p['pixels'] > 318: bad.append('past the right edge: %s' % p['text'])
        if p['room'] and p['pixels'] > p['room']: bad.append('wider than its room: %s' % p['text'])
    # 2. the whole screen
    bad += ['look: ' + x for x in tf.fit(scr)]
    # 3. and 4.
    for c in e['kept'] + (['Not financial advice.'] if n == 'FinanceLab' else []):
        if norm(c) not in said and norm(c).replace('its results', 'it') not in said: bad.append('a kept caution is not on the screen: %s' % c)
    for o in e['was']:
        head = norm(o)[:44]
        if head in said: bad.append('the old words are still there: %s' % head)
    if re.search(r'DISCLAIMER|casework|TEACHING & DEMONSTRATION', said): bad.append('an old word is still on the screen')
    # 5. a key leads on
    r2 = L.run([K(30)])
    on = not (r2.err and 'next event' not in str(r2.err)) and (r2.ended or len(r2.screens) > 1 or r2.screens[-1][0] != r.screens[-1][0])
    if not on: bad.append('a key does not lead on: %s' % r2.err)
    return dict(name=n, file=os.path.basename(f), first_screen=e['first_screen'], lines=where, texts_on_screen=len(v), bad=bad)


def typed():
    "the two programs that a student can start from Home with numbers: the line comes in a message box, then the work"
    out = []
    for call, pat, entry, name, args in (('Norm3(100,15,115)', 'Norm3', None, 'Norm3', (100, 15, 115)),
                                         ('EpiStats2x2(20,80,10,90)', 'EpiStats', 'EPISTATS2X2', 'EpiStats2x2', (20, 80, 10, 90))):
        f = glob.glob(R + 'programs/%s_beta_ver??.txt' % pat)[0]; L = Lab(f, entry); L.wrap(name, lambda g, *a, args=args: g(*args)); r = L.run([])
        boxes = [norm(m) for m in r.msgs]
        first = r.screens[0][0].startswith('MSGBOX') if r.screens else False          # the box comes before any picture or page
        after = [x for x in r.screens if not x[0].startswith(('MSGBOX', 'CHOOSE', 'INPUT'))]
        s = ' '.join(norm(t[1]) for t in visible(after[0][1])) if after else ''
        out.append(dict(call=call, file=os.path.basename(f), boxes=boxes, box_has_the_line=boxes == [W] and first, first_screen_has_the_line=W in s,
                        first_texts=s[:90] or 'no screen'))
    return out


if __name__ == '__main__':
    files = sorted(glob.glob(R + 'programs/*_beta_ver??.txt'))
    with ProcessPoolExecutor(12) as ex: res = list(ex.map(one, files))
    t = typed()
    json.dump(dict(line=W, programs=res, typed_with_numbers=t), open(os.path.join(HERE, 'opening_check.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    for o in res:
        w = o.get('lines') or []
        print('%-4s %-30s %-8s %s%s' % ('FAIL' if o['bad'] else 'PASS', o['file'], o.get('first_screen', ''), '; '.join('font %d at (%d, %d), %d dots, ends at %d' % (p['font'], p['x'], p['y'], p['pixels'], p['x'] + p['pixels']) for p in w),
                                     ('   ' + ' | '.join(o['bad'])) if o['bad'] else ''))
    for o in t: print('%s %s (%s): one message box with the line before anything else: %s.  After the box it shows: %s' % ('PASS' if o['box_has_the_line'] else 'FAIL', o['call'], o['file'], 'yes' if o['box_has_the_line'] else 'no, %r' % o['boxes'], o['first_texts']))
    nb = sum(bool(o['bad']) for o in res) + sum(not o['box_has_the_line'] for o in t)
    print('%d programs; the approved line in full on the first screen of %d, and in a message box at %d of %d calls with numbers; %d with a fault' % (len(res), sum(bool(o.get('lines')) for o in res), sum(o['box_has_the_line'] for o in t), len(t), nb)); sys.exit(1 if nb else 0)
