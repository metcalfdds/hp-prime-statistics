# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 33: every number on ProfileLab's screens on the Virtual Calculator, beside the PC harness's for the same
keys.  ProfileLab draws no random numbers, so the harness, given the tour's keys, taps and typed values in the same order,
must draw the same texts; each capture of verify/round33/vc/ is read by tesseract and every text of the harness's page
(or message box) that holds a digit is looked for in what tesseract read, both kept to their letters and digits
(vcdrive.norm); a message box is read twice, whole and cut to the box's own fill (the box alone: vc_ProfileLab.boxtext), because
read whole over the Program Catalog it comes back with the catalog's rows between its lines, or not at all.  A text that
tesseract did not find is listed, to be read in the picture by eye; the record of that reading is
verify/round33/vc_record.txt.  A capture of a stage that the tour finished in a second run (odds_rest, counted_rest) is
looked for under that run's name too (round 32's words; ProfileLab's final tour finished every stage in one run).

The tour's stages follow one another on the calculator, so a capture's state is everything the tour did before it:
each capture is set up here by replaying every stage before its own and its own stage up to it (Harness with no idle
key stops, with HarnessStall, at the page the program is showing when the script runs out).  Where the tour pressed
Enter to close a message box, the harness has nothing to press (its MSGBOX takes no key); where it pressed Enter to
leave a page of ProfileLab's own (the chances, the pages of every number, help), the harness presses Enter too.  Forms and menus
are the calculator's own drawing and are not read here.

    python3 verify/round33/vc_numbers.py        (about two minutes; writes vc_numbers_output.txt beside it)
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

PROG = os.path.join('candidates', 'ProfileLab_beta_ver01.txt')
VCD = os.path.join(HERE, 'vc')
K = {n: (int(26.7 + 53.4 * (n - 1)), 228) for n in range(1, 7)}

# each stage is a list of steps: ('do', fn) changes the state, ('page', name) and ('box', name) are captures of a page of
# ProfileLab's own or of a message box, and ('skip', name) a capture of a form or a menu, which the calculator draws itself
def soft(n): return ('do', lambda h: h.tap(*K[n]))
def key(*k): return ('do', lambda h: h.press(*k))
def tap(x, y): return ('do', lambda h: h.tap(x, y))
def ans(a): return ('do', lambda h: h.answer(a))
def pick(*n): return ('do', lambda h: h.choose(*n))


STAGES = [
    ('start', [('page', 'welcome'), key('Enter'), ('page', 'chart')]),
    ('theta', [key('Right'), ('page', 'right_1'), key('Right'), key('Right'), ('page', 'right_3'), key('Up'), ('page', 'up_10'),
               key('Down'), key('Down'), ('page', 'down_0'), key('Left'), ('page', 'left_at_0'), tap(82, 170), ('page', 'tap_003'),
               tap(116, 170), ('page', 'tap_005'), tap(200, 170), ('page', 'tap_01'), tap(240, 55), ('skip', 'theta_form'),
               ans({'ftV': 0.2}), ('box', 'theta_refused'), soft(3), ans({'ftV': 0.0375}), ('page', 'theta_00375'),
               soft(3), ans({'ftV': 0}), ('page', 'back_0')]),
    ('bars', [tap(40, 100), ('page', 'bar_th01'), tap(190, 100), ('page', 'bar_vwa'), tap(120, 100), ('page', 'bar_tpox')]),
    ('locus', [soft(1), ('skip', 'locus_menu'), pick(1, 5, 2), ('skip', 'first_allele'), ('skip', 'second_allele'), ('page', 'tpox_8_11'),
               soft(1), pick(2), ('skip', 'type_form'), ans({'flA': 9.25, 'flB': 9, 'flP': 0.1, 'flQ': 0.1}), ('box', 'type_refused'),
               soft(1), pick(2), ans({'flA': 6, 'flB': 9, 'flP': 0.006, 'flQ': 0.094}), ('page', 'typed'),
               soft(1), pick(3), ('page', 'taken_out'),
               soft(1), pick(4, 1), ('skip', 'add_list'), ('skip', 'csf1po_form'), ans({'flA': 10, 'flB': 12, 'flP': 0.25, 'flQ': 0.3}), ('page', 'csf1po_added'),
               soft(6), pick(5, 1), ('page', 'lucy')]),
    ('group', [soft(2), ('skip', 'group_menu'), pick(2), ('box', 'asian_refused'), soft(2), pick(1), ('page', 'african_american'),
               soft(6), pick(5, 1), ('page', 'lucy')]),
    ('common', [soft(6), pick(5, 4), ('page', 'common'), tap(116, 170), ('page', 'common_005'), key('Left'), ('page', 'common_0049'),
                tap(196, 100), ('page', 'common_bar20'), tap(36, 100), ('page', 'common_bar1'), soft(6), pick(4)]
               + sum([[('page', 'common_every_%d' % k), key('Enter')] for k in range(1, 6)], [])
               + [('page', 'common_after_every'), soft(6), pick(5, 1), ('page', 'lucy')]),
    ('pater', [soft(6), pick(5, 4), soft(4), ('page', 'common_pater'), key('Right'), key('Right'), ('page', 'common_pater_3'),
               tap(36, 100), ('page', 'common_pater_1'), soft(3), ('page', 'common_chances'), key('Enter'),
               soft(1), pick(1), ('skip', 'trio_menu'), ('skip', 'trio_form'), ans(CANCEL),
               soft(1), pick(1), ans({'fqC1': 10, 'fqC2': 12, 'fqM1': 11, 'fqM2': 12, 'fqF1': 7, 'fqF2': 11}), ('page', 'excluded'),
               soft(1), pick(1), ans({'fqC1': 10, 'fqC2': 12, 'fqM1': 11, 'fqM2': 13, 'fqF1': 12, 'fqF2': 12}), ('box', 'mother_refused'),
               soft(6), pick(5, 3), ('page', 'lucy_pater'), soft(3), ('page', 'lucy_chances'), key('Enter'),
               soft(1), pick(2), ('page', 'lucy_out_1'), soft(1), pick(2), ('page', 'lucy_out_2'), soft(1), pick(2), ('box', 'lucy_out_refused'),
               soft(1), pick(3, 1), ('box', 'lucy_add_refused'), soft(6), pick(5, 3), soft(2), pick(2), ('box', 'lucy_pater_asian'),
               soft(4), ('page', 'back_to_profile'), soft(6), pick(5, 1), ('page', 'lucy')]),
    ('search', [soft(5), ('page', 'search'), key('Right'), ('page', 'right'), key('Left'), key('Left'), ('page', 'left_2'),
                key('Up'), ('page', 'up'), key('Down'), ('page', 'down'), tap(60, 100), ('page', 'tap_60'), tap(150, 100), ('page', 'tap_150'),
                soft(1), ('skip', 'p_form'), ans({'fdV': 1}), ('box', 'p_refused'), soft(1), ans({'fdV': 1000000}), ('page', 'p_million'),
                soft(2), ans({'fnV': 2.5}), ('box', 'n_refused'), soft(2), ans({'fnV': 10000}), ('page', 'n_10000'),
                soft(3), ('page', 'profile_p'), soft(6), pick(5, 6), ('page', 'handbook'), soft(6), pick(5, 5), ('page', 'aitken_taroni'),
                soft(6), pick(5, 4), soft(6), pick(5, 7), ('page', 'common_ndis'), soft(6), pick(5, 1), ('page', 'lucy')]),
    ('every', [soft(6), pick(4)] + sum([[('page', 'every_%d' % k), key('Enter')] for k in range(1, 4)], []) + [('page', 'after_every')]),
    ('help', [soft(6), pick(6)] + sum([[('page', 'help_%d' % k), key('Enter')] for k in range(1, 9)], []) + [('page', 'after_help')]),
    ('quit', [soft(6), pick(7), ('ret', 'returned')]),
]
REST = {}


def replay(steps):
    """the harness after the steps, with no idle key: it stops at the page on the screen, or ends with what ProfileLab
    returns (the quit stage)"""
    h = Harness(PROG, idle_key=None, home_minus=True, seed=1)
    h.max_screens = 6000
    for kind, v in steps:
        if kind == 'do': v(h)
    ret = None
    try:
        ret = h.execute('ProfileLab()')
    except Exception as e:
        if type(e).__name__ != 'HarnessStall': raise
    return h, ret


def boxtext(path):
    """the words of a message box alone, as vc_ProfileLab.boxtext reads them: the capture cut to the extent of the box's fill,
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
