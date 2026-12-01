# -*- coding: utf-8 -*-
"""vc_returned.py -- round 39 (30 Nov 2026): the line that each of the four programs of round 39 returns, run from the
Program Catalog on the cloud Virtual Calculator (tools/vc_cloud_v2), in the case that took more than five lines in its
beta ver01: BayesTree after a second test, BurrLab after a fit of the 2,156 Danish fire losses in bins, FitCheck with a
chi-square fit, Darwin's sample with Dixon's test and the exact binomial test, and TrendTest with the scores 1,2,3...
and a count edited.  Each stage starts its program from the Program Catalog (from its Checked file, which round 39 put
on the calculator before anything ran), takes the steps below, captures the box in which the calculator shows the
returned line (verify/round39/vc/<Name>_returned.png, and three times the size, _returned_x3.png), reads it with
tesseract, closes the box with Enter and checks that the Program Catalog is back.  verify/round39/vc_record.txt says
what was seen.  vc_NetLab.py of round 38 was the model.

    VC=/tmp/vc python3 verify/round39/vc_returned.py STAGE      STAGE: trendtest, bayestree, burrlab, fitcheck
    python3 verify/round39/vc_returned.py --dry                 the same steps in the PC harness: the line each program
                                                                returns, set as the box sets it (returned_lines())

The steps are the same list for the harness and for the calculator (STEPS below).  Keys sent on after a missed step go
anywhere, so a step that does not do what it should stops the tour (vcdrive.must).  BurrLab's fit can be stopped by Esc
(its progress page says "Esc stops"), so after the Enter that starts the fit the tour waits until the page of results is
on the screen before it presses Esc to leave that page.
"""
import os, sys, time, io
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))

# Each step: ('key', name), ('soft', n), ('pick', n), ('ok',) = OK on a form, ('until', words, seconds) = wait until
# what tesseract reads of the screen holds every word (letters and digits only), and ('look', name) = a capture for the
# record.  The harness takes the same keys; ('until', ...) and ('look', ...) do nothing there.
STEPS = {
    'TrendTest': [('look', 'menu'), ('pick', 5), ('pick', 1), ('look', 'results'), ('soft', 3), ('look', 'scores_123'),
                  ('soft', 1), ('look', 'plot'), ('key', 'Up'), ('look', 'count_up'), ('soft', 6), ('pick', 7)],
    # BayesTree opens its Options menu first, by design (its line "kk := 30;   // seed Enter so the options menu pops
    # up first"); the first try of this tour pressed Enter there, which chose "Enter values"
    'BayesTree': [('look', 'menu'), ('pick', 8), ('look', 'second_form'), ('ok',), ('look', 'two_tests'),
                  ('key', 'Esc')],
    'BurrLab': [('key', 'Enter'), ('pick', 3), ('pick', 4), ('look', 'data_page'), ('key', 'Enter'),
                ('until', ['Table', 'Surv'], 600), ('look', 'results'), ('key', 'Esc'), ('pick', 8)],
    'FitCheck': [('key', 'Enter'), ('pick', 8), ('pick', 3), ('look', 'richmond_source'), ('key', 'Enter'), ('look', 'richmond_fit'),
                 ('soft', 6), ('pick', 8), ('pick', 7), ('look', 'darwin_source'), ('key', 'Enter'), ('look', 'darwin_qq'),
                 ('soft', 5), ('until', ['Dixon'], 120), ('look', 'darwin_dixon'), ('soft', 6), ('pick', 8), ('pick', 2),
                 ('look', 'castaneda_source'), ('key', 'Enter'), ('look', 'castaneda_test'), ('soft', 6), ('pick', 11)],
}
STAGE_OF = {'trendtest': 'TrendTest', 'bayestree': 'BayesTree', 'burrlab': 'BurrLab', 'fitcheck': 'FitCheck'}
# the last words of each line, which a box that dropped its last line would not show (letters and digits only)
LAST_WORDS = {'TrendTest': ['PearsonχinTRX2', 'TRX2'], 'BayesTree': ['spec0950'], 'BurrLab': ['S1023'],
              'FitCheck': ['binomialp00001']}


def harness_line(name, path=None):
    """the line the harness returns for the steps (16 digits; the calculator keeps 12, and BurrLab's time is the PC's);
    path names another file of the program (beta ver01, read from git)"""
    sys.setrecursionlimit(20000)
    import prime_facts_v1
    prime_facts_v1.apply()
    from ppl_run_v3e import Harness, ACCEPT
    K = {n: (int(26.7 + 53.4 * (n - 1)), 228) for n in range(1, 7)}
    h = Harness(path or os.path.join(ROOT, 'programs', name + '_beta_ver02.txt'), idle_key=None, home_minus=True, seed=1)
    h.max_screens = 6000
    h.anim_patience = 10 ** 9      # a key waits for the page that waits for it (BurrLab's fit polls for Esc)
    for st in STEPS[name]:
        if st[0] == 'key': h.press(st[1])
        elif st[0] == 'soft': h.tap(*K[st[1]])
        elif st[0] == 'pick': h.choose(st[1])
        elif st[0] == 'ok': h.answer(ACCEPT)
    ret = h.execute(name + '()')
    return ret, h


def dry():
    """each program's beta ver02 and, for the same steps, its beta ver01 as main had it before round 39 (make_round39's
    old_source, from git), each line set as the box sets it"""
    import tempfile
    from msgbox_fit_v1 import returned_lines
    sys.path.insert(0, HERE)
    import make_round39
    tmp = tempfile.mkdtemp()
    for name in STEPS:
        old = os.path.join(tmp, name + '_beta_ver01.txt')
        io.open(old, 'w', encoding='utf-8', newline='').write(make_round39.old_source(name))
        for ver, path in (('ver02', None), ('ver01', old)):
            ret, h = harness_line(name, path)
            ls = returned_lines(name + '_beta_' + ver, ret)
            print('%-10s %s  %s' % (name, ver, ret))
            print('           %d lines in the box (the first is the name)%s:' % (len(ls), ', MORE THAN FIVE' if len(ls) > 5 else ''))
            for l in ls:
                print('             | ' + l)
            print('           warnings: %s' % (h.warnings or 'none'))


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == '--dry':
    dry()
    sys.exit(0)

sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import vcdrive as V  # noqa: E402
OUT = os.environ.get('R39_VCD', os.path.join(HERE, 'vc')) + os.sep
os.makedirs(OUT, exist_ok=True)
STAGE = sys.argv[1] if len(sys.argv) > 1 else ''
if STAGE not in STAGE_OF:
    sys.exit(__doc__)
NAME = STAGE_OF[STAGE]
LABEL = NAME + '_beta_ver02'


def has(t, *words):
    return all(w.lower() in t.lower() for w in words)


def shot(name, say=None):
    p = V.cap(OUT + '%s_%s.png' % (NAME, name))
    t = V.norm(V.ocr(p, None, 6))
    print('%-10s %-18s %s' % (NAME, name, (say + ': ' if say else '') + t[:160]), flush=True)
    return t


def boxtext(path):
    """the words of the box alone: the capture cut to the extent of the box's fill, RGB(232,241,246) (round 38)"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts:
        return '', None
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6), (x0, y0, x1, y1)


t0 = time.time()
V.must(V.catalog(), 'the Program Catalog')
V.must(V.run_program(LABEL), LABEL + ' highlighted, and Run')
time.sleep(2.5); V.settle(25)
for st in STEPS[NAME]:
    if st[0] == 'key':
        V.must(V.act(V.key, st[1]), st[1])
    elif st[0] == 'soft':
        V.must(V.act(V.soft, st[1]), 'soft key %d' % st[1])
        time.sleep(0.8); V.settle(25)
    elif st[0] == 'pick':
        V.must(V.pick(st[1]), 'item %d of the menu' % st[1])
    elif st[0] == 'ok':
        V.must(V.act(V.soft, 6), 'OK on the form'); V.settle(20)
    elif st[0] == 'until':
        end = time.time() + st[2]
        while True:
            t = V.norm(V.ocr(V.cap(OUT + '%s_until.png' % NAME), None, 6))
            if has(t, *st[1]):
                break
            V.must(time.time() < end, 'the screen with %s within %d s' % (' and '.join(st[1]), st[2]))
            time.sleep(3)
        V.settle(25)
        print('%-10s %-18s %s on the screen after %.0f s' % (NAME, 'until', ' and '.join(st[1]), time.time() - t0), flush=True)
    elif st[0] == 'look':
        shot(st[1])
time.sleep(1.5); V.settle(20)
t = shot('returned', 'the box')
V.cap(OUT + '%s_returned_x3.png' % NAME, x3=True)
bt, ext = boxtext(OUT + '%s_returned.png' % NAME)
nb = V.norm(bt)
print('%-10s %-18s %s' % (NAME, 'box alone', bt.replace('\n', ' / ')), flush=True)
ext = ext or (None,) * 4
print('%-10s %-18s the box\'s fill spans x %s to %s, y %s to %s' % (NAME, 'box extent', ext[0], ext[2], ext[1], ext[3]), flush=True)
V.must(has(nb, NAME) or has(t, NAME), 'the returned line names ' + NAME)
V.must(any(has(nb, w) or has(t, w) for w in LAST_WORDS[NAME]), 'the last words of the line, %s, are in the box' % ' or '.join(LAST_WORDS[NAME]))
io.open(OUT + '%s_returned_box.txt' % NAME, 'w', encoding='utf-8').write(bt + '\n')
V.must(V.act(V.key, 'Enter'), 'Enter: the box closes')
V.must('Catalog' in V.title_text(), 'the Program Catalog again')
print('%-10s %-18s the box closed; the Program Catalog is back (%.0f s in all)' % (NAME, 'end', time.time() - t0), flush=True)
