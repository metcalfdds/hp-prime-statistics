# -*- coding: utf-8 -*-
"""vc_numbers.py -- round 38: every number on the screens of NetLab beta ver01 on the Virtual Calculator, beside the
PC harness's for the same keys (round 37's vc_numbers.py for LineupLab, with NetLab's stages of
verify/round38/vc_NetLab.py).  NetLab draws no random numbers, so the harness, given the tour's keys, taps and typed
values in the same order, must draw the same texts; each capture of verify/round38/vc/ is read by tesseract and every text of the harness's page (or
message box) that holds a digit is looked for in what tesseract read, both kept to their letters and digits
(vcdrive.norm); a message box is read twice, whole and cut to the box's own fill (the box alone: vc_NetLab.boxtext).
A text that tesseract did not find is listed, to be read in the picture by eye; the record of that reading is
verify/round38/vc_record.txt.

The tour's stages follow one another on the calculator, so a capture's state is everything the tour did before it:
each capture is set up here by replaying every stage before its own and its own stage up to it (Harness with no idle
key stops, with HarnessStall, at the page the program is showing when the script runs out).  Where the tour pressed
Enter to close a message box, the harness has nothing to press (its MSGBOX takes no key); where it pressed Enter to
leave a page of NetLab's own (the pages of steps, every number, the tables and help), the harness presses Enter too.  Forms and menus are
the calculator's own drawing and are not read here.

    python3 verify/round38/vc_numbers.py           (a few minutes; writes vc_numbers_output.txt beside it)
    python3 verify/round38/vc_numbers.py --dry     (no captures: each step of the tour in the harness, with the page or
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

# NW_PROG, NW_VCD and NW_OUT name another file, folder of captures and output
PROG = os.environ.get('NW_PROG', os.path.join('candidates', 'NetLab_beta_ver01.txt'))
VCD = os.environ.get('NW_VCD', os.path.join(HERE, 'vc'))
OUTF = os.environ.get('NW_OUT', os.path.join(HERE, 'vc_numbers_output.txt'))
K = {n: (int(26.7 + 53.4 * (n - 1)), 228) for n in range(1, 7)}

# each stage is a list of steps: ('do', fn) changes the state, ('page', name) and ('box', name) are captures of a page of
# NetLab's own or of a message box, ('skip', name) a capture of a form or a menu, which the calculator draws itself, and
# ('ret', name) the line that NetLab returns
def soft(n): return ('do', lambda h: h.tap(*K[n]))
def key(*k): return ('do', lambda h: h.press(*k))
def tap(x, y): return ('do', lambda h: h.tap(x, y))
def ans(a): return ('do', lambda h: h.answer(a))
def pick(*n): return ('do', lambda h: h.choose(*n))


STAGES = [
    ('start', [('page', 'welcome'), key('Enter'), ('page', 'cab')]),
    ('cab', [tap(272, 73), ('page', 'witness_blue'), tap(272, 153), ('page', 'flake_blue'), tap(272, 153), ('page', 'flake_forgot'),
             tap(150, 8), ('page', 'tap_title'), tap(160, 78), ('page', 'name_tap'), key('Right'), ('page', 'right'),
             key('Up'), ('page', 'up_white'), key('Up'), ('page', 'up_again'), key('Down'), ('page', 'down_blue'),
             key('Left', 'Left', 'Left'), ('page', 'left_wrap'), key('Down'), ('page', 'down_flake')]),
    ('steps', [soft(2), ('page', 'steps'), key('Enter'), ('page', 'back')]),
    ('every', [soft(4), ('page', 'every_1'), key('Enter'), ('page', 'every_2'), key('Enter'), ('page', 'every_3'), key('Enter'), ('page', 'back')]),
    ('tables', [soft(1), ('page', 'forget'), tap(272, 73), ('page', 'witness'), soft(3), ('page', 'tables'), tap(100, 35), ('skip', 'fleet_form'),
                ans({'fmA': 0.5}), ('page', 'tables_05'), key('Enter'), ('page', 'witness_05'), soft(3), tap(100, 66), ('skip', 'cab_form'),
                ans({'fmA': 2}), ('box', 'cab_refused'), ('page', 'tables_after'), tap(100, 66), ans(CANCEL), ('page', 'tables_cancel'),
                key('Enter'), ('page', 'network_after'), soft(6), pick(1), ('skip', 'which_menu'), pick(1), ('page', 'cab_again')]),
    ('dna', [soft(6), pick(2), ('skip', 'rows_menu'), pick(1), ('page', 'row1'), tap(160, 115), ('box', 'no_refused'), ('page', 'row1_after'),
             soft(6), pick(2), pick(2), ('page', 'row2'), soft(2), ('page', 'steps_row2'), key('Enter'), ('page', 'back_row2'),
             tap(160, 95), ('page', 'profiles_yes'), soft(2), ('page', 'steps_chain'), key('Enter'), ('page', 'back_chain'),
             soft(4), ('page', 'every_1'), key('Enter'), ('page', 'every_2'), key('Enter'), ('page', 'back_every'),
             soft(3), ('page', 'tables'), tap(100, 108), ('skip', 'fpp_form'), ans({'fmA': 1, 'fmZ': 0.01}), ('page', 'tables_own'),
             key('Enter'), ('page', 'own')]),
    ('help', [soft(5)] + sum([[('page', 'help_%d' % k), key('Enter')] for k in range(1, 11)], []) + [('page', 'after_help')]),
    ('quit', [soft(6), pick(8), ('ret', 'returned')]),
]
# what the tour looks for on its captures (vc_NetLab.py's V.must), kept to letters and digits
CAB, DNA = ['tapwhatisknown', 'hitandruncab'], ['tapwhatisknown', 'reportedDNAmatch']
MUST = {('start', 'welcome'): ['NetLab', 'betaver01'], ('start', 'cab'): CAB + ['380'],
        ('cab', 'witness_blue'): ['682'], ('cab', 'flake_blue'): ['951'], ('cab', 'flake_forgot'): ['682'], ('cab', 'tap_title'): ['Tapastate'],
        ('cab', 'down_blue'): ['682'], ('cab', 'down_flake'): ['951'],
        ('steps', 'steps'): ['Stepbystep'], ('steps', 'back'): CAB + ['951'],
        ('every', 'every_1'): ['Everynumber13'], ('every', 'every_2'): ['Everynumber23'], ('every', 'every_3'): ['Everynumber33'],
        ('every', 'back'): CAB + ['951'],
        ('tables', 'forget'): ['Nothingisknownnow'], ('tables', 'witness'): ['682'], ('tables', 'tables'): ['Thetablesofchances'],
        ('tables', 'tables_05'): ['Thetablesofchances'], ('tables', 'witness_05'): CAB + ['778'], ('tables', 'cab_refused'): ['nothingwas'],
        ('tables', 'tables_after'): ['Thetablesofchances'], ('tables', 'tables_cancel'): ['Thetablesofchances'],
        ('tables', 'network_after'): CAB + ['778'], ('tables', 'cab_again'): CAB + ['380'],
        ('dna', 'row1'): DNA + ['Row1ofTable138'], ('dna', 'no_refused'): ['nothingwas'], ('dna', 'row1_after'): DNA + ['Row1ofTable138'],
        ('dna', 'row2'): DNA + ['Row2ofTable138'], ('dna', 'steps_row2'): ['Stepbystep'], ('dna', 'steps_chain'): ['Stepbystep'],
        ('dna', 'every_1'): ['Everynumber12'], ('dna', 'every_2'): ['Everynumber22'], ('dna', 'tables'): ['Thetablesofchances'],
        ('dna', 'tables_own'): ['Thetablesofchances'], ('dna', 'own'): DNA + ['Yourownnumbers'],
        ('help', 'after_help'): ['tapwhatisknown'], ('quit', 'returned'): ['NetLab']}
for k_ in range(1, 11): MUST[('help', 'help_%d' % k_)] = ['help%d10' % k_]


def replay(steps):
    """the harness after the steps, with no idle key: it stops at the page on the screen, or ends with what NetLab
    returns (the quit stage)"""
    h = Harness(PROG, idle_key=None, home_minus=True, seed=1)
    h.max_screens = 6000
    for kind, v in steps:
        if kind == 'do': v(h)
    ret = None
    try:
        ret = h.execute('NetLab()')
    except Exception as e:
        if type(e).__name__ != 'HarnessStall': raise
    return h, ret


def boxtext(path):
    """the words of a message box alone, as vc_NetLab.boxtext reads them: the capture cut to the extent of the box's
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
