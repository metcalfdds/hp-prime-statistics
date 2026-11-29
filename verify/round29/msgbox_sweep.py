#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""msgbox_sweep.py -- round 28 (29 Nov 2026): the new device fact 12 of tools/prime_facts_v1.py (a MSGBOX wraps its
words itself and shows five lines; tools/msgbox_fit_v1.py) against every program a student can have: the 31
Statisticles in programs/, the bonus, and the five candidates.  DescribeLab's third file refused a start in a sentence
of six lines, and the Virtual Calculator showed five; the harness, and every check that counted a box's lines by its
line breaks, had passed it.  The words of a box made of words alone are checked without running anything (409 of them
in the fleet, none over five lines); a box with numbers in it is checked as the program makes it: each program is
driven by the monkey (tools/monkey_v1b.py, 150 random events a run, seeds 3000 and up, lists on, as fact11_sweep.py
does), every box shown in any run is set as the calculator sets it, and each that needs more than five lines is
listed with its program, its routine and a seed that shows it (--replay).

    python3 verify/round29/msgbox_sweep.py [RUNS] [NAME ...]   (100 a program by default; GaltonBoard gets RUNS/10;
                                                               NAMEs, such as PowerViz, limit it to those programs)

Written during round 28 and kept in round 29's folder, whose work it started.  It sets each box with the model as
tools/msgbox_fit_v1.py stands when it runs.  Its run over the whole fleet with the model at 223 pixels (round 28's
width) is msgbox_sweep_output_223px.txt: 37 programs, 801 different boxes, 86 over five lines, all of them in AgreeLab
(1), DNAMixLR (1) and PowerViz (84).  At 225 pixels, the width round 29 found a box shows whole, a line can only hold
more, so the other 34 programs stay at none.  Those three, run again at 225 pixels with their ver01 files from git
(msgbox_sweep_three_225px.txt): AgreeLab 0, DNAMixLR 1, PowerViz 84.
"""
import glob, io, os, re, sys, time, warnings
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
TOOLS = os.path.join(ROOT, 'tools')
os.environ.setdefault('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS)
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 100
NAMES = sys.argv[2:]                  # round 29: limit the sweep to these programs (PowerViz, ...)
os.chdir(TOOLS)
sys.argv = ['monkey_v1b.py']
import monkey_v1b as M  # noqa: E402
import msgbox_fit_v1 as MF  # noqa: E402
R = M.R
SEEN = []
_init = R.MsgBox.__init__


def _rec(self, text, func):
    _init(self, text, func)
    SEEN.append((text, func))


R.MsgBox.__init__ = _rec
UNMEASURED = set()


def lines_of(text):
    """the model's lines; a glyph that was not measured on the Virtual Calculator counts as 14 pixels, the widest"""
    try:
        return MF.box_lines(text)
    except KeyError:
        for c in text:
            if str(ord(c)) not in MF._G: UNMEASURED.add(c)
        safe = ''.join(c if str(ord(c)) in MF._G else 'W' for c in text)     # W: 12 pixels in the box's font
        return MF.box_lines(safe)


CALL = {'Norm3': 'Norm3(0,1,1.96)', 'DataLoad': 'DATALOAD()', 'NormExplorer': 'NormExp()', 'PowerViz': 'POWERVIZ()',
        'TTestLab': 'TTESTLAB()', 'TTestLabG': 'TTESTLABG()'}
files = sorted(glob.glob(os.path.join(ROOT, 'programs', '*.txt'))) + sorted(glob.glob(os.path.join(ROOT, 'extras', 'sudoku', 'Sudoku_beta_ver*.txt'))) \
    + sorted(glob.glob(os.path.join(ROOT, 'candidates', '*.txt')))
if NAMES:
    files = [f for f in files if os.path.basename(f).split('_beta_')[0] in NAMES]
found, t0, nboxes = [], time.time(), 0
for p in files:
    name = re.match(r'([A-Za-z0-9]+?)_', os.path.basename(p)).group(1)
    call = CALL.get(name, name + '()')
    runs = RUNS if name != 'GaltonBoard' else max(5, RUNS // 10)
    seen, verdicts = {}, {}
    # the boxes made of words alone, read from the source
    for c in re.findall(r'MSGBOX\((.*?)\);', io.open(p, encoding='utf-8').read()):
        m = re.fullmatch(r'\s*"([^"]*)"\s*', c)
        if m: seen.setdefault(m.group(1).replace('\\n', '\n'), ('the source', None))
    for k in range(runs):
        del SEEN[:]
        try:
            r = M.one_run(p, call, 3000 + k, 150, 60, True)
        except Exception as e:
            r = {'verdict': 'ERR', 'detail': str(e)[:200]}
        verdicts[r['verdict']] = verdicts.get(r['verdict'], 0) + 1
        for text, func in SEEN:
            if text not in seen or seen[text][1] is None: seen[text] = (func, 3000 + k)
    long_ = [(t, f, sd, lines_of(t)) for t, (f, sd) in seen.items() if len(lines_of(t)) > MF.LINES]
    nboxes += len(seen)
    found += [(os.path.basename(p),) + x for x in long_]
    print('%-34s %4d runs %s, %4d different boxes, %d over five lines' % (os.path.basename(p), runs, dict(sorted(verdicts.items())),
                                                                         len(seen), len(long_)), flush=True)
print('\n%d programs, %d different boxes, %d over five lines (%.0f s)' % (len(files), nboxes, len(found), time.time() - t0))
for f, t, fn, sd, ls in found:
    print('\n%s, in %s, %s: %d lines, the box shows five' % (f, fn, 'seed %d' % sd if sd is not None else 'words alone', len(ls)))
    for l in ls: print('      %3d  %s' % (MF.px(''.join(c if str(ord(c)) in MF._G else 'W' for c in l)), l))
if UNMEASURED:
    print('\nglyphs not measured on the Virtual Calculator, counted as W: %s' % ' '.join(sorted(UNMEASURED)))
