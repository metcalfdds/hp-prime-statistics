# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 37: every number on the screens of LineupLab beta ver01 on the Virtual Calculator, beside the
PC harness's for the same keys (round 36's vc_numbers.py for TippettLab, with LineupLab's stages of
verify/round37/vc_LineupLab.py).  LineupLab draws no random numbers, so the harness, given the tour's keys, taps and typed values in the same order, must
draw the same texts; each capture of verify/round37/vc/ is read by tesseract and every text of the harness's page (or
message box) that holds a digit is looked for in what tesseract read, both kept to their letters and digits
(vcdrive.norm); a message box is read twice, whole and cut to the box's own fill (the box alone: vc_LineupLab.boxtext).
A text that tesseract did not find is listed, to be read in the picture by eye; the record of that reading is
verify/round37/vc_record.txt.

The tour's stages follow one another on the calculator, so a capture's state is everything the tour did before it:
each capture is set up here by replaying every stage before its own and its own stage up to it (Harness with no idle
key stops, with HarnessStall, at the page the program is showing when the script runs out).  Where the tour pressed
Enter to close a message box, the harness has nothing to press (its MSGBOX takes no key); where it pressed Enter to
leave a page of LineupLab's own (the pages of every number, help), the harness presses Enter too.  Forms and menus are
the calculator's own drawing and are not read here.

    python3 verify/round37/vc_numbers.py           (a few minutes; writes vc_numbers_output.txt beside it)
    python3 verify/round37/vc_numbers.py --dry     (no captures: each step of the tour in the harness, with the page or
                                                    the form it leaves and the words that the tour looks for)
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

# LU_PROG, LU_VCD and LU_OUT name another file, folder of captures and output
PROG = os.environ.get('LU_PROG', os.path.join('candidates', 'LineupLab_beta_ver01.txt'))
VCD = os.environ.get('LU_VCD', os.path.join(HERE, 'vc'))
OUTF = os.environ.get('LU_OUT', os.path.join(HERE, 'vc_numbers_output.txt'))
K = {n: (int(26.7 + 53.4 * (n - 1)), 228) for n in range(1, 7)}

# each stage is a list of steps: ('do', fn) changes the state, ('page', name) and ('box', name) are captures of a page of
# LineupLab's own or of a message box, ('skip', name) a capture of a form or a menu, which the calculator draws itself, and
# ('ret', name) the line that LineupLab returns
def soft(n): return ('do', lambda h: h.tap(*K[n]))
def key(*k): return ('do', lambda h: h.press(*k))
def tap(x, y): return ('do', lambda h: h.tap(x, y))
def ans(a): return ('do', lambda h: h.answer(a))
def pick(*n): return ('do', lambda h: h.choose(*n))


STAGES = [
    ('start', [('page', 'welcome'), key('Enter'), ('page', 'first')]),
    ('roc', [key('Left'), ('page', 'left_1'), key('Left', 'Left'), ('page', 'left_3'), key('Right'), ('page', 'right_1'),
             tap(47, 131), ('page', 'tap_us90'), soft(3), ('page', 'area_off'), soft(3), ('page', 'area_on'),
             key(*(['Right'] * 9)), ('page', 'back')]),
    ('sure', [soft(2), ('page', 'sure'), key('Left'), ('page', 'left_1'), key('Left'), ('page', 'left_2'), key('Right', 'Right'),
              ('page', 'right_2'), key('Up'), ('page', 'up_1'), key('Down', 'Down'), ('page', 'down_2'), soft(3), ('page', 'each'),
              key('Left'), ('page', 'each_left'), soft(3), ('page', 'groups'), soft(4), ('skip', 'guilty_menu'), pick(2),
              ('skip', 'guilty_form'), ans({'gyV': 37}), ('page', 'guilty_37'), soft(4), pick(2), ans({'gyV': 0}), ('box', 'guilty_0_refused'),
              tap(230, 30), pick(1), ('page', 'as_in_study'), key('Esc'), ('page', 'esc')]),
    ('every', [soft(4), ('page', 'every_1'), key('Enter'), ('page', 'every_2'), key('Enter'), ('page', 'every_3'), key('Enter'), ('page', 'back')]),
    ('study2', [soft(1), pick(2), ('page', 'roc'), key('Left', 'Left'), ('page', 'left_2'), soft(2), ('page', 'sure'), soft(3), ('page', 'each'),
                soft(5), ('page', 'every_1'), key('Enter'), ('page', 'every_2'), key('Enter'), ('page', 'every_3'), key('Enter'), ('page', 'back'),
                soft(2), ('page', 'roc_again'), soft(1), pick(1), ('page', 'study1')]),
    ('own', [soft(1), pick(3), ('skip', 'kinds'), pick(1), ('skip', 'levels_form'), ans({'foI': 7}), ('box', 'd7_refused'),
             soft(1), pick(3), pick(1), ans({'foI': 12}), ('box', 'd12_refused'), ('page', 'after')]),
    ('help', [soft(5)] + sum([[('page', 'help_%d' % k), key('Enter')] for k in range(1, 9)], []) + [('page', 'after_help')]),
    ('quit', [soft(6), pick(7), ('ret', 'returned')]),
]
# what the tour looks for on its captures (vc_LineupLab.py's V.must), kept to letters and digits
MUST = {('start', 'welcome'): ['LineupLab', 'betaver01'], ('start', 'first'): ['culprit', 'Confidenceof', '0ormore'],
        ('roc', 'tap_us90'): ['90ormore'], ('roc', 'back'): ['culprit', 'Confidenceof', '0ormore'], ('sure', 'sure'): ['Guiltysuspects'],
        ('sure', 'guilty_37'): ['Guiltysuspects', '37'], ('sure', 'guilty_0_refused'): ['nothingwas'],
        ('sure', 'as_in_study'): ['Guiltysuspects', 'asinthestudy'], ('sure', 'esc'): ['culprit', 'Confidenceof'],
        ('every', 'every_1'): ['Everynumber'], ('every', 'every_2'): ['Everynumber'], ('every', 'every_3'): ['Everynumber'],
        ('every', 'back'): ['culprit', 'Confidenceof'], ('study2', 'roc'): ['culprit', 'Confidenceof', 'lookalike'],
        ('study2', 'sure'): ['Guiltysuspects'], ('study2', 'every_1'): ['Everynumber'], ('study2', 'back'): ['Guiltysuspects'],
        ('study2', 'roc_again'): ['culprit', 'Confidenceof'], ('study2', 'study1'): ['culprit', 'Confidenceof', 'USandUK', '0ormore'],
        ('own', 'd7_refused'): ['nothingwas'], ('own', 'd12_refused'): ['nothingwas'], ('own', 'after'): ['culprit', 'Confidenceof', 'USandUK'],
        ('help', 'after_help'): ['culprit', 'Confidenceof'], ('quit', 'returned'): ['LineupLab']}
for k_ in range(1, 9): MUST[('help', 'help_%d' % k_)] = ['help%d8' % k_]


def replay(steps):
    """the harness after the steps, with no idle key: it stops at the page on the screen, or ends with what LineupLab
    returns (the quit stage)"""
    h = Harness(PROG, idle_key=None, home_minus=True, seed=1)
    h.max_screens = 6000
    for kind, v in steps:
        if kind == 'do': v(h)
    ret = None
    try:
        ret = h.execute('LineupLab()')
    except Exception as e:
        if type(e).__name__ != 'HarnessStall': raise
    return h, ret


def boxtext(path):
    """the words of a message box alone, as vc_LineupLab.boxtext reads them: the capture cut to the extent of the box's
    fill, RGB(232,241,246), the one place on the screen in that colour"""
    from PIL import Image
    im = Image.open(path).convert('RGB'); px = im.load()
    pts = [(x, y) for y in range(im.size[1]) for x in range(im.size[0]) if px[x, y] == (232, 241, 246)]
    if not pts: return ''
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    return V.ocr(path, (x1 - x0 + 1, y1 - y0 + 1, x0, y0), 6)


out = []


def dry():
    """each capture of the tour in the harness: what is on the screen there, and whether the tour's words are in it"""
    prefix = []; bad = 0
    for stage, steps in STAGES:
        for i, (kind, name) in enumerate(steps):
            if kind == 'do': continue
            h, ret = replay(prefix + steps[:i])
            if kind == 'box':
                texts = [h.msgboxes[-1].text] if h.msgboxes else []
            elif kind == 'ret':
                texts = [str(ret)]
            elif kind == 'skip':
                last = (h.inputs[-1].title if h.inputs else '') + ' / ' + (str(h.chooses[-1].title) if h.chooses else '')
                texts = ['(form or menu) ' + last]
            else:
                texts = [t.text for t in h.pages[-1].texts] if h.pages else []
            got = V.norm(' '.join(texts))
            miss = [w for w in MUST.get((stage, name), []) if w.lower() not in got.lower()]
            bad += bool(miss)
            print('%-9s %-18s %-5s %s%s' % (stage, name, kind, (h.pages[-1].func if h.pages else '') + ' ' + got[:110],
                                            ('   MISSING ' + ', '.join(miss)) if miss else ''), flush=True)
        prefix = prefix + steps
    print('dry run: %d captures miss a word the tour looks for' % bad)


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
    io.open(OUTF, 'w', encoding='utf-8').write('\n'.join(out) + '\n')


if __name__ == '__main__':
    dry() if '--dry' in sys.argv else main()
