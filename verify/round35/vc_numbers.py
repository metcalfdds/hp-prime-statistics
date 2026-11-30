# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 35: every number on the screens of GlassLab beta ver01 on the Virtual Calculator, beside the PC
harness's for the same keys (round 34's vc_numbers.py for LRLab, with GlassLab's stages of verify/round35/vc_GlassLab.py).
GlassLab draws no random numbers, so the harness, given the tour's keys, taps and typed values in the same order, must
draw the same texts; each capture of verify/round35/vc/ is read by tesseract and every text of the harness's page (or
message box) that holds a digit is looked for in what tesseract read, both kept to their letters and digits
(vcdrive.norm); a message box is read twice, whole and cut to the box's own fill (the box alone: vc_GlassLab.boxtext).
A text that tesseract did not find is listed, to be read in the picture by eye; the record of that reading is
verify/round35/vc_record.txt.

The tour's stages follow one another on the calculator, so a capture's state is everything the tour did before it:
each capture is set up here by replaying every stage before its own and its own stage up to it (Harness with no idle
key stops, with HarnessStall, at the page the program is showing when the script runs out).  Where the tour pressed
Enter to close a message box, the harness has nothing to press (its MSGBOX takes no key); where it pressed Enter to
leave a page of GlassLab's own (the page of every number, help), the harness presses Enter too.  Forms and menus are
the calculator's own drawing and are not read here.

    python3 verify/round35/vc_numbers.py           (a few minutes; writes vc_numbers_output.txt beside it)
    python3 verify/round35/vc_numbers.py --dry     (no captures: each step of the tour in the harness, with the page or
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

# GL_PROG, GL_VCD and GL_OUT name another file, folder of captures and output (the first file's tour: vc_first_file/)
PROG = os.environ.get('GL_PROG', os.path.join('candidates', 'GlassLab_beta_ver01.txt'))
VCD = os.environ.get('GL_VCD', os.path.join(HERE, 'vc'))
OUTF = os.environ.get('GL_OUT', os.path.join(HERE, 'vc_numbers_output.txt'))
K = {n: (int(26.7 + 53.4 * (n - 1)), 228) for n in range(1, 7)}

# each stage is a list of steps: ('do', fn) changes the state, ('page', name) and ('box', name) are captures of a page of
# GlassLab's own or of a message box, ('skip', name) a capture of a form or a menu, which the calculator draws itself, and
# ('ret', name) the line that GlassLab returns
def soft(n): return ('do', lambda h: h.tap(*K[n]))
def key(*k): return ('do', lambda h: h.press(*k))
def tap(x, y): return ('do', lambda h: h.tap(x, y))
def ans(a): return ('do', lambda h: h.answer(a))
def pick(*n): return ('do', lambda h: h.choose(*n))


FIRST = [soft(6), pick(5), pick(1), ('page', 'first_again')]     # Menu, Load an example, Table 18.1
STAGES = [
    ('start', [('page', 'welcome'), key('Enter'), ('page', 'first')]),
    ('elements', [key('Right'), ('page', 'right_1'), key('Up'), ('page', 'up_1'), key('Left'), ('page', 'left_1'),
                  key('Down', 'Down'), ('page', 'down_2'), tap(170, 80), ('page', 'tap_170'), tap(150, 80), ('page', 'tap_150'),
                  tap(120, 80), ('page', 'tap_120')] + FIRST),
    ('kform', [soft(1), ('skip', 'k_form'), ans({'fkV': 10.5}), ('box', 'k_refused'), tap(230, 34), ('skip', 'k_form_tap'),
               ans({'fkV': 5.25}), ('page', 'k_5_25'), soft(1), ans(CANCEL), ('page', 'k_cancel')] + FIRST),
    ('rule', [soft(2), ('skip', 'rule_menu'), pick(2), ('page', 'e2926'), soft(2), pick(4), ('page', 'own_sd'),
              soft(2), pick(3), ('page', 'own_3'), soft(2), pick(1), ('page', 'e2330')]),
    ('every_e', [soft(5), ('page', 'every_1'), key('Enter'), ('page', 'every_2'), key('Enter'), ('page', 'back')]),
    ('errors', [soft(4), ('page', 'errors'), key('Right'), ('page', 'right_1'), key('Up'), ('page', 'up_10'),
                tap(100, 90), ('page', 'tap_100'), soft(1), ('skip', 'set_form'), ans({'foN': 31}), ('box', 'r_refused'),
                soft(1), ans({'foN': 9, 'foS': 2, 'foP': 14}), ('page', 'r9_2_14'), soft(5), ('page', 'every_9'), key('Enter'),
                soft(1), ans({'foN': 3, 'foS': 4, 'foP': 10}), ('page', 'r3_4_10'), soft(2), pick(2), ('page', 'errors_e2926'),
                soft(5), ('page', 'every_e2926'), key('Enter'), soft(2), pick(1), ('page', 'errors_e2330'), soft(3), ('page', 'back')]),
    ('ri', [soft(6), pick(2), ('page', 'ri'), key('Up'), ('page', 'up_1'), key('Down', 'Down'), ('page', 'down_2'),
            key('Right'), ('page', 'right_1'), key('Left'), ('page', 'left_1'), tap(77, 80), ('page', 'tap_77'),
            tap(150, 170), ('page', 'slider_150'), tap(40, 170), ('page', 'slider_40'), soft(5), ('page', 'every'), key('Enter')] + FIRST),
    ('riforms', [soft(6), pick(2), soft(1), ('skip', 'window_form'), ans({'fwX': 10001}), ('box', 'mean_refused'),
                 soft(1), ans({'fwX': 1.52, 'fwM': 4, 'fwS': 0.00005}), ('page', 'window_typed'),
                 soft(2), ('skip', 'found_form'), ans({'ffY': 1.52003, 'ffN': 2}), ('page', 'found_typed'),
                 soft(3), ('skip', 'width_form'), ans({'flV': 0.12}), ('page', 'width_typed'),
                 soft(3), ans({'flV': 11}), ('box', 'width_refused'), soft(5), ('page', 'every_typed'), key('Enter')] + FIRST),
    ('ridata', [soft(6), pick(2), soft(4), ('skip', 'data_menu'), pick(3), ('page', 'lucy'), soft(5), ('page', 'lucy_every'), key('Enter'),
                soft(4), pick(2), ('skip', 'list_form'), ans({'fbI': 7}), ('box', 'list_refused'),
                soft(4), pick(1), ('page', 'lambert_evett')] + FIRST),
]
ex = []
for n in range(1, 8):
    ex += [soft(6), pick(5, n), ('page', 'example_%d' % n)]
    if n >= 2:
        ex += [soft(5), ('page', 'example_%d_every' % n), key('Enter')]
STAGES += [
    ('examples', ex + FIRST),
    ('help', [soft(6), pick(6)] + sum([[('page', 'help_%d' % k), key('Enter')] for k in range(1, 10)], []) + [('page', 'after_help')]),
    ('quit', [soft(6), pick(7), ('ret', 'returned')]),
]
# what the tour looks for on its captures (vc_GlassLab.py's V.must), kept to letters and digits
MUST = {('start', 'welcome'): ['GlassLab', 'betaver01'], ('start', 'first'): ['SDused'],
        ('elements', 'first_again'): ['SDused', 'distinguishable'], ('kform', 'k_refused'): ['nothingwas'],
        ('kform', 'k_cancel'): ['SDused'], ('rule', 'e2330'): ['distinguishable'], ('every_e', 'every_1'): ['Everynumber'],
        ('every_e', 'every_2'): ['Everynumber'], ('every_e', 'back'): ['SDused'], ('errors', 'errors'): ['Howoften'],
        ('errors', 'r_refused'): ['nothingwas'], ('errors', 'back'): ['SDused'], ('ri', 'ri'): ['Widthofthebumps'],
        ('ri', 'every'): ['Everynumber'], ('riforms', 'mean_refused'): ['nothingwas'], ('riforms', 'width_refused'): ['nothingwas'],
        ('ridata', 'list_refused'): ['nothingwas'], ('quit', 'returned'): ['GlassLab']}
for k_ in range(1, 10): MUST[('help', 'help_%d' % k_)] = ['help%d9' % k_]


def replay(steps):
    """the harness after the steps, with no idle key: it stops at the page on the screen, or ends with what GlassLab
    returns (the quit stage)"""
    h = Harness(PROG, idle_key=None, home_minus=True, seed=1)
    h.max_screens = 6000
    for kind, v in steps:
        if kind == 'do': v(h)
    ret = None
    try:
        ret = h.execute('GlassLab()')
    except Exception as e:
        if type(e).__name__ != 'HarnessStall': raise
    return h, ret


def boxtext(path):
    """the words of a message box alone, as vc_GlassLab.boxtext reads them: the capture cut to the extent of the box's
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
