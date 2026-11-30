# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 34: every number on the screens of LRLab beta ver02 on the Virtual Calculator, beside the PC
harness's for the same keys (round 32's vc_numbers.py for beta ver01, with the stages digits, far and cross of
verify/round34/vc_LRLab.py).  For the stages far and cross the harness, which counts in 16 digits, and the calculator, which
keeps 12, agree only if beta ver02's arithmetic keeps the digits that beta ver01's lost there.  LRLab draws no random numbers, so the harness, given the tour's keys, taps and typed values in the same order,
must draw the same texts; each capture of verify/round32/vc/ is read by tesseract and every text of the harness's page
(or message box) that holds a digit is looked for in what tesseract read, both kept to their letters and digits
(vcdrive.norm); a message box is read twice, whole and cut to the box's own fill (the box alone: vc_LRLab.boxtext), because
read whole over the Program Catalog it comes back with the catalog's rows between its lines, or not at all.  A text that
tesseract did not find is listed, to be read in the picture by eye; the record of that reading is
verify/round34/vc_record.txt.  A capture of a stage that the tour finished in a second run (odds_rest, counted_rest) is
looked for under that run's name too.

The tour's stages follow one another on the calculator, so a capture's state is everything the tour did before it:
each capture is set up here by replaying every stage before its own and its own stage up to it (Harness with no idle
key stops, with HarnessStall, at the page the program is showing when the script runs out).  Where the tour pressed
Enter to close a message box, the harness has nothing to press (its MSGBOX takes no key); where it pressed Enter to
leave a page of LRLab's own (the table, the page of every number, help), the harness presses Enter too.  Forms and menus
are the calculator's own drawing and are not read here.

    python3 verify/round34/vc_numbers.py        (a few minutes; writes vc_numbers_output.txt beside it)
"""
import os, sys, io, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
os.chdir(ROOT)
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, os.path.join(ROOT, 'tools')); sys.setrecursionlimit(20000)
sys.path.insert(0, os.path.join(ROOT, 'tools', 'vc_cloud_v2'))
import prime_facts_v1  # noqa: E402
prime_facts_v1.apply()
from ppl_run_v3e import Harness, CANCEL  # noqa: E402
import vcdrive as V  # noqa: E402

PROG = os.path.join('candidates', 'LRLab_beta_ver02.txt')
VCD = os.path.join(HERE, 'vc')
K = {n: (int(26.7 + 53.4 * (n - 1)), 228) for n in range(1, 7)}

# each stage is a list of steps: ('do', fn) changes the state, ('page', name) and ('box', name) are captures of a page of
# LRLab's own or of a message box, and ('skip', name) a capture of a form or a menu, which the calculator draws itself
def soft(n): return ('do', lambda h: h.tap(*K[n]))
def key(*k): return ('do', lambda h: h.press(*k))
def tap(x, y): return ('do', lambda h: h.tap(x, y))
def ans(a): return ('do', lambda h: h.answer(a))
def pick(*n): return ('do', lambda h: h.choose(*n))


STAGES = [
    ('start', [('page', 'welcome'), key('Enter'), ('page', 'chart')]),
    ('chart', [key('Right'), ('page', 'right_1'), key('Right'), ('page', 'right_2'), key('Left'), ('page', 'left_1'),
               key('Up'), ('page', 'up_10'), key('Down', 'Down'), ('page', 'down_10'), tap(150, 70), ('page', 'tap_150'),
               tap(40, 70), ('page', 'tap_40'), tap(30, 70), ('page', 'tap_30'), soft(3), ('skip', 'value_form'),
               ans({'fxV': 185.5}), ('page', 'back_185_5')]),
    ('forms', [soft(1), ('skip', 'hp_form'), ans({'fmM': 10001}), ('box', 'hp_refused'),
               soft(1), ans({'fmM': 9000, 'fmS': 0.05}), ('box', 'sd_small'),
               soft(1), ans(CANCEL), ('page', 'hp_cancel'),
               soft(2), ('skip', 'hd_form'), ans({'fmM': 177.5, 'fmS': 1001}), ('box', 'hd_refused'),
               soft(1), ans({'fmM': 181.6, 'fmS': 9.76}), ('page', 'equal_sds'),
               soft(6), pick(5), ('page', 'every_equal'), key('Enter'),
               soft(1), ans({'fmM': 181.6, 'fmS': 5.41}), ('page', 'lucy_again')]),
    ('value', [tap(260, 60), ('skip', 'value_form'), ans({'fxV': 10001}), ('box', 'value_refused'),
               soft(3), ans({'fxV': 5000}), ('page', 'x_5000'), soft(3), ans({'fxV': 185.5}), ('page', 'x_back')]),
    ('odds', [soft(4), ('page', 'ladder'), key('Up'), ('page', 'up_1'), key('Up'), ('page', 'up_2'),
              key('Down', 'Down'), ('page', 'down_back'), tap(60, 60), ('page', 'tap_high'), tap(60, 190), ('page', 'tap_low'),
              soft(1), ('skip', 'prior_form'), ans({'fpA': 1, 'fpB': 100}), ('page', 'typed_1_100'),
              soft(1), ans({'fpA': 0.5}), ('box', 'prior_refused'),
              soft(5), ('page', 'table_from_ladder'), key('Enter'), soft(4), ('page', 'back')]),
    ('table', [soft(5), ('page', 'table'), key('Enter')]),
    ('every', [soft(6), ('skip', 'menu'), pick(5), ('page', 'every'), key('Enter')]),
]
ex = []
for n in range(2, 9):
    ex += [soft(6), pick(6, n), ('page', 'example_%d' % n)]
    if n in (6, 7, 8):
        ex += [soft(4), ('page', 'example_%d_ladder' % n), soft(5), ('page', 'example_%d_table' % n), key('Enter'), soft(4),
               soft(6), pick(5), ('page', 'example_%d_every' % n), key('Enter')]
ex += [soft(6), pick(6, 1), ('page', 'example_1')]
STAGES += [
    ('examples', ex),
    ('counted', [soft(6), pick(2), ('page', 'counted'), soft(2), ('skip', 'hd_form'), ans({'fdK': 5, 'fdN': 29, 'fdK2': 11880, 'fdN2': 2154000}),
                 ('page', 'two_parts'), soft(2), ans({'fdK': 0}), ('box', 'k_refused'), tap(260, 60), ('skip', 'hp_form'),
                 ans({'fkK': 2, 'fkN': 6}), ('page', 'two_of_six'), soft(1), ans({'fkK': 7}), ('box', 'k_above_n'),
                 soft(6), pick(1), ('page', 'measurement_again')]),
    ('zero', [soft(6), pick(2), soft(1), ans({'fkK': 0, 'fkN': 6}), ('page', 'ruled_out'), soft(4), ('page', 'ruled_out_ladder'),
              soft(5), ('page', 'ruled_out_table'), key('Enter'), soft(4), soft(6), pick(5), ('page', 'ruled_out_every'), key('Enter'),
              soft(1), ans({'fkK': 1, 'fkN': 1}), soft(6), pick(1), ('page', 'measurement_again')]),
    ('huge', [soft(1), ans({'fmM': 0, 'fmS': 0.0001}), soft(2), ans({'fmM': 50, 'fmS': 1}), soft(3), ans({'fxV': 0}), ('page', 'huge_chart'),
              soft(4), ('page', 'huge_ladder'), soft(5), ('page', 'huge_table'), key('Enter'), soft(4),
              soft(6), pick(5), ('page', 'huge_every'), key('Enter'), soft(6), pick(6, 1), ('page', 'lucy_again')]),
    ('digits', [soft(1), ans({'fmM': 10, 'fmS': 1}), soft(2), ans({'fmM': 16, 'fmS': 1}), soft(3), ans({'fxV': 10.5}), ('page', 'chart_3e6'),
                soft(4), ('page', 'ladder_3e6'), soft(5), ('page', 'table_3e6'), key('Enter'), soft(4),
                soft(6), pick(5), ('page', 'every_3e6'), key('Enter'), soft(3), ans({'fxV': 11}), ('page', 'chart_11'),
                soft(6), pick(5), ('page', 'every_11'), key('Enter'), soft(6), pick(6, 1), ('page', 'lucy_again')]),
    ('far', [soft(1), ans({'fmM': 500, 'fmS': 0.7}), soft(2), ans({'fmM': 4500, 'fmS': 0.3}), soft(3), ans({'fxV': 7500.0001}),
             ('page', 'chart_7500_0001'), soft(6), pick(5), ('page', 'every_7500_0001'), key('Enter'),
             soft(3), ans({'fxV': 7500.001}), ('page', 'chart_7500_001'), soft(6), pick(5), ('page', 'every_7500_001'), key('Enter'),
             soft(4), ('page', 'ladder_7500_001'), soft(4), soft(6), pick(6, 1), ('page', 'lucy_again')]),
    ('cross', [soft(1), ans({'fmM': 5824, 'fmS': 624.922485918}), soft(2), ans({'fmM': 5824, 'fmS': 624.922485804}), ('page', 'chart_cross'),
               soft(6), pick(5), ('page', 'every_cross'), key('Enter'), soft(6), pick(6, 1), ('page', 'lucy_again')]),
    ('help', [soft(6), pick(7)] + sum([[('page', 'help_%d' % k), key('Enter')] for k in range(1, 9)], []) + [('page', 'after_help')]),
    ('quit', [soft(6), pick(8), ('ret', 'returned')]),
]
REST = {'odds': 'odds_rest', 'counted': 'counted_rest'}


def replay(steps):
    """the harness after the steps, with no idle key: it stops at the page on the screen, or ends with what LRLab
    returns (the quit stage)"""
    h = Harness(PROG, idle_key=None, home_minus=True, seed=1)
    h.max_screens = 6000
    for kind, v in steps:
        if kind == 'do': v(h)
    ret = None
    try:
        ret = h.execute('LRLab()')
    except Exception as e:
        if type(e).__name__ != 'HarnessStall': raise
    return h, ret


def boxtext(path):
    """the words of a message box alone, as vc_LRLab.boxtext reads them: the capture cut to the extent of the box's fill,
    RGB(232,241,246), the one place on the screen in that colour"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


out = []


def main():
    global out
    out = []
    def say(s):
        print(s, flush=True); out.append(s)


    done, total, missed, nocap = [], 0, [], []
    prefix = []
    for stage, steps in STAGES:
        for i, (kind, name) in enumerate(steps):
            if kind not in ('page', 'box', 'ret'): continue
            cap = os.path.join(VCD, '%s_%s.png' % (stage, name))
            if not os.path.exists(cap) and stage in REST:
                cap = os.path.join(VCD, '%s_%s.png' % (REST[stage], name))
            if not os.path.exists(cap):
                nocap.append('%s_%s' % (stage, name)); continue
            h, ret = replay(prefix + steps[:i])
            if kind == 'box':
                texts = [h.msgboxes[-1].text] if h.msgboxes else []
            elif kind == 'ret':
                texts = [str(ret)]
            else:
                texts = [t.text for t in h.pages[-1].texts]
            got = V.norm(V.ocr(cap, None, 6))
            if kind in ('box', 'ret'):
                got += '|' + V.norm(boxtext(cap))
            nums = [t for t in texts if re.search(r'\d', t)]
            miss = [t for t in nums if V.norm(t) not in got]
            total += len(nums); done.append(cap)
            if miss: missed.append(('%s_%s' % (stage, name), miss))
            say('%-26s %-5s %3d texts with a digit, %3d found by tesseract%s' % ('%s_%s' % (stage, name), kind, len(nums), len(nums) - len(miss),
                                                                              ('   NOT FOUND: ' + ' | '.join(miss)) if miss else ''))
        prefix = prefix + steps
    say('')
    say('%d captures read (%d of the tour\'s pages and boxes had no capture: %s); %d texts with a digit, %d found by tesseract, %d to read by eye'
        % (len(done), len(nocap), ', '.join(nocap) if nocap else 'none', total, total - sum(len(m) for n, m in missed), sum(len(m) for n, m in missed)))
    io.open(os.path.join(HERE, 'vc_numbers_output.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
